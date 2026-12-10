# 🟡 38 bets net -1.66 bps/bet (-63 total); recent 16-window gross -7.6 bps is negative, not just costs. Watch holds.

_Updated 2026-12-10 10:11 UTC · model claude-opus-4-8_

> **WATCH:** Recent 16-bet window is gross-negative (-7.6 bps), suggesting the signal itself—not just costs—is misfiring lately. Sample still modest; monitor closely.

**Regime:** BTC ~$47.9k, far below the $80k+ levels where most trades were logged — a volatile downtrend that is structurally hostile to a fade/mean-reversion signal. Signal currently flat (0).

**How it's doing:** Still underwater. Across all 38 resolved trades the strategy averages **-1.66 bps/bet** (-63 bps total) with a **37% win rate**. That's below breakeven and consistent with the honest prior that this edge is marginal (~4 bps gross expected, ~3.9 bps cost to break even).

**What changed:** The newer wrinkle is the recent **16-bet window: -10.6 bps/bet net, and -7.6 bps *gross***. Gross being negative matters — it means the directional calls in this window were wrong on average, not merely eaten by the 3 bps cost. Earlier the gross edge was weakly positive (~+1.3 bps); now the latest slice has flipped negative.

**What the numbers do and don't tell us:** 16 and 38 are small samples for a signal this noisy; single trades swing ±25-50 bps (e.g. +48.7 and -36.7 bps appear in the log). So this could be ordinary bad luck rather than a broken edge. But the direction of drift — persistently sub-breakeven, now gross-negative recently — is exactly what early degradation looks like. The context is unfavorable: most trades were logged around $77-86k, while price is now ~$47.9k in a volatile downtrend that punishes fading. Separately, `edge_search_survivors = 0` at a 5 bps bar reinforces that no variant clears realistic costs.

**Bottom line:** No evidence of a reliable net edge; recent data leans negative. Not yet a confirmed breakdown worthy of a hard stop, but keep it on a short leash — a few more dozen gross-negative trades would justify pausing. No profit should be assumed.
