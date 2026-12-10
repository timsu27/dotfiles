#!/usr/bin/env python3
"""Run the formal same-state distribution pipeline for one ticker."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

DEFAULT_REPO = Path("/Users/junlinsu/workspace/quantitative-trading")
NEW_YORK = ZoneInfo("America/New_York")
TICKER_PATTERN = re.compile(r"^[A-Z][A-Z0-9.-]{0,14}$")
STATE_LABELS = {
    "lower_tail": "bottom 10%",
    "lower_middle": "P10-P25",
    "middle": "P25-P75",
    "upper_middle": "P75-P90",
    "upper_tail": "top 10%",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticker", help="One equity ticker; case-insensitive")
    parser.add_argument("--as-of", type=date.fromisoformat, help="Last completed session date")
    parser.add_argument("--lookback-days", type=int, default=180)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--feed", choices=("iex", "sip"), default="iex")
    return parser.parse_args()


def resolve_repo(explicit: Path | None) -> Path:
    candidates = [
        explicit,
        Path(os.environ["QUANT_TRADING_REPO"]) if "QUANT_TRADING_REPO" in os.environ else None,
        Path.cwd(),
        DEFAULT_REPO,
    ]
    for candidate in candidates:
        if candidate and (candidate / "research/risk_distribution/run.py").is_file():
            return candidate.resolve()
    raise FileNotFoundError(
        "quantitative-trading repo not found; pass --repo or set QUANT_TRADING_REPO"
    )


def latest_conservative_session(now: datetime | None = None) -> date:
    current = (now or datetime.now(UTC)).astimezone(NEW_YORK)
    candidate = current.date()
    if current.time() < time(16, 15):
        candidate -= timedelta(days=1)
    while candidate.weekday() >= 5:
        candidate -= timedelta(days=1)
    return candidate


def percentile_value(horizon: dict[str, Any], probability: float) -> float | None:
    for item in horizon["conditioned"].get("quantiles", []):
        if item["probability"] == probability:
            return item["value"]["simple_return"]
    return None


def key_threshold(horizon: int) -> float:
    return {1: 0.01, 5: 0.05, 20: 0.10}[horizon]


def pct(value: float | None, *, signed: bool = False) -> str:
    if value is None:
        return "unavailable"
    pattern = "+.2f" if signed else ".1f"
    return f"{value * 100:{pattern}}%"


def support_label(count: int) -> str:
    if count == 0:
        return "unavailable"
    if count < 10:
        return "extremely fragile"
    if count < 15:
        return "fragile"
    if count < 30:
        return "limited"
    return "relatively supported"


def horizon_label(horizon: dict[str, Any]) -> str:
    if horizon["conditioned"]["status"] != "available":
        return "unavailable"
    count = horizon["conditioned"]["support"]["historical_return_count"]
    up = horizon["direction_comparison"]["positive"]["conditioned"]["probability"]
    down = horizon["direction_comparison"]["negative"]["conditioned"]["probability"]
    median = percentile_value(horizon, 0.5)
    if count >= 15 and up >= 0.65 and median is not None and median > 0:
        return "positive screen"
    if count >= 15 and down >= 0.65 and median is not None and median < 0:
        return "negative screen"
    return "mixed screen"


def render_summary(payload: dict[str, Any]) -> str:
    provenance = payload["data_provenance"]
    lines = [
        f"# Ticker State Summary: {payload['instrument_id']}",
        "",
        f"Forecast origin: {payload['forecast_origin']}",
        "",
        (
            f"Data: `{provenance['data_mode']}` / `{provenance['feed']}` / "
            f"`{payload['adjustment']}`; {provenance['daily_bar_count']} completed daily Bars "
            f"from {provenance['actual_start']} to {provenance['actual_end']}."
        ),
        "",
        "| Horizon | Latest / state | n | U / D / F | Delta Up | Terminal D/M/U | P10 / P50 / P90 | Mechanical read |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for horizon in payload["horizons"]:
        number = horizon["horizon"]
        latest = horizon["closed_horizon_position"]["simple_return"]
        state = horizon["closed_horizon_position"]["state"]
        conditioned = horizon["conditioned"]
        count = conditioned.get("support", {}).get("historical_return_count", 0)
        if conditioned["status"] != "available":
            lines.append(
                f"| {number} | {pct(latest, signed=True)} / `{state}` | 0 | unavailable | unavailable | unavailable | unavailable | unavailable |"
            )
            continue
        direction = horizon["direction_comparison"]
        up = direction["positive"]["conditioned"]["probability"]
        down = direction["negative"]["conditioned"]["probability"]
        flat = direction["flat"]["conditioned"]["probability"]
        delta = direction["positive"]["conditioned_minus_baseline"]
        cut = key_threshold(number)
        threshold = next(item for item in conditioned["thresholds"] if item["threshold"] == cut)
        terminal = threshold["terminal"]
        dmu = "/".join(
            pct(terminal[key])
            for key in ("probability_down", "probability_middle", "probability_up")
        )
        quantiles = "/".join(
            pct(percentile_value(horizon, probability), signed=True)
            for probability in (0.1, 0.5, 0.9)
        )
        read = f"{horizon_label(horizon)}; {support_label(count)}"
        lines.append(
            f"| {number} | {pct(latest, signed=True)} / `{state}` ({STATE_LABELS[state]}) | "
            f"{count} | {pct(up)}/{pct(down)}/{pct(flat)} | {delta * 100:+.1f}pp | "
            f"{dmu} @ +/-{cut * 100:.0f}% | {quantiles} | {read} |"
        )
    lines.extend(
        [
            "",
            "The mechanical read is a screening label, not a buy/sell instruction. Use the skill's cross-horizon rubric and current-event check before a conclusion.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    ticker = args.ticker.upper()
    if not TICKER_PATTERN.fullmatch(ticker):
        raise ValueError(f"invalid ticker: {args.ticker!r}")
    if args.lookback_days < 40:
        raise ValueError("lookback-days must be at least 40 for the 20-session horizon")
    if shutil.which("uv") is None:
        raise FileNotFoundError("uv is required")

    repo = resolve_repo(args.repo)
    last_session = args.as_of or latest_conservative_session()
    start_date = last_session - timedelta(days=args.lookback_days)
    end_exclusive = last_session + timedelta(days=1)
    output_root = args.output_root or Path(
        tempfile.mkdtemp(prefix=f"ticker-state-{ticker}-{last_session.isoformat()}-")
    )
    output_root.mkdir(parents=True, exist_ok=True)

    command = [
        "uv",
        "run",
        "python",
        "-m",
        "research.risk_distribution.run",
        "--data-mode",
        "catalog-range",
        "--symbol",
        ticker,
        "--start",
        f"{start_date.isoformat()}T00:00:00Z",
        "--end",
        f"{end_exclusive.isoformat()}T00:00:00Z",
        "--catalog-root",
        "data/catalog",
        "--config",
        "configs/risk_distribution.toml",
        "--output",
        str(output_root),
        "--feed",
        args.feed,
    ]
    completed = subprocess.run(
        command,
        cwd=repo,
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        sys.stderr.write(completed.stderr)
        return completed.returncode

    run_summary = json.loads(completed.stdout)
    formal_json = Path(run_summary["risk_distribution_json"])
    formal_markdown = Path(run_summary["risk_distribution_markdown"])
    payload = json.loads(formal_json.read_text(encoding="utf-8"))
    compact_markdown = formal_json.parent / "ticker_state_summary.md"
    compact_markdown.write_text(render_summary(payload), encoding="utf-8")

    print(
        json.dumps(
            {
                "ticker": ticker,
                "requested_start": f"{start_date.isoformat()}T00:00:00Z",
                "requested_end": f"{end_exclusive.isoformat()}T00:00:00Z",
                "actual_start": payload["data_provenance"]["actual_start"],
                "actual_end": payload["data_provenance"]["actual_end"],
                "daily_bar_count": payload["data_provenance"]["daily_bar_count"],
                "compact_summary": str(compact_markdown),
                "formal_markdown": str(formal_markdown),
                "formal_json": str(formal_json),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
