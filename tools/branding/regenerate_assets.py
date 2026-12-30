#!/usr/bin/env python3
"""Rebuild the raster provenance assets used by the GaborSight social previews.

Sources are fixed public commits:
  Science 9687f4c82bc9e3dfa822293c0aaa899fa19de201 (0.6.0 release source)
  Lab     12fa03529962718606214f534bcd47a3a263fad4 (0.6.0 candidate)

The Science sampler is compiled inside a temporary export of the Science
repository, so the stimulus pixels are produced by Science's public Gabor API.
Lab images are cropped from screenshots already checked in at the fixed Lab
commit (synthetic headless Chromium data, no personal information).

Run in WSL/Linux from the workspace root:
  python3 -B tools/branding/regenerate_assets.py
Use --science-repo / --lab-repo when the sibling checkouts live elsewhere.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

SCIENCE_COMMIT = "9687f4c82bc9e3dfa822293c0aaa899fa19de201"
LAB_COMMIT = "12fa03529962718606214f534bcd47a3a263fad4"
ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "docs" / "branding" / "source" / "assets"

# Diverging Gabor colormap over normalized linear light [0.3, 0.7].
# Midpoint is a deep slate close to the cover field so the stimulus aperture
# reads as a specimen plate, not as a white box pasted on the cover.
COLORMAP = [
    (0.00, (10, 92, 104)),
    (0.28, (28, 156, 161)),
    (0.50, (23, 52, 74)),
    (0.72, (216, 148, 55)),
    (1.00, (244, 199, 102)),
]
BAYER4 = np.array(
    [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]],
    dtype=np.float64,
)


def main() -> None:
    args = parse_args()
    ASSETS.mkdir(parents=True, exist_ok=True)
    science_repo = args.science_repo or default_repo("gaborsight-science")
    lab_repo = args.lab_repo or default_repo("gaborsight-lab")
    if not (science_repo / ".git").exists():
        raise SystemExit(f"missing Science git checkout: {science_repo}")
    if not (lab_repo / ".git").exists():
        raise SystemExit(f"missing Lab git checkout: {lab_repo}")
    with tempfile.TemporaryDirectory(prefix="gs-branding-assets-") as tmp:
        tmp_path = Path(tmp)
        science = export_repo(science_repo, SCIENCE_COMMIT, tmp_path / "science")
        sampler_src = ROOT / "tools" / "branding" / "science_sampler"
        sampler_dst = science / "examples" / "branding_sampler"
        sampler_dst.mkdir(parents=True, exist_ok=True)
        for name in ("main.mbt", "moon.pkg"):
            shutil.copy2(sampler_src / name, sampler_dst / name)
        gabor_text = run_moon(
            science, ["run", "examples/branding_sampler", "--target", "native"]
        )
        gabor_meta = render_gabor_assets(gabor_text)
        curve_text = run_moon(
            science, ["run", "examples/weibull_curves", "--target", "native"]
        )
        curve_meta = write_weibull_csv(curve_text)
    lab_meta = render_lab_crops(lab_repo)
    manifest = {
        "schema": "gaborsight-branding-assets-v1",
        "science_commit": SCIENCE_COMMIT,
        "lab_commit": LAB_COMMIT,
        "generator": "tools/branding/regenerate_assets.py",
        "science_sampler": "tools/branding/science_sampler/main.mbt",
        "colormap": [
            {"position": p, "rgb": list(rgb)} for p, rgb in COLORMAP
        ],
        "assets": {**gabor_meta, **curve_meta, **lab_meta},
    }
    (ASSETS / "provenance.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"wrote {len(manifest['assets'])} assets to {relative(ASSETS)}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--science-repo", type=Path)
    parser.add_argument("--lab-repo", type=Path)
    return parser.parse_args()


def default_repo(name: str) -> Path:
    # A worktree at <main>/.worktrees/<slug> should read read-only siblings
    # from <main>; a normal checkout falls back to its parent directory.
    main = ROOT.parent.parent if ROOT.parent.name == ".worktrees" else ROOT
    return main / name


def export_repo(repo: Path, commit: str, dest: Path) -> Path:
    dest.mkdir(parents=True, exist_ok=True)
    archive = dest.parent / "source.tar"
    with archive.open("wb") as handle:
        result = subprocess.run(
            ["git", "-C", str(repo), "archive", commit],
            stdout=handle,
            stderr=subprocess.PIPE,
            text=True,
        )
    if result.returncode != 0:
        raise SystemExit(
            f"git archive {repo}@{commit} failed: {result.stderr.strip()}"
        )
    with tarfile.open(archive, "r:") as tar:
        tar.extractall(dest, filter="data")
    archive.unlink()
    return dest


def run_moon(cwd: Path, args: list[str]) -> str:
    result = subprocess.run(
        ["moon", *args],
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=600,
    )
    if result.returncode != 0:
        raise SystemExit(
            f"moon {' '.join(args)} failed ({result.returncode}):\n"
            f"{result.stderr[-4000:]}"
        )
    if not result.stdout.strip():
        raise SystemExit(f"moon {' '.join(args)} produced no output")
    return result.stdout


def render_gabor_assets(text: str) -> dict:
    tiles: dict[str, np.ndarray] = {}
    sizes: dict[str, int] = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            continue
        name = parts[0]
        values = [float(item) for item in parts[1:]]
        if name not in tiles:
            tiles[name] = []
            sizes[name] = len(values)
        if len(values) != sizes[name]:
            raise SystemExit(f"inconsistent row width for {name}")
        tiles[name].append(values)
    expected = [
        "science-gabor-2cpd-0deg",
        "science-gabor-4cpd-90deg",
        "science-gabor-2p5cpd-30deg",
    ]
    if list(tiles.keys()) != expected:
        raise SystemExit(f"unexpected Gabor tiles: {list(tiles.keys())}")
    manifest = {}
    for name in expected:
        data = np.asarray(tiles[name], dtype=np.float64)
        if data.ndim != 2 or data.shape[0] != data.shape[1]:
            raise SystemExit(f"{name}: expected square tile, got {data.shape}")
        if not np.isfinite(data).all() or data.min() < 0 or data.max() > 1:
            raise SystemExit(f"{name}: invalid linear light samples")
        rgb = colorize_linear_light(data)
        path = ASSETS / f"{name}.png"
        Image.fromarray(rgb, "RGB").save(path, optimize=True)
        manifest[path.name] = {
            "role": "science-stimulus",
            "size": [int(data.shape[1]), int(data.shape[0])],
            "shape": list(data.shape),
            "linear_min": round(float(data.min()), 6),
            "linear_max": round(float(data.max()), 6),
            "sha256": sha256(path),
        }
    return manifest


def colorize_linear_light(light: np.ndarray) -> np.ndarray:
    # The sampled Gabor contrast is 0.4 around linear background 0.5.
    t = np.clip((light - 0.3) / 0.4, 0.0, 1.0)
    positions = np.array([p for p, _ in COLORMAP])
    colors = np.array([rgb for _, rgb in COLORMAP], dtype=np.float64)
    flat = t.ravel()
    rgb = np.stack(
        [np.interp(flat, positions, colors[:, channel]) for channel in range(3)],
        axis=1,
    )
    # Deterministic ordered dither at +/-0.5 LSB keeps the wide Gaussian
    # gradient from banding once reduced to 8-bit PNG.
    yy, xx = np.mgrid[0 : light.shape[0], 0 : light.shape[1]]
    threshold = (BAYER4[yy % 4, xx % 4].ravel() + 0.5) / 16.0 - 0.5
    rgb = np.clip(np.rint(rgb + threshold[:, None]), 0, 255).astype(np.uint8)
    return rgb.reshape(light.shape[0], light.shape[1], 3)


def write_weibull_csv(text: str) -> dict:
    rows = []
    for line in text.splitlines():
        if not line.startswith("curve_probability "):
            continue
        fields = dict(token.split("=", 1) for token in line.split()[1:])
        if fields["label"] != "baseline":
            continue
        rows.append(
            (
                float(fields["level"]),
                float(fields["probability"]),
            )
        )
    if len(rows) != 101:
        raise SystemExit(f"expected 101 baseline Weibull points, got {len(rows)}")
    path = ASSETS / "science-weibull-baseline.csv"
    payload = "level,probability\n" + "".join(
        f"{level:.2f},{probability:.12g}\n" for level, probability in rows
    )
    path.write_text(payload, encoding="ascii")
    return {
        path.name: {
            "role": "science-weibull-curve",
            "rows": len(rows),
            "curve": "baseline T=0.40 slope=2.0 guess=0.5 lapse=0.02",
            "source_example": "examples/weibull_curves",
            "sha256": sha256(path),
        }
    }


def render_lab_crops(lab_repo: Path) -> dict:
    cards = image_from_git(
        lab_repo, LAB_COMMIT, "docs/images/preview/swapped.webp"
    ).crop((276, 350, 1164, 690))
    staircase = image_from_git(
        lab_repo, LAB_COMMIT, "docs/images/history/history-detail-1440.webp"
    ).crop((534, 535, 1380, 862))
    return write_crops(
        {
            "lab-preview-cards.png": (
                cards,
                "Lab 2IFC three-target preview card row; synthetic data",
                "docs/images/preview/swapped.webp crop (276,350,1164,690)",
            ),
            "lab-history-staircase.png": (
                staircase,
                "Lab history detail staircase chart; synthetic data",
                "docs/images/history/history-detail-1440.webp crop (534,535,1380,862)",
            ),
        }
    )


def image_from_git(repo: Path, commit: str, path: str) -> Image.Image:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{commit}:{path}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode != 0:
        raise SystemExit(
            f"git show {commit}:{path} failed: "
            f"{result.stderr.decode('utf-8', 'replace').strip()}"
        )
    image = Image.open(io.BytesIO(result.stdout)).convert("RGB")
    return image


def write_crops(crops: dict) -> dict:
    manifest = {}
    for name, (image, role, source) in crops.items():
        path = ASSETS / name
        image.save(path, optimize=True)
        manifest[name] = {
            "role": role,
            "size": [image.width, image.height],
            "source": source,
            "sha256": sha256(path),
        }
    return manifest


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


if __name__ == "__main__":
    main()
