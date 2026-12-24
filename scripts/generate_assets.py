#!/usr/bin/env python3
"""
Shiny Chrome Silver CRT GitHub Profile SVG Generator for @topsicu.

Uses only the Python standard library and renders all headings and icons as
crisp integer-aligned <rect> pixel grids (no external fonts, no <script>,
no <foreignObject>), so every SVG renders identically on GitHub.

Usage:
    python scripts/generate_assets.py
"""

from pathlib import Path
import xml.sax.saxutils as saxutils

# ==============================================================================
# CONFIG — Edit any values below and re-run `python scripts/generate_assets.py`
# ==============================================================================
CONFIG = {
    "username": "topsicu",
    "handle": "@topsicu",
    "role": "Computer Science Student",
    "status": "[ACTIVE] Compiling...",
    "discord": "t0opsi",
    "instagram": "@topsicu",
    "github": "@topsicu",
    "banner_kicker": "// BOOT_SEQ_0x86 :: TERMINAL READY",
    "banner_footer_left": "[ SYS: ONLINE ]",
    "banner_footer_mid": "[ PY / ASM / JAVA / TS / HTML / CSS ]",
    "banner_footer_right": "[ CRT: CHROME ]",
    "stats": [
        {"label": "LOW-LEVEL", "filled": 8, "total": 10, "tag": "80%"},
        {"label": "WEB / APP", "filled": 8, "total": 10, "tag": "80%"},
        {"label": "ALGORITHMS", "filled": 7, "total": 10, "tag": "70%"},
        {"label": "CAFFEINE", "filled": 10, "total": 10, "tag": "MAX"},
    ],
    "skills": [
        {
            "name": "PYTHON",
            "sprite": "python",
            "sub": "SCRIPTING / CS",
            "level": 7,
            "max_level": 8,
            "tag": "MAIN",
        },
        {
            "name": "ASSEMBLY",
            "sprite": "assembly",
            "sub": "LOW-LEVEL / X86",
            "level": 6,
            "max_level": 8,
            "tag": "CORE",
        },
        {
            "name": "JAVA",
            "sprite": "java",
            "sub": "OOP / JVM",
            "level": 6,
            "max_level": 8,
            "tag": "CORE",
        },
        {
            "name": "TYPESCRIPT",
            "sprite": "typescript",
            "sub": "TYPED WEB / APP",
            "level": 6,
            "max_level": 8,
            "tag": "TOOL",
        },
        {
            "name": "HTML",
            "sprite": "html",
            "sub": "MARKUP / DOM",
            "level": 7,
            "max_level": 8,
            "tag": "WEB",
        },
        {
            "name": "CSS",
            "sprite": "css",
            "sub": "STYLING / UI",
            "level": 7,
            "max_level": 8,
            "tag": "WEB",
        },
    ],
    # Customize project descriptions/tags here and re-run the generator.
    "projects": [
        {
            "filename": "cartridge-cx86.svg",
            "rom_label": "ROM-01 // SYSTEMS",
            "title": "CX86",
            "sprite": "cx86",
            "desc_line1": "Low-level x86 systems &",
            "desc_line2": "architecture project.",
            "tags": ["ASM", "SYSTEMS"],
            "prompt": "> INSERT CART // OPEN REPOSITORY",
        },
        {
            "filename": "cartridge-photoval.svg",
            "rom_label": "ROM-02 // FEATURED",
            "title": "PHOTOVAL",
            "sprite": "photoval",
            "desc_line1": "Visual media & image",
            "desc_line2": "project by @topsicu.",
            "tags": ["APP", "FEATURED"],
            "prompt": "> INSERT CART // OPEN REPOSITORY",
        },
    ],
    "socials": [
        {
            "filename": "social-discord.svg",
            "sprite": "discord",
            "label": "DISCORD // t0opsi",
        },
        {
            "filename": "social-instagram.svg",
            "sprite": "instagram",
            "label": "INSTA // @topsicu",
        },
        {
            "filename": "social-github.svg",
            "sprite": "github",
            "label": "GITHUB // @topsicu",
        },
    ],
    "palette": {
        "BG_VOID": "#080A0F",
        "BG_SCREEN": "#0E1117",
        "BG_PANEL": "#161B24",
        "BORDER_DARK": "#2D3646",
        "BORDER_MID": "#68778E",
        "STEEL_SHADOW": "#485468",
        "SILVER_BASE": "#A8B5C8",
        "SILVER_BRIGHT": "#D4DFEE",
        "CHROME_GLOW": "#ECF2FA",
        "SPECULAR_WHITE": "#FFFFFF",
        "TEXT_DIM": "#7F8EA3",
        "LED_ON": "#F2F8FF",
    },
}

P = CONFIG["palette"]
MONO_FONT = "'Courier New', 'Lucida Console', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
OUT_DIR = Path(__file__).resolve().parent.parent / "assets"

