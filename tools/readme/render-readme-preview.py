#!/usr/bin/env python3
"""Render a repository README locally with GitHub-like GFM CSS for review.

Usage:
  python3 tools/readme/render-readme-preview.py REPO_DIR README_NAME OUT_DIR LABEL

Serves REPO_DIR on loopback, renders README_NAME with markdown-it (tables
enabled), and captures desktop (900px) and mobile (390px) light/dark
screenshots plus a JSON summary. This is a local GFM approximation, not the
real GitHub renderer; record it as local preview only.
"""
import json
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from markdown_it import MarkdownIt
from PIL import Image
from playwright.sync_api import sync_playwright

repo = Path(sys.argv[1]).resolve()
readme = sys.argv[2]
out = Path(sys.argv[3]).resolve()
label = sys.argv[4] if len(sys.argv) > 4 else readme
out.mkdir(parents=True, exist_ok=True)

md = MarkdownIt("commonmark", {"html": True}).enable("table").enable("strikethrough")
body = md.render((repo / readme).read_text(encoding="utf-8"))

CSS = """
:root { color-scheme: light dark; }
body { margin: 0; background: #ffffff; color: #1f2328;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans",
    "Noto Sans CJK SC", "Microsoft YaHei", Helvetica, Arial, sans-serif;
  font-size: 16px; line-height: 1.5; }
.markdown-body { box-sizing: border-box; max-width: 900px; margin: 0 auto;
  padding: 28px 24px 48px; }
h1, h2 { font-weight: 600; line-height: 1.25; }
h1 { font-size: 2em; border-bottom: 1px solid #d1d9e0; padding-bottom: .3em; margin-bottom: .6em; }
h2 { font-size: 1.5em; border-bottom: 1px solid #d1d9e0; padding-bottom: .3em; margin-top: 1.6em; }
h3 { font-size: 1.2em; margin-top: 1.4em; }
a { color: #0969da; text-decoration: none; }
a:hover { text-decoration: underline; }
img { max-width: 100%; height: auto; }
p, li { overflow-wrap: anywhere; }
table { display: block; width: max-content; max-width: 100%; overflow: auto;
  border-collapse: collapse; margin: 1em 0; }
th, td { border: 1px solid #d1d9e0; padding: 6px 10px; vertical-align: top; }
th { background: #f6f8fa; font-weight: 600; }
code { background: #eff1f3; padding: .15em .35em; border-radius: 4px;
  font-family: ui-monospace, SFMono-Regular, Consolas, "DejaVu Sans Mono", monospace;
  font-size: 85%; }
pre { background: #f6f8fa; padding: 12px; border-radius: 6px; overflow: auto; }
pre code { background: transparent; padding: 0; font-size: 85%; }
blockquote { margin: 1em 0; padding: .2em 1em; border-left: 4px solid #d1d9e0;
  color: #59636e; background: #f6f8fa; border-radius: 0 6px 6px 0; }
blockquote p:first-child { margin-top: .5em; }
blockquote p:last-child { margin-bottom: .5em; }
hr { border: 0; border-top: 1px solid #d1d9e0; margin: 24px 0; }
@media (prefers-color-scheme: dark) {
  body { background: #0d1117; color: #e6edf3; }
  h1, h2 { border-color: #3d444d; }
  a { color: #4493f8; }
  th, td { border-color: #3d444d; }
  th { background: #151b23; }
  code, pre, blockquote { background: #151b23; }
  blockquote { color: #9198a1; border-color: #3d444d; }
  hr { border-color: #3d444d; }
}
"""

HTML = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label}</title><style>{CSS}</style></head>
<body><article class="markdown-body">{body}</article></body></html>"""


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        if self.path.split("?")[0] == "/__preview__.html":
            data = HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        super().do_GET()


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(repo)))
threading.Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"
summary = {"label": label, "readme": readme, "local_gfm_approximation": True,
           "screenshots": {}}

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for scheme in ("light", "dark"):
                for name, width, height in (("desktop", 900, 1000), ("mobile", 390, 844)):
                    ctx = browser.new_context(
                        viewport={"width": width, "height": height},
                        device_scale_factor=1, color_scheme=scheme,
                        locale="zh-CN")
                    page = ctx.new_page()
                    errors = []
                    page.on("pageerror", lambda exc: errors.append(str(exc)))
                    page.on("console", lambda msg: errors.append(msg.text)
                            if msg.type == "error" else None)
                    page.goto(origin + "/__preview__.html", wait_until="networkidle")
                    page.wait_for_function("document.fonts.ready")
                    page.wait_for_function(
                        "() => Array.from(document.images).every(i => i.complete)")
                    metrics = page.evaluate("""() => {
                        const imgs = Array.from(document.images);
                        return {
                            scrollHeight: document.documentElement.scrollHeight,
                            scrollWidth: document.documentElement.scrollWidth,
                            innerWidth: window.innerWidth,
                            images: imgs.map(i => ({src: i.getAttribute('src'),
                                ok: i.naturalWidth > 0,
                                natural: [i.naturalWidth, i.naturalHeight],
                                shown: [Math.round(i.getBoundingClientRect().width),
                                        Math.round(i.getBoundingClientRect().height)]})),
                            links: document.querySelectorAll('a[href]').length,
                            tables: document.querySelectorAll('table').length,
                        };
                    }""")
                    png = out / f"{label}-{name}-{scheme}.png"
                    page.screenshot(path=png, full_page=True)
                    # Split tall pages into readable chunks <= 1600 px high.
                    with Image.open(png) as im:
                        full_w, full_h = im.size
                        chunks = []
                        step = 1600
                        for index, top in enumerate(range(0, full_h, step)):
                            bottom = min(full_h, top + step)
                            chunk = out / f"{label}-{name}-{scheme}-part{index + 1}.png"
                            im.crop((0, top, full_w, bottom)).save(chunk)
                            chunks.append(chunk.name)
                    metrics.update({
                        "png": png.name, "size": [full_w, full_h],
                        "chunks": chunks, "errors": errors,
                        "horizontal_overflow": metrics["scrollWidth"] > metrics["innerWidth"] + 1,
                        "all_images_ok": all(i["ok"] for i in metrics["images"]),
                    })
                    summary["screenshots"][f"{name}-{scheme}"] = metrics
                    ctx.close()
        finally:
            browser.close()
finally:
    server.shutdown()
    server.server_close()

(out / f"{label}-preview-summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: {
    "size": v.get("size"),
    "horizontal_overflow": v.get("horizontal_overflow"),
    "all_images_ok": v.get("all_images_ok"),
    "images": len(v.get("images", [])),
    "tables": v.get("tables"),
    "links": v.get("links"),
    "errors": v.get("errors"),
} for k, v in summary["screenshots"].items()}, ensure_ascii=False, indent=2))
