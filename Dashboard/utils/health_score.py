"""
Inventory Health Score Engine for HRS Dashboard.
Converts raw stock / threshold / consumption into a continuous 0-100 score
mapped to 12 distinguishable severity levels.
"""

# ── 12-Level Health Classification ──────────────────────────────────────────
HEALTH_LEVELS = [
    {"level": 11, "label": "Excellent",        "min_score": 92, "color": "#0d9276"},
    {"level": 10, "label": "Very Good",        "min_score": 83, "color": "#1aab8a"},
    {"level":  9, "label": "Healthy",          "min_score": 75, "color": "#2dc29e"},
    {"level":  8, "label": "Stable",           "min_score": 67, "color": "#8fce00"},
    {"level":  7, "label": "Adequate",         "min_score": 58, "color": "#c5b800"},
    {"level":  6, "label": "Monitor",          "min_score": 50, "color": "#e6a817"},
    {"level":  5, "label": "Watch",            "min_score": 42, "color": "#e88a2e"},
    {"level":  4, "label": "Low",              "min_score": 33, "color": "#e05f2c"},
    {"level":  3, "label": "Very Low",         "min_score": 25, "color": "#c93c20"},
    {"level":  2, "label": "Critical",         "min_score": 17, "color": "#991b1b"},
    {"level":  1, "label": "Dangerously Low",  "min_score":  1, "color": "#6b0f0f"},
    {"level":  0, "label": "Out of Stock",     "min_score":  0, "color": "#1a1a1a"},
]


def compute_health_score(current_stock: int, threshold: int, daily_consumption: float) -> int:
    """
    Computes a continuous inventory health score from 0-100.

    Logic:
      - At or above 2× threshold → score approaches 100.
      - At threshold → score is ~50.
      - At zero → score is 0.
      - Days of supply remaining acts as a secondary factor.

    This uses a weighted blend of:
      (a) Stock-to-threshold ratio (70% weight)
      (b) Days of supply remaining (30% weight)
    """
    if current_stock <= 0:
        return 0
    if threshold <= 0:
        return 100

    # (a) Ratio-based component: 0 at 0 stock, 50 at threshold, 100 at 2× threshold
    ratio = current_stock / threshold
    ratio_score = min(100.0, ratio * 50.0)

    # (b) Days-of-supply component: how many days of inventory remain
    if daily_consumption > 0:
        days_remaining = current_stock / daily_consumption
        # 30+ days → 100, 14 days → 70, 7 days → 40, 0 days → 0
        dos_score = min(100.0, (days_remaining / 30.0) * 100.0)
    else:
        dos_score = 100.0  # No consumption means infinite supply

    # Blended score
    score = int(0.70 * ratio_score + 0.30 * dos_score)
    return max(0, min(100, score))


def get_health_level(score: int) -> dict:
    """
    Maps a 0-100 health score to one of 12 severity levels.
    Returns dict with keys: level, label, color, min_score.
    """
    for level_info in HEALTH_LEVELS:
        if score >= level_info["min_score"]:
            return level_info
    return HEALTH_LEVELS[-1]  # Out of Stock


def get_health_color(score: int) -> str:
    """Returns the hex color for a given health score."""
    return get_health_level(score)["color"]


def get_health_label(score: int) -> str:
    """Returns the human-readable label for a given health score."""
    return get_health_level(score)["label"]


def get_gradient_css() -> str:
    """Returns CSS for a full 12-level gradient bar background."""
    colors = [lvl["color"] for lvl in reversed(HEALTH_LEVELS)]
    stops = ", ".join(colors)
    return f"linear-gradient(to right, {stops})"
