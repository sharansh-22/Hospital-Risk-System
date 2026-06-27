import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import adfuller
import pymannkendall as mk
from typing import Dict, Any

def run_adf_test(series: pd.Series) -> Dict[str, Any]:
    """
    Runs the Augmented Dickey-Fuller (ADF) test for stationarity.
    Returns test statistics and p-values.
    """
    # Clean series of nulls
    clean_series = series.dropna()
    if len(clean_series) < 20:
        return {
            "statistic": np.nan,
            "p_value": np.nan,
            "is_stationary": False,
            "critical_values": {}
        }
        
    result = adfuller(clean_series, autolag='AIC')
    
    return {
        "statistic": float(result[0]),
        "p_value": float(result[1]),
        "is_stationary": bool(result[1] < 0.05),
        "critical_values": {k: float(v) for k, v in result[4].items()}
    }

def run_mann_kendall_test(series: pd.Series) -> Dict[str, Any]:
    """
    Runs the non-parametric Mann-Kendall Trend Test to assess monotonic behavior.
    """
    clean_series = series.dropna()
    if len(clean_series) < 10:
        return {
            "trend": "no trend",
            "p_value": np.nan,
            "tau": np.nan,
            "z": np.nan
        }
        
    try:
        res = mk.original_test(clean_series)
        return {
            "trend": str(res.trend),      # 'increasing', 'decreasing', or 'no trend'
            "p_value": float(res.p),
            "tau": float(res.Tau),
            "z": float(res.z)
        }
    except Exception as e:
        return {
            "trend": "error",
            "p_value": np.nan,
            "tau": np.nan,
            "z": np.nan,
            "error_msg": str(e)
        }
