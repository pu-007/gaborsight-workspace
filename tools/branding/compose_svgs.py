#!/usr/bin/env python3
"""Compose the editable GaborSight social-preview SVG sources.

The SVG files written here are the canonical design sources. They embed only
local provenance assets from docs/branding/source/assets and use open Noto
fonts installed on the build machine; no network resources are referenced.

Usage (from the workspace root, WSL/Linux):
  python3 -B tools/branding/compose_svgs.py --direction split
  python3 -B tools/branding/compose_svgs.py --direction dark --only science \
      --out-dir docs/branding/source/_explorations
"""

from __future__ import annotations

import argparse
import csv
import html
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "docs" / "branding" / "source" / "assets"

WIDTH, HEIGHT = 1280, 640

PAPER = "#F3F0E7"
INK = "#101826"
INK_DEEP = "#0C1320"
INK_PANEL = "#16283A"
CREAM = "#F5F1E6"
GREEN = "#155D52"
GREEN_DEEP = "#142F34"
RUST = "#B5582D"
TEAL = "#2FB5B2"
AMBER = "#E7A33C"
AMBER_LIGHT = "#F4C766"
MUTED_PAPER = "#526562"
MUTED_INK = "#94A9B7"
HAIR_PAPER = "#C9C5B8"
HAIR_INK = "#334354"

SPLIT_X = 452  # paper column width in the chosen split-field layout


def asset_href(name: str, out_dir: Path) -> str:
    path = os.path.relpath(ASSETS / name, start=out_dir).replace(os.sep, "/")
    return html.escape(path, quote=True)


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def svg_open(title: str, desc: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'width="{WIDTH}" height="{HEIGHT}" role="img" '
        'aria-labelledby="cover-title cover-desc">\n'
        f'  <title id="cover-title">{esc(title)}</title>\n'
        f'  <desc id="cover-desc">{esc(desc)}</desc>\n'
        "  <defs>\n"
        "    <style>\n"
        "      text { font-family: 'Noto Sans', sans-serif; }\n"
        "      .serif { font-family: 'Noto Serif', serif; }\n"
        "      .mono { font-family: 'Noto Sans Mono', monospace; }\n"
        "      .tile { image-rendering: auto; }\n"
        "    </style>\n"
        "    <pattern id=\"grid\" width=\"64\" height=\"64\" patternUnits=\"userSpaceOnUse\">\n"
        f"      <path d=\"M 64 0 L 0 0 0 64\" fill=\"none\" stroke=\"{CREAM}\" stroke-opacity=\"0.055\" stroke-width=\"1\"/>\n"
        "    </pattern>\n"
        + brand_mark_defs()
        + "  </defs>\n"
    )


def brand_mark_defs() -> str:
    return (
        '    <clipPath id="mark-clip"><circle cx="18" cy="18" r="18"/></clipPath>\n'
        '    <g id="brand-mark">\n'
        '      <g clip-path="url(#mark-clip)">\n'
        f'        <rect width="36" height="36" fill="{INK}"/>\n'
        f'        <rect x="3.2" y="9.5" width="3.1" height="17" rx="1.55" fill="{TEAL}" opacity="0.35"/>\n'
        f'        <rect x="9.1" y="6.5" width="3.6" height="23" rx="1.8" fill="{TEAL}" opacity="0.80"/>\n'
        f'        <rect x="15.4" y="4.2" width="4.2" height="27.6" rx="2.1" fill="{AMBER}"/>\n'
        f'        <rect x="22.3" y="6.5" width="3.6" height="23" rx="1.8" fill="{TEAL}" opacity="0.80"/>\n'
        f'        <rect x="28.7" y="9.5" width="3.1" height="17" rx="1.55" fill="{TEAL}" opacity="0.35"/>\n'
        "      </g>\n"
        '      <circle cx="18" cy="18" r="17.5" fill="none" stroke="' + CREAM + '" stroke-opacity="0.35"/>\n'
        "    </g>\n"
        '    <g id="brand-mark-on-paper">\n'
        '      <g clip-path="url(#mark-clip)">\n'
        f'        <rect width="36" height="36" fill="{INK}"/>\n'
        f'        <rect x="3.2" y="9.5" width="3.1" height="17" rx="1.55" fill="{TEAL}" opacity="0.40"/>\n'
        f'        <rect x="9.1" y="6.5" width="3.6" height="23" rx="1.8" fill="{TEAL}" opacity="0.88"/>\n'
        f'        <rect x="15.4" y="4.2" width="4.2" height="27.6" rx="2.1" fill="{AMBER}"/>\n'
        f'        <rect x="22.3" y="6.5" width="3.6" height="23" rx="1.8" fill="{TEAL}" opacity="0.88"/>\n'
        f'        <rect x="28.7" y="9.5" width="3.1" height="17" rx="1.55" fill="{TEAL}" opacity="0.40"/>\n'
        "      </g>\n"
        "    </g>\n"
    )


