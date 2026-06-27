"""
css.py — Generates the complete CSS stylesheet for the Hospital Risk System.
Uses CSS custom properties (variables) to support light/dark theme switching.
This is the ONLY place where CSS exists in the application.
"""

from .palette import LIGHT, DARK, FONT_FAMILY, SPACING, RADIUS, CARD, TYPOGRAPHY


def build_css():
    """Return the complete CSS overlay as a <style> block string."""
    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        /* ── Theme variables (Light Theme) ── */
        .stApp {{
            --hrs-bg: {LIGHT['background']};
            --hrs-surface: {LIGHT['surface']};
            --hrs-surface-sec: {LIGHT['surface_secondary']};
            --hrs-sidebar: {LIGHT['sidebar']};
            --hrs-border: {LIGHT['border']};
            --hrs-text: {LIGHT['text']};
            --hrs-text-sec: {LIGHT['text_secondary']};
            --hrs-text-muted: {LIGHT['text_muted']};
            --hrs-accent: {LIGHT['accent']};
            --hrs-accent-text: {LIGHT['accent_text']};
            --hrs-hover: {LIGHT['hover']};
            --hrs-selected: {LIGHT['selected']};
            --hrs-table-header: {LIGHT['table_header']};
            --hrs-table-hover: {LIGHT['table_hover']};
            --hrs-input-bg: {LIGHT['input_bg']};
            --hrs-input-border: {LIGHT['input_border']};
            --hrs-btn: {LIGHT['button']};
            --hrs-btn-hover: {LIGHT['button_hover']};
            --hrs-success: {LIGHT['success']};
            --hrs-warning: {LIGHT['warning']};
            --hrs-danger: {LIGHT['danger']};
            --hrs-shadow: {LIGHT['shadow']};
            --hrs-shadow-hover: {LIGHT['shadow_hover']};
        }}

        /* ── Layout ── */
        .main .block-container {{
            max-width: 95% !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
        }}

        /* ── Global Styles ── */
        .stApp {{
            background-color: var(--hrs-bg) !important;
            color: var(--hrs-text) !important;
            font-family: {FONT_FAMILY} !important;
        }}

        [data-testid="stAppViewContainer"] {{
            background-color: var(--hrs-bg) !important;
        }}

        [data-testid="stHeader"] {{
            background-color: var(--hrs-bg) !important;
        }}

        /* ── Typography ── */
        .stApp h1, .stApp h2, .stApp h3, .stApp h4,
        .stApp p, .stApp li, .stApp label {{
            color: var(--hrs-text) !important;
            font-family: {FONT_FAMILY} !important;
        }}

        [data-testid="stWidgetLabel"] {{
            color: var(--hrs-text-sec) !important;
            font-family: {FONT_FAMILY} !important;
            font-size: {TYPOGRAPHY['caption']['size']} !important;
            font-weight: {TYPOGRAPHY['caption']['weight']} !important;
        }}

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {{
            background-color: var(--hrs-sidebar) !important;
            border-right: 1px solid var(--hrs-border) !important;
        }}
        [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {{
            background-color: var(--hrs-sidebar) !important;
            padding-top: {SPACING['lg']} !important;
        }}

        .sidebar-title {{
            font-size: {TYPOGRAPHY['heading']['size']};
            font-weight: {TYPOGRAPHY['heading']['weight']};
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--hrs-text) !important;
            margin-bottom: {SPACING['lg']};
            padding-left: {SPACING['md']};
            font-family: {FONT_FAMILY} !important;
        }}

        div[data-testid="stSidebar"] button {{
            background-color: transparent !important;
            border: 1px solid transparent !important;
            color: var(--hrs-text-sec) !important;
            text-align: left !important;
            justify-content: flex-start !important;
            font-weight: 500 !important;
            border-radius: {RADIUS['md']} !important;
            padding: 10px {SPACING['md']} !important;
            width: 100% !important;
            margin-bottom: 6px !important;
            transition: all 0.15s ease !important;
            font-size: {TYPOGRAPHY['body']['size']} !important;
            font-family: {FONT_FAMILY} !important;
        }}
        div[data-testid="stSidebar"] button:hover {{
            background-color: var(--hrs-hover) !important;
            color: var(--hrs-text) !important;
        }}

        /* ── Inputs & Forms ── */
        div[data-testid="stSelectbox"] > div {{
            border-radius: {RADIUS['md']} !important;
        }}
        div[data-testid="stSelectbox"] div[role="combobox"] {{
            background-color: var(--hrs-input-bg) !important;
            border: 1px solid var(--hrs-input-border) !important;
            color: var(--hrs-text) !important;
            border-radius: {RADIUS['md']} !important;
            height: 42px !important;
            display: flex !important;
            align-items: center !important;
            font-family: {FONT_FAMILY} !important;
            font-size: {TYPOGRAPHY['body']['size']} !important;
        }}
        div[data-testid="stSelectbox"] div[role="combobox"]:hover {{
            border-color: var(--hrs-accent) !important;
        }}
        div[data-testid="stSelectbox"] svg {{
            fill: var(--hrs-text-sec) !important;
        }}
        div[data-testid="stSelectbox"] [role="listbox"] {{
            background-color: var(--hrs-surface) !important;
            border: 1px solid var(--hrs-border) !important;
        }}
        div[data-testid="stSelectbox"] [role="option"] {{
            color: var(--hrs-text) !important;
            font-family: {FONT_FAMILY} !important;
        }}
        div[data-testid="stSelectbox"] [role="option"]:hover,
        div[data-testid="stSelectbox"] [role="option"][aria-selected="true"] {{
            background-color: var(--hrs-hover) !important;
        }}

        div[data-testid="stTextInput"] > div > div > input {{
            font-size: {TYPOGRAPHY['body']['size']} !important;
            padding: 10px 14px !important;
            border-radius: {RADIUS['md']} !important;
            border: 1px solid var(--hrs-input-border) !important;
            background-color: var(--hrs-input-bg) !important;
            color: var(--hrs-text) !important;
            box-shadow: none !important;
            height: 42px !important;
            transition: border-color 0.15s ease !important;
            font-family: {FONT_FAMILY} !important;
        }}
        div[data-testid="stTextInput"] > div > div > input:focus {{
            border-color: var(--hrs-accent) !important;
            box-shadow: 0 0 0 1px var(--hrs-accent) !important;
            outline: none !important;
        }}
        div[data-testid="stTextInput"] > div > div > input::placeholder {{
            color: var(--hrs-text-muted) !important;
        }}

        /* ── Buttons ── */
        div.stButton > button {{
            color: var(--hrs-text) !important;
            border: 1px solid var(--hrs-input-border) !important;
            background-color: var(--hrs-btn) !important;
            border-radius: {RADIUS['md']} !important;
            padding: 10px {SPACING['md']} !important;
            font-weight: 500 !important;
            font-family: {FONT_FAMILY} !important;
            transition: all 0.15s ease !important;
            height: 42px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: {TYPOGRAPHY['body']['size']} !important;
        }}
        div.stButton > button:hover {{
            background-color: var(--hrs-btn-hover) !important;
            border-color: var(--hrs-border) !important;
            color: var(--hrs-text) !important;
        }}
        div.stButton > button:focus-visible {{
            outline: 2px solid var(--hrs-accent) !important;
            outline-offset: 2px !important;
        }}

        /* ── Tables ── */
        .enterprise-table {{
            width: 100%;
            border-collapse: collapse;
            font-family: {FONT_FAMILY};
            margin-top: {SPACING['md']};
        }}
        .enterprise-table thead th {{
            position: -webkit-sticky;
            position: sticky;
            top: 2.875rem;
            background-color: var(--hrs-table-header) !important;
            z-index: 99;
            border-bottom: 2px solid var(--hrs-border);
        }}
        .enterprise-table th {{
            text-align: left;
            padding: 12px {SPACING['md']};
            font-size: {TYPOGRAPHY['table_header']['size']};
            font-weight: {TYPOGRAPHY['table_header']['weight']};
            color: var(--hrs-text-sec) !important;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }}
        .enterprise-table tbody tr {{
            border-bottom: 1px solid var(--hrs-border);
            transition: background-color 0.1s ease;
        }}
        .enterprise-table tbody tr:hover {{
            background-color: var(--hrs-table-hover) !important;
        }}
        .enterprise-table tbody tr.selected {{
            background-color: var(--hrs-selected) !important;
        }}
        .enterprise-table td {{
            padding: 0;
            font-size: {TYPOGRAPHY['table']['size']};
        }}
        .enterprise-table td a {{
            display: block;
            padding: 14px {SPACING['md']};
            color: var(--hrs-text) !important;
            text-decoration: none;
            width: 100%;
            height: 100%;
        }}
        .enterprise-table td a.avail-out-of-stock {{
            color: var(--hrs-danger) !important;
            font-weight: 600;
        }}

        /* Prevent nested scrollbars inside Streamlit containers */
        div[data-testid="stHtml"],
        div[data-testid="stVerticalBlock"],
        div[data-testid="stVerticalBlockBorderWrapper"],
        .element-container {{
            overflow: visible !important;
        }}

        /* ── Cards ── */
        .card {{
            background-color: var(--hrs-surface) !important;
            border: {CARD['border_width']} solid var(--hrs-border) !important;
            border-radius: {CARD['radius']};
            padding: {CARD['padding']};
            box-shadow: var(--hrs-shadow) !important;
        }}
        .card-label {{
            font-size: {TYPOGRAPHY['label']['size']};
            font-weight: {TYPOGRAPHY['label']['weight']};
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--hrs-text-sec) !important;
            margin-bottom: {SPACING['sm']};
            font-family: {FONT_FAMILY};
        }}
        .card-val {{
            font-size: 24px;
            font-weight: 700;
            color: var(--hrs-text) !important;
            line-height: 1.2;
            font-family: {FONT_FAMILY};
        }}
        .card-subval {{
            font-size: {TYPOGRAPHY['caption']['size']};
            color: var(--hrs-text-muted) !important;
            margin-top: 6px;
            font-family: {FONT_FAMILY};
        }}
        .card-list {{
            margin: 0;
            padding-left: 18px;
            font-size: {TYPOGRAPHY['body']['size']};
            color: var(--hrs-text) !important;
            line-height: {TYPOGRAPHY['body']['line_height']};
            font-family: {FONT_FAMILY};
        }}

        /* ── Card Grid ── */
        .card-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: {SPACING['md']};
        }}
        .span-1 {{ grid-column: span 1; }}
        .span-2 {{ grid-column: span 2; }}
        .span-3 {{ grid-column: span 3; }}

        /* ── Section Headers ── */
        .section-header {{
            font-size: {TYPOGRAPHY['heading']['size']};
            font-weight: {TYPOGRAPHY['heading']['weight']};
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--hrs-text-sec) !important;
            margin-top: 36px;
            margin-bottom: {SPACING['md']};
            border-bottom: 1px solid var(--hrs-border) !important;
            padding-bottom: {SPACING['sm']};
            font-family: {FONT_FAMILY};
        }}

        /* ── Badges ── */
        .badge-chip {{
            background-color: var(--hrs-surface-sec) !important;
            border: 1px solid var(--hrs-border) !important;
            color: var(--hrs-text-sec) !important;
            padding: 6px 12px;
            border-radius: 6px;
            font-size: {TYPOGRAPHY['caption']['size']};
            font-weight: {TYPOGRAPHY['caption']['weight']};
            font-family: {FONT_FAMILY};
        }}
        .metadata-badges {{
            display: flex;
            flex-wrap: wrap;
            gap: {SPACING['sm']};
            margin-bottom: {SPACING['lg']};
        }}

        /* ── Status Indicators ── */
        .status-indicator {{
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            vertical-align: middle;
        }}

        /* ── Tooltips ── */
        .tooltip {{
            position: relative;
            display: inline-block;
            cursor: pointer;
            padding: 4px;
        }}
        .tooltip .tooltiptext {{
            visibility: hidden;
            width: 260px;
            background-color: var(--hrs-surface) !important;
            color: var(--hrs-text) !important;
            text-align: left;
            border: 1px solid var(--hrs-border) !important;
            border-radius: {RADIUS['md']};
            padding: 12px;
            position: absolute;
            z-index: 999;
            bottom: 125%;
            left: 50%;
            margin-left: -130px;
            opacity: 0;
            transition: opacity 0.15s;
            box-shadow: var(--hrs-shadow-hover);
            font-size: {TYPOGRAPHY['caption']['size']};
            line-height: 1.5;
            font-family: {FONT_FAMILY};
        }}
        .tooltip:hover .tooltiptext {{
            visibility: visible;
            opacity: 1;
        }}
        .tooltip .tooltiptext b {{
            color: var(--hrs-text) !important;
        }}

        /* ── Page Title ── */
        .title-header {{
            font-size: {TYPOGRAPHY['title']['size']};
            font-weight: {TYPOGRAPHY['title']['weight']};
            color: var(--hrs-text) !important;
            margin-top: 15px;
            margin-bottom: 2px;
            font-family: {FONT_FAMILY} !important;
        }}
        .title-subheader {{
            color: var(--hrs-text-sec) !important;
            font-weight: {TYPOGRAPHY['subtitle']['weight']};
            font-size: {TYPOGRAPHY['subtitle']['size']};
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: {SPACING['lg']};
            font-family: {FONT_FAMILY} !important;
        }}

        /* ── Medicine Profile ── */
        .profile-container {{
            font-family: {FONT_FAMILY};
            color: var(--hrs-text) !important;
            margin-top: 15px;
        }}
        .med-title {{
            font-size: {TYPOGRAPHY['title']['size']};
            font-weight: {TYPOGRAPHY['title']['weight']};
            color: var(--hrs-text) !important;
            margin-top: 5px;
            margin-bottom: 12px;
            font-family: {FONT_FAMILY};
        }}

        /* ── About Page ── */
        .about-header {{
            font-size: {TYPOGRAPHY['title']['size']};
            font-weight: {TYPOGRAPHY['title']['weight']};
            color: var(--hrs-text) !important;
            margin-top: 15px;
            margin-bottom: 2px;
            font-family: {FONT_FAMILY};
        }}
        .about-subheader {{
            color: var(--hrs-text-sec) !important;
            font-weight: {TYPOGRAPHY['subtitle']['weight']};
            font-size: {TYPOGRAPHY['subtitle']['size']};
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: {SPACING['lg']};
            font-family: {FONT_FAMILY};
        }}
        .about-section {{
            margin-top: {SPACING['lg']};
            margin-bottom: {SPACING['lg']};
            color: var(--hrs-text) !important;
            font-family: {FONT_FAMILY};
        }}
        .about-section h3 {{
            font-size: 18px;
            font-weight: 700;
            color: var(--hrs-text) !important;
            margin-bottom: {SPACING['sm']};
        }}
        .about-section p {{
            font-size: {TYPOGRAPHY['body']['size']};
            line-height: {TYPOGRAPHY['body']['line_height']};
            color: var(--hrs-text) !important;
        }}
        .about-section ul {{
            padding-left: 20px;
            font-size: {TYPOGRAPHY['body']['size']};
            line-height: {TYPOGRAPHY['body']['line_height']};
            color: var(--hrs-text) !important;
        }}

        /* ── Utility ── */
        .table-hint {{
            font-size: {TYPOGRAPHY['caption']['size']};
            color: var(--hrs-text-muted) !important;
            margin-top: 10px;
            margin-bottom: {SPACING['xs']};
            text-align: right;
            font-family: {FONT_FAMILY};
        }}

        /* Compact vertical spacing for filter grids */
        div[data-testid="stVerticalBlock"] > div {{
            padding-top: 0px !important;
            padding-bottom: 0px !important;
        }}

        /* ── Streamlit Alert Boxes ── */
        [data-testid="stAlert"] {{
            background-color: var(--hrs-surface-sec) !important;
            border: 1px solid var(--hrs-border) !important;
            color: var(--hrs-text) !important;
            border-radius: {RADIUS['md']} !important;
            font-family: {FONT_FAMILY} !important;
        }}

        /* ── Streamlit Expander ── */
        [data-testid="stExpander"] {{
            background-color: var(--hrs-surface) !important;
            border: 1px solid var(--hrs-border) !important;
            border-radius: {RADIUS['md']} !important;
        }}
        [data-testid="stExpander"] summary {{
            color: var(--hrs-text) !important;
            font-family: {FONT_FAMILY} !important;
        }}

        /* ── Scrollbar ── */
        ::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}
        ::-webkit-scrollbar-track {{
            background: {LIGHT['surface_secondary']};
        }}
        ::-webkit-scrollbar-thumb {{
            background: {LIGHT['border']};
            border-radius: 4px;
        }}

        /* ── Focus States for Accessibility ── */
        *:focus-visible {{
            outline: 2px solid var(--hrs-accent) !important;
            outline-offset: 2px !important;
        }}
    </style>
    """
