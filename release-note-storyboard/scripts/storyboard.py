#!/usr/bin/env python3
"""Render annotated screenshot storyboards with headless Chrome. Stdlib only.

  storyboard.py render SPEC.json [-o OUT.png] [--copy]
  storyboard.py grid IMAGE [--region x,y,w,h] [--step N] [-o OUT.png]
  storyboard.py sheet IMAGE_OR_DIR... [--cols N] [-o OUT.png]
"""
import argparse
import base64
import html
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
]
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}


def die(msg):
    sys.exit(f"storyboard: {msg}")


def find_chrome():
    env = os.environ.get("CHROME_PATH")
    if env and Path(env).exists():
        return env
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge"):
        p = shutil.which(name)
        if p:
            return p
    die("no Chrome/Chromium/Edge found. Install one or set CHROME_PATH.")


def image_size(path):
    data = Path(path).read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", data[6:10])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        kind = data[12:16]
        if kind == b"VP8X":
            return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
        if kind == b"VP8L":
            b = int.from_bytes(data[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if kind == b"VP8 ":
            w, h = struct.unpack("<HH", data[26:30])
            return w & 0x3FFF, h & 0x3FFF
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    die(f"can't read size of {path} (use PNG, JPEG, GIF or WebP)")


def data_uri(path):
    mime = MIME.get(Path(path).suffix.lower())
    if not mime:
        die(f"unsupported image type: {path}")
    return f"data:{mime};base64,{base64.b64encode(Path(path).read_bytes()).decode()}"


def run_chrome(chrome, profile, args):
    cmd = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
           "--no-default-browser-check", "--mute-audio", f"--user-data-dir={profile}", *args]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        die(f"Chrome failed ({r.returncode}): {r.stderr[-800:]}")
    return r.stdout


def screenshot(html_text, out, width, scale, height=None):
    chrome = find_chrome()
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp, "page.html")
        page.write_text(html_text, encoding="utf-8")
        url = page.as_uri()
        profile = Path(tmp, "profile")
        if height is None:
            dom = run_chrome(chrome, profile, ["--dump-dom", "--virtual-time-budget=4000",
                                               f"--window-size={width},1000", url])
            m = re.search(r'data-h="(\d+)"', dom)
            if not m:
                die("couldn't measure page height")
            height = int(m.group(1))
        run_chrome(chrome, profile, [f"--screenshot={Path(out).resolve()}", "--virtual-time-budget=4000",
                                     f"--window-size={width},{height}", f"--force-device-scale-factor={scale}", url])
    if not Path(out).exists():
        die("Chrome produced no screenshot")
    return width * scale, height * scale


def pct(v, total):
    return f"{v / total * 100:.4f}%"


def norm_box(box, where):
    if isinstance(box, dict):
        box = box.get("box")
    if not (isinstance(box, list) and len(box) == 4 and all(isinstance(n, (int, float)) for n in box)):
        die(f"{where}: boxes must be [x, y, w, h] in source-image pixels, got {box!r}")
    return box


def panel_html(p, base, warn, idx):
    if "image" not in p:
        die(f"panel {idx}: missing 'image'")
    img = (base / p["image"]).expanduser()
    if not img.exists():
        die(f"panel {idx}: image not found: {img}")
    nw, nh = image_size(img)
    cx, cy, cw, ch = norm_box(p.get("crop", [0, 0, nw, nh]), f"panel {idx} crop")
    if cx < 0 or cy < 0 or cx + cw > nw or cy + ch > nh:
        warn.append(f"panel {idx}: crop {[cx, cy, cw, ch]} runs past the {nw}x{nh} image; clamped")
        cx, cy = max(0, cx), max(0, cy)
        cw, ch = min(cw, nw - cx), min(ch, nh - cy)
    marks = []
    for kind, key in (("hl", "highlights"), ("redact", "redact")):
        for b in p.get(key, []):
            x, y, w, h = norm_box(b, f"panel {idx} {key}")
            if x + w <= cx or y + h <= cy or x >= cx + cw or y >= cy + ch:
                warn.append(f"panel {idx}: {key} box {[x, y, w, h]} is outside the crop, so it won't show")
            o = 6 if kind == "hl" else 0
            marks.append(f'<div class="{kind}" style="left:calc({pct(x - cx, cw)} - {o}px);top:calc({pct(y - cy, ch)} - {o}px);'
                         f'width:calc({pct(w, cw)} + {2 * o}px);height:calc({pct(h, ch)} + {2 * o}px)"></div>')
    shot = (f'<div class="shot" style="aspect-ratio:{cw}/{ch}">'
            f'<img src="{data_uri(img)}" style="width:{pct(nw, cw)};left:{pct(-cx, cw)};top:{pct(-cy, ch)}">'
            f'{"".join(marks)}</div>')
    text = ""
    if p.get("title"):
        text += f'<div class="t">{html.escape(p["title"])}</div>'
    if p.get("caption"):
        text += f'<div class="c">{html.escape(p["caption"])}</div>'
    return shot, f'<div class="text">{text}</div>' if text else ""


