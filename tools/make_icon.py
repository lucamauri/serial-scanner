# Copyright (C) 2026 Luca Mauri
# SPDX-License-Identifier: GPL-3.0-or-later
# Free software under the GNU GPL, version 3 or (at your option) any later
# version, WITHOUT ANY WARRANTY. See the LICENSE file in the repository root.
"""Generate the page icons (apple-touch-icon.png and favicon-32.png).

The icons are committed, so this script only needs to run again if the
design changes. It needs Pillow (pip install pillow); the page itself
does not depend on Python at all.

Usage (from the repository root):
    python3 tools/make_icon.py

Design: a white "label" with barcode bars, framed by the same yellow
targeting corners the live scanner shows, on a blue gradient matching the
page's accent colour (#0b5fff).

Notes on iPhone home-screen icons:
- iOS wants a PNG (SVG is ignored for apple-touch-icon); 180x180 px is the
  size used by current iPhones.
- The image must be a full, opaque square: iOS rounds the corners itself,
  and transparent pixels would turn black.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SS = 4                      # supersampling: draw 4x larger, then shrink = smooth edges
SIZE = 180 * SS

BLUE_TOP = (40, 120, 255)   # gradient top (slightly lighter than the accent)
BLUE_BOT = (8, 70, 200)     # gradient bottom (slightly darker)
YELLOW = (255, 214, 10)     # #ffd60a, the live-scan targeting frame colour
INK = (27, 31, 36)          # #1b1f24, the page text colour


def s(v):
    """Convert a coordinate given for the 180 px icon to the supersampled canvas."""
    return round(v * SS)


def draw_icon():
    img = Image.new("RGB", (SIZE, SIZE))
    d = ImageDraw.Draw(img)

    # 1. Background: vertical gradient, one line at a time.
    for y in range(SIZE):
        t = y / (SIZE - 1)
        d.line([(0, y), (SIZE, y)],
               fill=tuple(round(a + (b - a) * t) for a, b in zip(BLUE_TOP, BLUE_BOT)))

    # 2. White label in the middle.
    lx0, ly0, lx1, ly1 = 38, 52, 142, 128
    d.rounded_rectangle([s(lx0), s(ly0), s(lx1), s(ly1)], radius=s(9), fill="white")

    # 3. Barcode bars. Widths (in icon pixels) alternate bar/gap and are
    #    fixed, so the icon is the same every time the script runs.
    pattern = [3, 2, 1.5, 2, 4, 1.5, 1.5, 2, 3, 1.5, 1.5, 3, 4, 2, 1.5, 1.5,
               3, 2, 1.5, 2, 4, 1.5, 2, 1.5, 3]
    total = sum(pattern)
    x = lx0 + (lx1 - lx0 - total) / 2            # centre the bars on the label
    for i, w in enumerate(pattern):
        if i % 2 == 0:                           # even index = bar, odd = gap
            d.rectangle([s(x), s(ly0 + 12), s(x + w) - 1, s(ly1 - 22)], fill=INK)
        x += w
    # Small "digits" line under the bars, suggesting the printed serial.
    d.rounded_rectangle([s(lx0 + 22), s(ly1 - 15), s(lx1 - 22), s(ly1 - 10)],
                        radius=s(2.5), fill=(150, 156, 164))

    # 4. Yellow targeting corners around the label (like the live scanner).
    fx0, fy0, fx1, fy1 = 24, 38, 156, 142        # frame box
    arm, th = 22, 7                              # corner arm length and thickness
    for cx, cy, dx, dy in [(fx0, fy0, 1, 1), (fx1, fy0, -1, 1),
                           (fx0, fy1, 1, -1), (fx1, fy1, -1, -1)]:
        # horizontal arm
        d.rounded_rectangle(sorted_box(cx, cy, cx + dx * arm, cy + dy * th),
                            radius=s(th / 2), fill=YELLOW)
        # vertical arm
        d.rounded_rectangle(sorted_box(cx, cy, cx + dx * th, cy + dy * arm),
                            radius=s(th / 2), fill=YELLOW)

    # 5. Red scan line across the label (the "laser").
    d.rounded_rectangle([s(30), s(88.5), s(150), s(91.5)], radius=s(1.5),
                        fill=(255, 69, 58))
    return img


def sorted_box(x0, y0, x1, y1):
    """Pillow needs top-left before bottom-right; corners point in 4 directions."""
    return [s(min(x0, x1)), s(min(y0, y1)), s(max(x0, x1)), s(max(y0, y1))]


if __name__ == "__main__":
    big = draw_icon()
    big.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png", optimize=True)
    big.resize((32, 32), Image.LANCZOS).save(ROOT / "favicon-32.png", optimize=True)
    print("Wrote apple-touch-icon.png and favicon-32.png")
