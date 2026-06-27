import os
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Define output directories
VISUALS_DIR = "Visuals"
REPORTS_FIGS_DIR = "Reports/figures"

os.makedirs(VISUALS_DIR, exist_ok=True)
os.makedirs(REPORTS_FIGS_DIR, exist_ok=True)

# Colors matching a premium hospital/clinical palette (Sleek Slate, Deep Navy, Soft Teal, Warm Coral, Muted Orange)
COLOR_PRIMARY = "#1e3d59"       # Deep Navy
COLOR_SECONDARY = "#17b978"     # Soft Teal
COLOR_ACCENT = "#ff6f61"        # Warm Coral
COLOR_MUTED = "#a7bbc7"         # Muted Slate
COLOR_BACKGROUND = "#f5f7fa"    # Soft Off-white
COLOR_CARD_BG = "#ffffff"       # White card

# Modern layout configuration helper
def apply_premium_layout(fig, title, height=500, width=800):
    fig.update_layout(
        title={
            'text': f"<b>{title}</b>",
            'y': 0.95,
            'x': 0.05,
            'xanchor': 'left',
            'yanchor': 'top',
            'font': {'size': 18, 'color': COLOR_PRIMARY, 'family': 'Arial, sans-serif'}
        },
        paper_bgcolor=COLOR_CARD_BG,
        plot_bgcolor=COLOR_BACKGROUND,
        font={'family': 'Arial, sans-serif', 'color': '#333333'},
        margin={'t': 70, 'b': 50, 'l': 50, 'r': 50},
        height=height,
        width=width
    )
    fig.update_xaxes(showgrid=True, gridcolor='#e4e9f0', linecolor='#cccccc', ticks='outside')
    fig.update_yaxes(showgrid=True, gridcolor='#e4e9f0', linecolor='#cccccc', ticks='outside')

def save_fig(fig, filename):
    """Saves the plotly figure to both Visuals/ and Reports/figures/ as PNG."""
    path_visuals = os.path.join(VISUALS_DIR, filename)
    path_reports = os.path.join(REPORTS_FIGS_DIR, filename)
    
    # Save as static PNG
    fig.write_image(path_visuals, engine="kaleido", scale=2)
    fig.write_image(path_reports, engine="kaleido", scale=2)
    print(f"Saved visual to {path_visuals} and {path_reports}")

# Load datasets
metrics_path = "Disease_Trend_Analysis/outputs/metrics_summary.csv"
processed_path = "Data/processed/daily_disease_counts.parquet"

if not os.path.exists(metrics_path) or not os.path.exists(processed_path):
    raise FileNotFoundError("Missing data dependency. Run predictability and cleaning scripts first.")

df_metrics = pd.read_csv(metrics_path)
df_counts = pd.read_parquet(processed_path)
df_counts['date'] = pd.to_datetime(df_counts['date'])

# -------------------------------------------------------------
# 1. Disease Forecastability Ranking
# -------------------------------------------------------------
def make_forecastability_ranking():
    # Sort by seasonal strength
    df_sorted = df_metrics.sort_values(by='seasonal_strength', ascending=True).copy()
    
    # Define mapping and colors based on criteria
    colors = []
    labels = []
    for _, row in df_sorted.iterrows():
        # High seasonal strength and low entropy
        if row['seasonal_strength'] > 0.70 and row['spectral_entropy'] < 0.68:
            colors.append(COLOR_SECONDARY) # Forecastable (Teal)
            labels.append("Forecastable")
        elif row['seasonal_strength'] > 0.50:
            colors.append("#ffb8b8") # Partially Forecastable (Light Coral)
            labels.append("Partially Forecastable")
        else:
            colors.append(COLOR_MUTED) # Threshold-Based (Grey)
            labels.append("Threshold-Based")
            
    df_sorted['classification_label'] = labels
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df_sorted['disease'],
        x=df_sorted['seasonal_strength'],
        orientation='h',
        marker_color=colors,
        text=[f"  <b>{lbl}</b> (Strength: {val:.2f})" for lbl, val in zip(labels, df_sorted['seasonal_strength'])],
        textposition='inside',
        insidetextanchor='start',
        textfont={'color': 'white', 'size': 11}
    ))
    
    apply_premium_layout(fig, "Which Diseases Can Be Forecasted Reliably?", height=500, width=900)
    fig.update_xaxes(title="Forecastability Score (Seasonal Strength)", range=[0, 1.05])
    fig.update_yaxes(title="Disease Category")
    
    save_fig(fig, "disease_forecastability_ranking.png")

