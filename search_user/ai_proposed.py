"""
ai_proposed.py — strategies proposed by the automated research loop (Claude).
Generated 2026-12-15 04:24 UTC. Reviewed via PR before merge. Each fn(df) -> {-1,0,1} signal.
"""
import numpy as np
import pandas as pd


def illiq_gated_flow(df):
    # Use Amihud illiquidity (|ret|/volume) to decide whether a recent move continues (deep book, info-driven) or reverses (thin book, transient). This is a liquidity-conditioned interaction, not plain mome
    ret = df['close'].pct_change()
    illiq = ret.abs() / (df['volume'] + 1e-9)
    illiq_med = illiq.rolling(120, min_periods=30).median()
    mom = df['close'].pct_change(3)
    thr = mom.rolling(120, min_periods=30).std()
    deep = illiq < illiq_med
    thin = illiq >= illiq_med
    strong = mom.abs() > thr
    cont = deep & strong
    rev = thin & strong
    sig = np.zeros(len(df))
    d = np.sign(mom).values
    cm = (cont).values
    rm = (rev).values
    sig = np.where(cm, d, np.where(rm, -d, 0.0))
    sig = np.nan_to_num(sig)
    return sig.astype(int)

def semivar_exhaustion(df):
    # Decompose realized variance into upside/downside semivariance over a window; when one side massively dominates variance without a proportionate net move, it signals one-sided exhaustion and a bounce o
    ret = df['close'].pct_change()
    up = ret.clip(lower=0) ** 2
    dn = ret.clip(upper=0) ** 2
    rsv_up = up.rolling(12, min_periods=6).sum()
    rsv_dn = dn.rolling(12, min_periods=6).sum()
    skew = (rsv_up - rsv_dn) / (rsv_up + rsv_dn + 1e-12)
    net = df['close'].pct_change(12)
    netstd = net.rolling(120, min_periods=30).std()
    quiet = net.abs() < 0.5 * netstd
    s = np.where((skew < -0.45) & quiet, 1.0,
                 np.where((skew > 0.45) & quiet, -1.0, 0.0))
    s = np.nan_to_num(s)
    return s.astype(int)

def clv_accumulation(df):
    # Volume-weighted close-location-value measures whether trading repeatedly closes near highs (accumulation) or lows (distribution) within bars; persistent one-sided pressure predicts continuation and is
    rng = (df['high'] - df['low']) + 1e-12
    clv = ((df['close'] - df['low']) - (df['high'] - df['close'])) / rng
    vw = (clv * df['volume']).rolling(10, min_periods=5).sum()
    vs = df['volume'].rolling(10, min_periods=5).sum() + 1e-9
    acc = vw / vs
    acc_prev = acc.shift(1)
    both = (acc > 0.25) & (acc_prev > 0.1)
    bothd = (acc < -0.25) & (acc_prev < -0.1)
    s = np.where(both, 1.0, np.where(bothd, -1.0, 0.0))
    s = np.nan_to_num(s)
    return s.astype(int)

def coil_drift(df):
    # During volatility compression (coiling), the tiny net drift embeds the direction of the pending expansion. Only act when current short-term vol is well below its own recent baseline.
    ret = df['close'].pct_change()
    vol = ret.rolling(12, min_periods=6).std()
    base = vol.rolling(120, min_periods=40).median()
    compressed = vol < 0.6 * base
    drift = df['close'].pct_change(8)
    dstd = drift.rolling(120, min_periods=40).std()
    ok = drift.abs() > 0.3 * dstd
    d = np.sign(drift).values
    s = np.where((compressed & ok).values, d, 0.0)
    s = np.nan_to_num(s)
    return s.astype(int)

def adaptive_autocov(df):
    # Estimate the sign of lag-1 return autocovariance over a rolling window to detect whether the current regime is trending (positive) or mean-reverting (negative), then apply the matching directional rul
    ret = df['close'].pct_change()
    rc = ret - ret.rolling(50, min_periods=20).mean()
    ac = (rc * rc.shift(1)).rolling(50, min_periods=20).mean()
    mom = ret.rolling(3, min_periods=3).mean()
    mstd = mom.rolling(120, min_periods=30).std()
    strong = mom.abs() > 0.5 * mstd
    d = np.sign(mom).values
    trend = (ac > 0).values
    s = np.where(strong.values, np.where(trend, d, -d), 0.0)
    s = np.nan_to_num(s)
    return s.astype(int)

def path_efficiency_dir(df):
    # Fractal/path efficiency = net displacement divided by summed absolute moves. High efficiency means a clean directional push likely to persist; low efficiency means choppy noise to fade. Direction is c
    diff = df['close'].diff()
    net = (df['close'] - df['close'].shift(6))
    path = diff.abs().rolling(6, min_periods=6).sum() + 1e-12
    eff = net.abs() / path
    d = np.sign(net).values
    high = (eff > 0.55).values
    low = (eff < 0.25).values
    s = np.where(high, d, np.where(low, -d, 0.0))
    s = np.nan_to_num(s)
    return s.astype(int)

STRATEGIES = {
    "illiq_gated_flow": illiq_gated_flow,
    "semivar_exhaustion": semivar_exhaustion,
    "clv_accumulation": clv_accumulation,
    "coil_drift": coil_drift,
    "adaptive_autocov": adaptive_autocov,
    "path_efficiency_dir": path_efficiency_dir,
}
