# 🟢 40 trades net -1.71 bps/bet (-68.5 total), win 35%; last 4 bets +7.2. Marginal, mildly negative, still noise-dominated.

_Updated 2026-12-27 01:13 UTC · model claude-opus-4-8_

**Regime:** BTC near $49.2k, far below the $77-86k band where almost all logged trades fired; signal reads 0 (no open position). Edge-search survivors remain 0 at the 5 bps bar, consistent with a structurally marginal edge.

**How it's doing.** Over all 40 resolved live trades, the strategy is slightly in the red: an average of **-1.71 bps per bet**, **-68.5 bps total**, with a **35% win rate**. The most recent 4-bet window is positive (**+7.2 bps net**), but four trades tells us essentially nothing.

**What changed vs last time.** Almost nothing. The ledger count, averages, and the small positive recent window are unchanged from the prior read. Price has continued to drift lower (now ~$49.2k) and the signal is flat (0), so no new trades are firing in this regime.

**What the numbers do and don't tell us.** This signal was only ever a marginal candidate — gross edge ~4 bps against a ~3.9 bps breakeven cost, so it was expected to be roughly break-even-to-negative after realistic costs. A -1.71 bps/bet result over 40 trades is **well within noise** for a payoff this small and lumpy: single trades range from -37 to +49 bps, so a handful of entries swing the whole total. The low 35% win rate is also expected for a fade strategy that wins big occasionally and loses small often. We cannot conclude 'broken' or 'working' from this.

**Bottom line.** No action. The edge is marginal by design and currently mildly negative, but the sample is too thin and too variance-dominated to flag degradation. Note the current price sits far outside the band where nearly all trades fired, and no viable survivor passed the 5 bps edge bar — keep expectations low and do not treat this as a profitable system.
