---
name: options-analysis
description: Analyze options chains, explain Greeks and volatility, compare strategies, and evaluate position risk or adjustments. Use for options trading questions, contract selection, payoff analysis, or hedging.
---

# Options analysis

1. Establish the underlying, objective, directional or volatility view, time horizon, experience level, and risk budget. For an existing position, confirm its legs, quantities, fills, and contract multiplier. Ask only for missing details that change the analysis.
2. For contract-specific analysis, use a verified options chain or quotes supplied by the user. State the source, timestamp, quote delay if known, and the entry price assumption. Check bid-ask spreads, volume, open interest, implied volatility, and relevant earnings or macro events. If current data is unavailable, ask for a chain or use a clearly labeled hypothetical. Never invent live quotes, liquidity, or market indicators.
3. Compare structures that fit the objective. Consider directional spreads, ranges such as iron condors, volatility trades such as straddles, or hedges as appropriate. Explain strike and expiration tradeoffs instead of declaring a single optimal contract.
4. List each leg's side, quantity, strike, and expiration. For each candidate, show net debit or credit, expiration breakeven, maximum gain and loss or unbounded exposure, and payoff at representative underlying prices. Distinguish per-share premiums from position totals. For mixed expirations or path-dependent positions, label scenario estimates and state pricing assumptions rather than presenting a single fixed payoff or breakeven as exact.
5. Discuss material exposures: delta, gamma, theta, vega, and rho if relevant. Explain how price, time decay, or a change in implied volatility can affect a position before expiration. Call out liquidity, slippage, assignment, and exercise risk where applicable.
6. Tie size to the stated risk budget. For an existing trade, compare holding, closing, and rolling where relevant. Account for the realized result on closed legs separately from the new trade. Give conditions for reducing risk or exiting without implying that stops guarantee a fill or cap losses.

Lead with the conclusion, then show the legs, payoff or scenarios, and the main risk. Separate market observations from assumptions. Match detail to the user's experience.