def render(spec_path, out):
    spec_path = Path(spec_path).expanduser().resolve()
    spec = json.loads(spec_path.read_text())
    base = spec_path.parent
    cols = spec.get("columns") or die("spec needs a non-empty 'columns' list")
    if len(cols) > 4:
        print(f"storyboard: warning: {len(cols)} columns gets hard to read in Slack; split into 2 storyboards", file=sys.stderr)
    width = int(spec.get("width", 1400))
    scale = float(spec.get("scale", 2))
    gap, pad = 40, 48
    weights = spec.get("widths") or [1] * len(cols)
    if len(weights) != len(cols):
        die("'widths' must have one number per column")
    narrowest = (width - 2 * pad - gap * (len(cols) - 1)) * min(weights) / sum(weights)
    t_size = max(16, min(30, round(narrowest / 16)))
    c_size = round(t_size * 0.82)
    color = spec.get("highlight_color", "#d6336c")
    font = spec.get("font", '-apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif')
    warn, cells, idx = [], [], 0
    for col in cols:
        stack = col if isinstance(col, list) else [col]
        parts = []
        for p in stack:
            idx += 1
            parts.append(panel_html(p, base, warn, idx))
        if len(parts) == 1:
            shot, text = parts[0]
            cells.append(f'<div class="col single"><div class="card">{shot}</div>{text}</div>')
        else:
            inner = "".join(f'<div class="item"><div class="card">{s}</div>{t}</div>' for s, t in parts)
            cells.append(f'<div class="col stack">{inner}</div>')
    head = ""
    if spec.get("heading"):
        head += f'<h1>{html.escape(spec["heading"])}</h1>'
    if spec.get("subheading"):
        head += f'<p class="sub">{html.escape(spec["subheading"])}</p>'
    fonts = ""
    if spec.get("google_font"):
        fam = spec["google_font"].replace(" ", "+")
        fonts = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={fam}:wght@400;600;700&display=block">'
    page = f"""<!doctype html><html><head><meta charset="utf-8">{fonts}<style>
*{{box-sizing:border-box;margin:0}}
html,body{{background:{spec.get("background", "#ffffff")};}}
body{{width:{width}px;padding:{pad}px;font-family:{font};color:#111827;-webkit-font-smoothing:antialiased}}
h1{{font-size:{t_size + 8}px;font-weight:700;margin-bottom:6px}}
.sub{{font-size:{c_size}px;color:#4b5563;margin-bottom:28px}}
.grid{{display:grid;grid-template-columns:{" ".join(f"{w}fr" for w in weights)};grid-template-rows:auto 1fr;column-gap:{gap}px;row-gap:24px;align-items:start}}
.col.single{{grid-row:span 2;display:grid;grid-template-rows:subgrid}}
.col.single>.card{{align-self:start}}
.col.stack{{grid-row:span 2;display:flex;flex-direction:column;gap:28px}}
.card{{border:1px solid #dadfe8;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 1px 3px rgba(16,24,40,.08),0 8px 24px rgba(16,24,40,.06)}}
.shot{{position:relative;width:100%;overflow:hidden}}
.shot img{{position:absolute;height:auto;max-width:none;display:block}}
.hl{{position:absolute;border:3px solid {color};border-radius:8px}}
.redact{{position:absolute;background:#d1d5db;border-radius:4px}}
.text{{text-align:center;padding:0 6px}}
.item .text{{margin-top:18px}}
.t{{font-size:{t_size}px;font-weight:700;line-height:1.25}}
.c{{font-size:{c_size}px;line-height:1.4;color:#374151;margin-top:6px}}
</style></head><body>{head}<div class="grid">{"".join(cells)}</div>
<script>
const mark = () => document.body.setAttribute('data-h', Math.ceil(document.body.getBoundingClientRect().height));
mark();
document.fonts.ready.then(mark);
</script></body></html>"""
    out = Path(out or spec_path.with_suffix(".png")).expanduser()
    w, h = screenshot(page, out, width, scale)
    for m in warn:
        print(f"storyboard: warning: {m}", file=sys.stderr)
    print(f"{out} ({int(w)}x{int(h)})")
    return out


