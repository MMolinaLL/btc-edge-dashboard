# Automated research run — 2026-12-21 17:31 UTC

**Rationale:** The classics were rejected because they exploit first-order price/volume structure that is either arbitraged away or is a thin-book bounce. I'm instead targeting second-order / microstructure-shape features that have an economic rationale for surviving on a deep book: (1) the cross-sectional-in-time distribution of returns (realized skewness) which reflects option-like positioning rather than quote bounce; (2) regime-conditional switching driven by a variance-ratio statistic so the SAME momentum signal is followed or faded depending on whether price is in a trending vs mean-reverting micro-regime; (3) price-impact (Kyle lambda) as a gate so we only trade momentum when the book is demonstrably deep (this is the opposite of a thin-book artifact, so it should transfer across venues); (4) jump vs diffusion separation via bipower variation; (5) volatility-of-volatility as an instability detector that fades recent moves. These are feature interactions and conditional combinations, not relabeled momentum/MR.

Proposed 6 strategies; **0 cleared the strict cross-venue bar.**

| strategy | min net @5bps | survives |
|---|---|---|
| volvol_instability_fade | -4.907 |  |
| variance_ratio_regime | -5.083 |  |
| realized_skew_reversal | -5.124 |  |
| impact_asymmetry_direction | -5.204 |  |
| jump_vs_diffusion_fade | -5.461 |  |
| kyle_lambda_gated_momentum | -6.254 |  |
