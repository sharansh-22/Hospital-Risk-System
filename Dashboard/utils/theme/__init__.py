"""
theme — Centralized design system for the Hospital Risk System.

This package is the single source of truth for all visual elements:
colors, typography, spacing, borders, cards, tables, forms, Plotly styling,
sidebar, navigation, and dark/light themes.

No other file in the application should define styling.
"""

from .inject import render_page, render_html
from .plotly import get_theme_colors, get_plotly_layout, is_dark_mode
from .palette import (
    LIGHT,
    DARK,
    SPACING,
    RADIUS,
    TYPOGRAPHY,
    FONT_FAMILY,
    CARD,
    get_health_color,
    get_health_color_dark,
)

__all__ = [
    "render_page",
    "render_html",
    "get_theme_colors",
    "get_plotly_layout",
    "is_dark_mode",
    "LIGHT",
    "DARK",
    "SPACING",
    "RADIUS",
    "TYPOGRAPHY",
    "FONT_FAMILY",
    "CARD",
    "get_health_color",
    "get_health_color_dark",
]