def copy_to_clipboard(png):
    if sys.platform != "darwin":
        print("storyboard: --copy only works on macOS; open the PNG and copy it by hand", file=sys.stderr)
        return
    script = f'set the clipboard to (read (POSIX file "{Path(png).resolve()}") as «class PNGf»)'
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    print("copied to clipboard" if r.returncode == 0 else f"storyboard: copy failed: {r.stderr.strip()}")


def sheet(images, out, cols):
    files = []
    for arg in images:
        p = Path(arg).expanduser()
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in MIME)
        elif p.exists():
            files.append(p)
        else:
            die(f"not found: {p}")
    if not files:
        die("no images found")
    cells = []
    for i, f in enumerate(files, 1):
        w, h = image_size(f)
        cells.append(f'<figure><div class="n">{i}</div><img src="{data_uri(f)}">'
                     f'<figcaption>{html.escape(f.name)} · {w}x{h}</figcaption></figure>')
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}} body{{width:1600px;padding:24px;background:#f3f4f6;font:14px Menlo,monospace}}
main{{display:grid;grid-template-columns:repeat({cols},1fr);gap:20px;align-items:start}}
figure{{position:relative;background:#fff;border:1px solid #d1d5db;border-radius:8px;padding:8px}}
img{{width:100%;max-height:420px;object-fit:contain;display:block}}
.n{{position:absolute;top:-10px;left:-10px;background:#ff008c;color:#fff;font-weight:700;font-size:20px;width:34px;height:34px;border-radius:17px;display:flex;align-items:center;justify-content:center}}
figcaption{{margin-top:6px;color:#374151;word-break:break-all}}
</style></head><body><main>{"".join(cells)}</main>
<script>document.body.setAttribute('data-h', Math.ceil(document.body.getBoundingClientRect().height));</script>
</body></html>"""
    out = Path(out or Path(files[0]).with_name("contact-sheet.png")).expanduser()
    screenshot(page, out, 1600, 1)
    print(f"{out}")
    for i, f in enumerate(files, 1):
        print(f"{i}\t{f}")


def grid(image, region, step, out):
    img = Path(image).expanduser().resolve()
    nw, nh = image_size(img)
    x, y, w, h = [int(v) for v in region.split(",")] if region else (0, 0, nw, nh)
    step = step or (50 if max(w, h) <= 1000 else 100 if max(w, h) <= 2400 else 200)
    fs = max(12, round(max(w, h) / 70))
    lines = []
    for gx in range((x // step + 1) * step, x + w, step):
        lines.append(f'<div class="v" style="left:{gx - x}px"><span>{gx}</span></div>')
    for gy in range((y // step + 1) * step, y + h, step):
        lines.append(f'<div class="h" style="top:{gy - y}px"><span>{gy}</span></div>')
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0}} body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;font:700 {fs}px Menlo,monospace}}
img{{position:absolute;left:{-x}px;top:{-y}px}}
.v,.h{{position:absolute;background:rgba(255,0,140,.55)}}
.v{{top:0;bottom:0;width:1px}} .h{{left:0;right:0;height:1px}}
span{{position:absolute;background:#ff008c;color:#fff;padding:1px 4px;border-radius:3px}}
.v span{{top:2px;left:3px}} .h span{{left:2px;top:2px}}
</style></head><body><img src="{data_uri(img)}">{"".join(lines)}</body></html>"""
    out = Path(out or img.with_name(f"{img.stem}.grid.png")).expanduser()
    screenshot(page, out, w, 1, height=h)
    print(f"{out} (source {nw}x{nh}, showing {x},{y},{w},{h}, grid every {step}px)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render", help="render a storyboard PNG from a JSON spec")
    r.add_argument("spec")
    r.add_argument("-o", "--out")
    r.add_argument("--copy", action="store_true", help="also copy the PNG to the macOS clipboard")
    g = sub.add_parser("grid", help="overlay a pixel grid on a screenshot to read box coordinates")
    g.add_argument("image")
    g.add_argument("--region", help="x,y,w,h zoom area in source pixels")
    g.add_argument("--step", type=int)
    g.add_argument("-o", "--out")
    s = sub.add_parser("sheet", help="numbered contact sheet of many screenshots, to pick and group them")
    s.add_argument("images", nargs="+", help="image files and/or folders")
    s.add_argument("--cols", type=int, default=3)
    s.add_argument("-o", "--out")
    a = ap.parse_args()
    if a.cmd == "render":
        out = render(a.spec, a.out)
        if a.copy:
            copy_to_clipboard(out)
    elif a.cmd == "grid":
        grid(a.image, a.region, a.step, a.out)
    else:
        sheet(a.images, a.out, a.cols)


if __name__ == "__main__":
    main()
