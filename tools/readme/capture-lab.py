#!/usr/bin/env python3
"""Capture the two Lab README screenshots from the built app (Linux headless).

Usage:
  python3 -B tools/readme/capture-lab.py LAB_ROOT OUT_DIR CANDIDATE_SHA

Requires: `moon build` already run in LAB_ROOT; Linux Playwright and
CHROMIUM_PATH pointing to a Linux Chromium binary. The Lab test helpers in
LAB_ROOT/tests provide the isolated server and keyboard session drivers.
"""
import json
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import expect

root = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
commit = sys.argv[3] if len(sys.argv) > 3 else "local"
out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(root / "tests"))

from browser import headless_browser  # noqa: E402
from quality_harness import (  # noqa: E402
    RESPONSES_SEVEN, calibrate, exit_fullscreen_to_history, modes, practice,
    run_session, serve,
)

OVERFLOW_JS = "() => document.documentElement.scrollWidth - window.innerWidth"


def attach_errors(page):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    return errors


def save_webp(png, webp, quality=86):
    with Image.open(png) as im:
        im.convert("RGB").save(webp, format="WEBP", quality=quality, method=6)
    return {"png_bytes": png.stat().st_size, "webp_bytes": webp.stat().st_size}


summary = {"commit": commit, "viewports": {}}
with serve(root) as origin, headless_browser() as browser:
    ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                              screen={"width": 1440, "height": 900},
                              device_scale_factor=1, color_scheme="light",
                              locale="zh-CN")
    page = ctx.new_page()
    errors = attach_errors(page)
    page.goto(origin + "/", wait_until="networkidle")
    page.wait_for_function("document.fonts.ready")
    expect(page.get_by_role("heading", name="探索视觉感知")).to_be_visible()
    expect(page.locator("#enter")).to_be_visible()
    assert page.evaluate(OVERFLOW_JS) <= 0, "home horizontal overflow"
    home_png = out / "readme-home-1440.png"
    page.screenshot(path=home_png)
    ctx.close()
    assert not errors, errors
    home = {"url": "/", "width": 1440, "height": 900, "dpr": 1,
            "color_scheme": "light", "operation": "open home; viewport screenshot"}
    home.update(save_webp(home_png, out / "readme-home-1440.webp"))
    summary["viewports"]["home"] = home

    spec = modes()["single-a"]
    ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                              screen={"width": 1440, "height": 900},
                              device_scale_factor=1, color_scheme="light",
                              locale="zh-CN", accept_downloads=True)
    page = ctx.new_page()
    errors = attach_errors(page)
    page.goto(origin + spec["url"])
    page.wait_for_function("document.fonts.ready")
    expect(page.locator("#session-phase-status")).to_have_text("尚未开始 · 请先全屏校准")
    calibrate(page, dpr=1, distance=500, card=401, use_keyboard=True)
    practice(page, spec)
    run_session(page, spec, RESPONSES_SEVEN)
    exit_fullscreen_to_history(page)
    expect(page.locator("#session-phase-status")).to_have_text("已结束")
    expect(page.locator("#session-result")).to_be_visible()
    page.evaluate("document.getElementById('session-result')?.scrollIntoView({block:'start'})")
    page.wait_for_timeout(250)
    assert page.evaluate(OVERFLOW_JS) <= 0, "result horizontal overflow"
    result_png = out / "readme-result-1440.png"
    page.screenshot(path=result_png)
    result_text = page.locator("#session-result").inner_text()
    ctx.close()
    assert not errors, errors
    result = {"url": spec["url"], "width": 1440, "height": 900, "dpr": 1,
              "color_scheme": "light",
              "operation": "calibrate 401 CSS px / 500 mm; practice; 7-valid-response session "
                           "(T,T,T,F,T,T,T); stop; exit fullscreen; scroll #session-result to top",
              "result_text_excerpt": " ".join(result_text.split())[:300]}
    result.update(save_webp(result_png, out / "readme-result-1440.webp"))
    summary["viewports"]["result"] = result

(out / "readme-capture-summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
