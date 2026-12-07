# Automated research run — 2026-12-07 21:20 UTC

**Rationale:** The classics rejected are mostly single-axis signals (price-only trend/reversion, volume-only flow). My angle is conditional feature *interactions* and microstructure-flavored decompositions that are robust across venues because they don't rely on the tick/bid-ask-bounce: (1) price-impact efficiency (move per unit volume) to separate informed continuation from fragile reversion, (2) upside/downside realized semivariance asymmetry as a fear/overreaction gauge, (3) range-compression gating combined with accumulated micro-drift for release direction, (4) decomposing each bar into between-bar 'gap' vs within-bar 'body' and trading only when they disagree (gap-noise reverts toward realized body), and (5) a Kyle-lambda liquidity-regime gate where momentum is only taken when price impact is falling. Each is a two-factor conditional rather than a relabeled classic.

Proposed 5 strategies; **0 cleared the strict cross-venue bar.**

| strategy | min net @5bps | survives |
|---|---|---|
| impact_efficiency_flow | -4.821 |  |
| semivariance_asymmetry | -4.948 |  |
| gap_body_divergence | -5.371 |  |
| kyle_lambda_regime_momentum | -5.824 |  |
| compression_release_drift | -6.156 |  |
