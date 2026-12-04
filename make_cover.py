#!/usr/bin/env python3
"""Deterministic cover generator for MonQuantum-TraderX.

Generates assets/cover.png at 2736x912 (3:1 banner) using Pillow:
a dark Monad-purple trading backdrop with a seeded (fully
deterministic) candlestick chart, quantum orbit rings, the project
title, its one-line mission, and the seven merged source names.

No randomness, no timestamps, no network: running it twice produces
byte-identical output. Pillow is a build-time tool only - the agent
itself (main.py) is pure standard library.

Usage:
    python3 make_cover.py            # writes assets/cover.png
    python3 make_cover.py out.png    # writes to out.png instead
"""
from __future__ import annotations

import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 2736, 912

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
TITLE_FONT = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
BODY_FONT = os.path.join(FONT_DIR, "DejaVuSans.ttf")
BODY_FONT_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

# Palette: deep space navy -> Monad purple -> quantum cyan/green.
BG_TOP = (10, 8, 32)
BG_BOTTOM = (38, 16, 74)
PURPLE = (131, 110, 249)      # Monad purple
PURPLE_DEEP = (88, 62, 200)
CYAN = (64, 224, 255)
GREEN = (46, 204, 143)
RED = (235, 87, 87)
GOLD = (247, 201, 72)
WHITE = (245, 246, 255)
MUTED = (178, 182, 220)
GRID = (70, 58, 130)

TITLE = "MonQuantum-TraderX"
SUBTITLE = ("Fully Functional All-in-One Monad Agent - ERC-8004 Identity - "
            "x402 Micropayments - BEAR Regime Hedging")
TAGLINE = "7 sources merged - 16 image layers - 493 raw -> 455 unique - 0 duplicate features"
SOURCES = [
    "Bearish-Bull",
    "Quantum-TraderX",
    "AI-Muse-Trading",
    "0mni-B0t",
    "sandbox-api",
    "HoneypotX",
    "WEB3-insp3ct",
]


def _lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def background(img: Image.Image) -> None:
    """Vertical gradient + faint grid."""
    px = img.load()
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        row = tuple(_lerp(BG_TOP[i], BG_BOTTOM[i], t) for i in range(3))
        for x in range(WIDTH):
            px[x, y] = row
    d = ImageDraw.Draw(img, "RGBA")
    for gx in range(0, WIDTH, 114):
        d.line([(gx, 0), (gx, HEIGHT)], fill=GRID + (60,), width=2)
    for gy in range(0, HEIGHT, 114):
        d.line([(0, gy), (WIDTH, gy)], fill=GRID + (60,), width=2)


def candlesticks(d: ImageDraw.ImageDraw) -> None:
    """Seeded deterministic candlestick series across the lower half."""
    rng = random.Random(20261204)  # fixed seed: byte-identical output
    price = 460.0
    x = 90
    while x < WIDTH - 120:
        drift = rng.uniform(-46, 40)
        open_p = price
        close_p = price + drift
        high_p = max(open_p, close_p) + rng.uniform(4, 26)
        low_p = min(open_p, close_p) - rng.uniform(4, 26)
        color = GREEN if close_p >= open_p else RED
        d.line([(x + 17, HEIGHT - int(high_p)), (x + 17, HEIGHT - int(low_p))],
               fill=color, width=5)
        top = HEIGHT - int(max(open_p, close_p))
        bottom = HEIGHT - int(min(open_p, close_p))
        d.rectangle([x, top, x + 34, max(bottom, top + 6)], fill=color)
        price = min(640.0, max(300.0, close_p))
        x += 57


def quantum_orbits(d: ImageDraw.ImageDraw, cx: int, cy: int) -> None:
    """Concentric orbit rings + nodes: the quantum motif."""
    for r, col, w in ((150, PURPLE, 6), (215, CYAN, 4), (285, PURPLE_DEEP, 4)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=GOLD)
    for angle_deg, r, col in ((30, 150, CYAN), (150, 215, GREEN),
                              (255, 285, GOLD), (330, 215, WHITE)):
        a = math.radians(angle_deg)
        nx, ny = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        d.ellipse([nx - 17, ny - 17, nx + 17, ny + 17], fill=col)


def pill(d: ImageDraw.ImageDraw, x: int, y: int, text: str,
         font: ImageFont.FreeTypeFont) -> int:
    """Draw one rounded source-name pill; return its width."""
    bbox = d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    w = tw + 52
    d.rounded_rectangle([x, y, x + w, y + 64], radius=32,
                        fill=(24, 18, 58), outline=PURPLE, width=3)
    d.text((x + 26, y + 13), text, font=font, fill=WHITE)
    return w


def build(out_path: str) -> str:
    img = Image.new("RGB", (WIDTH, HEIGHT))
    background(img)
    d = ImageDraw.Draw(img, "RGBA")

    candlesticks(d)
    quantum_orbits(d, WIDTH - 330, 300)

    title_font = ImageFont.truetype(TITLE_FONT, 148)
    sub_font = ImageFont.truetype(BODY_FONT, 46)
    tag_font = ImageFont.truetype(BODY_FONT_BOLD, 44)
    pill_font = ImageFont.truetype(BODY_FONT_BOLD, 38)

    d.text((96, 92), TITLE, font=title_font, fill=WHITE)
    d.text((100, 268), SUBTITLE, font=sub_font, fill=MUTED)
    d.text((100, 336), TAGLINE, font=tag_font, fill=GOLD)

    # Source pills: one row of four, one row of three.
    x, y = 100, 700
    for i, name in enumerate(SOURCES):
        if i == 4:
            x, y = 100, 788
        x += pill(d, x, y, name, pill_font) + 26

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    img.save(out_path, format="PNG", optimize=False)
    return out_path


def main(argv: list[str]) -> int:
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "assets", "cover.png")
    out = argv[1] if len(argv) > 1 else default
    build(out)
    print(f"cover written: {out} ({WIDTH}x{HEIGHT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
