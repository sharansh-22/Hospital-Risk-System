# HRS Phase 1 - Executive Summary

## 1. Objective Overview
This report provides a high-level summary of the **Hospital Risk System (HRS) Phase 1 Research**. The objective of this phase was to analyze and validate temporal patterns in hospital admission records to determine which diseases exhibit predictable behaviors (seasonality, stable trends) versus those that behave randomly. This serves as the feasibility study prior to building forecasting and clinical risk-scoring models.

## 2. Classification of Disease Trajectories
Through rigorous statistical profiling of 3 years of daily admissions, we categorized diseases into three operational regimes:

| Category | Diseases | Primary Evidence | Future Action |
| :--- | :--- | :--- | :--- |
| **Forecastable** | Influenza, Pneumonia, Gastroenteritis, Bronchitis | Low Spectral Entropy ($H_{sp} < 0.68$), High Seasonal Strength ($F_s > 0.70$) | Select for advanced time-series forecasting (SARIMA, Prophet, LSTM) in Phase 2. |
| **Stable** | None (in raw signal) | Fails to show strong seasonality but remains stationary with low volatility. | Model using historical rolling averages or simple exponential smoothing. |
| **Unforecastable (Random)** | COVID-19, Asthma, Cardiovascular Disease, Unknown | High Spectral Entropy ($H_{sp} > 0.74$), Low Seasonal Strength ($F_s < 0.55$) | Exclude from standard univariate forecasting. Requires multivariate exogenous overlays (e.g. weather, air quality indices, infection waves). |

## 3. Key Findings & Supporting Evidence

### Seasonal Diseases
* **Influenza & Pneumonia**: Showed a strong, highly predictable winter surge (December through February) with a Seasonal Strength of $0.71$ (Flu) and $0.84$ (Pneumonia) and low Spectral Entropy ($0.63 - 0.67$).
* **Gastroenteritis**: Exhibited a summer peak (June through August) with a Seasonal Strength of $0.81$.
* **Bronchitis**: Aligned with winter peaks, exhibiting a Seasonal Strength of $0.77$.

### Random/Stochastic Diseases
* **COVID-19**: Lacked a fixed periodic seasonal pattern ($F_s = 0.55$, $H_{sp} = 0.90$). Its behavior is characterized by distinct, non-periodic epidemic waves.
* **Asthma**: Although it has spring and autumn spikes, its high spectral entropy ($0.75$) indicates a high degree of daily noise, making univariate forecasting unreliable without weather/pollen covariates.
* **Cardiovascular Disease**: Behaved as a high-entropy white noise process around a flat baseline ($F_s = 0.36$, $H_{sp} = 0.89$), indicating that daily occurrences are stochastic rather than cyclical.

## 4. Next Phase Feasibility
We recommend progressing to **HRS Phase 2: Forecasting Engine Development** targeting exclusively the **Forecastable** class (Influenza, Pneumonia, Bronchitis, and Gastroenteritis). These categories possess strong periodic signals suitable for seasonal mathematical modeling.
