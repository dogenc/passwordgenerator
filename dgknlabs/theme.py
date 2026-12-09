"""Design tokens and fonts for the DGKN@Labs glass UI."""

from __future__ import annotations

from dataclasses import dataclass

import tkinter.font as tkfont

# Surface stack: deep graphite, cool glass, a restrained mint signal colour
# and a single brass accent.  The palette stays quiet; the gloss comes from
# layered gradients and specular hairlines, not from saturation.
BG = "#05080A"
BG_RAISED = "#0A1013"
GLASS_TOP = "#142025"
GLASS_BOTTOM = "#0A1216"
CARD_TOP = "#17252B"
CARD_BOTTOM = "#0B151A"
INPUT_BG = "#070D11"
SURFACE_SOLID = "#0B1317"

# Lines
BORDER = "#23343A"
BORDER_STRONG = "#3C5861"
HAIRLINE = "#18272C"

# Text
TEXT = "#F3F7F4"
MUTED = "#AABAB5"
DIM = "#70837E"
INVERSE = "#03110D"

# Accents
ACCENT = "#7DE8D0"
ACCENT_SOFT = "#2C8175"
ACCENT_2 = "#C9A96E"
QUANTUM = "#A9D7FF"
OK = "#7DE3B2"
INFO = "#8EC9FF"
WARN = "#E9C47C"
DANGER = "#FF7C8C"
WHITE = "#FFFFFF"

TONES = {
    "accent": ACCENT,
    "ok": OK,
    "info": INFO,
    "warn": WARN,
    "danger": DANGER,
    "quantum": QUANTUM,
    "muted": MUTED,
}

# Geometry (pixels, DPI-unaware rendering for a stable layout)
HEADER_H = 112
STATUS_H = 34
PAGE_PAD = 28
PANEL_RADIUS = 22
CARD_RADIUS = 18
PANEL_PAD = 20

# Font stacks: first available family wins. Windows ships Segoe UI/Consolas,
# Linux falls back to Inter/DejaVu, macOS to SF.
_UI_STACK = (
    "SF Pro Text",
    "Segoe UI Variable Text",
    "Segoe UI",
    "Inter",
    "Helvetica Neue",
    "DejaVu Sans",
    "Liberation Sans",
    "Arial",
)
_DISPLAY_STACK = (
    "SF Pro Display",
    "Segoe UI Variable Display",
    "Segoe UI",
    "Inter",
    "Helvetica Neue",
    "DejaVu Sans",
    "Liberation Sans",
    "Arial",
)
_LABEL_STACK = (
    "Bahnschrift",
    "DIN Alternate",
    "SF Pro Text",
    "Segoe UI Variable Text",
    "Segoe UI",
    "Inter",
    "DejaVu Sans",
    "Liberation Sans",
    "Arial",
)
_MONO_STACK = (
    "Cascadia Mono",
    "Consolas",
    "JetBrains Mono",
    "SF Mono",
    "Menlo",
    "DejaVu Sans Mono",
    "Liberation Mono",
    "Courier New",
)


def _rgb(color: str) -> tuple[int, int, int]:
    value = color.lstrip("#")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def mix(color_a: str, color_b: str, ratio: float) -> str:
    """Blend two hex colours; ratio 0 -> a, 1 -> b."""

    ratio = max(0.0, min(1.0, ratio))
    a = _rgb(color_a)
    b = _rgb(color_b)
    return "#%02X%02X%02X" % tuple(
        round(a[index] + (b[index] - a[index]) * ratio) for index in range(3)
    )


def blend(color: str, alpha: float, base: str = BG) -> str:
    """Approximate alpha compositing against an opaque background."""

    return mix(base, color, alpha)


def tone(name: str) -> str:
    return TONES.get(name, MUTED)


@dataclass(frozen=True)
class Fonts:
    ui_family: str
    mono_family: str
    display_family: str
    label_family: str

    def ui(self, size: int = 13, weight: str = "normal") -> tuple[str, int, str]:
        return (self.ui_family, -abs(size), weight)

    def mono(self, size: int = 15, weight: str = "normal") -> tuple[str, int, str]:
        return (self.mono_family, -abs(size), weight)

    def display(self, size: int = 34, weight: str = "bold") -> tuple[str, int, str]:
        return (self.display_family, -abs(size), weight)

    def label(self, size: int = 9, weight: str = "bold") -> tuple[str, int, str]:
        return (self.label_family, -abs(size), weight)


def load_fonts(root: object) -> Fonts:
    families = set(tkfont.families(root))
    ui = next((name for name in _UI_STACK if name in families), "TkDefaultFont")
    mono = next((name for name in _MONO_STACK if name in families), "TkFixedFont")
    display = next(
        (name for name in _DISPLAY_STACK if name in families), ui
    )
    label = next(
        (name for name in _LABEL_STACK if name in families), ui
    )
    return Fonts(
        ui_family=ui,
        mono_family=mono,
        display_family=display,
        label_family=label,
    )