def weibull_points() -> list[tuple[float, float]]:
    path = ASSETS / "science-weibull-baseline.csv"
    with path.open(encoding="ascii", newline="") as handle:
        return [
            (float(row["level"]), float(row["probability"]))
            for row in csv.DictReader(handle)
        ]


def left_column(
    direction: str,
    role: str,
    kicker: str,
    subtitle_lines: list[str],
    meta_top: str,
    meta_bottom: str,
    slug: str,
    accent: str,
) -> str:
    """Shared paper typographic column for the split-field layout."""
    if direction == "split":
        paper, ink, muted, hair, mark = (
            PAPER,
            GREEN_DEEP,
            MUTED_PAPER,
            HAIR_PAPER,
            "brand-mark-on-paper",
        )
        rule_opacity = "0.22"
        green = GREEN
        serif_fill = GREEN
        brand_fill = ink
        mark_outline = ""
    else:
        paper, ink, muted, hair, mark = (
            INK,
            CREAM,
            MUTED_INK,
            HAIR_INK,
            "brand-mark",
        )
        rule_opacity = "0.45"
        green = TEAL
        serif_fill = CREAM
        brand_fill = CREAM
        mark_outline = ""

    role_size = {"Science": 78, "Lab": 78, "Workspace": 57}[role]
    out = []
    out.append(f'  <rect x="0" y="0" width="{SPLIT_X}" height="{HEIGHT}" fill="{paper}"/>\n')
    # Top brand lockup
    out.append(f'  <use href="#{mark}" x="56" y="40" width="36" height="36"/>\n')
    out.append(
        f'  <text x="104" y="65" font-size="22.5" font-weight="600" fill="{brand_fill}" letter-spacing="-0.5">{esc("GaborSight")}</text>\n'
    )
    out.append(
        f'  <text x="396" y="64" text-anchor="end" class="mono" font-size="11.5" fill="{green}" letter-spacing="1.1">{esc(meta_top)}</text>\n'
    )
    out.append(
        f'  <line x1="56" y1="92" x2="396" y2="92" stroke="{ink}" stroke-opacity="{rule_opacity}" stroke-width="1"/>\n'
    )
    # Kicker + display
    out.append(
        f'  <text x="56" y="152" class="mono" font-size="11.5" fill="{green}" letter-spacing="2.1">{esc(kicker)}</text>\n'
    )
    out.append(
        f'  <text x="55" y="224" font-size="56" font-weight="700" fill="{ink}" letter-spacing="-1.8">{esc("GaborSight")}</text>\n'
    )
    out.append(
        f'  <text x="55" y="{224 + role_size - 2}" class="serif" font-size="{role_size}" font-weight="700" fill="{serif_fill}" letter-spacing="-1.4">{esc(role)}</text>\n'
    )
    sub_y = 358
    for i, line in enumerate(subtitle_lines):
        out.append(
            f'  <text x="56" y="{sub_y + i * 33}" font-size="25" fill="{muted}">{esc(line)}</text>\n'
        )
    # Bottom provenance line: fixed across all covers for a shared baseline.
    bottom_rule = 500
    out.append(
        f'  <line x1="56" y1="{bottom_rule}" x2="396" y2="{bottom_rule}" stroke="{ink}" stroke-opacity="{rule_opacity}" stroke-width="1"/>\n'
    )
    out.append(
        f'  <text x="56" y="{bottom_rule + 27}" class="mono" font-size="11.5" fill="{green}">{esc(slug)}</text>\n'
    )
    out.append(
        f'  <text x="56" y="{bottom_rule + 50}" font-size="12" fill="{muted}">{esc(meta_bottom)}</text>\n'
    )
    return "".join(out)


