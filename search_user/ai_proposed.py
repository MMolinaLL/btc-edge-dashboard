"""
ai_proposed.py — strategies proposed by the automated research loop (Claude).
Generated 2026-12-07 21:20 UTC. Reviewed via PR before merge. Each fn(df) -> {-1,0,1} signal.
"""
import numpy as np
import pandas as pd


def impact_efficiency_flow(df):
    # Price impact = |net return| / volume over a window. Moves achieved with lots of supporting volume (low impact) are informed and continue; moves on thin volume (high impact) are fragile and revert. Tra
    w = 10
    net = df['close'].pct_change(w)
    sumvol = df['volume'].rolling(w).sum()
    impact = net.abs() / (sumvol + 1e-9)
    med = impact.rolling(100).median()
    thr = net.abs().rolling(100).median()
    raw = np.where(impact < med, np.sign(net), -np.sign(net))
    sig = np.where(net.abs() > thr, raw, 0)
    sig = pd.Series(sig, index=df.index).fillna(0)
    return sig.astype(int).values

def semivariance_asymmetry(df):
    # Decompose recent realized variance into upside and downside parts. A strong downside-variance skew reflects fear/overreaction (fade up); strong upside skew reflects euphoric overextension logic flips.
    w = 12
    ret = df['close'].pct_change()
    up = ret.clip(lower=0)
    dn = (-ret).clip(lower=0)
    usv = (up ** 2).rolling(w).sum()
    dsv = (dn ** 2).rolling(w).sum()
    asym = (dsv - usv) / (dsv + usv + 1e-12)
    g = asym.rolling(50).std()
    sig = np.where(asym > g, 1, np.where(asym < -g, -1, 0))
    return pd.Series(sig, index=df.index).fillna(0).astype(int).values

def compression_release_drift(df):
    # When bar ranges contract (recent average range well below the prior window's), energy coils. The small net drift accumulated during compression tends to point the direction of the subsequent release. 
    w = 12
    rng = df['high'] - df['low']
    recent = rng.rolling(w).mean()
    older = rng.rolling(w).mean().shift(w)
    compressing = recent < older * 0.8
    drift = df['close'].pct_change(w)
    sig = np.where(compressing, np.sign(drift), 0)
    return pd.Series(sig, index=df.index).fillna(0).astype(int).values

def gap_body_divergence(df):
    # Split each bar into a between-bar gap (open vs prior close) and within-bar body (close vs open). Gaps between 5m bars are mostly transient noise, bodies are realized flow. When cumulative gap and body
    w = 8
    gap = df['open'] / df['close'].shift(1) - 1
    body = df['close'] / df['open'] - 1
    g = gap.rolling(w).sum()
    b = body.rolling(w).sum()
    diverge = np.sign(g) != np.sign(b)
    sig = np.where(diverge, np.sign(b), 0)
    return pd.Series(sig, index=df.index).fillna(0).astype(int).values

def kyle_lambda_regime_momentum(df):
    # Estimate a rolling price-impact slope (Kyle's lambda) as cov(return, signed volume)/var(signed volume). When lambda is falling, liquidity is deepening and order flow pushes price persistently, so mome
    w = 20
    ret = df['close'].pct_change()
    sv = np.sign(ret) * df['volume']
    cov = ret.rolling(w).cov(sv)
    var = sv.rolling(w).var()
    lam = cov / (var + 1e-12)
    improving = lam < lam.shift(w)
    mom = df['close'].pct_change(w)
    sig = np.where(improving, np.sign(mom), 0)
    return pd.Series(sig, index=df.index).fillna(0).astype(int).values

STRATEGIES = {
    "impact_efficiency_flow": impact_efficiency_flow,
    "semivariance_asymmetry": semivariance_asymmetry,
    "compression_release_drift": compression_release_drift,
    "gap_body_divergence": gap_body_divergence,
    "kyle_lambda_regime_momentum": kyle_lambda_regime_momentum,
}
