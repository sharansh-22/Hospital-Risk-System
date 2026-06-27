"""
plotly.py — Plotly theme integration for the Hospital Risk System.
Provides theme-aware layout configs and color constants for Plotly charts.
Plotly cannot read CSS variables, so this module provides Python-side hex values.
"""
import streamlit as st

from .palette import LIGHT, DARK, FONT_FAMILY


def is_dark_mode():
    """Detect whether Streamlit is currently in dark mode (always returns False as dark mode is dropped)."""
    return False


def get_theme_colors():
    """Return the active palette dict based on current Streamlit theme (always returns LIGHT)."""
    return LIGHT


def get_plotly_layout(**overrides):
    """
    Return a Plotly-compatible layout dict themed for the active mode.

    Callers can pass keyword arguments to override any layout property.
    Example: get_plotly_layout(height=380, margin=dict(t=30))
    """
    p = get_theme_colors()
    layout = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family=FONT_FAMILY,
            color=p["text_secondary"],
        ),
        xaxis=dict(
            gridcolor=p["border"],
            tickfont=dict(color=p["text_muted"]),
            linecolor=p["border"],
            zerolinecolor=p["border"],
        ),
        yaxis=dict(
            gridcolor=p["border"],
            tickfont=dict(color=p["text_muted"]),
            linecolor=p["border"],
            zerolinecolor=p["border"],
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color=p["text_secondary"]),
        ),
        hovermode="x unified",
    )
    layout.update(overrides)
    return layout