# -------------------------------------------------------------
# 2. Disease Seasonality Calendar
# -------------------------------------------------------------
def make_seasonality_calendar():
    # Group by disease and month
    df_counts['month'] = df_counts['date'].dt.month
    monthly_avg = df_counts.groupby(['disease', 'month'])['admission_count'].mean().unstack(fill_value=0)
    
    # Normalize per disease [0, 100] to show relative activity footprint
    relative_activity = monthly_avg.div(monthly_avg.max(axis=1), axis=0) * 100
    relative_activity = relative_activity.round(0)
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    diseases = relative_activity.index.tolist()
    
    fig = go.Figure(data=go.Heatmap(
        z=relative_activity.values,
        x=months,
        y=diseases,
        colorscale='Blues',
        colorbar=dict(title=dict(text="Relative Activity %", side="right")),
        hoverongaps=False,
        text=relative_activity.values,
        texttemplate="%{text}%",
        textfont={"size": 10}
    ))
    
    apply_premium_layout(fig, "Disease Activity Calendar: When Do Diseases Peak?", height=500, width=900)
    fig.update_xaxes(title="Month of the Year")
    fig.update_yaxes(title="Disease Category")
    
    save_fig(fig, "disease_seasonality_calendar.png")

# -------------------------------------------------------------
# 3. Seasonal Peak Timeline
# -------------------------------------------------------------
def make_seasonal_peak_timeline():
    # Identify seasons
    # Winter: Dec - Feb, Summer: Mar - May, Monsoon: Jun - Aug, Post-Monsoon: Sep - Nov
    seasons_data = [
        {"season": "Winter<br>(Dec - Feb)", "disease": "Pneumonia", "window": "Dec - Feb", "color": "#2b5c8f"},
        {"season": "Winter<br>(Dec - Feb)", "disease": "Influenza", "window": "Dec - Feb", "color": "#2b5c8f"},
        {"season": "Winter<br>(Dec - Feb)", "disease": "Bronchitis", "window": "Dec - Jan", "color": "#2b5c8f"},
        {"season": "Summer<br>(Mar - May)", "disease": "Asthma (Spring Peak)", "window": "Apr - May", "color": "#e6ab02"},
        {"season": "Monsoon<br>(Jun - Aug)", "disease": "Gastroenteritis", "window": "Jun - Aug", "color": "#17b978"},
        {"season": "Post-Monsoon<br>(Sep - Nov)", "disease": "Asthma (Autumn Peak)", "window": "Sep - Oct", "color": "#d95f02"}
    ]
    df_timeline = pd.DataFrame(seasons_data)
    
    fig = go.Figure()
    
    # We can plot as a horizontal dot plot/timeline with segments
    for idx, row in df_timeline.iterrows():
        # Plot lines
        fig.add_trace(go.Scatter(
            x=[row["season"]],
            y=[row["disease"]],
            mode="markers+text",
            marker=dict(size=14, color=row["color"], symbol="square"),
            text=[f"Peak: {row['window']}"],
            textposition="middle right",
            name=row["season"],
            showlegend=False
        ))
        
    apply_premium_layout(fig, "Seasonal Disease Peaks: Preparation Timeline", height=450, width=900)
    fig.update_xaxes(title="Risk Season")
    fig.update_yaxes(title="Disease")
    fig.update_layout(margin={'r': 150}) # Add margin for right text labels
    
    save_fig(fig, "seasonal_peak_timeline.png")

