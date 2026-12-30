#!/usr/bin/env python3
"""Render the GaborSight social-preview SVGs with WSL/Linux headless Chromium.

The script:
  * verifies the provenance asset hashes and the open Noto font families;
  * opens each SVG directly in Chromium at 1280x640, DPR 1;
  * verifies no text is clipped or colliding and all embedded images exist;
  * writes an optimized true-color PNG and enforces the 900 KiB budget;
  * emits 640x320 / 320x160 QA thumbnails when --checks-dir is given;
  * writes the side-by-side comparison WebP when all three covers exist.

Run in WSL/Linux from the workspace root:
  python3 -B tools/branding/render.py --strict
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import subprocess
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs" / "branding" / "source"
ASSETS = SOURCE / "assets"
SOCIAL = ROOT / "docs" / "branding" / "social"
PREVIEWS = ROOT / "docs" / "branding" / "previews"

WIDTH, HEIGHT = 1280, 640
BUDGET_BYTES = 900 * 1024
HARD_BYTES = 1024 * 1024
COVERS = [
    ("science", "gaborsight-science.png"),
    ("lab", "gaborsight-lab.png"),
    ("workspace", "gaborsight-workspace.png"),
]


def main() -> None:
    args = parse_args()
    args.source_dir = resolve(args.source_dir)
    args.out_dir = resolve(args.out_dir)
    if args.checks_dir:
        args.checks_dir = resolve(args.checks_dir)
    if args.report:
        args.report = resolve(args.report)
    verify_fonts()
    verify_provenance()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    names = args.only or [name for name, _ in COVERS]
    report = {"chromium": None, "covers": {}}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            args=["--force-color-profile=srgb", "--disable-lcd-text"],
        )
        report["chromium"] = browser.version
        try:
            context = browser.new_context(
                viewport={"width": WIDTH, "height": HEIGHT},
                device_scale_factor=1,
                color_scheme="no-preference",
            )
            page = context.new_page()
            errors: list[str] = []
            page.on(
                "console",
                lambda msg: errors.append(msg.text) if msg.type == "error" else None,
            )
            page.on("pageerror", lambda err: errors.append(str(err)))
            for name in names:
                svg = args.source_dir / f"{name}.svg"
                if not svg.exists():
                    if args.strict:
                        raise SystemExit(f"missing SVG source: {svg}")
                    print(f"skip {name}: no {svg}")
                    continue
                errors.clear()
                info = render_one(page, svg, args.out_dir, name)
                if errors:
                    raise SystemExit(f"{name}: browser errors: {errors}")
                report["covers"][name] = info
                print(
                    f"{name}: {info['size']} {info['bytes']} bytes "
                    f"({info['bytes'] / 1024:.1f} KiB), text ok={info['text_ok']}"
                )
                if args.strict and (not info["budget_ok"] or not info["text_ok"]):
                    raise SystemExit(
                        f"{name}: strict validation failed "
                        f"(budget_ok={info['budget_ok']}, text_ok={info['text_ok']})"
                    )
            context.close()
        finally:
            browser.close()
    if args.checks_dir:
        write_thumbnails(args.out_dir, names, args.checks_dir)
        write_checks(names, args.checks_dir)
    if not args.no_compare and all(
        (SOCIAL / filename).exists() for _, filename in COVERS
    ):
        write_comparison(args.checks_dir)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=SOURCE)
    parser.add_argument("--out-dir", type=Path, default=SOCIAL)
    parser.add_argument(
        "--only",
        nargs="*",
        choices=["science", "lab", "workspace"],
        help="render only these covers",
    )
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--no-compare", action="store_true")
    parser.add_argument("--checks-dir", type=Path)
    parser.add_argument("--report", type=Path)
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def verify_fonts() -> None:
    checks = [
        ("Noto Sans:style=Regular", "Noto Sans"),
        ("Noto Sans:style=SemiBold", "Noto Sans"),
        ("Noto Sans:style=Bold", "Noto Sans"),
        ("Noto Serif:style=Bold", "Noto Serif"),
        ("Noto Sans Mono:style=Regular", "Noto Sans Mono"),
    ]
    for spec, expected in checks:
        result = subprocess.run(
            ["fc-match", "-f", "%{family}", spec],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or expected not in result.stdout:
            raise SystemExit(
                f"required open font not found: {spec} "
                f"(fc-match returned {result.stdout.strip()!r})"
            )
    print("fonts: Noto Sans, Noto Serif, Noto Sans Mono available")


def verify_provenance() -> None:
    manifest_path = ASSETS / "provenance.json"
    if not manifest_path.exists():
        raise SystemExit(f"missing provenance manifest: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for name, entry in manifest.get("assets", {}).items():
        path = ASSETS / name
        if not path.exists():
            raise SystemExit(f"missing provenance asset: {path}")
        if sha256(path) != entry["sha256"]:
            raise SystemExit(
                f"asset hash mismatch: {path} (run regenerate_assets.py and "
                "review the change before rendering)"
            )
        if "size" in entry and path.suffix == ".png":
            with Image.open(path) as image:
                if list(image.size) != entry["size"]:
                    raise SystemExit(f"asset size mismatch: {path}")
    print(f"assets: {len(manifest.get('assets', {}))} provenance hashes verified")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def render_one(page, svg: Path, out_dir: Path, name: str) -> dict:
    page.goto(svg.resolve().as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(350)
    audit = page.evaluate(
        """
        () => {
          const texts = Array.from(document.querySelectorAll('text')).map(el => {
            const r = el.getBoundingClientRect();
            return {
              text: (el.textContent || '').slice(0, 80),
              x: r.x, y: r.y, w: r.width, h: r.height,
              font: getComputedStyle(el).fontFamily,
              size: getComputedStyle(el).fontSize
            };
          });
          const images = Array.from(document.querySelectorAll('image')).map(el => {
            const r = el.getBoundingClientRect();
            return {href: el.getAttribute('href'), x: r.x, y: r.y, w: r.width, h: r.height};
          });
          return {
            scrollWidth: document.documentElement.scrollWidth,
            scrollHeight: document.documentElement.scrollHeight,
            viewport: [innerWidth, innerHeight],
            texts, images
          };
        }
        """
    )
    violations = []
    for box in audit["texts"]:
        if (
            box["x"] < 28
            or box["y"] < 24
            or box["x"] + box["w"] > WIDTH - 28
            or box["y"] + box["h"] > HEIGHT - 24
        ):
            violations.append(box)
    overlaps = text_overlaps(audit["texts"])
    missing_images = [
        image["href"]
        for image in audit["images"]
        if not image["href"] or not (svg.parent / image["href"]).resolve().exists()
    ]
    raster = page.screenshot(
        clip={"x": 0, "y": 0, "width": WIDTH, "height": HEIGHT},
        omit_background=False,
    )
    image = Image.open(io.BytesIO(raster)).convert("RGB")
    if image.size != (WIDTH, HEIGHT):
        raise SystemExit(f"{name}: unexpected screenshot size {image.size}")
    if out_dir.resolve() == SOCIAL.resolve():
        png_path = SOCIAL / dict(COVERS)[name]
    else:
        png_path = out_dir / f"{name}.png"
    png_path.parent.mkdir(parents=True, exist_ok=True)
    # Lossless recompression via Pillow usually saves 5-15% over Chromium's PNG.
    buffer = io.BytesIO()
    image.save(buffer, format="PNG", optimize=True)
    data = buffer.getvalue()
    if len(data) > len(raster):
        data = raster
    if len(data) > HARD_BYTES:
        raise SystemExit(
            f"{name}: PNG is {len(data)} bytes, over the 1 MiB GitHub limit"
        )
    png_path.write_bytes(data)
    return {
        "path": (
            str(png_path.relative_to(ROOT))
            if png_path.is_relative_to(ROOT)
            else str(png_path)
        ),
        "size": list(image.size),
        "bytes": len(data),
        "budget_ok": len(data) <= BUDGET_BYTES,
        "hard_limit_ok": len(data) <= HARD_BYTES,
        "text_count": len(audit["texts"]),
        "image_count": len(audit["images"]),
        "missing_images": missing_images,
        "text_ok": (
            len(violations) == 0
            and len(overlaps) == 0
            and len(missing_images) == 0
        ),
        "text_violations": violations,
        "text_overlaps": overlaps,
        "embedded_images": audit["images"],
        "fonts": sorted({box["font"] for box in audit["texts"]}),
        "scroll": [audit["scrollWidth"], audit["scrollHeight"]],
        "viewport": audit["viewport"],
    }


def text_overlaps(texts: list[dict]) -> list[dict]:
    """Report real text collisions after trimming generous SVG line boxes."""
    boxes = []
    for box in texts:
        if not box["text"].strip():
            continue
        pad_x = min(2.0, box["w"] * 0.04)
        pad_y = box["h"] * 0.18
        boxes.append(
            {
                "text": box["text"],
                "x": box["x"] + pad_x,
                "y": box["y"] + pad_y,
                "w": max(0.0, box["w"] - 2 * pad_x),
                "h": max(0.0, box["h"] - 2 * pad_y),
            }
        )
    overlaps = []
    for i, a in enumerate(boxes):
        for b in boxes[i + 1 :]:
            x = max(a["x"], b["x"])
            y = max(a["y"], b["y"])
            w = min(a["x"] + a["w"], b["x"] + b["w"]) - x
            h = min(a["y"] + a["h"], b["y"] + b["h"]) - y
            if w > 2.0 and h > 2.0:
                overlaps.append(
                    {"a": a["text"], "b": b["text"], "area": round(w * h, 1)}
                )
    return overlaps


def write_thumbnails(out_dir: Path, names: list[str], checks_dir: Path) -> None:
    checks_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        path = (
            SOCIAL / dict(COVERS)[name]
            if out_dir.resolve() == SOCIAL.resolve()
            else out_dir / f"{name}.png"
        )
        if not path.exists():
            continue
        image = Image.open(path).convert("RGB")
        for width in (640, 320):
            height = width // 2
            thumb = image.resize((width, height), Image.Resampling.LANCZOS)
            thumb.save(checks_dir / f"{name}-{width}x{height}.png", optimize=True)


def write_checks(names: list[str], checks_dir: Path) -> None:
    """Write a contact sheet of the requested thumbnail sizes for visual QA."""
    rows = []
    present = [name for name in names if (SOCIAL / dict(COVERS)[name]).exists()]
    if not present:
        return
    for name in present:
        image = Image.open(SOCIAL / dict(COVERS)[name]).convert("RGB")
        row = [image.resize((640, 320), Image.Resampling.LANCZOS)]
        row.append(image.resize((320, 160), Image.Resampling.LANCZOS))
        rows.append((name, row))
    checks_dir.mkdir(parents=True, exist_ok=True)
    if len(present) == 1:
        row = rows[0][1]
        sheet = Image.new("RGB", (640 + 20 + 320, 320), "#1B2430")
        sheet.paste(row[0], (0, 0))
        sheet.paste(row[1], (660, 80))
        sheet.save(checks_dir / "size-check.webp", quality=92)
        return
    cell_w = 640 + 16 + 320
    cell_h = 320 + 16
    sheet = Image.new(
        "RGB", (cell_w * 2 + 32, cell_h * ((len(rows) + 1) // 2) + 16), "#1B2430"
    )
    for index, (_, row) in enumerate(rows):
        col = index % 2
        line = index // 2
        x = 16 + col * (cell_w + 16)
        y = 16 + line * cell_h
        sheet.paste(row[0], (x, y))
        sheet.paste(row[1], (x + 640 + 16, y + 80))
    sheet.save(checks_dir / "size-check.webp", quality=92)


def write_comparison(checks_dir: Path | None) -> None:
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    covers = [
        Image.open(SOCIAL / filename).convert("RGB") for _, filename in COVERS
    ]
    tile_w, tile_h = 640, 320
    gap, margin = 24, 32
    width = margin * 2 + tile_w * 3 + gap * 2
    height = margin * 2 + tile_h
    sheet = Image.new("RGB", (width, height), "#1B2430")
    for index, cover in enumerate(covers):
        tile = cover.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        sheet.paste(tile, (margin + index * (tile_w + gap), margin))
    sheet.save(PREVIEWS / "comparison.webp", quality=90, method=6)
    if checks_dir:
        checks_dir.mkdir(parents=True, exist_ok=True)
        sheet.save(checks_dir / "comparison.png", optimize=True)


if __name__ == "__main__":
    main()
