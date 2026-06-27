import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Optional

# Set default styling for publication-style aesthetics
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica'],
    'axes.edgecolor': '#cccccc',
    'axes.linewidth': 0.8,
    'xtick.color': '#333333',
    'ytick.color': '#333333',
    'grid.color': '#eeeeee',
    'figure.titlesize': 14,
    'axes.titlesize': 12,
    'axes.labelsize': 10,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'legend.fontsize': 9
})

# Premium color palette: Cool grey, deep slate, soft teal, muted blue, warm coral
COLOR_PALETTE = ["#2b5c8f", "#d95f02", "#7570b3", "#e7298a", "#66a61e", "#e6ab02", "#a6761d"]

def plot_time_series(df: pd.DataFrame, disease: str, save_path: Optional[str] = None):
    """
    Plots the daily counts and rolling 30-day average for a given disease.
    """
    disease_df = df[df['disease'] == disease].sort_values(by='date').copy()
    if disease_df.empty:
        raise ValueError(f"No data found for disease: {disease}")
        
    disease_df['rolling_30'] = disease_df['admission_count'].rolling(window=30, center=True).mean()
    
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    
    # Plot daily dots
    ax.scatter(disease_df['date'], disease_df['admission_count'], 
               color=COLOR_PALETTE[0], alpha=0.15, s=10, label='Daily Admission Count')
    
    # Plot 30-day trend line
    ax.plot(disease_df['date'], disease_df['rolling_30'], 
            color=COLOR_PALETTE[0], linewidth=2.0, label='30-Day Centered Rolling Mean')
    
    ax.set_title(f"Admission Counts Trend: {disease}", fontweight='bold', pad=15)
    ax.set_xlabel("Admission Date", labelpad=10)
    ax.set_ylabel("Count", labelpad=10)
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="none")
    
    plt.tight_layout()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, bbox_inches='tight')
        plt.close()
    else:
        plt.show()

def plot_seasonal_footprint(df: pd.DataFrame, disease: str, save_path: Optional[str] = None):
    """
    Plots average monthly occurrences with 95% confidence intervals to highlight seasonality.
    """
    disease_df = df[df['disease'] == disease].copy()
    disease_df['month'] = disease_df['date'].dt.month
    
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    
    sns.lineplot(
        data=disease_df,
        x='month',
        y='admission_count',
        color=COLOR_PALETTE[1],
        linewidth=2.5,
        marker='o',
        markersize=6,
        errorbar=('ci', 95),
        ax=ax
    )
    
    ax.set_title(f"Monthly Seasonality Profile: {disease} (with 95% CI)", fontweight='bold', pad=15)
    ax.set_xlabel("Month of Year", labelpad=10)
    ax.set_ylabel("Average Daily Admissions", labelpad=10)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    
    plt.tight_layout()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, bbox_inches='tight')
        plt.close()
    else:
        plt.show()

def plot_decomposition(date: pd.Series, observed: pd.Series, trend: pd.Series, 
                       seasonal: pd.Series, resid: pd.Series, disease: str, save_path: Optional[str] = None):
    """
    Plots the components of STL decomposition (Observed, Trend, Seasonal, Resid).
    """
    fig, axes = plt.subplots(4, 1, figsize=(10, 8), sharex=True, dpi=300)
    
    components = [
        (observed, 'Observed Admissions', COLOR_PALETTE[2]),
        (trend, 'Trend (Loess)', COLOR_PALETTE[0]),
        (seasonal, 'Seasonality (Periodic)', COLOR_PALETTE[1]),
        (resid, 'Residual (Noise)', COLOR_PALETTE[3])
    ]
    
    for i, (series, label, color) in enumerate(components):
        axes[i].plot(date, series, color=color, linewidth=1.2)
        axes[i].set_ylabel(label, fontsize=9, labelpad=8)
        axes[i].tick_params(axis='y', labelsize=8)
        axes[i].grid(True, linestyle='--', alpha=0.5)
        
    axes[0].set_title(f"STL Decomposition: {disease}", fontweight='bold', pad=15)
    axes[3].set_xlabel("Date", labelpad=10)
    
    plt.tight_layout()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, bbox_inches='tight')
        plt.close()
    else:
        plt.show()
