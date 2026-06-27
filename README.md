# Hospital Risk System (HRS)

An operational analytics and forecast-assisted inventory intelligence platform designed to align clinical demand fluctuations with hospital supply chain management. By analyzing historical patient admission trends, HRS translates seasonal disease surges into proactive, adaptive inventory thresholds to optimize stock levels and prevent clinical supply-chain shortages.

---

## Motivation

Hospital resources—such as beds, ward staffing, and specialized medical inventory—suffer from chronic misalignment due to unpredictable patient surges. The Hospital Risk System transitions healthcare resource planning from reactive emergency scaling to proactive, data-driven planning by validating and exploiting seasonal disease trends.

---

## Project Vision

HRS focuses on establishing robust, automated pipelines to assist hospital managers and pharmacy coordinators:
- **Hospital Inventory Optimization**: Adapting clinical safety stock thresholds dynamically based on seasonality.
- **Medicine Stock Intelligence**: Real-time inventory tracking, health scoring, and expiration risk warnings.
- **Disease Trend Analysis**: Extracting decomposition cycles and stationarity profiles from admissions data.
- **Forecast-Assisted Replenishment**: Automating procurement gates using predictive trends rather than static buffers.

> [!IMPORTANT]
> **Clinical Disclaimer**: The Hospital Risk System is an operational resource planning and logistics management tool. It is **not** a clinical diagnostic system and is **not** intended to perform clinical diagnoses, prescribe treatment plans, or replace the professional judgment of healthcare practitioners.

---

## Current Version

**Version 1.0 (Current)** establishes the core analytical pipelines and the tracking interface:
- **Disease Trend Analysis**: Non-parametric trend testing (Mann-Kendall), Augmented Dickey-Fuller stationarity tests, STL decomposition, and Spectral Entropy-based predictability classification.
- **Forecastability Research**: Partitioning diseases into 4 Forecastable (cyclical) classes and 4 Threshold-Based (random) classes.
- **Inventory Intelligence Dashboard**: Streamlit interface to query stock levels, check days of remaining supply, and inspect warnings.
- **Interactive Medicine Browser**: A centralized enterprise grid with live status indicators and real-time category/clinical area filtering.
- **Synthetic Inventory Database**: SQLite database containing simulated inventory logs, usage rates, and expiry details.

### Out of Scope (Version 1.0)
- Direct integration with live Electronic Health Record (EHR) databases.
- Production-grade predictive inference (e.g. ARIMA, Prophet) models (current forecasting is research-oriented).
- Automated procurement order dispatching.

---

## Features

- **Centralized Design System**: Beautiful light theme design inspired by Stripe and Jane Street dashboards, utilizing the Inter font family.
- **Dynamic Search & Filtering**: Multi-parameter search across categories, clinical areas, and prescription requirements.
- **Interactive Medicine Profiles**: Detailed page displaying clinical summary badges, warning lists, and storage settings.
- **Interactive Plotly Trends**: Trend graphs with transparent cards, custom styling, safety thresholds, and daily consumption overlays.
- **Robust Data Pipeline**: Ingestion gateways, cleaning pipelines, and data quality check gates.

---

## Repository Structure

```
├── .streamlit/                  # Centralized Streamlit theme settings
├── Dashboard/                   # Streamlit Dashboard application code
│   ├── database/                # SQLite database and initialization scripts
│   ├── pages/                   # Dashboard pages (Search, Profile, About)
│   ├── sample_data/             # Synthetic CSV source datasets and generators
│   └── utils/                   # Database helpers, health score formulas, and theme overrides
├── Data/                        # Ingestion, cleaning, and validation pipelines (Confidential, Git Ignored)
│   ├── cleaning/                # Preprocessing and definition standardizers
│   ├── metadata/                # Data dictionaries and schema definitions
│   └── validation/              # Ingestion quality gates and logical checks
├── Disease_Trend_Analysis/      # Statistical decomposition and predictability engines
└── Reports/                     # Formatted research findings, static figures, and tables
    ├── final_reports/           # Markdown analytical findings reports
    ├── figures/                 # Plotly-generated static charts and STL decompositions
    └── tables/                  # Compiled statistical tables
```

