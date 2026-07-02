"""Lucide icon helpers for HTML injection in Streamlit."""

LUCIDE_CDN = "https://cdn.jsdelivr.net/npm/lucide-static@0.469.0/icons"


def lucide_icon(name: str, size: int = 20, color: str = "currentColor", css_class: str = "") -> str:
    """Render a Lucide icon as an inline img tag."""
    cls = f"sc-icon {css_class}".strip()
    return (
        f'<img src="{LUCIDE_CDN}/{name}.svg" '
        f'width="{size}" height="{size}" alt="" '
        f'class="{cls}" style="display:inline-block;vertical-align:middle;'
        f'opacity:0.9;filter:brightness(0) saturate(100%) '
        f'{"invert(27%) sepia(98%) saturate(2000%) hue-rotate(212deg) brightness(97%) contrast(93%)" if color == "#2563EB" else ""};" />'
    )


def lucide_icon_raw(name: str, size: int = 20, css_class: str = "") -> str:
    """Render icon without color filter (inherits from parent)."""
    cls = f"sc-icon {css_class}".strip()
    return (
        f'<img src="{LUCIDE_CDN}/{name}.svg" '
        f'width="{size}" height="{size}" alt="" '
        f'class="{cls}" style="display:inline-block;vertical-align:middle;" />'
    )