def science_right_split(out_dir: Path) -> str:
    tiles = [
        ("science-gabor-2cpd-0deg.png", "0° · 2 cpd", "σu 0.50° · σv 0.25°"),
        ("science-gabor-4cpd-90deg.png", "90° · 4 cpd", "σu 0.34° · σv 0.22°"),
        ("science-gabor-2p5cpd-30deg.png", "30° · 2.5 cpd", "σu 0.42° · σv 0.24°"),
    ]
    out = []
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="{INK}"/>\n')
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="url(#grid)"/>\n')
    out.append(
        f'  <text x="506" y="56" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.8">FIG. 01 / GABOR STIMULI</text>\n'
    )
    out.append(
        f'  <text x="1230" y="56" text-anchor="end" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.5">SCIENCE 0.6.0</text>\n'
    )
    size = 208
    gap = 30
    start_x = SPLIT_X + 72
    top = 100
    for i, (name, label, params) in enumerate(tiles):
        x = start_x + i * (size + gap)
        href = asset_href(name, out_dir)
        out.append(f'  <clipPath id="tile-clip-{i}"><rect x="{x}" y="{top}" width="{size}" height="{size}" rx="4"/></clipPath>\n')
        out.append(
            f'  <g clip-path="url(#tile-clip-{i})"><image class="tile" href="{href}" x="{x}" y="{top}" width="{size}" height="{size}" preserveAspectRatio="xMidYMid slice"/></g>\n'
        )
        out.append(
            f'  <rect x="{x}" y="{top}" width="{size}" height="{size}" rx="4" fill="none" stroke="{CREAM}" stroke-opacity="0.20"/>\n'
        )
        out.append(
            f'  <text x="{x + size / 2}" y="{top + size + 30}" text-anchor="middle" class="mono" font-size="13" fill="{CREAM}">{esc(label)}</text>\n'
        )
        out.append(
            f'  <text x="{x + size / 2}" y="{top + size + 49}" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED_INK}">{esc(params)}</text>\n'
        )
    out.append(science_weibull_block(SPLIT_X, chart_top=392, left=506, right=1230))
    return "".join(out)


def science_weibull_block(origin_x: int, chart_top: int, left: int, right: int) -> str:
    points = weibull_points()
    x0, y0, w, h = 592, chart_top + 28, 560, 128
    y_min, y_max = 0.45, 1.0
    out = []
    out.append(
        f'  <text x="{left}" y="{chart_top + 4}" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.6">PSYCHOMETRIC FUNCTION</text>\n'
    )
    out.append(
        f'  <text x="{right}" y="{chart_top + 4}" text-anchor="end" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.3">WEIBULL / SYNTHETIC OBSERVER</text>\n'
    )
    # horizontal grid + tick labels
    for value in (0.5, 0.75, 1.0):
        y = y0 + h * (1 - (value - y_min) / (y_max - y_min))
        out.append(
            f'  <line x1="{x0}" y1="{y:.1f}" x2="{x0 + w}" y2="{y:.1f}" stroke="{CREAM}" stroke-opacity="0.11" stroke-width="1"/>\n'
        )
        out.append(
            f'  <text x="{x0 - 10}" y="{y + 3.5:.1f}" text-anchor="end" class="mono" font-size="10.5" fill="{MUTED_INK}">{value:.2f}</text>\n'
        )
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = x0 + w * value
        out.append(
            f'  <line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 + h}" stroke="{CREAM}" stroke-opacity="0.07" stroke-width="1"/>\n'
        )
    for value in (0.0, 0.5, 1.0):
        x = x0 + w * value
        out.append(
            f'  <text x="{x:.1f}" y="{y0 + h + 18}" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED_INK}">{value:.1f}</text>\n'
        )
    out.append(
        f'  <line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="{CREAM}" stroke-opacity="0.35"/>\n'
    )
    out.append(
        f'  <line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="{CREAM}" stroke-opacity="0.35"/>\n'
    )
    # curve
    coords = []
    for level, prob in points:
        x = x0 + w * level
        y = y0 + h * (1 - (prob - y_min) / (y_max - y_min))
        coords.append(f"{x:.1f},{y:.1f}")
    out.append(
        f'  <polyline fill="none" stroke="{AMBER_LIGHT}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(coords)}"/>\n'
    )
    # threshold marker T=0.4
    tx = x0 + w * 0.40
    ty = y0 + h * (1 - (0.802837 - y_min) / (y_max - y_min))
    out.append(
        f'  <line x1="{tx:.1f}" y1="{y0}" x2="{tx:.1f}" y2="{y0 + h}" stroke="{MUTED_INK}" stroke-width="1" stroke-dasharray="3 4" stroke-opacity="0.8"/>\n'
    )
    out.append(
        f'  <circle cx="{tx:.1f}" cy="{ty:.1f}" r="4.5" fill="{AMBER_LIGHT}" stroke="{INK}" stroke-width="1.5"/>\n'
    )
    out.append(
        f'  <text x="{tx + 12:.1f}" y="{ty + 25:.1f}" class="mono" font-size="11" fill="{AMBER_LIGHT}">T = 0.40</text>\n'
    )
    out.append(
        f'  <text x="{x0 - 42}" y="{y0 + h / 2:.1f}" transform="rotate(-90 {x0 - 42} {y0 + h / 2:.1f})" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED_INK}">p(correct)</text>\n'
    )
    out.append(
        f'  <text x="{x0 + w / 2}" y="{y0 + h + 38}" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED_INK}">contrast</text>\n'
    )
    out.append(
        f'  <text x="{left}" y="604" class="mono" font-size="10.5" fill="{MUTED_INK}">Synthetic observer · T 0.40 · β 2.0 · γ 0.50 · δ 0.02</text>\n'
    )
    out.append(
        f'  <text x="{right}" y="604" text-anchor="end" class="mono" font-size="10.5" fill="{MUTED_INK}">examples/weibull_curves · 101 points</text>\n'
    )
    return "".join(out)


