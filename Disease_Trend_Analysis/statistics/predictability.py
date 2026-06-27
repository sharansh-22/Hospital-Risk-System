import os
import json
import numpy as np
import pandas as pd
from typing import Dict, Any, Tuple

from .stationarity import run_adf_test, run_mann_kendall_test
from .decomposition import decompose_stl
from Disease_Trend_Analysis.visualizations.plotting import plot_time_series, plot_seasonal_footprint, plot_decomposition

def calculate_spectral_entropy(series: pd.Series) -> float:
    """
    Calculates the normalized spectral entropy of a time series.
    A value close to 0 indicates a highly predictable periodic signal,
    while a value close to 1 indicates white noise (unpredictable).
    """
    x = series.dropna().values
    if len(x) < 10 or np.all(x == x[0]):
        return 1.0
        
    # Subtract mean to remove DC component
    x = x - np.mean(x)
    
    # Calculate Power Spectral Density (PSD) via FFT
    fft_vals = np.fft.rfft(x)
    psd = np.abs(fft_vals) ** 2
    
    # Normalize PSD to create a probability distribution
    psd_sum = np.sum(psd)
    if psd_sum == 0:
        return 1.0
    psd_norm = psd / psd_sum
    
    # Remove zeros for log computation
    psd_norm = psd_norm[psd_norm > 0]
    
    # Shannon Entropy
    entropy = -np.sum(psd_norm * np.log2(psd_norm))
    
    # Normalize by log2 of number of spectral bins
    n_bins = len(psd_norm)
    if n_bins <= 1:
        return 1.0
    return float(entropy / np.log2(n_bins))

def evaluate_disease_predictability(df: pd.DataFrame, disease: str) -> Dict[str, Any]:
    """
    Runs the full battery of statistical checks for a single disease series.
    Analyzes both daily and weekly aggregated scales to capture local and macro behaviors.
    """
    # Filter and sort
    disease_df = df[df['disease'] == disease].sort_values(by='date').copy()
    
    # Daily metrics
    daily_series = disease_df.set_index('date')['admission_count']
    daily_cv = daily_series.std() / daily_series.mean() if daily_series.mean() > 0 else np.nan
    
    # Weekly aggregation for macro trend/seasonality analysis (52 period)
    weekly_df = disease_df.resample('W', on='date')['admission_count'].sum().reset_index()
    weekly_series = weekly_df.set_index('date')['admission_count']
    
    # Run tests
    adf_res = run_adf_test(weekly_series)
    mk_res = run_mann_kendall_test(weekly_series)
    
    # STL Decomposition (annual frequency for weekly is 52)
    trend, seasonal, resid, stl_metrics = decompose_stl(weekly_series, period=52)
    
    # Spectral Entropy
    entropy = calculate_spectral_entropy(weekly_series)
    
    # Calculate Signal-to-Noise Ratio (SNR)
    signal_var = np.var(trend + seasonal)
    noise_var = np.var(resid)
    snr = float(signal_var / noise_var) if noise_var > 0 else 0.0
    
    # Classification Logic
    # 1. Forecastable (Highly Structured)
    # - Low spectral entropy (structured spectrum)
    # - High seasonal strength or strong monotonic trend
    # - Reasonable signal-to-noise ratio
    if entropy < 0.68 and (stl_metrics["seasonal_strength"] > 0.45 or stl_metrics["trend_strength"] > 0.5):
        classification = "Forecastable"
        reason = "Strong seasonal/trend components and low spectral entropy."
    # 2. Stable (Stationary/Mean-Reverting)
    # - Stationary (p < 0.05)
    # - Low volatility (CV < 0.8)
    # - Low trend/seasonality strength
    elif adf_res["is_stationary"] and daily_cv < 0.8 and stl_metrics["seasonal_strength"] < 0.35:
        classification = "Stable"
        reason = "Stationary mean-reverting behavior with low variance."
    # 3. Unforecastable (Random/Stochastic)
    # - High entropy, or high sparsity/coefficient of variation
    else:
        classification = "Unforecastable"
        reason = "High spectral entropy or high coefficient of variation (sparse data)."

    # Save decomposition plots for key diseases
    plots_dir = "Reports/figures"
    os.makedirs(plots_dir, exist_ok=True)
    
    # Save standard decomposition
    plot_decomposition(
        date=weekly_series.index,
        observed=weekly_series.values,
        trend=trend.values,
        seasonal=seasonal.values,
        resid=resid.values,
        disease=disease,
        save_path=os.path.join(plots_dir, f"stl_{disease.lower().replace(' ', '_')}.png")
    )
    
    # Save seasonality profile
    plot_seasonal_footprint(
        df=disease_df,
        disease=disease,
        save_path=os.path.join(plots_dir, f"seasonal_{disease.lower().replace(' ', '_')}.png")
    )

    return {
        "disease": disease,
        "daily_mean": float(daily_series.mean()),
        "daily_std": float(daily_series.std()),
        "daily_cv": float(daily_cv),
        "weekly_mean": float(weekly_series.mean()),
        "weekly_std": float(weekly_series.std()),
        "adf_p_value": adf_res["p_value"],
        "adf_stationary": adf_res["is_stationary"],
        "mk_trend": mk_res["trend"],
        "mk_p_value": mk_res["p_value"],
        "mk_tau": mk_res["tau"],
        "seasonal_strength": stl_metrics["seasonal_strength"],
        "trend_strength": stl_metrics["trend_strength"],
        "spectral_entropy": entropy,
        "snr": snr,
        "classification": classification,
        "reason": reason
    }

def main():
    processed_file = "Data/processed/daily_disease_counts.parquet"
    if not os.path.exists(processed_file):
        print(f"Processed file {processed_file} not found. Running cleaning pipeline first.")
        # Try to run cleaning pipeline
        from Data.cleaning.cleaning_pipelines import clean_raw_admissions
        # We assume the user has run the pipeline. For this run, we expect it to exist.
        raise FileNotFoundError(f"Missing {processed_file}")
        
    df = pd.read_parquet(processed_file)
    df['date'] = pd.to_datetime(df['date'])
    
    diseases = df['disease'].unique()
    print(f"Found {len(diseases)} disease categories. Running predictability evaluations...")
    
    results = []
    for d in diseases:
        print(f"Analyzing {d}...")
        res = evaluate_disease_predictability(df, d)
        results.append(res)
        
    results_df = pd.DataFrame(results)
    
    # Create outputs directory
    outputs_dir = "Disease_Trend_Analysis/outputs"
    os.makedirs(outputs_dir, exist_ok=True)
    os.makedirs(os.path.join(outputs_dir, "partitions"), exist_ok=True)
    
    # Save CSV summary
    summary_path = os.path.join(outputs_dir, "metrics_summary.csv")
    results_df.to_csv(summary_path, index=False)
    print(f"Saved statistical summary to {summary_path}.")
    
    # Partition and save lists
    partitions = {
        "forecastable": results_df[results_df["classification"] == "Forecastable"]["disease"].tolist(),
        "stable": results_df[results_df["classification"] == "Stable"]["disease"].tolist(),
        "unforecastable": results_df[results_df["classification"] == "Unforecastable"]["disease"].tolist()
    }
    
    partition_path = os.path.join(outputs_dir, "partitions/predictability_groups.json")
    with open(partition_path, 'w') as f:
        json.dump(partitions, f, indent=4)
        
    print(f"Saved partitioned disease lists to {partition_path}.")
    
    # Print out results overview
    print("\nPredictability Summary:")
    print(results_df[["disease", "classification", "seasonal_strength", "spectral_entropy"]].to_string(index=False))

if __name__ == "__main__":
    main()