# ==============================================================================
# 5x7 BITMAP PIXEL FONT (A-Z, 0-9, punctuation)
# ==============================================================================
FONT_5X7 = {
    "A": [
        "01110",
        "10001",
        "10001",
        "11111",
        "10001",
        "10001",
        "10001",
    ],
    "B": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10001",
        "10001",
        "11110",
    ],
    "C": [
        "01111",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "01111",
    ],
    "D": [
        "11110",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "11110",
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "11111",
    ],
    "F": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "10000",
    ],
    "G": [
        "01111",
        "10000",
        "10000",
        "10111",
        "10001",
        "10001",
        "01111",
    ],
    "H": [
        "10001",
        "10001",
        "10001",
        "11111",
        "10001",
        "10001",
        "10001",
    ],
    "I": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "11111",
    ],
    "J": [
        "00111",
        "00010",
        "00010",
        "00010",
        "10010",
        "10010",
        "01100",
    ],
    "K": [
        "10001",
        "10010",
        "10100",
        "11000",
        "10100",
        "10010",
        "10001",
    ],
    "L": [
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "11111",
    ],
    "M": [
        "10001",
        "11011",
        "10101",
        "10101",
        "10001",
        "10001",
        "10001",
    ],
    "N": [
        "10001",
        "11001",
        "10101",
        "10011",
        "10001",
        "10001",
        "10001",
    ],
    "O": [
        "01110",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01110",
    ],
    "P": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10000",
        "10000",
        "10000",
    ],
    "Q": [
        "01110",
        "10001",
        "10001",
        "10001",
        "10101",
        "10010",
        "01101",
    ],
    "R": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10100",
        "10010",
        "10001",
    ],
    "S": [
        "01111",
        "10000",
        "10000",
        "01110",
        "00001",
        "00001",
        "11110",
    ],
    "T": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
    ],
    "U": [
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01110",
    ],
    "V": [
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01010",
        "00100",
    ],
    "W": [
        "10001",
        "10001",
        "10001",
        "10101",
        "10101",
        "11011",
        "10001",
    ],
    "X": [
        "10001",
        "10001",
        "01010",
        "00100",
        "01010",
        "10001",
        "10001",
    ],
    "Y": [
        "10001",
        "10001",
        "01010",
        "00100",
        "00100",
        "00100",
        "00100",
    ],
    "Z": [
        "11111",
        "00001",
        "00010",
        "00100",
        "01000",
        "10000",
        "11111",
    ],
    "0": [
        "01110",
        "10011",
        "10101",
        "10101",
        "11001",
        "10001",
        "01110",
    ],
    "1": [
        "00100",
        "01100",
        "00100",
        "00100",
        "00100",
        "00100",
        "01110",
    ],
    "2": [
        "01110",
        "10001",
        "00001",
        "00110",
        "01000",
        "10000",
        "11111",
    ],
    "3": [
        "11110",
        "00001",
        "00001",
        "01110",
        "00001",
        "00001",
        "11110",
    ],
    "4": [
        "00010",
        "00110",
        "01010",
        "10010",
        "11111",
        "00010",
        "00010",
    ],
    "5": [
        "11111",
        "10000",
        "11110",
        "00001",
        "00001",
        "10001",
        "01110",
    ],
    "6": [
        "01110",
        "10000",
        "11110",
        "10001",
        "10001",
        "10001",
        "01110",
    ],
    "7": [
        "11111",
        "00001",
        "00010",
        "00100",
        "01000",
        "01000",
        "01000",
    ],
    "8": [
        "01110",
        "10001",
        "10001",
        "01110",
        "10001",
        "10001",
        "01110",
    ],
    "9": [
        "01110",
        "10001",
        "10001",
        "01111",
        "00001",
        "00001",
        "01110",
    ],
    " ": [
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
    ],
    "@": [
        "01110",
        "10001",
        "10111",
        "10101",
        "10110",
        "10000",
        "01111",
    ],
    "_": [
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "11111",
    ],
    "-": [
        "00000",
        "00000",
        "00000",
        "11111",
        "00000",
        "00000",
        "00000",
    ],
    ".": [
        "00000",
        "00000",
        "00000",
        "00000",
        "00000",
        "01100",
        "01100",
    ],
    ":": [
        "00000",
        "01100",
        "01100",
        "00000",
        "01100",
        "01100",
        "00000",
    ],
    "/": [
        "00001",
        "00010",
        "00010",
        "00100",
        "01000",
        "01000",
        "10000",
    ],
    "+": [
        "00000",
        "00100",
        "00100",
        "11111",
        "00100",
        "00100",
        "00000",
    ],
    ">": [
        "10000",
        "01000",
        "00100",
        "00010",
        "00100",
        "01000",
        "10000",
    ],
    "<": [
        "00001",
        "00010",
        "00100",
        "01000",
        "00100",
        "00010",
        "00001",
    ],
    "[": [
        "01110",
        "01000",
        "01000",
        "01000",
        "01000",
        "01000",
        "01110",
    ],
    "]": [
        "01110",
        "00010",
        "00010",
        "00010",
        "00010",
        "00010",
        "01110",
    ],
    "#": [
        "01010",
        "01010",
        "11111",
        "01010",
        "11111",
        "01010",
        "01010",
    ],
    "!": [
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00000",
        "00100",
    ],
    "&": [
        "01100",
        "10010",
        "10100",
        "01000",
        "10101",
        "10010",
        "01101",
    ],
    "(": [
        "00010",
        "00100",
        "01000",
        "01000",
        "01000",
        "00100",
        "00010",
    ],
    ")": [
        "01000",
        "00100",
        "00010",
        "00010",
        "00010",
        "00100",
        "01000",
    ],
}

# ==============================================================================
# PIXEL ART SPRITES (color key: . = transparent)
# ==============================================================================
SPRITE_PALETTE = {
    "v": P["BG_VOID"],
    "s": P["BG_SCREEN"],
    "p": P["BG_PANEL"],
    "d": P["BORDER_DARK"],
    "m": P["BORDER_MID"],
    "b": P["SILVER_BASE"],
    "o": P["SILVER_BRIGHT"],
    "a": P["CHROME_GLOW"],
    "h": P["SPECULAR_WHITE"],
    "t": P["TEXT_DIM"],
    "r": P["LED_ON"],
}

# 14x12 retro CRT terminal mascot
SPRITE_CRT_MASCOT = [
    ".bbbbbbbbbbbb.",
    "bmmmmmmmmmmmmb",
    "bmvvvvvvvvvvmb",
    "bmvssssssssvmb",
    "bmvssssssssvmb",
    "bmvssssssssvmb",
    "bmvssssssssvmb",
    "bmvvvvvvvvvvmb",
    "bmmmmmmmmmrrmb",
    ".bbbbbbbbbbbb.",
    "...ddmmmmdd...",
    ".bbbbbbbbbbbb.",
]

# 16x16 retro terminal-visor coder avatar
SPRITE_CODER_AVATAR = [
    "....bbbbbbbb....",
    "...baaaaaaaab...",
    "..bbooooooobbb..",
    "..bbohhhhhobbb..",
    ".bboobbbbbboobb.",
    ".bbossssssssobb.",
    ".bbosaaasaaosbb.",
    ".bbosahhsahosbb.",
    ".bbossssssssobb.",
    ".bbooddddddoobb.",
    "..bbodaaaadobb..",
    "..bbbbddddbbbb..",
    ".bmmbboooobbmmb.",
    "bmddmbbbbbbmddmb",
    "bmddmbaaaabmddmb",
    "bmmmmbbbbbbmmmmb",
]

# 8x8 Skill Icons
SPRITE_PYTHON = [
    "..aaaa..",
    ".ahhhha.",
    ".ahvhha.",
    ".aaaa...",
    "...bbbb.",
    "..boob..",
    ".boovob.",
    "..bbbb..",
]

SPRITE_ASSEMBLY = [
    ".a.a.a..",
    "bbbbbbbb",
    "a.hhhh.a",
    "b.hooh.b",
    "a.hooh.a",
    "b.hhhh.b",
    "bbbbbbbb",
    ".a.a.a..",
]

SPRITE_JAVA = [
    "..a..a..",
    ".a..a...",
    "hhhhhh..",
    "booooobb",
    "booooobb",
    "booooob.",
    ".bbbbbb.",
    "aaaaaaaa",
]

SPRITE_TYPESCRIPT = [
    "bbbbbbbb",
    "bssssssb",
    "bhhhaaab",
    "bshsassb",
    "bshsaaab",
    "bshsssab",
    "bshsaaab",
    "bbbbbbbb",
]

