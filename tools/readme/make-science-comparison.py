#!/usr/bin/env python3
"""Compose the Science README comparison figure from examples/gabor output.

Usage:
  moon -C gaborsight-science run examples/gabor --target native > /tmp/gabor.txt
  python3 tools/readme/make-science-comparison.py /tmp/gabor.txt OUT.webp

Input: text stream from the fixed `examples/gabor` example (66,564 samples).
Output: lossless WebP, 876x1200, 3x nearest-neighbour sample panels.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager

source = Path(sys.argv[1])
out = Path(sys.argv[2])

PAPER = (243, 240, 231)
SURFACE = (255, 253, 249)
INK = (16, 24, 38)
MUTED = (79, 93, 100)
PRIMARY = (21, 93, 82)
AMBER = (231, 163, 60)
BORDER = (216, 209, 193)

W, H = 129, 129
names = ["x", "y", "oblique", "flat"]
grids = {n: [0.0] * (W * H) for n in names}
header = None
for line in source.read_text(encoding="utf-8").splitlines():
    parts = line.split()
    if parts[0] == "field":
        header = parts
        continue
    if len(parts) != 4 or parts[0] not in grids:
        continue
    name, x, y, linear = parts[0], float(parts[1]), float(parts[2]), float(parts[3])
    col = round(x * 64 + 64)
    row = 64 - round(y * 64)
    grids[name][row * W + col] = linear
assert header == ["field", "x_deg", "y_deg", "linear"], header
for n in names:
    assert all(0.0 <= v <= 1.0 for v in grids[n])

def font(size, bold=False):
    return ImageFont.truetype(
        font_manager.findfont("DejaVu Sans:bold" if bold else "DejaVu Sans"), size)

scale = 3
pw, ph = W * scale, H * scale
margin = 36
gap = 30
label_h = 78
header_h = 106
footer_h = 98
img_w = margin * 2 + pw * 2 + gap
img_h = header_h + label_h * 2 + ph * 2 + gap + footer_h + margin
img = Image.new("RGB", (img_w, img_h), PAPER)
d = ImageDraw.Draw(img)

d.text((margin, 22), "GaborSight Science · examples/gabor", font=font(34, True), fill=INK)
d.text((margin, 66), "One 2 cpd carrier: direction θ, phase φ and contrast vary",
       font=font(21), fill=MUTED)

labels = [
    ("x", "A · θ = 0° · φ = 0°", "vertical stripes · centre L = 0.7"),
    ("y", "B · θ = 90° · φ = 0°", "horizontal stripes · centre L = 0.7"),
    ("oblique", "C · θ = 30° · φ = 60°", "diagonal · centre L = 0.6"),
    ("flat", "D · contrast C = 0 (control)", "uniform background · L = 0.5"),
]
for n, (name, title, sub) in enumerate(labels):
    col, row = n % 2, n // 2
    x0 = margin + col * (pw + gap)
    y0 = header_h + row * (label_h + ph + gap)
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + label_h - 10], radius=10,
                        fill=SURFACE, outline=BORDER, width=2)
    d.rectangle([x0, y0, x0 + 8, y0 + label_h - 10], fill=AMBER)
    d.text((x0 + 20, y0 + 8), title, font=font(22, True), fill=PRIMARY)
    d.text((x0 + 20, y0 + 42), sub, font=font(18), fill=INK)
    values = bytes(max(0, min(255, round(v * 255))) for v in grids[name])
    panel = Image.frombytes("L", (W, H), values).resize(
        (pw, ph), Image.Resampling.NEAREST).convert("RGB")
    px, py = x0, y0 + label_h
    d.rectangle([px - 2, py - 2, px + pw + 1, py + ph + 1], outline=BORDER, width=2)
    img.paste(panel, (px, py))

d.text((margin, img_h - footer_h + 4),
       "2 cpd · σu 0.5° · σv 0.25° · background L 0.5 · 129×129 at 1/64°",
       font=font(18), fill=MUTED)
d.text((margin, img_h - footer_h + 32),
       "Grey = round(255 × L) for reading, not sRGB output · shown 3× nearest",
       font=font(18), fill=MUTED)
d.text((margin, img_h - footer_h + 60),
       "Source: examples/gabor/main.mbt · 66,564 samples verified by validation/gabor.py",
       font=font(17), fill=PRIMARY)

img.save(out, format="WEBP", lossless=True, method=6)
print(f"wrote {out} {img.size} {out.stat().st_size} bytes")
