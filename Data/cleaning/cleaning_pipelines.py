import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from standardizer import DiseaseStandardizer

def generate_mock_raw_data(output_path: str, num_records: int = 15000):
    """
    Generates realistic, raw, messy medical admissions records for research and validation.
    Includes missing ages, inconsistent strings, and seasonal trends.
    """
    np.random.seed(42)
    start_date = datetime(2023, 1, 1)
    
    # Disease profiles for simulating seasonality and base levels
    diseases = [
        ("J11.1", "influenza A virus", 0.15, True),      # Strong winter seasonality
        ("J18.9", "PNEUMONIA, UNSPECIFIED", 0.10, True),  # Winter seasonality
        ("U07.1", "Covid-19 infection", 0.20, False),     # Random waves
        ("J45.909", "Asthma, unspecified", 0.12, True),   # Spring & autumn spikes
        ("I50.9", "Heart failure, unspecified", 0.18, False), # Stable baseline
        ("K52.9", "Viral Gastroenteritis", 0.08, True),   # Summer seasonality
        ("J20.9", "acute bronchitis", 0.07, True)         # Winter seasonality
    ]
    
    records = []
    for i in range(num_records):
        admission_id = f"ADM_{100000 + i}"
        patient_id = f"PAT_{200000 + np.random.randint(1, 8000)}"
        
        # Decide date based on disease seasonal profile or random distribution
        diag_code, diag_name, base_weight, is_seasonal = diseases[np.random.randint(len(diseases))]
        
        # Add random noise to dates
        random_days = np.random.randint(0, 1095) # ~3 years
        date = start_date + timedelta(days=random_days)
        
        # Superimpose seasonal weight if applicable
        if is_seasonal:
            month = date.month
            # Winter peaks for Flu/Pneumonia/Bronchitis (Dec, Jan, Feb)
            if diag_name in ["influenza A virus", "PNEUMONIA, UNSPECIFIED", "acute bronchitis"]:
                seasonal_boost = 0.5 if month in [12, 1, 2] else 0.05
            # Summer peak for Gastro
            elif diag_name == "Viral Gastroenteritis":
                seasonal_boost = 0.4 if month in [6, 7, 8] else 0.05
            # Spring/Autumn for Asthma
            else:
                seasonal_boost = 0.3 if month in [4, 5, 9, 10] else 0.05
            
            # Re-evaluate selection probability
            if np.random.rand() > (base_weight + seasonal_boost):
                continue
        else:
            if np.random.rand() > base_weight:
                continue

        # Introduce anomalies
        # Missing Age
        age = np.random.randint(0, 95) if np.random.rand() > 0.08 else np.nan
        
        # Inconsistent disease casing / naming
        messy_name = diag_name
        if np.random.rand() > 0.8:
            messy_name = messy_name.upper() if np.random.rand() > 0.5 else messy_name.lower()
        if np.random.rand() > 0.95:
            messy_name = "  " + messy_name + " "
        if np.random.rand() > 0.98:
            messy_name = None  # Missing names

        # Random discharge date (1-14 days after admission)
        discharge_date = date + timedelta(days=int(np.random.exponential(4) + 1)) if np.random.rand() > 0.05 else np.nan
        
        records.append({
            "admission_id": admission_id,
            "patient_id": patient_id,
            "admission_date": date.strftime("%Y-%m-%d"),
            "discharge_date": discharge_date.strftime("%Y-%m-%d") if isinstance(discharge_date, datetime) else discharge_date,
            "diagnosis_code": diag_code,
            "diagnosis_name": messy_name,
            "age": age
        })
        
    df = pd.DataFrame(records)
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} mock raw admission records at {output_path}.")


def clean_raw_admissions(raw_df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans raw admissions DataFrame: parses dates, handles null values,
    imputes missing data, and standardizes disease columns.
    """
    df = raw_df.copy()
    
    # 1. Parse datetime columns with error coercion
    df['admission_date'] = pd.to_datetime(df['admission_date'], errors='coerce')
    df['discharge_date'] = pd.to_datetime(df['discharge_date'], errors='coerce')
    
    # Drop rows where critical admission_date is missing
    df = df.dropna(subset=['admission_date'])
    
    # 2. Impute age
    median_age = df['age'].median()
    if pd.isna(median_age):
        median_age = 45.0
    df['age'] = df['age'].fillna(median_age).astype(int)
    
    # 3. Standardize diagnoses using DiseaseStandardizer
    standardizer = DiseaseStandardizer()
    df['diagnosis_name'] = df['diagnosis_name'].fillna("Unknown").astype(str)
    df['diagnosis_code'] = df['diagnosis_code'].fillna("UNKNOWN").astype(str)
    
    df['disease'] = df['diagnosis_name'].apply(standardizer.standardize_name)
    df['diagnosis_code'] = df['diagnosis_code'].apply(standardizer.standardize_code)
    
    # 4. Standardize data shapes/types
    df = df.sort_values(by='admission_date').reset_index(drop=True)
    return df


def aggregate_to_time_series(cleaned_df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates cleaned patient records to daily admission counts per disease category.
    Creates a full date grid to fill zero-count days for each disease.
    """
    # Group and count
    agg_df = cleaned_df.groupby(['admission_date', 'disease']).size().reset_index(name='admission_count')
    agg_df.rename(columns={'admission_date': 'date'}, inplace=True)
    
    # Create complete index to fill empty days with 0
    all_dates = pd.date_range(start=agg_df['date'].min(), end=agg_df['date'].max(), freq='D')
    all_diseases = agg_df['disease'].unique()
    
    full_idx = pd.MultiIndex.from_product([all_dates, all_diseases], names=['date', 'disease'])
    agg_df = agg_df.set_index(['date', 'disease']).reindex(full_idx, fill_value=0).reset_index()
    
    return agg_df.sort_values(by=['disease', 'date']).reset_index(drop=True)


if __name__ == "__main__":
    raw_dir = "Data/raw"
    processed_dir = "Data/processed"
    
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(processed_dir, exist_ok=True)
    
    raw_file = os.path.join(raw_dir, "admissions_raw.csv")
    
    # If raw data does not exist, build mock raw data
    if not os.path.exists(raw_file):
        generate_mock_raw_data(raw_file)
        
    print("Executing Ingestion Pipeline...")
    raw_data = pd.read_csv(raw_file)
    
    print("Executing Cleaning Pipeline...")
    cleaned_data = clean_raw_admissions(raw_data)
    
    print("Executing Aggregation Pipeline...")
    time_series_data = aggregate_to_time_series(cleaned_data)
    
    output_file = os.path.join(processed_dir, "daily_disease_counts.parquet")
    time_series_data.to_parquet(output_file, index=False)
    print(f"Aggregation complete. Cleaned timeseries data saved to {output_file}.")