---

## Installation & Setup

### Conda Installation (Recommended)
1. Initialize the environment:
   ```bash
   conda env create -f environment.yml
   conda activate HRS
   ```

### Pip Installation
1. Initialize a virtual environment and install packages:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

### Running the Dashboard
Launch the Streamlit dashboard from the repository root directory:
```bash
streamlit run Dashboard/app.py --server.port 8501
```
Open [http://localhost:8501/](http://localhost:8501/) in your web browser.

---

## Dashboard Overview

- **Medicine Inventory Search**: Central search console with filters for categories, prescription status, clinical areas, and stock availability. Uses color-coded inventory health dots (Green, Lime, Yellow, Orange, Red) mapping the health score gradient.
- **Medicine Profile**: Detail pane containing clinical uses, route of administration, storage constraints, and warnings.
- **Inventory Trend Chart**: Interactively visualizes 90 days of stock level changes, restocks, daily consumption rates, safety thresholds, and maximum capacity limits.

---

## Research Findings

Our exploratory analysis of historical admissions data yielded the following operational conclusions:
- **Cyclical Seasonal Patterns**: Certain diseases (e.g. Influenza, Gastroenteritis) show strong cyclical seasonality, letting departments anticipate staffing and stock requirements.
- **Varying Predictability Grades**: Forecastability differs significantly across categories. High-volume cyclical diseases exhibit low Spectral Entropy (highly predictable), whereas others are dominated by random fluctuations (high Spectral Entropy).
- **Inefficiency of Static Policies**: Simple fixed safety stocks create massive overstocking (tying up hospital capital) off-season, and dangerous shortages (stockouts) during surge periods.
- **Potential of Adaptive Thresholds**: Implementing dynamic safety stock thresholds that scale in anticipation of seasonal peaks has the mathematical potential to significantly reduce stockouts while optimizing hospital inventory budgets.

---

## Visual Results

Static visualizations generated during the trend analysis are stored under [Reports/figures/](file:///home/sharansh/Hospital%20Risk%20System/Reports/figures/):

- **`hrs_decision_flow.png`**: Outlines the five-step analytics pipeline mapping patient logs to inventory safety thresholds.
- **`executive_summary_dashboard.png`**: Summarizes predictability classes (4 forecastable, 4 threshold-based) and the winter surge convergence.
- **`disease_forecastability_ranking.png`**: Ranks diseases by Spectral Entropy to target forecasting vs. threshold-based buffers.
- **`disease_seasonality_calendar.png`**: Heat calendar showing relative patient volume transitions throughout the year.
- **`seasonal_peak_timeline.png`**: Prep calendar outlining procurement shifts (Winter, Summer, and Shoulder transitions).
- **`disease_regime_map.png`**: Maps disease categories into four distinct management quadrants based on volume and predictability.

---

## Limitations

- **Synthetic Inventory Data**: The medicine inventory counts, historical stock logs, and restocking actions are simulated.
- **No EHR Integration**: The pipeline operates on batch time-series exports and does not connect to active electronic health record (EHR) databases.
- **Research Prototype**: The analytical outputs and dashboard represent a research prototype and are not intended for clinical decision-making.

---

## Future Roadmap

### Version 2: Adaptive Inventory & Replenishment
- Integrate dynamic safety stock thresholds that automatically scale with seasonal trends.
- Implement automated replenishment triggers and restock volume estimation.
- Build mock pharmacy API integration endpoints.

### Version 3: Forecasting Engine & Multi-Site Support
- Implement a production-grade time-series forecasting engine (ARIMA, Prophet).
- Add support for regional multi-hospital data partitioning.
- Simulate inventory shelf-life degradation.

### Version 4: Decision Explanations & Resource Analytics
- Build explainable inventory recommendation cards.
- Add department-level forecasting (staffing requirements, bed capacity management).
- Build regional executive analytics summaries.

---

## Contributors
- Suryansh Spec (Lead Engineer)
- [Add contributor name / placeholder]

---

## License
This project is licensed under the MIT License - see the LICENSE placeholder for details.
