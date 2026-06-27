"""
palette.py — Single source of truth for all colors, spacing, typography, and design tokens.
No other file in the application should define colors or visual constants.
"""

# ── Light Theme (Inspired by Linear + Stripe + GitHub Light) ──────────────────
LIGHT = {
    "background": "#F8FAFC",
    "surface": "#FFFFFF",
    "surface_secondary": "#F1F5F9",
    "sidebar": "#F8FAFC",
    "border": "#E2E8F0",
    "text": "#0F172A",
    "text_secondary": "#475569",
    "text_muted": "#94A3B8",
    "accent": "#2563EB",
    "accent_text": "#FFFFFF",
    "hover": "#EFF6FF",
    "selected": "#DBEAFE",
    "table_header": "#F1F5F9",
    "table_hover": "#F8FAFC",
    "input_bg": "#FFFFFF",
    "input_border": "#CBD5E1",
    "button": "#FFFFFF",
    "button_hover": "#F8FAFC",
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "shadow": "0 1px 3px rgba(15, 23, 42, 0.04), 0 1px 2px rgba(15, 23, 42, 0.02)",
    "shadow_hover": "0 4px 6px rgba(15, 23, 42, 0.06), 0 2px 4px rgba(15, 23, 42, 0.03)",
}

# ── Dark Theme (Inspired by GitHub Dark Dimmed + VS Code) ─────────────────────
DARK = {
    "background": "#0D1117",
    "surface": "#161B22",
    "surface_secondary": "#1C2128",
    "sidebar": "#161B22",
    "border": "#30363D",
    "text": "#E6EDF3",
    "text_secondary": "#9DA7B3",
    "text_muted": "#7D8590",
    "accent": "#58A6FF",
    "accent_text": "#FFFFFF",
    "hover": "#21262D",
    "selected": "#30363D",
    "table_header": "#161B22",
    "table_hover": "#21262D",
    "input_bg": "#161B22",
    "input_border": "#30363D",
    "button": "#21262D",
    "button_hover": "#30363D",
    "success": "#3FB950",
    "warning": "#D29922",
    "danger": "#F85149",
    "shadow": "0 1px 3px rgba(0, 0, 0, 0.12), 0 1px 2px rgba(0, 0, 0, 0.08)",
    "shadow_hover": "0 4px 6px rgba(0, 0, 0, 0.16), 0 2px 4px rgba(0, 0, 0, 0.1)",
}


# ── Spacing Tokens ────────────────────────────────────────────────────────────
SPACING = {
    "xs": "4px",
    "sm": "8px",
    "md": "16px",
    "lg": "24px",
    "xl": "32px",
    "xxl": "48px",
}

# ── Border Radius Tokens ─────────────────────────────────────────────────────
RADIUS = {
    "sm": "4px",
    "md": "8px",
    "lg": "12px",
}

# ── Typography Tokens ─────────────────────────────────────────────────────────
FONT_FAMILY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"

TYPOGRAPHY = {
    "title":        {"size": "28px", "weight": "800", "line_height": "1.2"},
    "heading":      {"size": "14px", "weight": "700", "line_height": "1.4"},
    "subtitle":     {"size": "14px", "weight": "500", "line_height": "1.4"},
    "body":         {"size": "14px", "weight": "400", "line_height": "1.6"},
    "table":        {"size": "14px", "weight": "400", "line_height": "1.4"},
    "table_header": {"size": "13px", "weight": "600", "line_height": "1.4"},
    "caption":      {"size": "12px", "weight": "500", "line_height": "1.4"},
    "label":        {"size": "11px", "weight": "600", "line_height": "1.3"},
}

# ── Card Tokens ───────────────────────────────────────────────────────────────
CARD = {
    "padding": "18px",
    "border_width": "1px",
    "radius": RADIUS["md"],
}


# ── Health Score Color Gradient ───────────────────────────────────────────────
# Maps health scores to a smooth visual gradient:
#   Green → Lime → Yellow → Orange → Red → Dark Red
# Used for the 10px status indicator dots in tables and profiles.

def get_health_color(score):
    """Return a hex color for a given health score (0–100) — light theme."""
    if score >= 92: return "#059669"   # Emerald 600
    if score >= 83: return "#10B981"   # Emerald 500
    if score >= 75: return "#22C55E"   # Green 500
    if score >= 67: return "#84CC16"   # Lime 500
    if score >= 58: return "#CA8A04"   # Yellow 600
    if score >= 50: return "#D97706"   # Amber 600
    if score >= 42: return "#EA580C"   # Orange 600
    if score >= 33: return "#DC2626"   # Red 600
    if score >= 17: return "#B91C1C"   # Red 700
    if score >= 8:  return "#991B1B"   # Red 800
    return "#7F1D1D"                   # Red 900


def get_health_color_dark(score):
    """Return a hex color for a given health score (0–100) — dark theme (brighter variants)."""
    if score >= 92: return "#3FB950"
    if score >= 83: return "#56D364"
    if score >= 75: return "#7EE787"
    if score >= 67: return "#A3E635"
    if score >= 58: return "#D29922"
    if score >= 50: return "#E3B341"
    if score >= 42: return "#F0883E"
    if score >= 33: return "#F85149"
    if score >= 17: return "#DA3633"
    if score >= 8:  return "#CD2B31"
    return "#B62324"