# -------------------------------------------------------------
# 4. Disease Regime Map
# -------------------------------------------------------------
def make_disease_regime_map():
    # X: Predictability = 100 * (1 - Spectral Entropy)
    # Y: Average Patient Volume = Weekly Mean
    df_map = df_metrics.copy()
    df_map["predictability_score"] = (1.0 - df_map["spectral_entropy"]) * 100
    
    fig = go.Figure()
    
    # Define quadrant boundaries
    x_mid = 20.0  # 1 - 0.8 = 0.2 (20% predictability)
    y_mid = 3.0   # 3 weekly admissions
    
    # Background Quadrant Colors & Annotations
    fig.add_vrect(x0=0, x1=x_mid, fillcolor="#ffe8e8", opacity=0.3, layer="below", line_width=0)
    fig.add_vrect(x0=x_mid, x1=45, fillcolor="#eafaf1", opacity=0.3, layer="below", line_width=0)
    
    # Add scatter trace
    fig.add_trace(go.Scatter(
        x=df_map["predictability_score"],
        y=df_map["weekly_mean"],
        mode="markers+text",
        marker=dict(size=16, color=COLOR_PRIMARY, line=dict(width=2, color="white")),
        text=[f"<b>{d}</b>" for d in df_map["disease"]],
        textposition="top center",
        textfont=dict(size=11, color=COLOR_PRIMARY),
        showlegend=False
    ))
    
    # Add boundary lines
    fig.add_shape(type="line", x0=x_mid, y0=0, x1=x_mid, y1=5.0, line=dict(color="#888888", width=1.5, dash="dash"))
    fig.add_shape(type="line", x0=0, y0=y_mid, x1=45, y1=y_mid, line=dict(color="#888888", width=1.5, dash="dash"))
    
    # Quadrant Text Labels
    fig.add_annotation(x=32.5, y=4.5, text="<b>Forecasting Engine</b><br>High Volume + Highly Seasonal<br><i>Automate Inventory Orders</i>", showarrow=False, font=dict(color="#115e59", size=10))
    fig.add_annotation(x=32.5, y=1.5, text="<b>Routine Monitor</b><br>Low Volume + Highly Seasonal<br><i>Watch for surges</i>", showarrow=False, font=dict(color="#115e59", size=10))
    fig.add_annotation(x=10.0, y=4.5, text="<b>Threshold Management</b><br>High Volume + Random Spikes<br><i>Maintain Safe Buffer</i>", showarrow=False, font=dict(color="#991b1b", size=10))
    fig.add_annotation(x=10.0, y=1.5, text="<b>Emergency Reserve</b><br>Low Volume + Random Spikes<br><i>Stock minimum reserve</i>", showarrow=False, font=dict(color="#991b1b", size=10))
    
    apply_premium_layout(fig, "Disease Management Strategy Map", height=600, width=900)
    fig.update_xaxes(title="Predictability Index % (Based on Spectral Entropy)", range=[5, 42])
    fig.update_yaxes(title="Average Weekly Admissions Volume", range=[0, 5.0])
    
    save_fig(fig, "disease_regime_map.png")

# -------------------------------------------------------------
# 5. HRS Decision Flow
# -------------------------------------------------------------
def make_hrs_decision_flow():
    # Draw a custom diagram using Plotly shapes and annotations
    fig = go.Figure()
    
    steps = [
        {"text": "<b>1. Disease Trends</b><br>Ingest Raw Admissions", "x": 0.1, "y": 0.5, "color": "#1e3d59"},
        {"text": "<b>2. Forecastability</b><br>Analyze Seasonality", "x": 0.3, "y": 0.5, "color": "#2d5a27"},
        {"text": "<b>3. Classification</b><br>Segment by Predictability", "x": 0.5, "y": 0.5, "color": "#8a6d1c"},
        {"text": "<b>4. Demand Estimation</b><br>Model Counts & Volatility", "x": 0.7, "y": 0.5, "color": "#7a2a1d"},
        {"text": "<b>5. Inventory Decisions</b><br>Set Safe Buffer Levels", "x": 0.9, "y": 0.5, "color": "#17b978"}
    ]
    
    # Plot blocks as large scatter points/squares
    for step in steps:
        # Draw box
        fig.add_shape(
            type="rect",
            x0=step["x"] - 0.08,
            y0=step["y"] - 0.12,
            x1=step["x"] + 0.08,
            y1=step["y"] + 0.12,
            fillcolor=step["color"],
            line=dict(color="white", width=2),
            opacity=0.9
        )
        # Add text
        fig.add_annotation(
            x=step["x"],
            y=step["y"],
            text=step["text"],
            showarrow=False,
            font=dict(color="white", size=10),
            align="center"
        )
        
    # Draw arrows connecting them
    for i in range(len(steps) - 1):
        fig.add_annotation(
            x=steps[i+1]["x"] - 0.08,
            y=0.5,
            ax=steps[i]["x"] + 0.08,
            ay=0.5,
            xref="x", yref="y",
            axref="x", ayref="y",
            showarrow=True,
            arrowhead=3,
            arrowsize=1.5,
            arrowwidth=2,
            arrowcolor=COLOR_PRIMARY
        )
        
    apply_premium_layout(fig, "How HRS Works: From Admission Patterns to Inventory Decisions", height=350, width=950)
    fig.update_xaxes(showgrid=False, showticklabels=False, range=[0, 1.0], linecolor="white")
    fig.update_yaxes(showgrid=False, showticklabels=False, range=[0.2, 0.8], linecolor="white")
    
    save_fig(fig, "hrs_decision_flow.png")

