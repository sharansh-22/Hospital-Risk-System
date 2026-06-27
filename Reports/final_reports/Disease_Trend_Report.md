# HRS Phase 1 - Disease Trend Report

This report provides detailed profiling for the major disease categories studied in Phase 1, outlining their temporal properties, backing metrics, and chart references.

---

## 1. Influenza & Pneumonia (Respiratory Sub-Group)
* **Status**: **Forecastable**
* **Decomposition Plot**: ![Influenza STL](../../Reports/figures/stl_influenza.png)
* **Seasonality Footprint**: ![Influenza Seasonality](../../Reports/figures/seasonal_influenza.png)

### Observations:
* **Pattern**: Exhibit a highly aligned seasonal pattern peaking in mid-winter (December-February).
* **Evidence**: Seasonal strength metrics of $0.71$ (Influenza) and $0.84$ (Pneumonia) with very low spectral entropy ($0.63 - 0.67$) validate that these admissions are highly periodic and strongly structured.
* **Forecasting Recommendation**: Highly suitable for seasonal modeling. A weekly aggregation SARIMA or Prophet model will capture this winter surge with high accuracy.

---

## 2. Gastroenteritis (Gastrointestinal Sub-Group)
* **Status**: **Forecastable**
* **Decomposition Plot**: ![Gastroenteritis STL](../../Reports/figures/stl_gastroenteritis.png)
* **Seasonality Footprint**: ![Gastroenteritis Seasonality](../../Reports/figures/seasonal_gastroenteritis.png)

### Observations:
* **Pattern**: Exhibited a distinct summer seasonality peaking between June and August.
* **Evidence**: Fs score of $0.81$ and low spectral entropy ($0.67$) support a highly structured annual cycle.
* **Forecasting Recommendation**: Excellent candidate for forecasting. Models must include annual seasonality components.

---

## 3. COVID-19 (Epidemic Sub-Group)
* **Status**: **Unforecastable**
* **Decomposition Plot**: ![COVID-19 STL](../../Reports/figures/stl_covid-19.png)
* **Seasonality Footprint**: ![COVID-19 Seasonality](../../Reports/figures/seasonal_covid-19.png)

### Observations:
* **Pattern**: Shows non-periodic wave behaviors instead of calendar-aligned cycles.
* **Evidence**: Fs score is low ($0.55$) and Spectral Entropy is extremely high ($0.90$). The time series lacks stable seasonality.
* **Forecasting Recommendation**: Fails feasibility test for univariate forecasting. Future forecasting modules should treat COVID-19 using epidemic SIR/SEIR models or multivariate models incorporating exogenous regional infection rates.

---

## 4. Asthma (Chronic Respiratory Sub-Group)
* **Status**: **Unforecastable**
* **Decomposition Plot**: ![Asthma STL](../../Reports/figures/stl_asthma.png)
* **Seasonality Footprint**: ![Asthma Seasonality](../../Reports/figures/seasonal_asthma.png)

### Observations:
* **Pattern**: Displays bi-annual spikes (spring and autumn) but with high daily volatility.
* **Evidence**: Despite a moderate Fs of $0.68$, its high spectral entropy ($0.75$) and daily coefficient of variation ($1.56$) confirm that local daily noise dominates the periodic signal.
* **Forecasting Recommendation**: Requires multivariate forecasting models. Univariate models will struggle with the high noise floor. Covariates like pollen count, temperature, and PM2.5 levels are required.
