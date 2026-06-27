"""
Medicine Profile Page — Detailed medicine information and inventory state.
Provides inventory status, clinical summary, and historical stock trends.
No styling is defined here — all presentation is handled by the theme module.
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from Dashboard.utils.theme import render_page, render_html, is_dark_mode
from Dashboard.utils.theme.plotly import get_plotly_layout, get_theme_colors
from Dashboard.utils.theme.palette import get_health_color, get_health_color_dark
from Dashboard.utils.db import get_medicine_by_id, get_inventory_history
from Dashboard.utils.health_score import compute_health_score, get_health_level

# ── Initialize Page ─────────────────────────────────────────────────────────
render_page(active_page="profile", title="Medicine Profile")

# ── Back Navigation ─────────────────────────────────────────────────────────
if st.button("Back to Medicine Search"):
    st.session_state.selected_medicine_id = None
    st.switch_page("pages/Medicine_Search.py")

# ── Load Selected Medicine ──────────────────────────────────────────────────
med_id = st.session_state.get('selected_medicine_id', None)
if not med_id:
    st.warning("No medicine selected. Please return to the search page.")
    st.stop()

med = get_medicine_by_id(med_id)
if not med:
    st.error("Selected medicine details could not be found.")
    st.stop()

# ── Calculations ────────────────────────────────────────────────────────────
score = compute_health_score(
    int(med['current_stock']),
    int(med['threshold']),
    float(med['daily_consumption'])
)
level = get_health_level(score)
status_label = level['label']
days_supply = int(med['current_stock'] / max(float(med['daily_consumption']), 0.1))

dark = is_dark_mode()
health_color = get_health_color_dark(score) if dark else get_health_color(score)

# ── Parse List Fields ───────────────────────────────────────────────────────
def get_bullets_html(field_val):
    if not field_val:
        return "<li>None recorded</li>"
    bullets = [f"<li>{b.strip()}</li>" for b in field_val.split(';') if b.strip()]
    return "".join(bullets) if bullets else "<li>None recorded</li>"

uses_html = get_bullets_html(med.get('common_uses', ''))
clinical_areas_html = get_bullets_html(med.get('primary_clinical_areas', ''))
warnings_html = get_bullets_html(med.get('contraindications', ''))

# ── Medicine Header and Badges ──────────────────────────────────────────────
rx_badge = "Prescription Required" if med['prescription_required'] == 'Yes' else "Over the Counter"
brand_list = med['brands'].split(';')
brand_count = len([b for b in brand_list if b.strip()])

colors = get_theme_colors()

render_html(f"""
<div class="profile-container">
    <div class="med-title">{med['name']}</div>
    <div class="metadata-badges">
        <div class="badge-chip">Category: {med['category']}</div>
        <div class="badge-chip">{rx_badge}</div>
        <div class="badge-chip">Type: {med['medicine_type']}</div>
        <div class="badge-chip">Generic: {med['generic_name']}</div>
        <div class="badge-chip">Brands: {brand_count}</div>
        <div class="badge-chip">Storage: {med['storage_location']}</div>
    </div>
</div>
""")

# ── Inventory Information Grid ──────────────────────────────────────────────
render_html(f"""
<div class="section-header">Inventory Information</div>
<div class="card-grid">
    <div class="card span-2">
        <div class="card-label">Current Stock</div>
        <div class="card-val" style="font-size: 32px;">{int(med['current_stock']):,}</div>
        <div class="card-subval">units in storage</div>
    </div>
    <div class="card span-1">
        <div class="card-label">Inventory Health</div>
        <div class="card-val">
            <span class="status-indicator" style="background-color: {health_color}; margin-right: 8px;"></span>
            {status_label}
        </div>
        <div class="card-subval">Score: {score}%</div>
    </div>

    <div class="card span-1">
        <div class="card-label">Days Remaining</div>
        <div class="card-val">{days_supply} Days</div>
        <div class="card-subval">estimated supply duration</div>
    </div>
    <div class="card span-2">
        <div class="card-label">Expiry Range</div>
        <div class="card-val">{med['earliest_expiry']} &rarr; {med['latest_expiry']}</div>
        <div class="card-subval">oldest to newest batch range</div>
    </div>

    <div class="card span-1">
        <div class="card-label">Average Daily Usage</div>
        <div class="card-val">{med['daily_consumption']:.1f}/day</div>
        <div class="card-subval">average consumption rate</div>
    </div>
    <div class="card span-1">
        <div class="card-label">Upper Safety Limit</div>
        <div class="card-val">{int(med['upper_bound']):,}</div>
        <div class="card-subval">maximum stock threshold</div>
    </div>
    <div class="card span-1">
        <div class="card-label">Storage Location</div>
        <div class="card-val" style="font-size: 20px;">{med['storage_location']}</div>
        <div class="card-subval">assigned pharmacy section</div>
    </div>