SPRITE_HTML = [
    "........",
    "..a..h..",
    ".a..h.a.",
    "a..h...a",
    ".a.h..a.",
    "..ah.a..",
    "...h....",
    "........",
]

SPRITE_CSS = [
    "bbbbbbbb",
    "bhhhhhhb",
    "bssssssb",
    "baabaaab",
    "baabaaab",
    "bssssssb",
    "boooooob",
    "bbbbbbbb",
]

# 12x12 Cartridge Icons
SPRITE_CX86 = [
    "..a..aa..a..",
    "..b..bb..b..",
    ".bbbbbbbbbb.",
    "abssssssssba",
    "absaaaaaasba",
    "absahhhhasba",
    "absahvvhasba",
    "absahhhhasba",
    "absaaaaaasba",
    "abssssssssba",
    ".bbbbbbbbbb.",
    "..b..bb..b..",
]

SPRITE_PHOTOVAL = [
    "....bbbb....",
    "...baaaab...",
    ".bbbbbbbbbb.",
    "boooooooooob",
    "boosaaaaosob",
    "booaahhhhaob",
    "booahvvhhaob",
    "booaahhhhaob",
    "boosaaaaosob",
    "boooooooobob",
    "boooooooooob",
    ".bbbbbbbbbb.",
]

# 8x8 Social Icons
SPRITE_DISCORD = [
    ".bb..bb.",
    "baaaaaab",
    "bahaaahb",
    "baaaaaab",
    "bavvvvab",
    "bahhhhab",
    ".bb..bb.",
    "........",
]

SPRITE_INSTAGRAM = [
    ".bbbbbb.",
    "baaaaahb",
    "basaaasb",
    "basahhab",
    "basaaasb",
    "baaaaaab",
    ".bbbbbb.",
    "........",
]

SPRITE_GITHUB = [
    ".b....b.",
    ".baaaab.",
    "bahaaahb",
    "baaaaaab",
    ".baaaab.",
    "..baab..",
    ".ba..ab.",
    "........",
]

SPRITES = {
    "crt_mascot": SPRITE_CRT_MASCOT,
    "coder_avatar": SPRITE_CODER_AVATAR,
    "python": SPRITE_PYTHON,
    "assembly": SPRITE_ASSEMBLY,
    "java": SPRITE_JAVA,
    "typescript": SPRITE_TYPESCRIPT,
    "html": SPRITE_HTML,
    "css": SPRITE_CSS,
    "cx86": SPRITE_CX86,
    "photoval": SPRITE_PHOTOVAL,
    "discord": SPRITE_DISCORD,
    "instagram": SPRITE_INSTAGRAM,
    "github": SPRITE_GITHUB,
}


# ==============================================================================
# SVG PRIMITIVE HELPERS
# ==============================================================================
def esc(text: str) -> str:
    return saxutils.escape(text, {'"': "&quot;"})


def svg_open(w: int, h: int, css: str = "", defs: str = "") -> str:
    style_block = f"<style>\n{css}\n</style>" if css else ""
    defs_block = f"<defs>\n{defs}\n</defs>" if defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n'
        f"{defs_block}\n{style_block}\n"
    )


def scanline_pattern_def(pid: str = "scanlines", opacity: float = 0.22) -> str:
    return (
        f'  <pattern id="{pid}" width="4" height="4" patternUnits="userSpaceOnUse">\n'
        f'    <rect x="0" y="0" width="4" height="2" fill="{P["BG_VOID"]}" opacity="{opacity}"/>\n'
        f"  </pattern>"
    )


def sheen_gradient_def(gid: str = "sheen", peak_opacity: float = 0.22) -> str:
    return (
        f'  <linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="30%">\n'
        f'    <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>\n'
        f'    <stop offset="40%" stop-color="#E6EEF9" stop-opacity="{peak_opacity * 0.45:.2f}"/>\n'
        f'    <stop offset="50%" stop-color="#FFFFFF" stop-opacity="{peak_opacity:.2f}"/>\n'
        f'    <stop offset="60%" stop-color="#E6EEF9" stop-opacity="{peak_opacity * 0.45:.2f}"/>\n'
        f'    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>\n'
        f"  </linearGradient>"
    )


def draw_sparkle(cx: int, cy: int, s: int = 2, cls: str = "sparkle1") -> str:
    """Draw a crisp 4-point 8-bit pixel sparkle centered at (cx, cy)."""
    return (
        f'<g class="{cls}">'
        f'<rect x="{cx}" y="{cy - s * 2}" width="{s}" height="{s * 5}" fill="{P["SILVER_BRIGHT"]}"/>'
        f'<rect x="{cx - s * 2}" y="{cy}" width="{s * 5}" height="{s}" fill="{P["SILVER_BRIGHT"]}"/>'
        f'<rect x="{cx}" y="{cy - s}" width="{s}" height="{s * 3}" fill="{P["SPECULAR_WHITE"]}"/>'
        f'<rect x="{cx - s}" y="{cy}" width="{s * 3}" height="{s}" fill="{P["SPECULAR_WHITE"]}"/>'
        f"</g>"
    )


