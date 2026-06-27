"""
About Page — Hospital Risk System operational specifications.
No styling is defined here — all presentation is handled by the theme module.
"""
import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from Dashboard.utils.theme import render_page, render_html

# ── Initialize Page ─────────────────────────────────────────────────────────
render_page(active_page="about", title="About")

# ── Content ─────────────────────────────────────────────────────────────────
render_html('<div class="about-header">About the Hospital Risk System</div>')
render_html('<div class="about-subheader">Operational Specifications</div>')

render_html("""
<div class="about-section">
    <h3>Overview</h3>
    <p>The Hospital Risk System (HRS) is an enterprise inventory management and operational intelligence platform designed for pharmacists, stock managers, and hospital administrators. It provides real-time tracking, forecasting, and threshold calibration to ensure seamless supply chain stability for critical clinical medications.</p>
</div>

<div class="about-section">
    <h3>Design Philosophy</h3>
    <p>HRS is built around a single core principle: <b>The software should disappear.</b> The interface is structured to prioritize rapid medication search, immediate stock level assessment, and straightforward operational indicators. There are no distracting animations, complex charts, or unnecessary graphics—only essential inventory metrics.</p>
</div>

<div class="about-section">
    <h3>Backend Intelligence Layer</h3>
    <p>While the user interface remains minimal, a sophisticated analytical engine runs in the background to dynamically adjust threshold levels, calculate upper limits, and profile demand stability:</p>
    <ul>
        <li><b>Disease Trend Analysis</b>: Evaluates raw admission reports to anticipate consumption spikes.</li>
        <li><b>Seasonality Detection</b>: Automatically detects seasonal influences (e.g., flu spikes in winter) and flags corresponding medications.</li>
        <li><b>Threshold Calibration</b>: Adjusts safety thresholds based on volatility and replenishment lead times.</li>
        <li><b>Demand Stability Engine</b>: Evaluates whether demand is highly volatile, stable, or highly seasonal, enabling proactive order staging.</li>
    </ul>
</div>

<div class="about-section">
    <h3>Inventory Health Score</h3>
    <p>Inventory status is evaluated continuously on a <b>0 to 100 blended score</b> mapping to 12 precise status levels from <i>Excellent</i> to <i>Out of Stock</i>. This scoring combines the stock-to-threshold ratio (70% weight) and the days-of-supply remaining (30% weight) to provide a highly granular and reliable operational health assessment.</p>
</div>
""")
