"""
inject.py — Page-level theme injection and rendering utilities.
Every page calls render_page() as its very first statement.
Pages should not know themes exist — this module handles everything.
"""
import streamlit as st

from .css import build_css
from .sidebar import render_sidebar, get_navigation_css


def render_page(active_page, title="Hospital Risk System"):
    """
    Initialize a page with the full design system.
    Must be the first Streamlit call in every page.

    Handles:
      - st.set_page_config()
      - Google Fonts link injection
      - CSS variable and overlay injection
      - Sidebar navigation rendering
      - Active page highlighting

    Parameters
    ----------
    active_page : str
        One of "medicines", "about", "profile", or any string.
        Controls sidebar active-state highlighting.
    title : str
        Browser tab title (prefixed with "HRS · ").
    """
    st.set_page_config(
        page_title=f"HRS \u00b7 {title}",
        page_icon=None,
        layout="wide"
    )

    # 1. Inject complete CSS design system
    st.markdown(build_css(), unsafe_allow_html=True)

    # 2. Inject navigation active-state overrides
    st.markdown(get_navigation_css(active_page), unsafe_allow_html=True)

    # 3. Render sidebar
    render_sidebar(active_page)


def render_html(html_str):
    """Render an HTML block in the main content area, stripping leading whitespace."""
    clean = "\n".join(line.lstrip() for line in html_str.split("\n"))
    st.markdown(clean, unsafe_allow_html=True)