def compose_science_split(out_dir: Path) -> str:
    title = "GaborSight Science — Visual psychophysics in MoonBit"
    desc = (
        "Publication-style social preview for GaborSight Science. Left: "
        "GaborSight Science, visual psychophysics in MoonBit, v0.6.0, MIT, "
        "Native/JS/Wasm/Wasm GC. Right: three actual linear-light Gabor "
        "stimuli generated by Science 0.6.0 (commit 9687f4c) at 2 cpd 0 deg, "
        "4 cpd 90 deg and 2.5 cpd 30 deg, plus the baseline synthetic Weibull "
        "curve from examples/weibull_curves."
    )
    out = [svg_open(title, desc)]
    out.append(
        left_column(
            "split",
            "Science",
            "SCIENTIFIC LIBRARY",
            ["Visual psychophysics", "in MoonBit"],
            "v0.6.0",
            "Native · JS · Wasm · Wasm GC",
            "pu-007 / gaborsight-science",
            AMBER,
        )
    )
    out.append(science_right_split(out_dir))
    out.append("</svg>\n")
    return "".join(out)


def compose_science_dark(out_dir: Path) -> str:
    """Alternative full-bleed dark atlas direction (exploration)."""
    title = "GaborSight Science — full-bleed exploration"
    desc = (
        "Alternative full-bleed dark composition for GaborSight Science: "
        "left typography, one dominant 30-degree Gabor stimulus with two "
        "secondary orientations, and an unbounded synthetic Weibull trace."
    )
    out = [svg_open(title, desc)]
    out.append(f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="{INK}"/>\n')
    out.append(f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#grid)"/>\n')
    # left type block
    out.append('  <use href="#brand-mark" x="64" y="44" width="36" height="36"/>\n')
    out.append(
        f'  <text x="112" y="69" font-size="22.5" font-weight="600" fill="{CREAM}">GaborSight</text>\n'
    )
    out.append(
        f'  <text x="520" y="68" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.8">SCIENCE 0.6.0 / VISUAL PSYCHOPHYSICS</text>\n'
    )
    out.append(
        f'  <line x1="64" y1="104" x2="480" y2="104" stroke="{CREAM}" stroke-opacity="0.3"/>\n'
    )
    out.append(
        f'  <text x="64" y="190" class="mono" font-size="12" fill="{TEAL}" letter-spacing="2.2">SCIENTIFIC LIBRARY</text>\n'
    )
    out.append(
        f'  <text x="62" y="300" class="serif" font-size="86" font-weight="700" fill="{CREAM}" letter-spacing="-2.6">GaborSight</text>\n'
    )
    out.append(
        f'  <text x="64" y="386" class="serif" font-size="86" font-weight="700" fill="{TEAL}" letter-spacing="-2">Science</text>\n'
    )
    out.append(
        f'  <text x="64" y="446" font-size="25" fill="{MUTED_INK}">Visual psychophysics in MoonBit</text>\n'
    )
    out.append(
        f'  <text x="64" y="480" font-size="25" fill="{MUTED_INK}">Reproducible stimuli. Four targets.</text>\n'
    )
    out.append(
        f'  <line x1="64" y1="536" x2="520" y2="536" stroke="{CREAM}" stroke-opacity="0.3"/>\n'
    )
    out.append(
        f'  <text x="64" y="568" class="mono" font-size="11.5" fill="{TEAL}">v0.6.0  ·  MIT  ·  NATIVE / JS / WASM / WASM GC</text>\n'
    )
    # big hero tile
    hero = "science-gabor-2p5cpd-30deg.png"
    x, y, s = 790, 70, 340
    out.append(f'  <clipPath id="hero-clip"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="6"/></clipPath>\n')
    out.append(
        f'  <g clip-path="url(#hero-clip)"><image href="{asset_href(hero, out_dir)}" x="{x}" y="{y}" width="{s}" height="{s}" preserveAspectRatio="xMidYMid slice"/></g>\n'
    )
    out.append(
        f'  <rect x="{x}" y="{y}" width="{s}" height="{s}" rx="6" fill="none" stroke="{CREAM}" stroke-opacity="0.22"/>\n'
    )
    out.append(
        f'  <text x="{x}" y="{y + s + 28}" class="mono" font-size="13" fill="{CREAM}">30° · 2.5 cpd</text>\n'
    )
    # secondary tiles
    for i, (name, label, tx, ty) in enumerate(
        [
            ("science-gabor-2cpd-0deg.png", "0° · 2 cpd", 610, 98),
            ("science-gabor-4cpd-90deg.png", "90° · 4 cpd", 610, 290),
        ]
    ):
        sz = 150
        out.append(f'  <clipPath id="small-clip-{i}"><rect x="{tx}" y="{ty}" width="{sz}" height="{sz}" rx="4"/></clipPath>\n')
        out.append(
            f'  <g clip-path="url(#small-clip-{i})"><image href="{asset_href(name, out_dir)}" x="{tx}" y="{ty}" width="{sz}" height="{sz}" preserveAspectRatio="xMidYMid slice"/></g>\n'
        )
        out.append(
            f'  <rect x="{tx}" y="{ty}" width="{sz}" height="{sz}" rx="4" fill="none" stroke="{CREAM}" stroke-opacity="0.2"/>\n'
        )
        out.append(
            f'  <text x="{tx}" y="{ty + sz + 22}" class="mono" font-size="11.5" fill="{MUTED_INK}">{esc(label)}</text>\n'
        )
    # full-width faint curve along bottom right
    points = weibull_points()
    x0, y0, w, h = 600, 506, 610, 92
    coords = " ".join(
        f"{x0 + w * lvl:.1f},{y0 + h * (1 - (p - 0.45) / 0.55):.1f}" for lvl, p in points
    )
    out.append(
        f'  <polyline fill="none" stroke="{AMBER_LIGHT}" stroke-opacity="0.9" stroke-width="2" points="{coords}"/>\n'
    )
    out.append(
        f'  <text x="600" y="488" class="mono" font-size="11" fill="{MUTED_INK}" letter-spacing="1.6">WEIBULL / SYNTHETIC OBSERVER</text>\n'
    )
    out.append("</svg>\n")
    return "".join(out)


def lab_right_split(out_dir: Path) -> str:
    out = []
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="{INK}"/>\n')
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="url(#grid)"/>\n')
    out.append(
        f'  <text x="506" y="56" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.7">FIG. 02 / INTERACTIVE SESSION</text>\n'
    )
    out.append(
        f'  <text x="1216" y="56" text-anchor="end" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.5">SYNTHETIC DATA</text>\n'
    )
    # Real Lab 2IFC preview cards crop.
    px, py, pw = 516, 88, 700
    ph = round(pw * 340 / 888)
    out.append(f'  <clipPath id="lab-cards-clip"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12"/></clipPath>\n')
    out.append(
        f'  <g clip-path="url(#lab-cards-clip)"><image href="{asset_href("lab-preview-cards.png", out_dir)}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/></g>\n'
    )
    out.append(
        f'  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="none" stroke="{CREAM}" stroke-opacity="0.18"/>\n'
    )
    out.append(
        f'  <text x="516" y="386" class="mono" font-size="12.5" fill="{CREAM}" letter-spacing="1.3">THREE-TARGET FLANKING · 2IFC</text>\n'
    )
    out.append(
        f'  <text x="1216" y="386" text-anchor="end" class="mono" font-size="11" fill="{MUTED_INK}" letter-spacing="1.2">APP UI CROP</text>\n'
    )
    # Real Lab history staircase crop.
    cx, cy, cw = 726, 410, 486
    ch = round(cw * 327 / 846)
    out.append(f'  <clipPath id="lab-stair-clip"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10"/></clipPath>\n')
    out.append(
        f'  <g clip-path="url(#lab-stair-clip)"><image href="{asset_href("lab-history-staircase.png", out_dir)}" x="{cx}" y="{cy}" width="{cw}" height="{ch}" preserveAspectRatio="xMidYMid slice"/></g>\n'
    )
    out.append(
        f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10" fill="none" stroke="{CREAM}" stroke-opacity="0.18"/>\n'
    )
    out.append(
        f'  <text x="516" y="440" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.7">HISTORY DETAIL</text>\n'
    )
    out.append(
        f'  <text x="516" y="482" font-size="26" font-weight="600" fill="{CREAM}">Staircase &amp;</text>\n'
    )
    out.append(
        f'  <text x="516" y="514" font-size="26" font-weight="600" fill="{CREAM}">session history</text>\n'
    )
    out.append(
        f'  <text x="516" y="552" class="mono" font-size="11.5" fill="{MUTED_INK}">Local-first · JSON / CSV</text>\n'
    )
    return "".join(out)


def compose_lab_split(out_dir: Path) -> str:
    title = "GaborSight Lab — Interactive visual experiments in your browser"
    desc = (
        "Social preview for GaborSight Lab. Left: GaborSight Lab, "
        "interactive visual experiments in your browser. Right: actual "
        "headless-Chromium crops of the Lab 2IFC three-target preview "
        "(synthetic data) and the Lab history detail staircase chart "
        "from commit 12fa035."
    )
    out = [svg_open(title, desc)]
    out.append(
        left_column(
            "split",
            "Lab",
            "INTERACTIVE EXPERIMENT",
            ["Interactive visual", "experiments in", "your browser"],
            "LOCAL-FIRST",
            "MoonBit · Rabbita · Science 0.6.0",
            "pu-007 / gaborsight-lab",
            AMBER,
        )
    )
    out.append(lab_right_split(out_dir))
    out.append("</svg>\n")
    return "".join(out)


def workspace_right_split(out_dir: Path) -> str:
    out = []
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="{INK}"/>\n')
    out.append(f'  <rect x="{SPLIT_X}" y="0" width="{WIDTH - SPLIT_X}" height="{HEIGHT}" fill="url(#grid)"/>\n')
    out.append(
        f'  <text x="506" y="56" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.7">FIG. 03 / SCIENCE → LAB</text>\n'
    )
    out.append(
        f'  <text x="1230" y="56" text-anchor="end" class="mono" font-size="11.5" fill="{MUTED_INK}" letter-spacing="1.5">OPEN SOURCE / MIT</text>\n'
    )
    # Science Gabor tile on the left of the hand-off, Lab preview on the right.
    tx, ty, ts = 510, 192, 260
    lx, ly, lw = 822, 249, 400
    lh = round(lw * 340 / 888)
    out.append(f'  <clipPath id="ws-gabor-clip"><rect x="{tx}" y="{ty}" width="{ts}" height="{ts}" rx="5"/></clipPath>\n')
    out.append(
        f'  <g clip-path="url(#ws-gabor-clip)"><image href="{asset_href("science-gabor-2p5cpd-30deg.png", out_dir)}" x="{tx}" y="{ty}" width="{ts}" height="{ts}" preserveAspectRatio="xMidYMid slice"/></g>\n'
    )
    out.append(
        f'  <rect x="{tx}" y="{ty}" width="{ts}" height="{ts}" rx="5" fill="none" stroke="{CREAM}" stroke-opacity="0.20"/>\n'
    )
    out.append(f'  <clipPath id="ws-lab-clip"><rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10"/></clipPath>\n')
    out.append(
        f'  <g clip-path="url(#ws-lab-clip)"><image href="{asset_href("lab-preview-cards.png", out_dir)}" x="{lx}" y="{ly}" width="{lw}" height="{lh}" preserveAspectRatio="xMidYMid slice"/></g>\n'
    )
    out.append(
        f'  <rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="none" stroke="{CREAM}" stroke-opacity="0.18"/>\n'
    )
    # hand-off marker
    mid_y = 325
    out.append(
        f'  <line x1="780" y1="{mid_y}" x2="808" y2="{mid_y}" stroke="{AMBER}" stroke-width="1.5"/>\n'
    )
    out.append(
        f'  <polygon points="816,{mid_y} 806,{mid_y - 4.5} 806,{mid_y + 4.5}" fill="{AMBER}"/>\n'
    )
    out.append(
        f'  <text x="510" y="174" class="mono" font-size="12.5" fill="{CREAM}" letter-spacing="1.6">SCIENCE</text>\n'
    )
    out.append(
        f'  <text x="822" y="229" class="mono" font-size="12.5" fill="{CREAM}" letter-spacing="1.6">LAB</text>\n'
    )
    out.append(
        f'  <text x="510" y="482" font-size="14" fill="{CREAM}">Stimuli · geometry</text>\n'
    )
    out.append(
        f'  <text x="510" y="502" font-size="14" fill="{MUTED_INK}">Photometry · psychophysics</text>\n'
    )
    out.append(
        f'  <text x="822" y="432" font-size="14" fill="{CREAM}">2IFC · five modes</text>\n'
    )
    out.append(
        f'  <text x="822" y="452" font-size="14" fill="{MUTED_INK}">History · export</text>\n'
    )
    out.append(
        f'  <line x1="510" y1="524" x2="1230" y2="524" stroke="{CREAM}" stroke-opacity="0.16"/>\n'
    )
    out.append(
        f'  <text x="510" y="554" font-size="14.5" fill="{MUTED_INK}">Science generates the stimulus. Lab presents it,</text>\n'
    )
    out.append(
        f'  <text x="510" y="578" font-size="14.5" fill="{MUTED_INK}">records the session and exports the data.</text>\n'
    )
    return "".join(out)


def compose_workspace_split(out_dir: Path) -> str:
    title = "GaborSight — From visual science to interactive experiments"
    desc = (
        "Social preview for GaborSight Workspace. Left: GaborSight, "
        "from visual science to interactive experiments. Right: a Science "
        "Gabor stimulus feeding an actual Lab 2IFC preview crop, showing "
        "the shared open-source visual psychophysics stack."
    )
    out = [svg_open(title, desc)]
    out.append(
        left_column(
            "split",
            "Workspace",
            "OPEN-SOURCE ECOSYSTEM",
            ["From visual science", "to interactive", "experiments"],
            "OPEN SOURCE",
            "Architecture · verification · story",
            "pu-007 / gaborsight-workspace",
            AMBER,
        )
    )
    out.append(workspace_right_split(out_dir))
    out.append("</svg>\n")
    return "".join(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direction", choices=["split", "dark"], default="split")
    parser.add_argument("--only", choices=["science", "lab", "workspace"], default=None)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "docs" / "branding" / "source")
    args = parser.parse_args()
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {}
    if args.direction == "split":
        if args.only in (None, "science"):
            outputs["science.svg"] = compose_science_split(out_dir)
        if args.only in (None, "lab"):
            outputs["lab.svg"] = compose_lab_split(out_dir)
        if args.only in (None, "workspace"):
            outputs["workspace.svg"] = compose_workspace_split(out_dir)
    else:
        if args.only in (None, "science"):
            outputs["science.svg"] = compose_science_dark(out_dir)
        if args.only in (None, "lab"):
            raise SystemExit("Lab dark composition is not implemented yet")
        if args.only in (None, "workspace"):
            raise SystemExit("Workspace dark composition is not implemented yet")
    for name, content in outputs.items():
        path = out_dir / name
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} "
              f"({len(content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
