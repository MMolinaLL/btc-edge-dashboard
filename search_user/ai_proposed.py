"""
ai_proposed.py — strategies proposed by the automated research loop (Claude).
Generated 2026-12-21 17:30 UTC. Reviewed via PR before merge. Each fn(df) -> {-1,0,1} signal.
"""
import numpy as np
import pandas as pd


def realized_skew_reversal(df):
    # Rolling realized skewness of 5-min returns reflects asymmetric positioning; extreme realized skew tends to mean-revert in future returns (fade the skew). This is distributional, not a bid-ask bounce, 
    r = df['close'].pct_change()
    sk = r.rolling(48).skew()
    m = sk.rolling(300).mean()
    s = sk.rolling(300).std()
    z = (sk - m) / (s + 1e-9)
    sig = np.where(z > 1.0, -1, np.where(z < -1.0, 1, 0))
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def variance_ratio_regime(df):
    # Use a rolling variance-ratio statistic (var of k-step returns vs k*var of 1-step) to decide the micro-regime: VR>1 means trending so FOLLOW recent momentum, VR<1 means mean-reverting so FADE it. Same 
    k = 6
    r = df['close'].pct_change()
    rk = df['close'].pct_change(k)
    var1 = r.rolling(120).var()
    vark = rk.rolling(120).var()
    vr = vark / (k * var1 + 1e-12)
    mom = np.sign(rk)
    sig = np.where(vr > 1.15, mom, np.where(vr < 0.85, -mom, 0))
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def kyle_lambda_gated_momentum(df):
    # Estimate rolling price impact (Kyle's lambda ~ cov(|ret|,vol)/var(vol)). Only take short-horizon momentum when impact is in its LOW regime (deep, liquid book where informed flow pushes price smoothly)
    r = df['close'].pct_change()
    a = r.abs()
    v = df['volume']
    w = 96
    cov = a.rolling(w).cov(v)
    var = v.rolling(w).var()
    lam = cov / (var + 1e-12)
    low = lam < lam.rolling(288).median()
    mom = np.sign(r.rolling(3).sum())
    sig = np.where(low.fillna(False), mom, 0)
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def jump_vs_diffusion_fade(df):
    # Separate jumps from continuous moves using bipower variation. A bar whose return far exceeds the robust continuous-vol estimate is a jump; jumps in liquid crypto tend to partially revert (overshoot) w
    r = df['close'].pct_change()
    a = r.abs()
    bpv = (a * a.shift(1)).rolling(48).mean() * (np.pi / 2.0)
    thr = 3.0 * np.sqrt(bpv.clip(lower=0) + 1e-18)
    jump = a > thr
    sig = np.where(jump.fillna(False), -np.sign(r), 0)
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def volvol_instability_fade(df):
    # Volatility-of-volatility spikes mark unstable regimes where recent directional moves are unreliable and tend to reverse. When vol-of-vol is in a high regime, fade the recent cumulative move; otherwise
    r = df['close'].pct_change()
    vol = r.rolling(12).std()
    vv = vol.rolling(48).std()
    m = vv.rolling(300).mean()
    s = vv.rolling(300).std()
    z = (vv - m) / (s + 1e-9)
    mom = np.sign(r.rolling(6).sum())
    sig = np.where(z > 1.0, -mom, 0)
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def impact_asymmetry_direction(df):
    # Compare price impact per unit volume on up-bars vs down-bars over a window. If up-moves require far less volume than down-moves (buy-side liquidity thinner / stronger demand), lean long, and vice vers
    r = df['close'].pct_change()
    v = df['volume']
    up_imp = (r.clip(lower=0) / (v + 1e-9)).rolling(72).mean()
    dn_imp = ((-r.clip(upper=0)) / (v + 1e-9)).rolling(72).mean()
    diff = up_imp - dn_imp
    m = diff.rolling(300).mean()
    s = diff.rolling(300).std()
    z = (diff - m) / (s + 1e-9)
    sig = np.where(z > 1.0, 1, np.where(z < -1.0, -1, 0))
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

STRATEGIES = {
    "realized_skew_reversal": realized_skew_reversal,
    "variance_ratio_regime": variance_ratio_regime,
    "kyle_lambda_gated_momentum": kyle_lambda_gated_momentum,
    "jump_vs_diffusion_fade": jump_vs_diffusion_fade,
    "volvol_instability_fade": volvol_instability_fade,
    "impact_asymmetry_direction": impact_asymmetry_direction,
}
