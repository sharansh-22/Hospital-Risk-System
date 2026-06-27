"""
sidebar.py — Sidebar navigation rendering and active-state CSS generation.
"""
import streamlit as st


def render_sidebar(active_page):
    """Render the sidebar navigation with proper active-state highlighting."""
    st.sidebar.markdown(
        '<div class="sidebar-title">Hospital Risk System</div>',
        unsafe_allow_html=True
    )

    if st.sidebar.button("Medicines", use_container_width=True, key="nav_medicines"):
        if active_page != "medicines":
            st.switch_page("pages/Medicine_Search.py")

    if st.sidebar.button("About", use_container_width=True, key="nav_about"):
        if active_page != "about":
            st.switch_page("pages/About.py")


def get_navigation_css(active_page):
    """Return a <style> block that highlights the active sidebar button."""
    if active_page == "medicines":
        active_idx, inactive_idx = 1, 2
    elif active_page == "about":
        active_idx, inactive_idx = 2, 1
    else:
        # No active state (e.g., medicine profile page)
        return """
        <style>
            div[data-testid="stSidebar"] div.stButton:nth-of-type(1) button,
            div[data-testid="stSidebar"] div.stButton:nth-of-type(2) button {
                background-color: transparent !important;
                color: var(--hrs-text-sec) !important;
                border-color: transparent !important;
            }
        </style>
        """

    return f"""
    <style>
        div[data-testid="stSidebar"] div.stButton:nth-of-type({active_idx}) button {{
            background-color: var(--hrs-hover) !important;
            color: var(--hrs-accent) !important;
            border-color: var(--hrs-border) !important;
            font-weight: 600 !important;
        }}
        div[data-testid="stSidebar"] div.stButton:nth-of-type({inactive_idx}) button {{
            background-color: transparent !important;
            color: var(--hrs-text-sec) !important;
            border-color: transparent !important;
        }}
    </style>
    """