</div>
""")

# ── Clinical Summary Grid ───────────────────────────────────────────────────
render_html(f"""
<div class="section-header">Clinical Summary</div>
<div class="card-grid">
    <div class="card span-1">
        <div class="card-label">Medicine Type</div>
        <div class="card-val" style="font-size: 20px;">{med['medicine_type']}</div>
        <div class="card-subval">dosage form classification</div>
    </div>
    <div class="card span-1">
        <div class="card-label">Administration</div>
        <div class="card-val" style="font-size: 20px;">{med['medicine_type']}</div>
        <div class="card-subval">standard route of delivery</div>
    </div>
    <div class="card span-1">
        <div class="card-label">Prescription</div>
        <div class="card-val" style="font-size: 20px;">{rx_badge}</div>
        <div class="card-subval">regulatory distribution control</div>
    </div>

    <div class="card span-1">
        <div class="card-label">Common Uses</div>
        <ul class="card-list">
            {uses_html}
        </ul>
    </div>
    <div class="card span-2">
        <div class="card-label">Primary Clinical Areas</div>
        <ul class="card-list">
            {clinical_areas_html}
        </ul>
    </div>

    <div class="card span-2" style="border-color: {colors['danger']} !important;">
        <div class="card-label" style="color: {colors['danger']} !important;">Warnings and Precautions</div>
        <ul class="card-list" style="color: {colors['danger']} !important;">
            {warnings_html}
        </ul>
    </div>
    <div class="card span-1">
        <div class="card-label">Storage Conditions</div>
        <div class="card-val" style="font-size: 18px;">Room Temperature</div>
        <div class="card-subval">standard storage guidelines</div>
    </div>
</div>
""")

# ── Inventory Trend Chart ───────────────────────────────────────────────────
render_html('<div class="section-header">Inventory Trend</div>')

history_df = get_inventory_history(med_id)
if not history_df.empty:
    df = history_df.copy()
    df['date'] = pd.to_datetime(df['date'])

    hover_text = []
    for _, row in df.iterrows():
        h_score = int(row['inventory_health'])
        h_level = get_health_level(h_score)
        h_days = int(row['stock_level'] / max(float(med['daily_consumption']), 0.1))

        hover_text.append(
            f"Date: {row['date'].strftime('%Y-%m-%d')}<br>"
            f"Stock: {int(row['stock_level']):,}<br>"
            f"Threshold: {int(med['threshold']):,}<br>"
            f"Consumption: {int(row['consumption']):,}<br>"
            f"Restock Event: {int(row['restock']):,}<br>"
            f"Days Remaining: {h_days}<br>"
            f"Inventory Health: {h_level['label']}"
        )

    fig = go.Figure()

    # Daily Stock Area Chart
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=df['stock_level'],
        mode='lines',
        name='Daily Stock',
        line=dict(color=colors['accent'], width=2),
        fill='tozeroy',
        fillcolor=f"rgba({int(colors['accent'][1:3], 16)}, {int(colors['accent'][3:5], 16)}, {int(colors['accent'][5:7], 16)}, 0.04)",
        hovertext=hover_text,
        hoverinfo='text'
    ))

    # Safety Threshold Line
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=[med['threshold']] * len(df),
        mode='lines',
        name='Safety Threshold',
        line=dict(color=colors['danger'], width=1.5, dash='dash'),
        hoverinfo='skip'
    ))

    # Upper Limit Line
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=[med['upper_bound']] * len(df),
        mode='lines',
        name='Upper Limit',
        line=dict(color=colors['success'], width=1.5, dash='dot'),
        hoverinfo='skip'
    ))

    # Restocking Event Markers
    restocks = df[df['restock'] > 0]
    if not restocks.empty:
        fig.add_trace(go.Scatter(
            x=restocks['date'],
            y=restocks['stock_level'],
            mode='markers',
            name='Restock Event',
            marker=dict(color=colors['success'], size=9, symbol='triangle-up'),
            hoverinfo='skip'
        ))

    # Consumption Line
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=df['consumption'],
        mode='lines',
        name='Consumption',
        line=dict(color=colors['text_muted'], width=1, dash='dot'),
        hoverinfo='skip'
    ))

    layout = get_plotly_layout(
        height=380,
        margin=dict(t=30, b=40, l=50, r=30),
    )
    layout['xaxis']['title'] = "Date"
    layout['xaxis']['rangeslider'] = dict(visible=True, thickness=0.06)
    layout['xaxis']['type'] = "date"
    layout['yaxis']['title'] = "Stock Level (Units)"

    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No historical inventory data available.")
