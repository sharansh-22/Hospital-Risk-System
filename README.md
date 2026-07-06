# Hospital Risk System (HRS)

## Overview
The Hospital Risk System (HRS) is an enterprise inventory management and operational intelligence platform designed for pharmacists, stock managers, and hospital administrators. It provides real-time tracking, inventory health assessment, and threshold calibration to ensure seamless supply chain stability for critical clinical medications.

## Motivation
Maintaining optimal inventory levels in hospital environments is a complex operational challenge. Stockouts of critical medications can severely disrupt patient care, while overstocking leads to capital inefficiency and waste due to expiration. HRS was built to solve this problem by offering clear visibility into inventory health, enabling proactive restocks, and dynamically flagging at-risk medications before they reach critical levels.

## Features
- **Medicine Inventory Management**: Comprehensive tracking of medicine profiles, including generic names, stock thresholds, clinical categories, and storage locations.
- **Interactive Dashboard**: A minimalist, high-performance Streamlit interface emphasizing rapid data retrieval and actionable insights.
- **Search & Filtering**: Real-time filtering by category, clinical area, inventory health, availability, and prescription requirements.
- **Inventory Health Score**: A proprietary 0-100 blended score that evaluates stock-to-threshold ratio and days-of-supply remaining to provide an immediate assessment of inventory stability.
- **Historical Inventory Trends**: Interactive visualizations to analyze historical consumption, restocking events, and safety thresholds over time.
- **SQLite-backed Storage**: Lightweight, robust, and persistent local database storage requiring zero external database configuration.

## Architecture
The application is built on a clean, decoupled architecture optimized for rapid deployment and maintainability:
- **Data Pipeline**: Python-based ingestion and cleaning utilities (retained as research artifacts).
- **Dashboard**: A multi-page Streamlit application acting as the primary user interface.
- **Visualization Layer**: Plotly-driven interactive charts embedded within the Streamlit interface.
- **Database**: SQLite3 database providing local, persistent storage with a pre-configured schema and sample dataset.
- **Utility Modules**: Reusable Python modules handling database connections, data transformations, theme injection, and analytics.

## Repository Structure
```text
.
├── Dashboard/                 # [RUNTIME] Core Streamlit application and UI components
│   ├── app.py                 # Central router and navigation controller
│   ├── database/              # SQLite database initialization and storage
│   ├── pages/                 # Streamlit page modules (Search, Profile, About)
│   ├── sample_data/           # Sample CSV datasets for demo initialization
│   └── utils/                 # Application utilities (analytics, db, theme, health score)
├── Data/                      # [RESEARCH] Data pipelines for raw ingestion and cleaning
├── Disease_Trend_Analysis/    # [RESEARCH] Statistical models and predictability analysis
├── Reports/                   # [RESEARCH] Generated visual reports and executive summaries
├── Dockerfile                 # Docker configuration for isolated deployment
├── docker-compose.yml         # Compose file with database persistence
├── environment.yml            # Conda environment specification
└── requirements.txt           # Pip dependencies
```
> **Note**: The `Data/`, `Disease_Trend_Analysis/`, and `Reports/` directories are retained as valuable research artifacts documenting the evolution of the project. They are not required to run the Version 1.0 dashboard.

## Installation

### Docker (Recommended)
The easiest way to run HRS is via Docker. This ensures all dependencies are isolated and requires zero manual setup.
```bash
# Start the application using Docker Compose
docker compose up -d
```
The database will automatically initialize with sample data and persist across restarts using a mounted volume.

### Conda
```bash
# Create and activate the conda environment
conda env create -f environment.yml
conda activate HRS

# Initialize the database
python Dashboard/database/init_db.py
```

### Pip
```bash
# Create a virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
pip install -r requirements.txt

# Initialize the database
python Dashboard/database/init_db.py
```

## Running HRS
If you are running the application locally (without Docker), execute the following command to start the Streamlit server:
```bash
streamlit run Dashboard/app.py
```
Navigate to `http://localhost:8501` in your web browser to view the application.

## Screenshots
*(Add screenshots of the Dashboard here)*
- Dashboard Overview
- Medicine Profile
- Inventory Trends

## Current Version
**Version 1.0** focuses exclusively on operational inventory management, interactive analytics, and dashboard visualization. 

Forecasting, predictive analytics, recommendation systems, and machine learning components are intentionally omitted from this release. This is a deliberate engineering decision to prioritize architectural stability, immediate operational utility, and deployment reliability before introducing complex predictive models.

## Future Roadmap
Future iterations of HRS will build upon the V1.0 operational foundation to introduce intelligent supply chain capabilities:
- **Seasonal Disease Intelligence**: Integrating local epidemiological data to anticipate demand.
- **Forecasting**: Advanced time-series forecasting for volatile medications.
- **Inventory Recommendations**: Automated procurement suggestions based on lead times and projected consumption.
- **Procurement Optimization**: Financial optimization for bulk ordering and expiring stock management.

## License
MIT License
