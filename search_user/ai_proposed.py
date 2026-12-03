"""
ai_proposed.py — strategies proposed by the automated research loop (Claude).
Generated 2026-11-30 20:45 UTC. Reviewed via PR before merge. Each fn(df) -> {-1,0,1} signal.
"""
import numpy as np
import pandas as pd


def absorption_fade(df):
    # High volume accompanied by an unusually SMALL candle range signals that a directional push was absorbed by passive liquidity; the attempted direction tends to fail, so fade the sign of the bar's net m
    close=df['close']; openp=df['open']; high=df['high']; low=df['low']; vol=df['volume']
    ret = close - openp
    rng = (high - low)
    vol_med = vol.rolling(50, min_periods=20).median()
    rng_med = rng.rolling(50, min_periods=20).median()
    high_vol = vol > 1.6 * vol_med
    low_rng = rng < 0.75 * rng_med
    attempt = np.sign(ret)
    cond = (high_vol & low_rng).fillna(False)
    sig = np.where(cond.values, -attempt.values, 0)
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def liquidity_gated_momentum(df):
    # Amihud illiquidity = |return|/volume. Short-horizon momentum is informational (persists) when the market is unusually liquid (low price impact) and is noise when illiquid. Only trade momentum in the l
    close=df['close']; vol=df['volume']
    ret = close.pct_change()
    illiq = ret.abs() / (vol + 1e-9)
    illiq_med = illiq.rolling(100, min_periods=40).median()
    liquid = (illiq < 0.7 * illiq_med).fillna(False)
    mom = np.sign(close - close.shift(3))
    sig = np.where(liquid.values, mom.values, 0)
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def semivariance_asymmetry(df):
    # Decompose recent realized variance into upside and downside semivariance. A strong, persistent imbalance (one side dominating the variance budget) reflects one-sided order flow pressure that tends to 
    close=df['close']
    ret = close.pct_change()
    up = ret.clip(lower=0)
    dn = (-ret).clip(lower=0)
    usv = (up**2).rolling(24, min_periods=12).sum()
    dsv = (dn**2).rolling(24, min_periods=12).sum()
    skew = (usv - dsv) / (usv + dsv + 1e-12)
    thr = 0.35
    sig = np.where(skew.values > thr, 1, np.where(skew.values < -thr, -1, 0))
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def interbar_information_regime(df):
    # Compare between-bar movement (gap from prior close to current open) with within-bar range. When inter-bar gaps dominate intra-bar range, information is arriving in discrete jumps rather than being tra
    close=df['close']; openp=df['open']; high=df['high']; low=df['low']
    intrabar = (high - low)
    interbar = (openp - close.shift(1)).abs()
    ratio = interbar / (intrabar + 1e-9)
    r_med = ratio.rolling(50, min_periods=20).median()
    gap_regime = (ratio > 1.3 * r_med).fillna(False)
    mom = np.sign(close - openp)
    sig = np.where(gap_regime.values, mom.values, 0)
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def effort_result_breakdown(df):
    # Normally volume and |return| are positively correlated (effort produces result). When the rolling correlation between volume and absolute return collapses or goes negative, large effort is producing l
    close=df['close']; vol=df['volume']
    ret = close.pct_change()
    aret = ret.abs()
    corr = aret.rolling(30, min_periods=15).corr(vol)
    recent_push = np.sign(close - close.shift(2))
    breakdown = (corr < 0.0).fillna(False)
    sig = np.where(breakdown.values, -recent_push.values, 0)
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def volofvol_regime_switch(df):
    # Volatility-of-volatility distinguishes stable trending regimes from unstable chaotic ones. In stable (low vol-of-vol) states, multi-bar momentum carries; in unstable (high vol-of-vol) states the tape 
    close=df['close']
    ret = close.pct_change()
    vol20 = ret.rolling(20, min_periods=10).std()
    vov = vol20.rolling(20, min_periods=10).std()
    vov_med = vov.rolling(100, min_periods=40).median()
    unstable = (vov > 1.2 * vov_med).fillna(False)
    mr = -np.sign(close - close.shift(1))
    mom = np.sign(close - close.shift(5))
    sig = np.where(unstable.values, mr.values, mom.values)
    sig = np.nan_to_num(sig)
    return sig.astype(int)

STRATEGIES = {
    "absorption_fade": absorption_fade,
    "liquidity_gated_momentum": liquidity_gated_momentum,
    "semivariance_asymmetry": semivariance_asymmetry,
    "interbar_information_regime": interbar_information_regime,
    "effort_result_breakdown": effort_result_breakdown,
    "volofvol_regime_switch": volofvol_regime_switch,
}
