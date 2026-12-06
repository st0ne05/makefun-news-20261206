"""Deterministic generator for entry.png — World News, Sunday 6 December 2026.

Renders a 1024x1024 dark editorial front-page infographic at 2x supersampling
(2048x2048 downsampled with LANCZOS) for crisp typography and anti-aliased
vector-style pictograms.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Callable

from PIL import Image, ImageDraw, ImageFont

# Final output dimensions and supersampling factor
FINAL_SIZE = 1024
SCALE = 2
W = FINAL_SIZE * SCALE
H = FINAL_SIZE * SCALE

# Editorial dark palette
BG_TOP = (10, 14, 23)
BG_BOTTOM = (15, 22, 35)
HEADER_BG = (14, 20, 32)
CARD_BG = (20, 28, 42)
CARD_BORDER = (40, 54, 78)
ICON_BG = (14, 20, 31)
FOOTER_BG = (15, 22, 34)
GOLD = (245, 185, 66)
GOLD_DIM = (180, 134, 48)
TEXT_WHITE = (248, 250, 252)
TEXT_BODY = (218, 227, 239)
TEXT_MUTED = (160, 174, 192)
RULE_COLOR = (46, 62, 88)


def S(val: float) -> int:
    """Scale logical 1024px coordinates to supersampled canvas coordinates."""
    return int(round(val * SCALE))


def load_font(candidates: list[str], size_px: int) -> ImageFont.FreeTypeFont:
    """Load the first available TrueType font from candidates at scaled size."""
    font_dirs = [
        Path("C:/Windows/Fonts"),
        Path("/usr/share/fonts/truetype/dejavu"),
        Path("/usr/share/fonts/truetype/liberation"),
        Path("/usr/share/fonts/truetype/noto"),
    ]
    for name in candidates:
        p = Path(name)
        if p.is_file():
            return ImageFont.truetype(str(p), size=S(size_px))
        for d in font_dirs:
            fp = d / name
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=S(size_px))
    return ImageFont.load_default()


def draw_vertical_gradient(img: Image.Image, top: tuple[int, int, int], bottom: tuple[int, int, int]) -> None:
    """Fill image with a subtle smooth vertical background gradient."""
    draw = ImageDraw.Draw(img)
    for y in range(img.height):
        t = y / max(1, img.height - 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        draw.line([(0, y), (img.width, y)], fill=(r, g, b))


def blend_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    """Word-wrap text to fit within max_w pixels."""
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        bbox = draw.textbbox((0, 0), trial, font=font)
        if bbox[2] - bbox[0] <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------------------
# Custom vector-style editorial pictograms (drawn inside box (x, y, size))
# ---------------------------------------------------------------------------

def draw_icon_frame(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    size: int,
    accent: tuple[int, int, int],
) -> None:
    """Draw a subtle dark rounded badge with a muted accent border."""
    r = S(12)
    border = blend_color(ICON_BG, accent, 0.45)
    inner_glow = blend_color(ICON_BG, accent, 0.12)
    draw.rounded_rectangle([x, y, x + size, y + size], radius=r, fill=inner_glow, outline=border, width=S(1.5))


def icon_gaza(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Overnight Gaza City strike: dark skyline, crescent moon, starburst blast."""
    draw_icon_frame(draw, x, y, size, accent)
    # Night sky crescent moon (top left)
    mx, my, mr = x + int(size * 0.24), y + int(size * 0.24), int(size * 0.10)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(226, 232, 240))
    bg_cut = blend_color(ICON_BG, accent, 0.12)
    draw.ellipse([mx - mr + int(mr * 0.55), my - mr - int(mr * 0.2), mx + mr + int(mr * 0.55), my + mr - int(mr * 0.2)], fill=bg_cut)

    # Impact burst (upper right)
    bx, by = x + int(size * 0.66), y + int(size * 0.34)
    outer_r = int(size * 0.20)
    inner_r = int(size * 0.08)
    pts = []
    for i in range(16):
        ang = i * math.pi / 8.0 - math.pi / 2
        rad = outer_r if i % 2 == 0 else inner_r
        pts.append((bx + math.cos(ang) * rad, by + math.sin(ang) * rad))
    draw.polygon(pts, fill=accent)
    core_r = int(size * 0.06)
    draw.ellipse([bx - core_r, by - core_r, bx + core_r, by + core_r], fill=(254, 240, 138))

    # City skyline silhouettes along bottom
    base_y = y + int(size * 0.86)
    buildings = [
        (0.12, 0.24, 0.36),
        (0.25, 0.40, 0.50),
        (0.42, 0.56, 0.42),
        (0.58, 0.74, 0.30),
        (0.75, 0.88, 0.44),
    ]
    b_col = (68, 84, 108)
    for x0, x1, h in buildings:
        rx0 = x + int(size * x0)
        rx1 = x + int(size * x1)
        ry0 = base_y - int(size * h * 0.75)
        draw.rectangle([rx0, ry0, rx1, base_y], fill=b_col)
    # Lit windows
    for wx, wy in [(0.30, 0.62), (0.35, 0.62), (0.30, 0.72), (0.47, 0.68), (0.80, 0.66), (0.80, 0.75)]:
        px, py = x + int(size * wx), y + int(size * wy)
        draw.rectangle([px, py, px + S(3), py + S(3)], fill=(186, 200, 218))
    draw.line([(x + int(size * 0.10), base_y), (x + int(size * 0.90), base_y)], fill=(125, 142, 166), width=S(2))


