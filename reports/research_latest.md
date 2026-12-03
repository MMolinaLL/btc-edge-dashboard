# Automated research run — 2026-11-30 20:46 UTC

**Rationale:** I'm targeting microstructure/behavioral inefficiencies that should exist on BOTH deep and thin books rather than classic price-pattern signals. The common thread is 'effort vs result' relationships (volume/liquidity vs realized price movement), which capture absorption, liquidity provision, and informed-flow dynamics that aren't pure bid-ask bounce. I lean on conditional interactions (take a directional view ONLY in a specific liquidity/variance-asymmetry regime) so the edge is state-dependent rather than a raw autocorrelation that already failed. Each uses only rolling/expanding stats and past data.

Proposed 6 strategies; **0 cleared the strict cross-venue bar.**

| strategy | min net @5bps | survives |
|---|---|---|
| absorption_fade | -4.976 |  |
| effort_result_breakdown | -5.18 |  |
| volofvol_regime_switch | -5.461 |  |
| interbar_information_regime | -5.476 |  |
| semivariance_asymmetry | -5.83 |  |
| liquidity_gated_momentum | -5.964 |  |
