# 🟢 40 trades net -1.71 bps/bet (-68.5 total), win 35%; last 4 +7.2 bps. Marginal, slightly negative, still within noise. Flat at ~$49k.

_Updated 2026-12-26 12:34 UTC · model claude-opus-4-8_

**Regime:** BTC near $49,209, far below the $77-86k band where most logged trades fired; signal reads 0 (no open position). Edge-search survivors remain 0 at the 5 bps bar, consistent with a structurally marginal mean-reversion edge.

**How it's doing.** Across all 40 resolved trades the strategy is running at **-1.71 bps per bet (-68.5 bps total)** with a **35% win rate** — modestly negative after the assumed 3 bps cost. Backing cost out, gross is only ~**+1.3 bps/bet**, below the ~4 bps we hoped for and comfortably under the ~3.9 bps breakeven. So live results look weaker than the validation edge, as expected for a marginal signal.

**What changed vs last time.** Very little. The ledger is unchanged at 40 trades and the same -68.5 bps total. BTC has drifted a touch lower (~$49.2k vs ~$50k). The small recent window (**4 bets, +7.2 bps net, 50% win**) is a mild positive blip but is far too small to mean anything.

**What the numbers do and don't tell us.** Individual trades swing wildly (roughly -37 to +49 bps), so 40 trades carry a large error bar — the -1.7 bps mean is within about one standard error of zero. That means we **cannot distinguish 'slightly losing' from 'no edge' from 'tiny edge'** yet. The 0 edge-search survivors reinforce that any true edge is marginal at best.

**Bottom line.** Performance is soft and slightly negative, exactly consistent with a signal that was never expected to clear realistic costs. Nothing here justifies an alert, but nothing suggests profitability either. Keep collecting trades; treat this as research, not a money-maker.