def icon_israel(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Parliament hemicycle (47/120 seats) + midnight deadline clock."""
    draw_icon_frame(draw, x, y, size, accent)
    # Clock dial in upper center showing near midnight (11:55)
    cx, cy, cr = x + int(size * 0.50), y + int(size * 0.27), int(size * 0.165)
    draw.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(15, 23, 42), outline=(226, 232, 240), width=S(2))
    # 12 o'clock tick
    draw.line([(cx, cy - cr + S(2)), (cx, cy - cr + S(5))], fill=GOLD, width=S(2))
    # Hour hand near 12, minute hand at 11
    draw.line([(cx, cy), (cx, cy - int(cr * 0.65))], fill=accent, width=S(2.5))
    draw.line([(cx, cy), (cx - int(cr * 0.42), cy - int(cr * 0.50))], fill=(248, 113, 113), width=S(2))
    draw.ellipse([cx - S(2), cy - S(2), cx + S(2), cy + S(2)], fill=TEXT_WHITE)

    # Hemicycle seat dots in lower half (47/120 ≈ 39.2% filled in accent blue)
    hx, hy = x + int(size * 0.50), y + int(size * 0.86)
    rows = [(0.21, 7), (0.31, 11)]
    for rad_f, count in rows:
        rad = size * rad_f
        for i in range(count):
            ang = math.pi + (i / (count - 1)) * math.pi
            dx = hx + math.cos(ang) * rad
            dy = hy + math.sin(ang) * rad
            is_filled = (i / (count - 1)) <= (47.0 / 120.0)
            col = accent if is_filled else (82, 97, 118)
            dr = S(3.3)
            draw.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=col)
    # Majority threshold midline tick (61/120)
    draw.line([(hx, hy - int(size * 0.36)), (hx, hy - int(size * 0.16))], fill=GOLD, width=S(1.8))


def icon_gulf(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Tanker ship on Strait of Hormuz waves with flame plume."""
    draw_icon_frame(draw, x, y, size, accent)
    # Flame plumes above tanker
    fx, fy = x + int(size * 0.43), y + int(size * 0.46)
    flame_outer = [
        (fx, fy - int(size * 0.25)),
        (fx + int(size * 0.11), fy - int(size * 0.08)),
        (fx + int(size * 0.07), fy + int(size * 0.04)),
        (fx - int(size * 0.08), fy + int(size * 0.04)),
        (fx - int(size * 0.12), fy - int(size * 0.10)),
    ]
    draw.polygon(flame_outer, fill=(239, 68, 68))
    flame_inner = [
        (fx, fy - int(size * 0.16)),
        (fx + int(size * 0.055), fy - int(size * 0.04)),
        (fx, fy + int(size * 0.02)),
        (fx - int(size * 0.055), fy - int(size * 0.05)),
    ]
    draw.polygon(flame_inner, fill=(253, 224, 71))

    # Secondary smoke plumes
    sx, sy = x + int(size * 0.62), y + int(size * 0.36)
    draw.ellipse([sx - S(6), sy - S(6), sx + S(6), sy + S(6)], fill=(148, 163, 184))
    draw.ellipse([sx + S(4), sy - S(12), sx + S(14), sy - S(2)], fill=(100, 116, 139))

    # Tanker hull + bridge
    hull = [
        (x + int(size * 0.13), y + int(size * 0.56)),
        (x + int(size * 0.87), y + int(size * 0.56)),
        (x + int(size * 0.79), y + int(size * 0.70)),
        (x + int(size * 0.19), y + int(size * 0.70)),
    ]
    draw.polygon(hull, fill=(215, 224, 236))
    # Bridge stern
    draw.rectangle(
        [x + int(size * 0.69), y + int(size * 0.43), x + int(size * 0.82), y + int(size * 0.56)],
        fill=(148, 163, 184),
    )
    # Cargo tanks on deck
    for tx in (0.27, 0.41, 0.55):
        draw.rectangle(
            [x + int(size * tx), y + int(size * 0.50), x + int(size * (tx + 0.095)), y + int(size * 0.56)],
            fill=accent,
        )

    # Stylized waves
    for wy_f in (0.76, 0.86):
        wy = y + int(size * wy_f)
        pts = []
        for i in range(9):
            wx = x + int(size * (0.11 + i * 0.097))
            dy = -S(3) if i % 2 == 0 else S(3)
            pts.append((wx, wy + dy))
        draw.line(pts, fill=(56, 189, 248), width=S(2.2))


def icon_ukraine(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Radar rings, incoming missile arc, and winter snowflake cue."""
    draw_icon_frame(draw, x, y, size, accent)
    # Concentric radar rings
    cx, cy = x + int(size * 0.43), y + int(size * 0.56)
    for rf in (0.31, 0.21, 0.11):
        r = int(size * rf)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(62, 80, 106), width=S(1.6))
    draw.line([(cx - int(size * 0.31), cy), (cx + int(size * 0.31), cy)], fill=(62, 80, 106), width=S(1.2))
    draw.line([(cx, cy - int(size * 0.31)), (cx, cy + int(size * 0.31))], fill=(62, 80, 106), width=S(1.2))

    # Missile/drone trajectory arc across radar
    arc_pts = [
        (x + int(size * 0.18), y + int(size * 0.74)),
        (x + int(size * 0.40), y + int(size * 0.52)),
        (x + int(size * 0.67), y + int(size * 0.31)),
    ]
    draw.line(arc_pts, fill=accent, width=S(3.2))
    ax, ay = arc_pts[-1]
    draw.polygon([(ax + S(6), ay - S(4)), (ax - S(8), ay - S(3)), (ax - S(1), ay + S(8))], fill=accent)
    ox, oy = arc_pts[0]
    draw.ellipse([ox - S(5.5), oy - S(5.5), ox + S(5.5), oy + S(5.5)], fill=(239, 68, 68))

    # Crisp winter snowflake (peace unlikely before spring)
    sx, sy, sr = x + int(size * 0.78), y + int(size * 0.74), int(size * 0.115)
    for k in range(3):
        ang = k * math.pi / 3.0
        dx, dy = math.cos(ang) * sr, math.sin(ang) * sr
        draw.line([(sx - dx, sy - dy), (sx + dx, sy + dy)], fill=(186, 230, 253), width=S(2.2))


def icon_pakistan(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Balochistan mountain ridge + mining headframe & camp hut + alert marker."""
    draw_icon_frame(draw, x, y, size, accent)
    base_y = y + int(size * 0.85)
    # Mountain silhouette
    mtn = [
        (x + int(size * 0.09), base_y),
        (x + int(size * 0.30), y + int(size * 0.40)),
        (x + int(size * 0.48), y + int(size * 0.60)),
        (x + int(size * 0.71), y + int(size * 0.32)),
        (x + int(size * 0.91), base_y),
    ]
    draw.polygon(mtn, fill=(52, 70, 92))

    # Mining headgear / A-frame derrick
    tx, ty = x + int(size * 0.42), y + int(size * 0.38)
    draw.line([(tx, ty), (tx - int(size * 0.13), base_y)], fill=accent, width=S(2.8))
    draw.line([(tx, ty), (tx + int(size * 0.13), base_y)], fill=accent, width=S(2.8))
    draw.line([(tx - int(size * 0.08), y + int(size * 0.61)), (tx + int(size * 0.08), y + int(size * 0.61))], fill=accent, width=S(2.2))
    draw.line([(tx - int(size * 0.11), y + int(size * 0.74)), (tx + int(size * 0.11), y + int(size * 0.74))], fill=accent, width=S(2.0))
    wr = S(6)
    draw.ellipse([tx - wr, ty - wr, tx + wr, ty + wr], fill=ICON_BG, outline=TEXT_WHITE, width=S(2.2))

    # Camp building silhouette beside derrick
    cx0, cx1 = x + int(size * 0.62), x + int(size * 0.84)
    cy0 = y + int(size * 0.67)
    draw.rectangle([cx0, cy0, cx1, base_y], fill=(100, 116, 139))
    draw.polygon([(cx0 - S(3), cy0), ((cx0 + cx1) // 2, cy0 - S(8)), (cx1 + S(3), cy0)], fill=(148, 163, 184))
    draw.rectangle([cx0 + S(5), cy0 + S(5), cx0 + S(10), cy0 + S(10)], fill=(253, 224, 71))

    # Red alert diamond (top-left)
    ax, ay, ar = x + int(size * 0.23), y + int(size * 0.23), int(size * 0.12)
    draw.polygon([(ax, ay - ar), (ax + ar, ay), (ax, ay + ar), (ax - ar, ay)], fill=(239, 68, 68))
    draw.line([(ax, ay - S(4.5)), (ax, ay + S(1.5))], fill=TEXT_WHITE, width=S(2.2))
    draw.ellipse([ax - S(1.6), ay + S(3.5), ax + S(1.6), ay + S(6.7)], fill=TEXT_WHITE)


def icon_us(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """US Capitol dome silhouette with subtle 2028 exit badge."""
    draw_icon_frame(draw, x, y, size, accent)
    cx = x + int(size * 0.44)
    base_y = y + int(size * 0.83)
    # Capitol wings
    draw.rectangle([cx - int(size * 0.31), y + int(size * 0.68), cx + int(size * 0.31), base_y], fill=(148, 163, 184))
    # Drum / colonnade
    drum_x0, drum_x1 = cx - int(size * 0.18), cx + int(size * 0.18)
    draw.rectangle([drum_x0, y + int(size * 0.55), drum_x1, y + int(size * 0.68)], fill=(226, 232, 240))
    for k in range(5):
        col_x = drum_x0 + int((drum_x1 - drum_x0) * (k + 0.5) / 5.0)
        draw.line([(col_x, y + int(size * 0.57)), (col_x, y + int(size * 0.66))], fill=(71, 85, 105), width=S(1.8))
    # Dome
    dr = int(size * 0.165)
    draw.pieslice([cx - dr, y + int(size * 0.39), cx + dr, y + int(size * 0.72)], start=180, end=360, fill=TEXT_WHITE)
    # Cupola / lantern spire
    draw.rectangle([cx - S(3), y + int(size * 0.31), cx + S(3), y + int(size * 0.40)], fill=TEXT_WHITE)
    draw.line([(cx, y + int(size * 0.22)), (cx, y + int(size * 0.31))], fill=TEXT_WHITE, width=S(2.2))

    # Exit / retirement badge in upper right
    ex, ey = x + int(size * 0.76), y + int(size * 0.28)
    er = int(size * 0.145)
    draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=accent)
    draw.line([(ex - S(6.5), ey), (ex + S(5), ey)], fill=TEXT_WHITE, width=S(2.6))
    draw.polygon([(ex + S(9), ey), (ex + S(2), ey - S(5.5)), (ex + S(2), ey + S(5.5))], fill=TEXT_WHITE)


def icon_asia(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """BOJ rising rate bars + upward trend arrow + ocean sonar rings."""
    draw_icon_frame(draw, x, y, size, accent)
    base_y = y + int(size * 0.67)
    # 3 rising rate bars
    bars = [
        (0.16, 0.15, (82, 97, 118)),
        (0.35, 0.25, (116, 134, 158)),
        (0.54, 0.38, accent),
    ]
    bw = int(size * 0.13)
    for bx_f, bh_f, col in bars:
        bx0 = x + int(size * bx_f)
        by0 = base_y - int(size * bh_f)
        draw.rounded_rectangle([bx0, by0, bx0 + bw, base_y], radius=S(2.5), fill=col)

    # Upward rate arrow
    p1 = (x + int(size * 0.18), y + int(size * 0.43))
    p2 = (x + int(size * 0.78), y + int(size * 0.18))
    draw.line([p1, p2], fill=GOLD, width=S(2.8))
    draw.polygon([(p2[0] + S(5), p2[1] - S(2)), (p2[0] - S(8), p2[1] - S(4)), (p2[0] - S(2), p2[1] + S(7))], fill=GOLD)

    # Ocean / sonar sweep line below (maritime + MH370 search)
    wy = y + int(size * 0.81)
    draw.line([(x + int(size * 0.13), wy), (x + int(size * 0.87), wy)], fill=(56, 189, 248), width=S(2.2))
    sx = x + int(size * 0.75)
    for sr in (6, 13):
        r = S(sr)
        draw.arc([sx - r, wy - r, sx + r, wy + r], start=200, end=340, fill=(125, 211, 252), width=S(1.8))


def icon_africa(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, accent: tuple[int, int, int]) -> None:
    """Burning village silhouettes (Nigeria) + jet silhouette (DR Congo)."""
    draw_icon_frame(draw, x, y, size, accent)
    # Stylized jet sweeping top-right
    jx, jy = x + int(size * 0.69), y + int(size * 0.27)
    jet = [
        (jx + S(15), jy - S(5)),
        (jx - S(13), jy + S(2)),
        (jx - S(4), jy + S(5)),
        (jx - S(11), jy + S(13)),
        (jx + S(2), jy + S(5)),
        (jx + S(9), jy + S(8)),
        (jx + S(6), jy + S(1)),
    ]
    draw.polygon(jet, fill=(226, 232, 240))
    draw.line([(jx - S(16), jy + S(3)), (x + int(size * 0.14), y + int(size * 0.35))], fill=(148, 163, 184), width=S(1.8))

    # Flame glow behind huts
    fx, fy = x + int(size * 0.46), y + int(size * 0.64)
    draw.polygon(
        [
            (fx, fy - int(size * 0.24)),
            (fx + int(size * 0.15), fy + int(size * 0.06)),
            (fx - int(size * 0.15), fy + int(size * 0.06)),
        ],
        fill=accent,
    )
    draw.polygon(
        [
            (fx, fy - int(size * 0.14)),
            (fx + int(size * 0.07), fy + int(size * 0.04)),
            (fx - int(size * 0.07), fy + int(size * 0.04)),
        ],
        fill=(253, 224, 71),
    )
    draw.polygon(
        [
            (fx + int(size * 0.18), fy - int(size * 0.16)),
            (fx + int(size * 0.28), fy + int(size * 0.06)),
            (fx + int(size * 0.08), fy + int(size * 0.06)),
        ],
        fill=(239, 68, 68),
    )

    # Village house silhouettes along bottom (higher contrast edges)
    base_y = y + int(size * 0.86)
    for hx_f, hw_f, hh_f in [(0.14, 0.21, 0.17), (0.38, 0.23, 0.20), (0.64, 0.21, 0.17)]:
        hx0 = x + int(size * hx_f)
        hw = int(size * hw_f)
        hh = int(size * hh_f)
        draw.rectangle([hx0, base_y - hh, hx0 + hw, base_y], fill=(66, 82, 105))
        draw.polygon(
            [(hx0 - S(3), base_y - hh), (hx0 + hw // 2, base_y - hh - S(12)), (hx0 + hw + S(3), base_y - hh)],
            fill=(100, 116, 139),
        )
    draw.line([(x + int(size * 0.10), base_y), (x + int(size * 0.90), base_y)], fill=(148, 163, 184), width=S(2))


# ---------------------------------------------------------------------------
# Story definitions (faithful wording, 6 December 2026)
# ---------------------------------------------------------------------------

STORIES: list[dict] = [
    {
        "tag": "GAZA",
        "accent": (239, 68, 68),       # Crimson
        "headline": ["Israel says Hamas", "armed-wing chief killed"],
        "fact": "Nafez Sbeih killed in Gaza City strike, IDF says; medics say 6 dead, incl. 2 children.",
        "icon": icon_gaza,
    },
    {
        "tag": "ISRAEL",
        "accent": (59, 130, 246),      # Royal blue
        "headline": ["Eisenkot faces Sunday", "midnight deadline"],
        "fact": "Bid to form government and end Netanyahu era; his bloc holds 47 of 120 Knesset seats.",
        "icon": icon_israel,
    },
    {
        "tag": "GULF / IRAN",
        "accent": (245, 158, 11),      # Amber
        "headline": ["Hormuz tanker fires;", "Gulf dialogue begins"],
        "fact": "IRGC claims 5 tankers on fire; UKMTO says 3 hit off Fujairah; Araghchi cites talks; Houthi drone downed.",
        "icon": icon_gulf,
    },
    {
        "tag": "UKRAINE",
        "accent": (56, 189, 248),      # Sky blue
        "headline": ["Russian missiles kill 4+;", "drones hit Tver factory"],
        "fact": "Strikes hit Ukraine & Russia's Tver region; CIA chief sees no Putin peace deal before spring.",
        "icon": icon_ukraine,
    },
    {
        "tag": "PAKISTAN",
        "accent": (16, 185, 129),      # Emerald
        "headline": ["Reko Diq mining camp", "attack ends in Balochistan"],
        "fact": "8 civilians incl. foreign staff dead; all attackers killed; India rejects Pakistan's blame.",
        "icon": icon_pakistan,
    },
    {
        "tag": "UNITED STATES",
        "accent": (129, 140, 248),     # Indigo
        "headline": ["Sen. Chuck Schumer", "will not run in 2028"],
        "fact": "Senate Democratic leader says in NYT interview he will not seek re-election.",
        "icon": icon_us,
    },
    {
        "tag": "ASIA / MARKETS",
        "accent": (6, 182, 212),       # Cyan
        "headline": ["BOJ plans 1.5% rate;", "MH370 search resumes"],
        "fact": "Kyodo: rate hike planned next week; China coast guard expels Japanese fishing boat.",
        "icon": icon_asia,
    },
    {
        "tag": "AFRICA",
        "accent": (249, 115, 22),      # Orange
        "headline": ["30+ killed in Nigeria;", "DR Congo jets hit rebels"],
        "fact": "About 1,000 homes burnt in Plateau State (toll may rise); battle for Uvira intensifies.",
        "icon": icon_africa,
    },
]


def render_image(out_path: Path) -> None:
    img = Image.new("RGB", (W, H), BG_TOP)
    draw_vertical_gradient(img, BG_TOP, BG_BOTTOM)
    draw = ImageDraw.Draw(img)

    # Load crisp TrueType fonts
    f_masthead = load_font(["georgiab.ttf", "cambriab.ttf", "segoeuib.ttf", "DejaVuSerif-Bold.ttf"], 44)
    f_date = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 27)
    f_edition = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 13)
    f_tag = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 14)
    f_headline = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 24)
    f_fact = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 16)
    f_footer_lbl = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 14)
    f_footer_txt = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 15)
    f_sources = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 13)

    # -----------------------------------------------------------------------
    # Header / Masthead (y = 0 .. 122)
    # -----------------------------------------------------------------------
    draw.rectangle([0, 0, W, S(122)], fill=HEADER_BG)
    draw.rectangle([0, 0, W, S(6)], fill=GOLD)

    draw.text((S(24), S(15)), "WORLD NEWS", font=f_masthead, fill=TEXT_WHITE)
    draw.text(
        (S(26), S(73)),
        "MIDDLE EAST  •  EUROPE  •  ASIA  •  AMERICAS  •  AFRICA",
        font=f_edition,
        fill=TEXT_BODY,
    )

    # Prominent dated banner ("SUNDAY 6 DECEMBER 2026")
    date_text = "SUNDAY 6 DECEMBER 2026"
    dt_bbox = draw.textbbox((0, 0), date_text, font=f_date)
    dt_w = dt_bbox[2] - dt_bbox[0]
    dt_h = dt_bbox[3] - dt_bbox[1]
    pill_pad_x = S(20)
    pill_pad_y = S(13)
    pill_x1 = W - S(24)
    pill_x0 = pill_x1 - dt_w - pill_pad_x * 2
    pill_y0 = S(24)
    pill_y1 = pill_y0 + dt_h + pill_pad_y * 2
    draw.rounded_rectangle([pill_x0, pill_y0, pill_x1, pill_y1], radius=S(8), fill=(28, 39, 58), outline=GOLD, width=S(2.2))
    draw.text((pill_x0 + pill_pad_x, pill_y0 + pill_pad_y - dt_bbox[1]), date_text, font=f_date, fill=GOLD)

    # Masthead bottom double-rule
    draw.line([(S(24), S(110)), (W - S(24), S(110))], fill=GOLD_DIM, width=S(2))
    draw.line([(S(24), S(116)), (W - S(24), S(116))], fill=RULE_COLOR, width=S(1))

    # -----------------------------------------------------------------------
    # 8 Story Panels (2 columns x 4 rows)
    # -----------------------------------------------------------------------
    margin_x = S(24)
    gap_x = S(16)
    gap_y = S(12)
    grid_top = S(128)
    grid_bottom = S(914)

    card_w = (W - margin_x * 2 - gap_x) // 2
    card_h = (grid_bottom - grid_top - gap_y * 3) // 4
    icon_size = S(110)

    for idx, story in enumerate(STORIES):
        col = idx % 2
        row = idx // 2
        x0 = margin_x + col * (card_w + gap_x)
        y0 = grid_top + row * (card_h + gap_y)
        x1 = x0 + card_w
        y1 = y0 + card_h

        accent = story["accent"]
        draw.rounded_rectangle([x0, y0, x1, y1], radius=S(10), fill=CARD_BG, outline=CARD_BORDER, width=S(1.5))
        draw.rounded_rectangle([x0, y0, x0 + S(6), y1], radius=S(3), fill=accent)

        # Colored region tag pill (richer tint for crisp 300px contrast)
        tag_text = story["tag"]
        tb = draw.textbbox((0, 0), tag_text, font=f_tag)
        tw = tb[2] - tb[0]
        th = tb[3] - tb[1]
        tag_x0 = x0 + S(18)
        tag_y0 = y0 + S(12)
        tag_pad_x = S(10)
        tag_pad_y = S(4)
        tag_bg = blend_color(CARD_BG, accent, 0.34)
        tag_outline = blend_color(CARD_BG, accent, 0.80)
        draw.rounded_rectangle(
            [tag_x0, tag_y0, tag_x0 + tw + tag_pad_x * 2, tag_y0 + th + tag_pad_y * 2],
            radius=S(5),
            fill=tag_bg,
            outline=tag_outline,
            width=S(1.2),
        )
        draw.text((tag_x0 + tag_pad_x, tag_y0 + tag_pad_y - tb[1]), tag_text, font=f_tag, fill=TEXT_WHITE)

        # Pictogram on the right side of the card
        icon_x = x1 - icon_size - S(13)
        icon_y = y0 + (card_h - icon_size) // 2 + S(4)
        story["icon"](draw, icon_x, icon_y, icon_size, accent)

        # Text column width (left of pictogram)
        text_x = x0 + S(18)
        text_max_w = icon_x - text_x - S(12)

        # 2-line crisp headline (verified against text_max_w)
        hl_y = tag_y0 + th + tag_pad_y * 2 + S(9)
        hl_line_h = S(28)
        for line in story["headline"]:
            hb = draw.textbbox((0, 0), line, font=f_headline)
            hw = hb[2] - hb[0]
            if hw > text_max_w:
                raise ValueError(f"Headline overflow in {tag_text}: {line!r} ({hw} > {text_max_w})")
            draw.text((text_x, hl_y), line, font=f_headline, fill=TEXT_WHITE)
            hl_y += hl_line_h

        # Concise factual summary (verified <= 3 lines and inside card bottom)
        fact_y = hl_y + S(7)
        fact_lines = wrap_text(draw, story["fact"], f_fact, text_max_w)
        if len(fact_lines) > 3:
            raise ValueError(f"Fact overflow (>3 lines) in {tag_text}: {fact_lines}")
        fact_line_h = S(20)
        for line in fact_lines:
            draw.text((text_x, fact_y), line, font=f_fact, fill=TEXT_BODY)
            fact_y += fact_line_h
        if fact_y > y1 - S(6):
            raise ValueError(f"Vertical overflow in {tag_text}: {fact_y} > {y1 - S(6)}")

    # -----------------------------------------------------------------------
    # Footer strip: "Also today" + Sources line (y = 924 .. 1012)
    # -----------------------------------------------------------------------
    foot_x0 = margin_x
    foot_x1 = W - margin_x
    foot_y0 = S(924)
    foot_y1 = S(1012)
    draw.rounded_rectangle([foot_x0, foot_y0, foot_x1, foot_y1], radius=S(8), fill=FOOTER_BG, outline=CARD_BORDER, width=S(1.5))

    # Row 1: ALSO TODAY badge + two concise briefs (vertically centered)
    row1_cy = foot_y0 + S(24)
    at_label = "ALSO TODAY"
    atb = draw.textbbox((0, 0), at_label, font=f_footer_lbl)
    at_w = atb[2] - atb[0]
    at_h = atb[3] - atb[1]
    at_x0 = foot_x0 + S(14)
    at_pad_y = S(5)
    at_y0 = row1_cy - (at_h // 2) - at_pad_y
    at_y1 = row1_cy + (at_h - at_h // 2) + at_pad_y
    draw.rounded_rectangle([at_x0, at_y0, at_x0 + at_w + S(16), at_y1], radius=S(4), fill=GOLD)
    draw.text((at_x0 + S(8), at_y0 + at_pad_y - atb[1]), at_label, font=f_footer_lbl, fill=(15, 23, 42))

    also_text = "Lebanon's Pres. Aoun urges calm after Hezbollah-supporter protests  •  Abu Dhabi to host F1 through 2040"
    also_x = at_x0 + at_w + S(26)
    ab = draw.textbbox((0, 0), also_text, font=f_footer_txt)
    if also_x + (ab[2] - ab[0]) > foot_x1 - S(12):
        raise ValueError("Footer 'Also today' text overflows right edge")
    also_h = ab[3] - ab[1]
    draw.text((also_x, row1_cy - also_h // 2 - ab[1]), also_text, font=f_footer_txt, fill=TEXT_WHITE)

    # Divider line inside footer
    div_y = foot_y0 + S(49)
    draw.line([(foot_x0 + S(14), div_y), (foot_x1 - S(14), div_y)], fill=RULE_COLOR, width=S(1))

    # Row 2: Sources line (vertically centered in lower strip)
    row2_cy = (div_y + foot_y1) // 2
    sources_text = "Sources: Reuters, AP, The Guardian, Al Jazeera, Anadolu, The Hindu, Kyodo. Early reports; figures may change."
    sb = draw.textbbox((0, 0), sources_text, font=f_sources)
    if foot_x0 + S(14) + (sb[2] - sb[0]) > foot_x1 - S(12):
        raise ValueError("Footer sources text overflows right edge")
    src_h = sb[3] - sb[1]
    draw.text((foot_x0 + S(14), row2_cy - src_h // 2 - sb[1]), sources_text, font=f_sources, fill=TEXT_MUTED)

    # Downsample to 1024x1024 with LANCZOS and save as optimized whole PNG
    final_img = img.resize((FINAL_SIZE, FINAL_SIZE), Image.Resampling.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    final_img.save(out_path, format="PNG", optimize=True)


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "entry.png"
    render_image(out_path)
    size_bytes = out_path.stat().st_size
    print(f"Wrote {out_path} ({FINAL_SIZE}x{FINAL_SIZE}, {size_bytes:,} bytes)")


if __name__ == "__main__":
    main()
