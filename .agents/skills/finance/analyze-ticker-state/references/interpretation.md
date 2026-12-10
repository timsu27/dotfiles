# Same-state interpretation rubric

## Reliability first

Use conditioned support before probability:

| Support | Label | Use |
|---:|---|---|
| 0 | unavailable | Do not infer a distribution. |
| 1–9 | extremely fragile | Scenario only; one observation moves probability by at least 10pp. |
| 10–14 | fragile | Do not use as a standalone entry signal. |
| 15–29 | limited | Allow tactical interpretation with explicit caveat. |
| 30+ | relatively supported | Still not independent if rolling pairs overlap. |

Tail states naturally have smaller support. Do not promote a tail-state 100% result over a less spectacular result with materially greater support.

## State meaning

- `lower_tail`: bottom 10%; extremely weak latest return.
- `lower_middle`: P10–P25; weak.
- `middle`: P25–P75; ordinary.
- `upper_middle`: P75–P90; strong.
- `upper_tail`: top 10%; extremely strong.

State is relative to that ticker and horizon. It is not comparable as an absolute volatility level across tickers.

## Cross-horizon decision rubric

Use judgment rather than a hard score. The following are screening defaults, not trading rules.

### Buy candidate

Prefer all of:

- 20-session support at least 30.
- 20-session Up at least 65%, positive P50, and tolerable P10/down-threshold risk.
- Five-session distribution is not materially bearish, or the latest five-session state is a weak-state setup with rebound evidence.
- `ΔUp` is non-negative or the baseline itself is explicitly acknowledged as the source of the high Up probability.
- No imminent binary event inside the intended horizon unless the user explicitly accepts gap risk.

Use staged entry language. Never infer position size without the user's portfolio and loss budget.

### Tactical only

Use when the five-session distribution is favorable with support at least 15, positive P50, and positive `ΔUp`, but the 20-session distribution is unavailable, fragile, or contradictory. State the holding horizon explicitly.

### Watch or wait

Use when the 20-session distribution is favorable but the latest five-session return is `upper_tail`, the next-five-session distribution is mixed, or P10/downside risk is large. Explain the condition for re-entry, such as a completed five-session state reset.

### Avoid new longs

Prefer this label when:

- Five- and 20-session distributions both have at least 60% Down, negative P50, and adequate support; or
- A supported 20-session distribution has at least 65% Down with negative P50 and materially negative `ΔUp`; or
- A recently extreme positive return is paired with adverse supported 20-session outcomes, making chase risk dominant.

`Avoid` means avoid a new long under this screen. It is not automatically a short recommendation.

### Unavailable

Use when required support is zero, market data failed, provenance is unsuitable, or a ticker-changing corporate action makes the result non-comparable.

## Fixed-band interpretation

Read each threshold triplet together:

- 1 session: ±1%.
- 5 sessions: ±5%.
- 20 sessions: ±10%.

`D/M/U` partitions terminal outcomes at one threshold and sums to 100%. Thresholds across rows are nested and must not be added. Middle means inside the band, not flat.

Direction and magnitude can disagree. A high Up probability with most results inside the band means frequent but small gains. A modest Down probability with a deeply negative P10 can still imply serious tail risk.

## Adversarial pass

Always state:

1. What could make the result wrong: short sample, rolling overlap, selection bias, stale ticker identity, adjustment issues, or current catalyst.
2. Strongest alternative explanation: sector trend or one clustered regime rather than state dependence.
3. Heaviest assumption: the next horizon resembles the sampled 180-day regime.
4. Evidence that changes the conclusion: non-overlapping out-of-sample replication, a state reset, new earnings/guidance, or materially different costs/liquidity.
