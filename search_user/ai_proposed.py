"""
ai_proposed.py — strategies proposed by the automated research loop (Claude).
Generated 2026-12-28 18:28 UTC. Reviewed via PR before merge. Each fn(df) -> {-1,0,1} signal.
"""
import numpy as np
import pandas as pd


def price_impact_regime_momentum(df):
    # Estimate rolling price impact (sum|ret|/sum volume ~ Kyle's lambda). When impact is low (large volume moves price little = absorption/deep book), follow short-term momentum; when impact is high (thin,
    w=48
    ret=df['close'].pct_change()
    vol=df['volume']
    impact=ret.abs().rolling(w).sum()/(vol.rolling(w).sum()+1e-12)
    imp_ref=impact.expanding(min_periods=w).median()
    r=df['close'].pct_change(3)
    deep=impact<imp_ref
    sig=np.where(deep,np.sign(r),-np.sign(r))
    sig=pd.Series(sig,index=df.index)
    sig[impact.isna()|imp_ref.isna()|r.isna()]=0
    return sig.fillna(0).astype(int).values

def variance_ratio_regime(df):
    # Use the Lo-MacKinlay variance ratio (var of k-bar returns vs k*var of 1-bar returns) as an online regime detector. VR>1 => returns trend (continue recent move); VR<1 => returns mean-revert (fade). Thi
    w=72; k=6
    ret=df['close'].pct_change()
    var1=ret.rolling(w).var()
    retk=df['close'].pct_change(k)
    vark=retk.rolling(w).var()
    vr=vark/(k*var1+1e-12)
    mom=np.sign(df['close'].pct_change(3))
    band=0.15
    sig=np.where(vr>1+band,mom,np.where(vr<1-band,-mom,0))
    sig=pd.Series(sig,index=df.index)
    sig[vr.isna()|mom.isna()]=0
    return sig.fillna(0).astype(int).values

def semivariance_asymmetry_fade(df):
    # Decompose realized variance into upside and downside semivariance over a window. When one side's variance sharply dominates (violent, panic-like moves on that side) relative to its own recent norm, fa
    w=36
    ret=df['close'].pct_change()
    up=(ret.clip(lower=0)**2).rolling(w).sum()
    dn=(ret.clip(upper=0)**2).rolling(w).sum()
    asym=(up-dn)/(up+dn+1e-12)
    asym_ref=asym.rolling(w*3).mean()
    asym_sd=asym.rolling(w*3).std()
    z=(asym-asym_ref)/(asym_sd+1e-12)
    sig=np.where(z>1,-1,np.where(z<-1,1,0))
    sig=pd.Series(sig,index=df.index)
    sig[z.isna()]=0
    return sig.fillna(0).astype(int).values

def jump_diffusion_fade(df):
    # Separate the continuous (diffusive) part from jumps using realized variance vs bipower variation. When the most recent bar is a large move AND the window shows a significant jump component (RV>>BV), f
    w=24
    ret=df['close'].pct_change()
    rv=(ret**2).rolling(w).sum()
    bv=(ret.abs()*ret.abs().shift(1)).rolling(w).sum()*(np.pi/2.0)
    jump_frac=(rv-bv).clip(lower=0)/(rv+1e-12)
    sd=ret.rolling(w).std()
    big=ret.abs()>2.0*sd
    jumpy=jump_frac>0.4
    sig=np.where(big&jumpy,-np.sign(ret),0)
    sig=pd.Series(sig,index=df.index)
    sig[ret.isna()|sd.isna()|jump_frac.isna()]=0
    return sig.fillna(0).astype(int).values

def path_efficiency_regime(df):
    # Kaufman-style fractal efficiency = net displacement / total path length over a window. High efficiency means directional tape (follow), low efficiency means choppy accumulation (fade the recent wiggle
    w=12
    disp=(df['close']-df['close'].shift(w))
    path=df['close'].diff().abs().rolling(w).sum()
    eff=disp.abs()/(path+1e-12)
    eff_ref=eff.rolling(w*4).mean()
    dirn=np.sign(disp)
    sig=np.where(eff>eff_ref,dirn,-dirn)
    sig=pd.Series(sig,index=df.index)
    sig[eff.isna()|eff_ref.isna()|dirn.isna()]=0
    return sig.fillna(0).astype(int).values

STRATEGIES = {
    "price_impact_regime_momentum": price_impact_regime_momentum,
    "variance_ratio_regime": variance_ratio_regime,
    "semivariance_asymmetry_fade": semivariance_asymmetry_fade,
    "jump_diffusion_fade": jump_diffusion_fade,
    "path_efficiency_regime": path_efficiency_regime,
}
