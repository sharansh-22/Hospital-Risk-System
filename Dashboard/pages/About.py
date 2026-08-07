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
    <p>The Hospital Risk System (HRS) is a real-time inventory analyzer and operational intelligence platform designed for pharmacists, stock managers, and hospital administrators. It provides live tracking, continuous health assessments, and instant threshold monitoring to ensure seamless supply chain stability for critical clinical medications.</p>
</div>

<div class="about-section">
    <h3>Design Philosophy</h3>
    <p>HRS is built around a single core principle: <b>Immediate operational clarity.</b> The interface is structured to prioritize rapid medication search, instantaneous stock level assessment, and straightforward real-time indicators. There are no distracting animations or complex charts—only essential, live inventory metrics that update continuously.</p>
</div>

<div class="about-section">
    <h3>Real-Time Intelligence Layer</h3>
    <p>A sophisticated analytical engine runs in the background to provide continuous insights and alert you to immediate risks:</p>
    <ul>
        <li><b>Live Stock Monitoring</b>: Continuously evaluates current stock against dynamic safety thresholds.</li>
        <li><b>Instant Risk Flagging</b>: Immediately flags medications approaching critical low levels to prevent stockouts.</li>
        <li><b>Consumption Tracking</b>: Analyzes historical and real-time usage rates to assess days of supply remaining.</li>
        <li><b>Operational Health Diagnostics</b>: Provides a comprehensive, real-time snapshot of your entire supply chain's stability.</li>
    </ul>
</div>

<div class="about-section">
    <h3>Live Inventory Health Score</h3>
    <p>Inventory status is evaluated continuously in real-time, outputting a <b>0 to 100 blended score</b> mapping to 12 precise status levels from <i>Excellent</i> to <i>Out of Stock</i>. This live scoring mechanism combines the immediate stock-to-threshold ratio (70% weight) and the dynamically calculated days-of-supply remaining (30% weight) to provide a highly granular and actionable health assessment.</p>
</div>
""")
