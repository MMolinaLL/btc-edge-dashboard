# Automated research run — 2026-12-28 18:28 UTC

**Rationale:** Cross-venue survival means the edge must come from real liquidity/price-formation structure that exists on any deep book, not from quote-bounce noise. My angle is microstructure feature-interactions and regime-conditioned direction: (1) price-impact (Kyle-lambda-style) conditioning of momentum — continuation only holds when moves are cheap/absorbed, reversion when they are expensive/thin; (2) a variance-ratio regime switch that decides trend-vs-revert statistically rather than assuming one; (3) signed-semivariance asymmetry used as a fade of panic-driven jumpy sides; (4) jump-vs-diffusion decomposition via bipower variation to fade genuine discontinuities; (5) path-efficiency regime that separates choppy from directional tape. These are conditional combinations, not relabeled classics, and each is defined from invariant volume/return structure so it should behave consistently across Binance.US and Coinbase.

Proposed 5 strategies; **0 cleared the strict cross-venue bar.**

| strategy | min net @5bps | survives |
|---|---|---|
| semivariance_asymmetry_fade | -4.968 |  |
| price_impact_regime_momentum | -5.139 |  |
| variance_ratio_regime | -5.148 |  |
| path_efficiency_regime | -5.324 |  |
| jump_diffusion_fade | -6.663 |  |
