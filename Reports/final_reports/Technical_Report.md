# HRS Phase 1 - Technical Report: Statistical Validation of Disease Trends

This report documents the mathematical methodologies, experimental results, and statistical findings of the validation phase for the **Hospital Risk System (HRS)**.

---

## 1. Research Methodology & Mathematical Formulations

To evaluate disease time series predictability without relying on specific forecast models, we utilized three non-parametric statistical methods and one information-theoretic metric.

### 1.1 Trend Validation (Mann-Kendall Test)
The non-parametric **Mann-Kendall (MK)** test is used to detect monotonic upward or downward trends in a time-series $x_1, x_2, \dots, x_n$.
The test statistic $S$ is computed as:
$$S = \sum_{i=1}^{n-1} \sum_{j=i+1}^n \text{sgn}(x_j - x_i)$$
where:
$$\text{sgn}(\theta) = \begin{cases} 1 & \text{if } \theta > 0 \\ 0 & \text{if } \theta = 0 \\ -1 & \text{if } \theta < 0 \end{cases}$$
Kendall's Tau ($\tau$) normalizes $S$ into $[-1, 1]$:
$$\tau = \frac{S}{n(n-1)/2}$$
A $p$-value $< 0.05$ rejects the null hypothesis of no trend.

### 1.2 Seasonality Strength (STL Decomposition)
We decompose the weekly time-series $Y_t$ using Loess smoothing (STL):
$$Y_t = T_t + S_t + R_t$$
where $T_t$ is the trend, $S_t$ is the seasonal component, and $R_t$ is the residuals.
The seasonal strength $F_s$ and trend strength $F_t$ are calculated as:
$$F_s = \max\left(0, 1 - \frac{\text{Var}(R_t)}{\text{Var}(S_t + R_t)}\right)$$
$$F_t = \max\left(0, 1 - \frac{\text{Var}(R_t)}{\text{Var}(T_t + R_t)}\right)$$
We define $F_s > 0.45$ as indicating strong seasonal footprints.

### 1.3 Time Series Predictability (Spectral Entropy)
Spectral entropy ($H_{sp}$) applies Shannon's entropy to the normalized Power Spectral Density (PSD) of the time-series:
$$P(f) = |X(f)|^2$$
where $X(f)$ is the discrete Fourier transform of the mean-centered series.
The normalized probability distribution $p_i$ is:
$$p_i = \frac{P(f_i)}{\sum_{j=1}^M P(f_j)}$$
$$H_{sp} = -\frac{1}{\log_2(M)} \sum_{i=1}^M p_i \log_2(p_i)$$
where $M$ is the number of spectral bins. A value close to 0 denotes a perfectly predictable cyclical signal, whereas $H_{sp} \approx 1.0$ indicates white noise.

---

## 2. Experimental Results

The statistical parameters computed from the 3-year aggregated daily hospital admissions dataset are summarized below:

| Disease Category | Daily Mean | Weekly Mean | ADF $p$-value | MK Trend | MK Tau ($\tau$) | Seasonal Strength ($F_s$) | Trend Strength ($F_t$) | Spectral Entropy ($H_{sp}$) | Classification |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Asthma** | 0.50 | 3.44 | < 0.001 | No Trend | 0.009 | 0.68 | 0.012 | 0.75 | Unforecastable |
| **Bronchitis** | 0.46 | 3.22 | 0.003 | No Trend | -0.075 | 0.77 | 0.000 | 0.63 | **Forecastable** |
| **COVID-19** | 0.38 | 2.63 | 0.021 | No Trend | -0.093 | 0.55 | 0.023 | 0.90 | Unforecastable |
| **Cardiovascular** | 0.35 | 2.44 | < 0.001 | No Trend | -0.071 | 0.36 | 0.007 | 0.89 | Unforecastable |
| **Gastroenteritis** | 0.44 | 3.04 | 0.032 | No Trend | 0.009 | 0.81 | 0.009 | 0.67 | **Forecastable** |
| **Influenza** | 0.55 | 3.82 | < 0.001 | No Trend | -0.024 | 0.71 | 0.002 | 0.67 | **Forecastable** |
| **Pneumonia** | 0.50 | 3.46 | 0.009 | No Trend | -0.030 | 0.84 | 0.003 | 0.63 | **Forecastable** |
| **Unknown** | 0.06 | 0.43 | < 0.001 | No Trend | 0.009 | 0.48 | 0.002 | 0.91 | Unforecastable |

---

## 3. Discussion of Findings

### 3.1 Validation of Seasonality
Four diseases—**Pneumonia ($F_s = 0.84$)**, **Gastroenteritis ($F_s = 0.81$)**, **Bronchitis ($F_s = 0.77$)**, and **Influenza ($F_s = 0.71$)**—showed strong seasonality profiles.
* **Influenza/Pneumonia/Bronchitis** co-decompose into a winter seasonal curve peaking between December and February.
* **Gastroenteritis** peaks during summer months.
These profiles are supported by low spectral entropy values ($0.63 \le H_{sp} \le 0.67$), showing that a significant fraction of their variance is captured by these periodic oscillations.

### 3.2 Evaluation of Predictability
While **Asthma** showed high seasonal strength ($F_s = 0.68$), its spectral entropy ($H_{sp} = 0.75$) and daily coefficient of variation ($1.56$) remain elevated. This indicates that while there are macro-seasonal periods (spring/autumn spikes), the daily/weekly signal is highly stochastic, likely driven by sharp, non-periodic environmental factors (e.g. pollen or pollution spikes). It is classified as unforecastable using univariate techniques.

**COVID-19** and **Cardiovascular Disease** exhibit high spectral entropy ($H_{sp} \approx 0.90$), indicating that their time series resemble high-frequency random noise or complex multi-wave epidemic trajectories that cannot be modeled by simple seasonal patterns.
