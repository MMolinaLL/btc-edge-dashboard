# 🟢 40 trades net -1.71 bps/bet (-68.5 total), win 35%; recent 11-bet +9.9 bps is noise. Signal flat, BTC ~$49.2k.

_Updated 2027-01-01 02:29 UTC · model claude-opus-4-8_

**Regime:** BTC ~$49.2k sits far below the $77-86k band where most logged trades fired, and the signal is currently 0 (flat). Edge-search survivors remain 0 against the 5 bps bar, consistent with a structurally marginal edge.

**How it's doing.** Over the full live ledger of 40 resolved trades, the strategy is net **-1.71 bps per bet** (**-68.5 bps total**) with a 35% win rate. After the assumed 3 bps cost, that implies a gross edge of only ~1.3 bps — below the ~4 bps gross seen in validation, and below the ~3.9 bps it needs just to break even. In plain terms: on this sample it has not paid for its own trading costs.

**What changed vs last time.** Essentially nothing material. One new trade resolved (the Dec 25 long, -0.40 bps). The flattering recent window — 11 bets, 73% wins, +9.9 bps net — is the same kind of short, noisy snapshot we flagged before. A handful of bets swings easily; it does not override the 40-trade picture.

**What the numbers do and don't tell us.** They confirm the strategy is behaving as a *marginal, probably-not-net-profitable* signal — exactly what validation warned. They do **not** prove a fresh breakdown: 40 selective trades is still a thin sample, individual outcomes are large (e.g. +48.7 vs -36.7 bps), and the mean is dominated by a few fat tails. We can't yet distinguish 'no real edge' from 'tiny edge buried in noise.'

**Bottom line.** Performing in line with low expectations — slightly negative, not a dramatic collapse. No profit is implied or guaranteed. Keep logging; I'd move to *watch* only if the net stays clearly negative as the sample grows toward ~60-80 trades.
