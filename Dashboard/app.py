"""
Hospital Risk System (HRS) — Operational Inventory Platform.
Central router and navigation controller.
"""
import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Configure the page navigation structure
search_page = st.Page(
    "pages/Medicine_Search.py",
    title="Medicines",
    icon=None,
    default=True
)

about_page = st.Page(
    "pages/About.py",
    title="About",
    icon=None
)

profile_page = st.Page(
    "pages/Medicine_Profile.py",
    title="Medicine Profile",
    icon=None
)

# Position is set to hidden to prevent default sidebar links.
# Sidebar links are rendered manually to maintain a clean Jane Street-style UI/UX.
pg = st.navigation([search_page, about_page, profile_page], position="hidden")
pg.run()
