---
name: analyze-ticker-state
description: Run the quantitative-trading repository's split-adjusted 180-calendar-day same-state risk distribution for one equity ticker, summarize next 1/5/20-session probabilities, and explain buy, watch, wait, or avoid with sample-size and current-event checks. Use when a user supplies a ticker and asks for stock analysis, an entry assessment, same-state conditioned distribution, horizon probabilities, or whether the ticker is buyable or should be avoided.
---

# Analyze Ticker State

Run one ticker through the repository's representative `catalog-range` path, then interpret the formal output without turning a historical proportion into a guaranteed forecast.

## Execute

1. Normalize the ticker to uppercase.
2. Run:

   ```bash
   python3 ~/.codex/skills/analyze-ticker-state/scripts/run_ticker_state.py TICKER
   ```

   The only required argument is the ticker. Defaults are the latest conservatively completed U.S. session and a 180-calendar-day lookback. Use `--as-of YYYY-MM-DD` only when the user specifies a historical endpoint.
3. If market-data access requires credentials, network access, or sandbox escalation, request it. Do not substitute synthetic data.
4. Read both paths printed by the script:
   - `ticker_state_summary.md` for the compact 1/5/20-session table.
   - `risk_distribution.md` for baseline comparisons, terminal thresholds, path touch probabilities, VaR/ES, and provenance.
5. Confirm the actual first/last sessions, completed daily-Bar count, bar types, and forecast origin before interpreting.

The default repository is `/Users/junlinsu/workspace/quantitative-trading`. Override with `--repo` or the task-specific `QUANT_TRADING_REPO` environment variable when needed.

## Interpret

Read [references/interpretation.md](references/interpretation.md) whenever the user asks whether to buy, enter, hold, watch, wait, or avoid. Apply its cross-horizon rubric; do not rank solely by the largest Up probability.

Distinguish:

- `Current state`: percentile bucket of the latest completed h-session return.
- `Next horizon`: the immediately following historical segment of the same length.
- `U/D/F`: positive, negative, or zero terminal return.
- `D/M/U @ ±x%`: terminal return below, inside, or above the fixed band.
- `ΔUp`: conditioned Up probability minus the unconditional baseline, in percentage points.
- `P10/P50/P90`: empirical same-state terminal-return quantiles.

Treat terminal probability and path touch probability as different questions.

## Current-event check

If the user asks for a buy/avoid conclusion, browse for current information because this is financially consequential and time-sensitive.

1. Check the latest earnings release, guidance, scheduled earnings date, material acquisition, financing, regulatory event, or ticker change.
2. Prefer company investor relations and SEC filings; cite each current factual claim.
3. Flag an earnings event inside the proposed holding horizon as gap risk.
4. Explain when a catalyst may invalidate the historical state distribution.

Do not browse merely to restate the local historical table when the user asks only for the distribution.

## Respond

Lead with exactly one repository outcome status: **Demonstrated**, **Failed**, **Blocked**, or **Not demonstrated**.

Then provide:

1. Data window, forecast origin, actual Bar count, and provenance.
2. A 1/5/20-session summary table with latest return/state, n, U/D/F, ΔUp, fixed-band D/M/U, and P10/P50/P90.
3. One plain-language explanation per horizon.
4. A conclusion labeled `Buy candidate`, `Tactical only`, `Watch/wait`, `Avoid new longs`, or `Unavailable`.
5. The strongest reason the conclusion could be wrong, the heaviest regime assumption, and evidence that would reverse it.
6. Clickable links to the compact and formal Markdown reports.

Never present the result as personalized advice, a calibrated future probability, a price target, or authorization for live trading. Do not recommend deployment without out-of-sample evidence, costs, slippage, and competing explanations.
