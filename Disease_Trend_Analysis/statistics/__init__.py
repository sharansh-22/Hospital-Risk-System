"""
Statistics Submodule
Provides engines for ADF testing, STL decomposition, Mann-Kendall trend tests,
and entropy-based predictability calculation.
"""
from .stationarity import run_adf_test, run_mann_kendall_test
from .decomposition import decompose_stl
from .predictability import calculate_spectral_entropy, evaluate_disease_predictability

__all__ = [
    "run_adf_test",
    "run_mann_kendall_test",
    "decompose_stl",
    "calculate_spectral_entropy",
    "evaluate_disease_predictability"
]
