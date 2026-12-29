# 🟢 40 trades net -1.71 bps/bet (-68.5 total), win 35%; marginal-as-expected, still too thin to call broken.

_Updated 2026-12-29 04:08 UTC · model claude-opus-4-8_

**Regime:** BTC ~$49.1k, well below the $77-86k band where nearly all logged trades fired; signal is 0 (no open position). Edge-search survivors remain 0 against the 5 bps bar, consistent with a structurally marginal edge.

**How it's doing.** The live ledger stands at 40 resolved trades averaging **-1.71 bps per bet** (**-68.5 bps** cumulative), with a **35% win rate**. That's modestly negative, but remember this signal's validated gross edge was only ~4 bps against a ~3.9 bps breakeven cost — i.e. it was always expected to be roughly flat-to-slightly-negative after costs. Losing a bit is not yet evidence the edge *vanished*; it's consistent with the thin margin we already knew about.

**What changed vs last time.** Essentially nothing. The ledger is still at 40 trades with the same -1.71 bps/-68.5 bps figures. The small 2-bet rolling window shows +25.88 bps net, but two bets tell us nothing — ignore it. BTC has drifted to ~$49.1k, far from the $77-86k zone where almost every historical trade triggered, and the signal is currently 0.

**What the numbers do and don't tell us.** With only 40 trades and large per-trade variance (individual results range from -37 to +49 bps), the uncertainty band easily spans zero. We cannot statistically distinguish 'small real loss' from 'noise around breakeven.' The edge search finding **0 survivors** at a 5 bps cost bar is the more durable signal: no version of this cleanly clears realistic costs.

**Bottom line.** Behaving as expected for a marginal, likely-not-net-profitable strategy. No degradation alarm warranted, but no profit should be expected or implied. Keep accumulating trades before drawing conclusions.
