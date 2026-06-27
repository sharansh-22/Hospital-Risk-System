import pandas as pd
from typing import Tuple

def compute_frequency_ranking(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ranks diseases by total admission counts and percentage of overall cases.
    """
    total_admissions = df['admission_count'].sum()
    summary = df.groupby('disease')['admission_count'].sum().reset_index()
    summary['percentage'] = (summary['admission_count'] / total_admissions) * 100
    summary = summary.sort_values(by='admission_count', ascending=False).reset_index(drop=True)
    return summary

def compute_monthly_occurrences(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates admissions by month of the year (1-12) to observe seasonal footprints.
    """
    df_copy = df.copy()
    df_copy['month'] = df_copy['date'].dt.month
    monthly = df_copy.groupby(['disease', 'month'])['admission_count'].agg(['mean', 'sum', 'std']).reset_index()
    return monthly.sort_values(by=['disease', 'month']).reset_index(drop=True)

def compute_yoy_comparison(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates admissions by year to evaluate year-over-year macro trends.
    """
    df_copy = df.copy()
    df_copy['year'] = df_copy['date'].dt.year
    yoy = df_copy.groupby(['disease', 'year'])['admission_count'].sum().reset_index()
    
    # Calculate year-over-year percentage change
    yoy['yoy_pct_change'] = yoy.groupby('disease')['admission_count'].pct_change() * 100
    return yoy
