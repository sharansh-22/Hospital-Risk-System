"""
Medicine Search Page — Enterprise inventory search table.
Contains real-time search, grid filters, sorting, and a custom HTML data table.
No styling is defined here — all presentation is handled by the theme module.
"""
import streamlit as st
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from Dashboard.utils.theme import render_page, render_html, is_dark_mode
from Dashboard.utils.theme.palette import get_health_color, get_health_color_dark
from Dashboard.utils.db import get_all_medicines
from Dashboard.utils.search import search_medicines
from Dashboard.utils.health_score import compute_health_score, get_health_level, HEALTH_LEVELS

# ── Initialize Page ─────────────────────────────────────────────────────────
render_page(active_page="medicines", title="Medicine Inventory")

# ── Handle Row Click Navigation ─────────────────────────────────────────────
select_id = st.query_params.get("select_id")
if select_id:
    st.session_state.selected_medicine_id = int(select_id)
    st.query_params.clear()
    st.switch_page("pages/Medicine_Profile.py")

# ── Page Header ──────────────────────────────────────────────────────────────
render_html('<div class="title-header">Hospital Risk System</div>')
render_html('<div class="title-subheader">Inventory Intelligence Platform</div>')

# ── Load Base Data ──────────────────────────────────────────────────────────
medicines_df = get_all_medicines()

categories = ["All"] + sorted(medicines_df['category'].dropna().unique().tolist())
health_labels = ["All"] + [lvl['label'] for lvl in HEALTH_LEVELS]
rx_options = ["All", "Yes", "No"]

areas = set()
for val in medicines_df['primary_clinical_areas'].dropna():
    for area in val.split(';'):
        if area.strip():
            areas.add(area.strip())
clinical_areas = ["All"] + sorted(list(areas))

avail_options = ["All", "In Stock", "Low Stock", "Out of Stock"]
brands_options = ["All", "Yes", "No"]

# ── Search Bar ───────────────────────────────────────────────────────────────
query = st.text_input(
    "Search Bar",
    value=st.session_state.get("search_query", ""),
    placeholder="Search medicines by name, brand or generic name...",
    label_visibility="collapsed",
    key="inventory_search_query"
)
st.session_state["search_query"] = query

# ── Filter Grid (2 Rows of 4 Columns) ───────────────────────────────────────
render_html("<div style='height: 10px;'></div>")
r1c1, r1c2, r1c3, r1c4 = st.columns(4)
with r1c1:
    sel_cat = st.selectbox("Category", categories, index=0)
with r1c2:
    sel_clinical = st.selectbox("Clinical Area", clinical_areas, index=0)
with r1c3:
    sel_health = st.selectbox("Inventory Health", health_labels, index=0)
with r1c4:
    sort_by = st.selectbox("Sort By", [
        "Medicine Name (A-Z)",
        "Medicine Name (Z-A)",
        "Current Stock (Low to High)",
        "Current Stock (High to Low)",
        "Inventory Health (Worst first)",
        "Inventory Health (Best first)"
    ])

r2c1, r2c2, r2c3, r2c4 = st.columns(4)
with r2c1:
    sel_rx = st.selectbox("Prescription Required", rx_options, index=0)
with r2c2:
    sel_brands = st.selectbox("Brands Available", brands_options, index=0)
with r2c3:
    sel_avail = st.selectbox("Availability", avail_options, index=0)
with r2c4:
    render_html("<div style='height: 24px;'></div>")
    if st.button("Reset Filters", use_container_width=True):
        st.session_state.search_query = ""
        st.query_params.clear()
        st.rerun()

# ── Filter Application ──────────────────────────────────────────────────────
filtered_df = medicines_df.copy()

if query:
    filtered_df = search_medicines(query, filtered_df)


def augment_row(row):
    score = compute_health_score(row['current_stock'], row['threshold'], row['daily_consumption'])
    lvl = get_health_level(score)

    if row['current_stock'] <= 0:
        avail = "Out of Stock"
    elif row['current_stock'] <= row['threshold']:
        avail = "Low Stock"
    else:
        avail = "In Stock"

    has_brands = "Yes" if (pd.notna(row['brands']) and row['brands'].strip() != "") else "No"
    return pd.Series([lvl['label'], avail, has_brands])


if not filtered_df.empty:
    filtered_df[['computed_health', 'computed_avail', 'computed_brands']] = filtered_df.apply(augment_row, axis=1)
