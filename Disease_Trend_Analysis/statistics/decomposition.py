import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import STL
from typing import Dict, Any, Tuple

def decompose_stl(series: pd.Series, period: int = 7) -> Tuple[pd.Series, pd.Series, pd.Series, Dict[str, float]]:
    """
    Decomposes a time-series into trend, seasonal, and residual components using STL.
    Calculates the seasonal strength (Fs) and trend strength (Ft).
    
    Formula:
      Fs = max(0, 1 - Var(remainder) / Var(seasonal + remainder))
      Ft = max(0, 1 - Var(remainder) / Var(trend + remainder))
    """
    # Align index and clean nulls
    clean_series = series.interpolate(method='linear').fillna(method='bfill').fillna(method='ffill')
    
    if len(clean_series) < 2 * period:
        # Not enough data for STL
        zero_series = pd.Series(0.0, index=series.index)
        return zero_series, zero_series, clean_series, {"seasonal_strength": 0.0, "trend_strength": 0.0}
        
    stl = STL(clean_series, period=period, robust=True)
    res = stl.fit()
    
    # Calculate variances
    var_resid = np.var(res.resid)
    var_seas_resid = np.var(res.seasonal + res.resid)
    var_trend_resid = np.var(res.trend + res.resid)
    
    # Seasonal Strength
    f_s = max(0.0, 1.0 - (var_resid / var_seas_resid)) if var_seas_resid > 0 else 0.0
    # Trend Strength
    f_t = max(0.0, 1.0 - (var_resid / var_trend_resid)) if var_trend_resid > 0 else 0.0
    
    metrics = {
        "seasonal_strength": float(f_s),
        "trend_strength": float(f_t)
    }
    
    return res.trend, res.seasonal, res.resid, metrics
