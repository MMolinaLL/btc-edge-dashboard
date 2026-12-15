# Automated research run — 2026-12-15 04:24 UTC

**Rationale:** The classics fail because they bet on a single unconditional regime. My angle is conditional feature-interactions and microstructure proxies that adapt to context, which should survive cross-venue tests because they key off relationships (liquidity-vs-move, variance asymmetry, path-efficiency) rather than raw price ticks that are contaminated by bid-ask bounce. I target: (1) Amihud illiquidity gating momentum vs reversal, (2) realized semivariance asymmetry for exhaustion reversals, (3) volume-weighted close-location-value as a stealth accumulation proxy, (4) volatility-compression coiling drift, (5) data-driven autocovariance-sign adaptive trend/revert, (6) path-efficiency conditioned direction. These encode interactions the rejected single-factor studies wouldn't capture.

Proposed 6 strategies; **0 cleared the strict cross-venue bar.**

| strategy | min net @5bps | survives |
|---|---|---|
| adaptive_autocov | -5.094 |  |
| illiq_gated_flow | -5.097 |  |
| clv_accumulation | -5.483 |  |
| path_efficiency_dir | -5.706 |  |
| semivar_exhaustion | -5.711 |  |
| coil_drift | -6.42 |  |
