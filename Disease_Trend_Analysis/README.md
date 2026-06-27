# Disease Trend Analysis Module

This module houses the statistical validation engines used to detect trends, decompose seasonal movements, and classify disease predictability.

## Subdirectories
* `eda/`: Scripts for frequency ranking, volume distribution, and base occurrences.
* `visualizations/`: Standardized plotting logic for seasonal subplots, trend overlays, and decompositions.
* `statistics/`: Test harnesses implementing stationarity (ADF), seasonality strength (STL), and predictability (Spectral Entropy) measures.
* `notebooks/`: Prototype notebooks for sandboxed analysis.
* `outputs/`: Metrics databases and partitioned disease classification lists.

## Mathematical Validations
1. **Mann-Kendall Test**: Non-parametric trend validation.
2. **STL Decomposition**: Time-series component separation.
3. **Spectral Entropy ($H_{sp}$)**: Information-theoretic predictability metric.