def draw_pixel_text(
    text: str,
    x: int,
    y: int,
    scale: int,
    color: str,
    shadow_color: str | None = None,
    shadow_offset: tuple[int, int] | None = None,
    top_highlight: str | None = None,
    chrome: bool = False,
) -> str:
    """Render uppercase text using the built-in 5x7 bitmap pixel font."""
    text = text.upper()
    for ch in text:
        if ch not in FONT_5X7:
            raise ValueError(f"Character {ch!r} is missing from FONT_5X7!")

    parts = []
    dx, dy = shadow_offset if shadow_offset else (max(2, scale // 3), max(2, scale // 3))

    def emit_layer(fill: str, ox: int, oy: int, rows_filter=None):
        rects = []
        cx = x + ox
        for ch in text:
            glyph = FONT_5X7[ch]
            for r_idx, row in enumerate(glyph):
                if rows_filter is not None and r_idx not in rows_filter:
                    continue
                for c_idx, bit in enumerate(row):
                    if bit == "1":
                        rx = cx + c_idx * scale
                        ry = y + oy + r_idx * scale
                        rects.append(f'<rect x="{rx}" y="{ry}" width="{scale}" height="{scale}"/>')
            cx += 6 * scale
        if rects:
            parts.append(f'<g fill="{fill}">' + "".join(rects) + "</g>")

    if shadow_color:
        emit_layer(shadow_color, dx, dy)
    if chrome:
        # Classic shiny chrome horizon reflection bands across the 7 pixel rows
        emit_layer("#FFFFFF", 0, 0, rows_filter={0, 1})
        emit_layer("#E2EAF5", 0, 0, rows_filter={2})
        emit_layer("#9AA8BC", 0, 0, rows_filter={3})
        emit_layer("#6D7C92", 0, 0, rows_filter={4})
        emit_layer("#DCE6F3", 0, 0, rows_filter={5, 6})
    else:
        emit_layer(color, 0, 0)
        if top_highlight:
            emit_layer(top_highlight, 0, 0, rows_filter={0, 1})
    return "\n".join(parts)


def pixel_text_width(text: str, scale: int) -> int:
    if not text:
        return 0
    return (len(text) * 6 - 1) * scale


def draw_sprite(grid: list[str], x: int, y: int, scale: int, palette: dict[str, str] = SPRITE_PALETTE) -> str:
    """Render an ASCII pixel grid as grouped <rect> elements."""
    by_color: dict[str, list[str]] = {}
    for r_idx, row in enumerate(grid):
        for c_idx, key in enumerate(row):
            if key == ".":
                continue
            if key not in palette:
                raise ValueError(f"Unknown sprite color key: {key!r}")
            color = palette[key]
            by_color.setdefault(color, []).append(
                f'<rect x="{x + c_idx * scale}" y="{y + r_idx * scale}" width="{scale}" height="{scale}"/>'
            )
    return "\n".join(f'<g fill="{c}">' + "".join(rects) + "</g>" for c, rects in by_color.items())


def draw_stepped_box(x: int, y: int, w: int, h: int, fill: str, border: str, notch: int = 4) -> str:
    """Draw a crisp 8-bit stepped-corner rectangle."""
    n = notch
    outer = (
        f"M{x+n},{y} H{x+w-n} V{y+n} H{x+w} V{y+h-n} H{x+w-n} V{y+h} "
        f"H{x+n} V{y+h-n} H{x} V{y+n} H{x+n} Z"
    )
    return f'<path d="{outer}" fill="{fill}" stroke="{border}" stroke-width="2"/>'


def draw_crt_frame(
    w: int,
    h: int,
    title: str | None = None,
    right_tag: str | None = None,
    show_led: bool = True,
    scanlines: bool = True,
) -> str:
    """Draw the outer CRT bezel, notched corners, header bar, LED, and scanlines."""
    parts = [
        # Outer void fill with stepped pixel corners
        f'<path d="M8,0 H{w-8} V4 H{w-4} V8 H{w} V{h-8} H{w-4} V{h-4} H{w-8} V{h} '
        f'H8 V{h-4} H4 V{h-8} H0 V8 H4 V4 H8 Z" fill="{P["BG_VOID"]}"/>',
        # Metallic silver outer frame
        f'<path d="M10,2 H{w-10} V6 H{w-6} V10 H{w-2} V{h-10} H{w-6} V{h-6} H{w-10} V{h-2} '
        f'H10 V{h-6} H6 V{h-10} H2 V10 H6 V6 H10 Z" fill="{P["SILVER_BASE"]}"/>',
        # Top mirror-white specular bevel highlight
        f'<rect x="10" y="2" width="{w-20}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.72"/>',
        # Inner dark steel border bevel
        f'<rect x="6" y="6" width="{w-12}" height="{h-12}" fill="{P["BORDER_DARK"]}"/>',
        # Screen interior
        f'<rect x="10" y="10" width="{w-20}" height="{h-20}" fill="{P["BG_SCREEN"]}"/>',
        # Crisp top hairline highlight inside screen
        f'<rect x="10" y="10" width="{w-20}" height="1" fill="{P["SPECULAR_WHITE"]}" opacity="0.30"/>',
    ]

    if title is not None:
        parts.extend([
            f'<rect x="10" y="10" width="{w-20}" height="24" fill="{P["BG_PANEL"]}"/>',
            f'<rect x="10" y="10" width="{w-20}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.22"/>',
            f'<rect x="10" y="34" width="{w-20}" height="2" fill="{P["SILVER_BASE"]}"/>',
        ])
        tx = 22
        if show_led:
            parts.append(
                f'<rect class="led" x="22" y="18" width="8" height="8" fill="{P["LED_ON"]}"/>'
            )
            tx = 38
        parts.append(
            f'<text x="{tx}" y="26" font-family="{MONO_FONT}" font-size="11.5" '
            f'font-weight="bold" fill="{P["CHROME_GLOW"]}" letter-spacing="1">{esc(title)}</text>'
        )
        if right_tag:
            parts.append(
                f'<text x="{w-24}" y="26" text-anchor="end" font-family="{MONO_FONT}" '
                f'font-size="11" fill="{P["TEXT_DIM"]}" letter-spacing="1">{esc(right_tag)}</text>'
            )

    if scanlines:
        top = 36 if title is not None else 10
        parts.append(
            f'<rect x="10" y="{top}" width="{w-20}" height="{h-top-10}" fill="url(#scanlines)"/>'
        )

    # Corner shiny pixel screw/rivet accents inside screen
    for cx, cy in [(14, 40 if title else 14), (w - 18, 40 if title else 14), (14, h - 18), (w - 18, h - 18)]:
        parts.append(f'<rect x="{cx}" y="{cy}" width="4" height="4" fill="{P["BORDER_MID"]}"/>')
        parts.append(f'<rect x="{cx}" y="{cy}" width="2" height="2" fill="{P["SILVER_BRIGHT"]}" opacity="0.7"/>')

    return "\n".join(parts)


def draw_segmented_bar(x: int, y: int, filled: int, total: int, seg_w: int, seg_h: int, gap: int, pulse_last: bool = False) -> str:
    rects = []
    for i in range(total):
        bx = x + i * (seg_w + gap)
        if i < filled:
            color = P["SPECULAR_WHITE"] if i == filled - 1 else (P["CHROME_GLOW"] if i >= total * 0.6 else P["SILVER_BRIGHT"])
            cls = ' class="blink-soft"' if (pulse_last and i == filled - 1) else ""
            rects.append(f'<rect{cls} x="{bx}" y="{y}" width="{seg_w}" height="{seg_h}" fill="{color}"/>')
            # Tiny top specular glint on each lit segment
            rects.append(f'<rect x="{bx}" y="{y}" width="{seg_w}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.65"/>')
        else:
            rects.append(f'<rect x="{bx}" y="{y}" width="{seg_w}" height="{seg_h}" fill="{P["BORDER_DARK"]}"/>')
    return "".join(rects)


# ==============================================================================
# ASSET BUILDERS
# ==============================================================================
def build_banner() -> str:
    w, h = 840, 240
    css = f"""
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes ledPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes sparkle1 {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} }}
      @keyframes sparkle2 {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 1; }} }}
      @keyframes scanSweep {{
        0%   {{ transform: translateY(36px); opacity: 0; }}
        8%   {{ opacity: 0.12; }}
        92%  {{ opacity: 0.12; }}
        100% {{ transform: translateY(196px); opacity: 0; }}
      }}
      @keyframes sheenSweep {{
        0%   {{ transform: translateX(-260px); }}
        45%  {{ transform: translateX(920px); }}
        100% {{ transform: translateX(920px); }}
      }}
      .cursor {{ animation: blink 1s steps(1) infinite; }}
      .led {{ animation: ledPulse 1.8s ease-in-out infinite; }}
      .sparkle1 {{ animation: sparkle1 2.2s ease-in-out infinite; }}
      .sparkle2 {{ animation: sparkle2 2.8s ease-in-out infinite; }}
      .sweep {{ animation: scanSweep 5.5s linear infinite; }}
      .sheen {{ animation: sheenSweep 6s ease-in-out infinite; }}
    """
    defs = (
        scanline_pattern_def(opacity=0.22)
        + "\n"
        + sheen_gradient_def("sheen", peak_opacity=0.20)
        + '\n  <clipPath id="bannerClip"><rect x="10" y="36" width="820" height="194"/></clipPath>'
    )
    out = [
        svg_open(w, h, css=css, defs=defs),
        draw_crt_frame(w, h, title="CRT-86 // CHROME_SILVER_OS", right_tag="PWR [OK]"),
        # Recessed bay for CRT mascot
        draw_stepped_box(30, 50, 168, 144, P["BG_PANEL"], P["BORDER_MID"], notch=4),
        f'<rect x="34" y="51" width="160" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.45"/>',
        f'<rect x="34" y="54" width="160" height="136" fill="{P["BG_SCREEN"]}"/>',
        draw_sprite(SPRITES["crt_mascot"], 51, 60, 9),
        # Mini prompt inside mascot CRT screen (interior x=78..150, y=87..123)
        f'<text x="88" y="109" font-family="{MONO_FONT}" font-size="13" font-weight="bold" fill="{P["CHROME_GLOW"]}">&gt;_</text>',
        f'<rect class="cursor" x="108" y="98" width="7" height="12" fill="{P["SPECULAR_WHITE"]}"/>',
        # Tiny LED pixel dot on mascot
        f'<rect class="led" x="141" y="132" width="18" height="9" fill="{P["LED_ON"]}"/>',
        # Mascot label bar
        f'<text x="114" y="185" text-anchor="middle" font-family="{MONO_FONT}" font-size="10" fill="{P["TEXT_DIM"]}">UNIT // TOP-86</text>',
        # Right content area
        f'<text x="224" y="68" font-family="{MONO_FONT}" font-size="12" fill="{P["TEXT_DIM"]}" letter-spacing="1">{esc(CONFIG["banner_kicker"])}</text>',
        # Big chrome-banded pixel font title TOPSICU (scale=12 => 41*12 = 492px wide, 84px tall)
        draw_pixel_text(
            CONFIG["username"],
            224,
            80,
            scale=12,
            color=P["CHROME_GLOW"],
            shadow_color=P["STEEL_SHADOW"],
            shadow_offset=(5, 5),
            chrome=True,
        ),
        # Twinkling 8-bit sparkles framing the chrome title
        draw_sparkle(748, 72, s=3, cls="sparkle1"),
        draw_sparkle(786, 106, s=2, cls="sparkle2"),
        draw_sparkle(736, 152, s=2, cls="sparkle2"),
        # Subtitle + blinking block cursor
        f'<text x="226" y="186" font-family="{MONO_FONT}" font-size="16" font-weight="bold" fill="{P["SPECULAR_WHITE"]}" letter-spacing="1">&gt; {esc(CONFIG["role"].upper())}</text>',
        f'<rect class="cursor" x="510" y="172" width="10" height="16" fill="{P["CHROME_GLOW"]}"/>',
        # Bottom status strip
        f'<rect x="10" y="202" width="{w-20}" height="2" fill="{P["BORDER_MID"]}"/>',
        f'<rect x="10" y="204" width="{w-20}" height="26" fill="{P["BG_PANEL"]}"/>',
        f'<text x="24" y="221" font-family="{MONO_FONT}" font-size="11" font-weight="bold" fill="{P["CHROME_GLOW"]}">{esc(CONFIG["banner_footer_left"])}</text>',
        f'<text x="{w//2}" y="221" text-anchor="middle" font-family="{MONO_FONT}" font-size="11" fill="{P["TEXT_DIM"]}">{esc(CONFIG["banner_footer_mid"])}</text>',
        f'<text x="{w-24}" y="221" text-anchor="end" font-family="{MONO_FONT}" font-size="11" font-weight="bold" fill="{P["SPECULAR_WHITE"]}">{esc(CONFIG["banner_footer_right"])}</text>',
        # Slow horizontal scanline sweep + diagonal metallic sheen glint clipped to screen
        '<g clip-path="url(#bannerClip)">',
        f'  <rect class="sweep" x="10" y="0" width="{w-20}" height="20" fill="{P["CHROME_GLOW"]}"/>',
        '  <polygon class="sheen" points="0,36 160,36 60,230 -100,230" fill="url(#sheen)"/>',
        "</g>",
        "</svg>",
    ]
    return "\n".join(out)


def build_divider() -> str:
    w, h = 840, 24
    css = """
      @keyframes sparkle1 { 0%, 100% { opacity: 1; } 50% { opacity: 0.25; } }
      @keyframes sparkle2 { 0%, 100% { opacity: 0.3; } 50% { opacity: 1; } }
      .sparkle1 { animation: sparkle1 2.2s ease-in-out infinite; }
      .sparkle2 { animation: sparkle2 2.8s ease-in-out infinite; }
    """
    parts = [
        svg_open(w, h, css=css),
        # Subtle edge brackets
        f'<rect x="10" y="8" width="4" height="8" fill="{P["BORDER_MID"]}"/>',
        f'<rect x="{w-14}" y="8" width="4" height="8" fill="{P["BORDER_MID"]}"/>',
        # Main metallic silver rails with thin mirror highlight
        f'<rect x="18" y="11" width="368" height="2" fill="{P["SILVER_BASE"]}"/>',
        f'<rect x="18" y="11" width="368" height="1" fill="{P["SPECULAR_WHITE"]}" opacity="0.65"/>',
        f'<rect x="454" y="11" width="368" height="2" fill="{P["SILVER_BASE"]}"/>',
        f'<rect x="454" y="11" width="368" height="1" fill="{P["SPECULAR_WHITE"]}" opacity="0.65"/>',
        # Dashed chrome ticks near center
        f'<rect x="330" y="9" width="8" height="6" fill="{P["BORDER_MID"]}"/>',
        f'<rect x="348" y="10" width="12" height="4" fill="{P["SILVER_BRIGHT"]}"/>',
        f'<rect x="480" y="10" width="12" height="4" fill="{P["SILVER_BRIGHT"]}"/>',
        f'<rect x="502" y="9" width="8" height="6" fill="{P["BORDER_MID"]}"/>',
        # Flanking 8-bit sparkles
        draw_sparkle(386, 12, s=2, cls="sparkle1"),
        draw_sparkle(452, 12, s=2, cls="sparkle2"),
        # Stepped pixel chrome diamond emblem centered at x=420, y=12
        f'<rect x="418" y="2" width="4" height="4" fill="{P["SPECULAR_WHITE"]}"/>',
        f'<rect x="414" y="6" width="12" height="4" fill="{P["CHROME_GLOW"]}"/>',
        f'<rect x="410" y="10" width="20" height="4" fill="{P["SILVER_BRIGHT"]}"/>',
        f'<rect x="416" y="10" width="8" height="4" fill="{P["SPECULAR_WHITE"]}"/>',
        f'<rect x="414" y="14" width="12" height="4" fill="{P["CHROME_GLOW"]}"/>',
        f'<rect x="418" y="18" width="4" height="4" fill="{P["SPECULAR_WHITE"]}"/>',
        "</svg>",
    ]
    return "\n".join(parts)


def build_player_card() -> str:
    w, h = 840, 240
    css = """
      @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      @keyframes blinkSoft { 0%, 100% { opacity: 1; } 50% { opacity: 0.45; } }
      @keyframes ledPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }
      .cursor { animation: blink 1s steps(1) infinite; }
      .blink-soft { animation: blinkSoft 1.4s steps(2) infinite; }
      .led { animation: ledPulse 1.8s ease-in-out infinite; }
    """
    handle_badge = CONFIG["handle"].upper()
    badge_w = pixel_text_width(handle_badge, 2)
    badge_x = 26 + (178 - badge_w) // 2

    lines = [
        ("HANDLE", CONFIG["handle"], P["SPECULAR_WHITE"]),
        ("CLASS ", CONFIG["role"], P["CHROME_GLOW"]),
        ("QUESTS", "CX86 // Photoval", P["CHROME_GLOW"]),
        ("COMMS ", f'Discord: {CONFIG["discord"]}  |  IG: {CONFIG["instagram"]}', P["CHROME_GLOW"]),
        ("STATUS", CONFIG["status"], P["SILVER_BRIGHT"]),
    ]
    field_elems = []
    for i, (k, v, col) in enumerate(lines):
        ly = 72 + i * 20
        field_elems.append(
            f'<text x="242" y="{ly}" font-family="{MONO_FONT}" font-size="13" fill="{P["TEXT_DIM"]}" font-weight="bold">{esc(k)} :</text>'
            f'<text x="314" y="{ly}" font-family="{MONO_FONT}" font-size="13" fill="{col}">{esc(v)}</text>'
        )
    # Blinking cursor after STATUS line
    status_cursor_x = 314 + int(len(CONFIG["status"]) * 7.85) + 6
    field_elems.append(
        f'<rect class="cursor" x="{status_cursor_x}" y="140" width="8" height="13" fill="{P["SPECULAR_WHITE"]}"/>'
    )

    stat_elems = []
    for idx, stat in enumerate(CONFIG["stats"]):
        col_i = idx % 2
        row_i = idx // 2
        sx = 242 if col_i == 0 else 528
        sy = 182 + row_i * 26
        stat_elems.append(
            f'<text x="{sx}" y="{sy + 10}" font-family="{MONO_FONT}" font-size="11.5" font-weight="bold" fill="{P["CHROME_GLOW"]}">{esc(stat["label"])}</text>'
        )
        stat_elems.append(
            draw_segmented_bar(
                sx + 88,
                sy,
                stat["filled"],
                stat["total"],
                seg_w=10,
                seg_h=11,
                gap=3,
                pulse_last=(stat["filled"] == stat["total"]),
            )
        )
        stat_elems.append(
            f'<text x="{sx + 224}" y="{sy + 10}" font-family="{MONO_FONT}" font-size="11" fill="{P["TEXT_DIM"]}">{esc(stat["tag"])}</text>'
        )

    out = [
        svg_open(w, h, css=css, defs=scanline_pattern_def(opacity=0.2)),
        draw_crt_frame(w, h, title="// PLAYER_CARD.SYS", right_tag="LVL 01 // CS"),
        # Portrait recessed frame
        draw_stepped_box(26, 48, 178, 174, P["BG_PANEL"], P["BORDER_MID"], notch=4),
        f'<rect x="30" y="49" width="170" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.45"/>',
        f'<rect x="36" y="56" width="158" height="132" fill="{P["BG_SCREEN"]}"/>',
        f'<rect x="36" y="56" width="158" height="132" fill="none" stroke="{P["BORDER_DARK"]}" stroke-width="2"/>',
        draw_sprite(SPRITES["coder_avatar"], 51, 58, 8),
        draw_pixel_text(handle_badge, badge_x, 198, scale=2, color=P["CHROME_GLOW"]),
        # Right data panel
        draw_stepped_box(224, 48, 590, 174, P["BG_PANEL"], P["BORDER_MID"], notch=4),
        f'<rect x="228" y="49" width="582" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.45"/>',
        "\n".join(field_elems),
        # Separator between fields and stats
        f'<rect x="240" y="166" width="558" height="2" fill="{P["BORDER_DARK"]}"/>',
        "\n".join(stat_elems),
        "</svg>",
    ]
    return "\n".join(out)


def build_inventory() -> str:
    w, h = 840, 256
    css = """
      @keyframes ledPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }
      .led { animation: ledPulse 1.8s ease-in-out infinite; }
    """
    slots = []
    for i, skill in enumerate(CONFIG["skills"]):
        col = i % 2
        row = i // 2
        sx = 24 if col == 0 else 430
        sy = 46 + row * 68
        sw, sh = 386, 58
        slots.append(draw_stepped_box(sx, sy, sw, sh, P["BG_PANEL"], P["BORDER_MID"], notch=3))
        # Specular top bevel strip on each slot
        slots.append(f'<rect x="{sx+3}" y="{sy+1}" width="{sw-6}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.55"/>')
        # Icon box
        slots.append(f'<rect x="{sx+10}" y="{sy+7}" width="44" height="44" fill="{P["BG_SCREEN"]}"/>')
        slots.append(f'<rect x="{sx+10}" y="{sy+7}" width="44" height="44" fill="none" stroke="{P["SILVER_BASE"]}" stroke-width="2"/>')
        slots.append(f'<rect x="{sx+10}" y="{sy+6}" width="44" height="1" fill="{P["SPECULAR_WHITE"]}" opacity="0.7"/>')
        slots.append(draw_sprite(SPRITES[skill["sprite"]], sx + 16, sy + 13, 4))
        # Skill name in 5x7 pixel font
        slots.append(draw_pixel_text(skill["name"], sx + 66, sy + 12, scale=2, color=P["SPECULAR_WHITE"]))
        # Subtitle
        slots.append(
            f'<text x="{sx+66}" y="{sy+45}" font-family="{MONO_FONT}" font-size="11" fill="{P["TEXT_DIM"]}">{esc(skill["sub"])}</text>'
        )
        # Right-side tag and segmented pixel meter
        slots.append(
            f'<text x="{sx+370}" y="{sy+23}" text-anchor="end" font-family="{MONO_FONT}" font-size="10.5" font-weight="bold" fill="{P["SILVER_BRIGHT"]}">[{esc(skill["tag"])}]</text>'
        )
        slots.append(
            draw_segmented_bar(sx + 269, sy + 32, skill["level"], skill["max_level"], seg_w=10, seg_h=12, gap=3)
        )

    out = [
        svg_open(w, h, css=css, defs=scanline_pattern_def(opacity=0.2)),
        draw_crt_frame(w, h, title="// SKILL_INVENTORY.BIN", right_tag=f'{len(CONFIG["skills"])} EQUIPPED'),
        "\n".join(slots),
        "</svg>",
    ]
    return "\n".join(out)


def build_cartridge(project: dict) -> str:
    w, h = 405, 225
    css = """
      @keyframes ledPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }
      @keyframes sparkle1 { 0%, 100% { opacity: 1; } 50% { opacity: 0.2; } }
      @keyframes sheenSweep {
        0%   { transform: translateX(-180px); }
        50%  { transform: translateX(480px); }
        100% { transform: translateX(480px); }
      }
      .led { animation: ledPulse 1.6s ease-in-out infinite; }
      .sparkle1 { animation: sparkle1 2.4s ease-in-out infinite; }
      .sheen { animation: sheenSweep 6.5s ease-in-out infinite; }
    """
    # Notched Game Boy ROM cartridge silhouette (cut top-right corner)
    outer_path = f"M8,0 H{w-32} L{w},32 V{h-8} H{w-4} V{h-4} H{w-8} V{h} H8 V{h-4} H4 V{h-8} H0 V8 H4 V4 H8 Z"
    trim_path = f"M10,3 H{w-34} L{w-3},34 V{h-10} H{w-6} V{h-6} H{w-10} V{h-3} H10 V{h-6} H6 V{h-10} H3 V10 H6 V6 H10 Z"

    # Grip grooves across top
    grooves = "".join(
        f'<rect x="26" y="{10 + i * 5}" width="322" height="2" fill="{P["BORDER_DARK"]}"/>'
        f'<rect x="26" y="{12 + i * 5}" width="322" height="1" fill="{P["BORDER_MID"]}" opacity="0.35"/>'
        for i in range(5)
    )

    # Tag pills
    pills = []
    px = 36
    for tag in project["tags"]:
        pw = len(tag) * 8 + 18
        pills.append(
            f'<rect x="{px}" y="156" width="{pw}" height="20" fill="{P["BG_PANEL"]}" stroke="{P["SILVER_BASE"]}" stroke-width="1.5"/>'
            f'<rect x="{px+1}" y="156" width="{pw-2}" height="1" fill="{P["SPECULAR_WHITE"]}" opacity="0.6"/>'
            f'<text x="{px + pw // 2}" y="170" text-anchor="middle" font-family="{MONO_FONT}" font-size="10.5" font-weight="bold" fill="{P["CHROME_GLOW"]}">{esc(tag)}</text>'
        )
        px += pw + 10

    defs = (
        scanline_pattern_def(opacity=0.22)
        + "\n"
        + sheen_gradient_def("sheen", peak_opacity=0.20)
        + '\n  <clipPath id="cartClip"><rect x="22" y="68" width="361" height="118"/></clipPath>'
    )
    out = [
        svg_open(w, h, css=css, defs=defs),
        f'<path d="{outer_path}" fill="{P["BG_VOID"]}"/>',
        f'<path d="{trim_path}" fill="{P["BG_PANEL"]}" stroke="{P["SILVER_BASE"]}" stroke-width="2"/>',
        # Top mirror bevel along cartridge casing
        f'<rect x="10" y="3" width="{w-44}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.68"/>',
        grooves,
        # Recessed CRT label bay
        f'<rect x="20" y="42" width="365" height="146" fill="{P["BORDER_DARK"]}"/>',
        f'<rect x="22" y="44" width="361" height="142" fill="{P["BG_SCREEN"]}"/>',
        f'<rect x="22" y="44" width="361" height="22" fill="{P["BG_PANEL"]}"/>',
        f'<rect x="22" y="44" width="361" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.28"/>',
        f'<rect x="22" y="66" width="361" height="2" fill="{P["SILVER_BASE"]}"/>',
        f'<text x="34" y="59" font-family="{MONO_FONT}" font-size="10.5" font-weight="bold" fill="{P["CHROME_GLOW"]}" letter-spacing="1">{esc(project["rom_label"])}</text>',
        f'<rect class="led" x="362" y="51" width="8" height="8" fill="{P["LED_ON"]}"/>',
        # Scanlines inside label screen
        f'<rect x="22" y="68" width="361" height="118" fill="url(#scanlines)"/>',
        # Sprite box
        f'<rect x="36" y="78" width="68" height="68" fill="{P["BG_PANEL"]}" stroke="{P["BORDER_MID"]}" stroke-width="2"/>',
        f'<rect x="36" y="78" width="68" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.5"/>',
        draw_sprite(SPRITES[project["sprite"]], 46, 88, 4),
        # Title in chrome-banded 5x7 bitmap pixel font
        draw_pixel_text(
            project["title"],
            120,
            80,
            scale=4,
            color=P["CHROME_GLOW"],
            shadow_color=P["STEEL_SHADOW"],
            shadow_offset=(2, 2),
            chrome=True,
        ),
        # Twinkling pixel sparkle accent in top-right of label
        draw_sparkle(360, 88, s=2, cls="sparkle1"),
        # Description lines
        f'<text x="120" y="126" font-family="{MONO_FONT}" font-size="11.5" fill="{P["SPECULAR_WHITE"]}">{esc(project["desc_line1"])}</text>',
        f'<text x="120" y="142" font-family="{MONO_FONT}" font-size="11.5" fill="{P["TEXT_DIM"]}">{esc(project["desc_line2"])}</text>',
        # Tag pills
        "".join(pills),
        # Diagonal metallic sheen clipped inside label screen
        '<g clip-path="url(#cartClip)">',
        '  <polygon class="sheen" points="0,68 90,68 35,186 -55,186" fill="url(#sheen)"/>',
        "</g>",
        # Bottom cartridge arrow & prompt
        f'<text x="{w//2}" y="208" text-anchor="middle" font-family="{MONO_FONT}" font-size="11" font-weight="bold" fill="{P["SILVER_BRIGHT"]}" letter-spacing="1">{esc(project["prompt"])}</text>',
        "</svg>",
    ]
    return "\n".join(out)


def build_social_badge(social: dict) -> str:
    w, h = 256, 48
    css = """
      @keyframes sheenSweep {
        0%   { transform: translateX(-120px); }
        45%  { transform: translateX(340px); }
        100% { transform: translateX(340px); }
      }
      .sheen { animation: sheenSweep 5.5s ease-in-out infinite; }
    """
    defs = (
        sheen_gradient_def("sheen", peak_opacity=0.22)
        + f'\n  <clipPath id="socialClip"><rect x="4" y="4" width="{w-8}" height="{h-8}"/></clipPath>'
    )
    out = [
        svg_open(w, h, css=css, defs=defs),
        f'<path d="M6,0 H{w-6} V3 H{w-3} V6 H{w} V{h-6} H{w-3} V{h-3} H{w-6} V{h} H6 V{h-3} H3 V{h-6} H0 V6 H3 V3 H6 Z" fill="{P["BG_VOID"]}"/>',
        f'<path d="M7,2 H{w-7} V5 H{w-5} V7 H{w-2} V{h-7} H{w-5} V{h-5} H{w-7} V{h-2} H7 V{h-5} H5 V{h-7} H2 V7 H5 V5 H7 Z" fill="{P["BG_PANEL"]}" stroke="{P["SILVER_BASE"]}" stroke-width="2"/>',
        # Top inner mirror-white specular highlight
        f'<rect x="8" y="3" width="{w-16}" height="2" fill="{P["SPECULAR_WHITE"]}" opacity="0.72"/>',
        # Left icon
        draw_sprite(SPRITES[social["sprite"]], 18, 13, 3),
        # Vertical pixel divider
        f'<rect x="52" y="10" width="2" height="28" fill="{P["BORDER_MID"]}"/>',
        # Label
        f'<text x="150" y="29" text-anchor="middle" font-family="{MONO_FONT}" font-size="12.5" font-weight="bold" fill="{P["SPECULAR_WHITE"]}" letter-spacing="0.5">{esc(social["label"])}</text>',
        # Subtle animated metallic sheen glint
        '<g clip-path="url(#socialClip)">',
        '  <polygon class="sheen" points="0,4 54,4 28,44 -26,44" fill="url(#sheen)"/>',
        "</g>",
        "</svg>",
    ]
    return "\n".join(out)


def build_footer() -> str:
    w, h = 840, 72
    css = """
      @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      @keyframes bar1 { 0%, 100% { height: 10px; y: 38px; } 50% { height: 22px; y: 26px; } }
      @keyframes bar2 { 0%, 100% { height: 20px; y: 28px; } 50% { height: 8px;  y: 40px; } }
      @keyframes bar3 { 0%, 100% { height: 14px; y: 34px; } 50% { height: 26px; y: 22px; } }
      .cursor { animation: blink 1s steps(1) infinite; }
      .b1 { animation: bar1 1.4s ease-in-out infinite; }
      .b2 { animation: bar2 1.1s ease-in-out infinite; }
      .b3 { animation: bar3 1.7s ease-in-out infinite; }
    """
    signal_left = (
        f'<rect class="b1" x="28" y="38" width="6" height="10" fill="{P["SILVER_BASE"]}"/>'
        f'<rect class="b2" x="38" y="28" width="6" height="20" fill="{P["SILVER_BRIGHT"]}"/>'
        f'<rect class="b3" x="48" y="34" width="6" height="14" fill="{P["CHROME_GLOW"]}"/>'
        f'<rect class="b2" x="58" y="28" width="6" height="20" fill="{P["SPECULAR_WHITE"]}"/>'
    )
    signal_right = (
        f'<rect class="b2" x="{w-64}" y="28" width="6" height="20" fill="{P["SPECULAR_WHITE"]}"/>'
        f'<rect class="b3" x="{w-54}" y="34" width="6" height="14" fill="{P["CHROME_GLOW"]}"/>'
        f'<rect class="b2" x="{w-44}" y="28" width="6" height="20" fill="{P["SILVER_BRIGHT"]}"/>'
        f'<rect class="b1" x="{w-34}" y="38" width="6" height="10" fill="{P["SILVER_BASE"]}"/>'
    )
    out = [
        svg_open(w, h, css=css, defs=scanline_pattern_def(opacity=0.2)),
        draw_crt_frame(w, h, title=None, scanlines=True),
        signal_left,
        signal_right,
        f'<text x="{w//2 - 8}" y="34" text-anchor="middle" font-family="{MONO_FONT}" font-size="14" font-weight="bold" fill="{P["CHROME_GLOW"]}" letter-spacing="1.5">EOF // THANKS FOR VISITING {esc(CONFIG["handle"].upper())}</text>',
        f'<rect class="cursor" x="604" y="21" width="9" height="14" fill="{P["SPECULAR_WHITE"]}"/>',
        f'<text x="{w//2}" y="53" text-anchor="middle" font-family="{MONO_FONT}" font-size="10.5" fill="{P["TEXT_DIM"]}" letter-spacing="1">[ END OF TRANSMISSION :: PRESS F5 TO REBOOT ]</text>',
        # Bottom bright silver specular trim
        f'<rect x="10" y="{h-12}" width="{w-20}" height="2" fill="{P["SILVER_BRIGHT"]}"/>',
        "</svg>",
    ]
    return "\n".join(out)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = {
        "banner.svg": build_banner(),
        "divider.svg": build_divider(),
        "player-card.svg": build_player_card(),
        "inventory.svg": build_inventory(),
        "footer.svg": build_footer(),
    }
    for proj in CONFIG["projects"]:
        files[proj["filename"]] = build_cartridge(proj)
    for social in CONFIG["socials"]:
        files[social["filename"]] = build_social_badge(social)

    for name, content in files.items():
        path = OUT_DIR / name
        path.write_text(content + "\n", encoding="utf-8")
        print(f"Generated {path.relative_to(OUT_DIR.parent)} ({len(content)} bytes)")

    print(f"\nDone! Generated {len(files)} SVG assets in {OUT_DIR}")


if __name__ == "__main__":
    main()