# -------------------------------------------------------------
# 6. Executive Summary Dashboard
# -------------------------------------------------------------
def make_executive_summary_dashboard():
    # Generate a layout of cards summarizing insights
    fig = go.Figure()
    
    # Total Analysed
    total_diseases = len(df_metrics)
    # Forecastable count
    forecastable_count = len(df_metrics[df_metrics["classification"] == "Forecastable"])
    # Threshold count
    threshold_count = len(df_metrics[df_metrics["classification"] == "Unforecastable"])
    # Most seasonal
    most_seasonal = df_metrics.loc[df_metrics["seasonal_strength"].idxmax()]["disease"]
    max_strength = df_metrics["seasonal_strength"].max()
    
    cards = [
        {"title": "Total Diseases Studied", "value": f"{total_diseases}", "x": 0.2, "y": 0.7, "color": COLOR_PRIMARY},
        {"title": "Forecastable Categories", "value": f"{forecastable_count}", "x": 0.5, "y": 0.7, "color": COLOR_SECONDARY},
        {"title": "Threshold-Based Categories", "value": f"{threshold_count}", "x": 0.8, "y": 0.7, "color": COLOR_ACCENT},
        {"title": "Most Seasonal Trend", "value": f"{most_seasonal}", "sub": f"Strength: {max_strength:.2f}", "x": 0.35, "y": 0.3, "color": COLOR_PRIMARY},
        {"title": "Highest Risk Season", "value": "Winter (Dec - Feb)", "sub": "Flu, Pneumonia, Bronchitis", "x": 0.65, "y": 0.3, "color": "#d95f02"}
    ]
    
    for card in cards:
        # Draw card background
        fig.add_shape(
            type="rect",
            x0=card["x"] - 0.13,
            y0=card["y"] - 0.16,
            x1=card["x"] + 0.13,
            y1=card["y"] + 0.16,
            fillcolor="#ffffff",
            line=dict(color=card["color"], width=2.5),
            layer="below"
        )
        
        # Draw text value
        fig.add_annotation(
            x=card["x"],
            y=card["y"] + 0.04,
            text=f"<span style='font-size:24px; font-weight:bold; color:{card['color']}'>{card['value']}</span>",
            showarrow=False,
            align="center"
        )
        
        # Draw title
        fig.add_annotation(
            x=card["x"],
            y=card["y"] - 0.08,
            text=f"<span style='font-size:11px; font-weight:bold; color:#555555'>{card['title']}</span>",
            showarrow=False,
            align="center"
        )
        
        # Subtitle if present
        if "sub" in card:
            fig.add_annotation(
                x=card["x"],
                y=card["y"] - 0.02,
                text=f"<span style='font-size:10px; color:#888888'>{card['sub']}</span>",
                showarrow=False,
                align="center"
            )
            
    apply_premium_layout(fig, "HRS Executive Summary Dashboard", height=500, width=950)
    fig.update_xaxes(showgrid=False, showticklabels=False, range=[0, 1.0], linecolor="white")
    fig.update_yaxes(showgrid=False, showticklabels=False, range=[0, 1.0], linecolor="white")
    
    save_fig(fig, "executive_summary_dashboard.png")

# Run all generators
if __name__ == "__main__":
    make_forecastability_ranking()
    make_seasonality_calendar()
    make_seasonal_peak_timeline()
    make_disease_regime_map()
    make_hrs_decision_flow()
    make_executive_summary_dashboard()
    print("All storytelling visualizations successfully created.")