else:
    filtered_df['computed_health'] = []
    filtered_df['computed_avail'] = []
    filtered_df['computed_brands'] = []

if sel_cat != "All":
    filtered_df = filtered_df[filtered_df['category'] == sel_cat]
if sel_health != "All":
    filtered_df = filtered_df[filtered_df['computed_health'] == sel_health]
if sel_rx != "All":
    filtered_df = filtered_df[filtered_df['prescription_required'] == sel_rx]
if sel_clinical != "All":
    filtered_df = filtered_df[filtered_df['primary_clinical_areas'].str.contains(sel_clinical, na=False, case=False)]
if sel_avail != "All":
    filtered_df = filtered_df[filtered_df['computed_avail'] == sel_avail]
if sel_brands != "All":
    filtered_df = filtered_df[filtered_df['computed_brands'] == sel_brands]

# Sorting
if sort_by == "Medicine Name (A-Z)":
    filtered_df = filtered_df.sort_values(by="name", ascending=True)
elif sort_by == "Medicine Name (Z-A)":
    filtered_df = filtered_df.sort_values(by="name", ascending=False)
elif sort_by == "Current Stock (Low to High)":
    filtered_df = filtered_df.sort_values(by="current_stock", ascending=True)
elif sort_by == "Current Stock (High to Low)":
    filtered_df = filtered_df.sort_values(by="current_stock", ascending=False)
elif sort_by == "Inventory Health (Worst first)":
    filtered_df['_score'] = filtered_df.apply(
        lambda r: compute_health_score(r['current_stock'], r['threshold'], r['daily_consumption']), axis=1)
    filtered_df = filtered_df.sort_values(by="_score", ascending=True).drop(columns=['_score'])
elif sort_by == "Inventory Health (Best first)":
    filtered_df['_score'] = filtered_df.apply(
        lambda r: compute_health_score(r['current_stock'], r['threshold'], r['daily_consumption']), axis=1)
    filtered_df = filtered_df.sort_values(by="_score", ascending=False).drop(columns=['_score'])

# ── Render Table ─────────────────────────────────────────────────────────────
render_html("<div style='height: 15px;'></div>")

if filtered_df.empty:
    st.info("No medications match the specified search and filter criteria.")
else:
    render_html('<div class="table-hint">Click any row to view full medicine profile</div>')

    dark = is_dark_mode()
    color_fn = get_health_color_dark if dark else get_health_color

    table_html = """
    <table class="enterprise-table">
        <thead>
            <tr>
                <th>Medicine</th>
                <th>Generic Name</th>
                <th>Category</th>
                <th>Current Stock</th>
                <th style="text-align: center; width: 80px;">Health</th>
                <th>Availability</th>
            </tr>
        </thead>
        <tbody>
    """

    for _, row in filtered_df.iterrows():
        score = compute_health_score(row['current_stock'], row['threshold'], row['daily_consumption'])
        lvl = get_health_level(score)
        dot_color = color_fn(score)
        days_rem = int(row['current_stock'] / max(float(row['daily_consumption']), 0.1))

        tooltip_html = f"""
        <div class="tooltip">
          <span class="status-indicator" style="background-color: {dot_color};"></span>
          <span class="tooltiptext">
            <b>Inventory Health:</b> {lvl['label']}<br>
            <b>Health Score:</b> {score}%<br>
            <b>Current Stock:</b> {row['current_stock']:,}<br>
            <b>Est. Days Remaining:</b> {days_rem}
          </span>
        </div>
        """

        if row['current_stock'] <= 0:
            avail = "Out of Stock"
            avail_class = "avail-out-of-stock"
        elif row['current_stock'] <= row['threshold']:
            avail = "Low Stock"
            avail_class = ""
        else:
            avail = "In Stock"
            avail_class = ""

        mid = row['medicine_id']
        table_html += f"""
            <tr>
                <td><a href="?select_id={mid}" target="_self">{row['name']}</a></td>
                <td><a href="?select_id={mid}" target="_self">{row['generic_name']}</a></td>
                <td><a href="?select_id={mid}" target="_self">{row['category']}</a></td>
                <td><a href="?select_id={mid}" target="_self">{row['current_stock']:,}</a></td>
                <td style="text-align: center; padding: 10px 16px;">{tooltip_html}</td>
                <td><a href="?select_id={mid}" target="_self" class="{avail_class}">{avail}</a></td>
            </tr>
        """

    table_html += """
        </tbody>
    </table>
    """

    render_html(table_html)
