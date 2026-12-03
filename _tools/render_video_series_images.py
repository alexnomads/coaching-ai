#!/usr/bin/env python3
"""Render AI Coach Alex brand images for the AI Video / AI Avatar series.

Usage: python3 _tools/render_video_series_images.py spec.json
spec = {"out": "assets/blog/video-01-higgsfield", "fonts": "/path/to/node_modules (with @fontsource)",
        "logos": {...},
        "langs": {"en": {"label": "AI Video", "title": "How to use Higgsfield to", "em": "make money with AI videos.",
                         "chips": [["4 ways", "to earn"], ...], "logos": ["higgsfield"], "badges": ["Venice.ai"],
                         "list_title": "...", "list_em": "...", "items": [["One-person agency", "Fixed monthly packages for local businesses"], ...]}}}
Writes hero-h-<l>.webp (1600x900), hero-v-<l>.webp (1080x1350), ways-h/-v (if items), og-<l>.png (1200x630).
"""
import sys, json, base64, pathlib, html, io
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
e = lambda s: html.escape(s, quote=False)


def fonts_css(fp):
    fp = pathlib.Path(fp)
    b = lambda p: base64.b64encode((fp / p).read_bytes()).decode()
    return f"""
@font-face{{font-family:'Fraunces';font-weight:100 900;src:url(data:font/woff2;base64,{b('@fontsource-variable/fraunces/files/fraunces-latin-wght-normal.woff2')}) format('woff2');}}
@font-face{{font-family:'Fraunces';font-style:italic;font-weight:100 900;src:url(data:font/woff2;base64,{b('@fontsource-variable/fraunces/files/fraunces-latin-wght-italic.woff2')}) format('woff2');}}
@font-face{{font-family:'Instrument Sans';font-weight:400;src:url(data:font/woff2;base64,{b('@fontsource/instrument-sans/files/instrument-sans-latin-400-normal.woff2')}) format('woff2');}}
@font-face{{font-family:'Instrument Sans';font-weight:500;src:url(data:font/woff2;base64,{b('@fontsource/instrument-sans/files/instrument-sans-latin-500-normal.woff2')}) format('woff2');}}"""


BASE = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Instrument Sans',sans-serif;-webkit-font-smoothing:antialiased}
.f{font-family:'Fraunces',serif}.lbl{letter-spacing:.16em;text-transform:uppercase;font-weight:500}"""


def logo_row(L, logos, s):
    out = ""
    for k in L.get("logos", []):
        if logos[k].startswith("svg:"):
            out += (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{64*s}px;height:{64*s}px;'
                    f'border-radius:{14*s}px;background:#f8f6f1"><img src="data:image/svg+xml;base64,{logos[k][4:]}" '
                    f'style="width:{38*s}px;height:{38*s}px"></span>')
        else:
            out += f'<img src="{logos[k]}" style="width:{64*s}px;height:{64*s}px;border-radius:{14*s}px">'
    for b in L.get("badges", []):
        out += (f'<span class="f" style="display:inline-flex;align-items:center;height:{64*s}px;padding:0 {22*s}px;'
                f'border:{2*s}px solid rgba(248,246,241,.35);border-radius:{14*s}px;font-size:{28*s}px;font-weight:700">{e(b)}</span>')
    return f'<div style="display:flex;gap:{14*s}px;align-items:center">{out}</div>'


def hero(L, logos, w, h, vertical=False):
    s = 1.0 if not vertical else 0.9
    tsize = 96 if not vertical else 92
    chips = "".join(
        f'<div style="border:{1.5*s}px solid rgba(248,246,241,.22);border-radius:{10*s}px;padding:{18*s}px {20*s}px">'
        f'<div class="f" style="font-size:{34*s}px;font-weight:700;letter-spacing:-.02em">{e(a)}</div>'
        f'<div style="font-size:{20*s}px;color:#9fe870;margin-top:{6*s}px">{e(b)}</div></div>' for a, b in L["chips"])
    cols = "repeat(2,1fr)" if vertical else f"repeat({len(L['chips'])},1fr)"
    return f"""<div style="width:{w}px;height:{h}px;background:#0d0c0a;color:#f8f6f1;padding:{72*s}px {80*s}px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden">
<div style="position:absolute;right:-{140*s}px;top:-{140*s}px;width:{560*s}px;height:{560*s}px;border-radius:50%;border:{2*s}px solid rgba(159,232,112,.25)"></div>
<div style="position:absolute;right:-{50*s}px;top:-{50*s}px;width:{380*s}px;height:{380*s}px;border-radius:50%;border:{2*s}px solid rgba(159,232,112,.18)"></div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative">
 <div style="display:flex;gap:{18*s}px;align-items:center"><span class="lbl" style="font-size:{20*s}px;background:#9fe870;color:#0d0c0a;padding:{6*s}px {14*s}px">{e(L['label'])}</span><span class="lbl" style="font-size:{20*s}px;color:#7a7670">AI Coach Alex</span></div>
 {logo_row(L, logos, s) if not vertical else ''}
</div>
{logo_row(L, logos, s) if vertical else ''}
<h1 class="f" style="font-size:{tsize*s}px;font-weight:900;line-height:1;letter-spacing:-.035em;max-width:{1300*s}px">{e(L['title'])}<br><em style="color:#9fe870;font-weight:700">{e(L['em'])}</em></h1>
<div style="display:grid;grid-template-columns:{cols};gap:{14*s}px">{chips}</div>
</div>"""


def ways(L, w, h, vertical=False):
    s = 1.0
    items = "".join(
        f'<div style="background:#0d0c0a;color:#f8f6f1;border-radius:{12*s}px;padding:{26*s}px {28*s}px;display:flex;flex-direction:column;gap:{10*s}px">'
        f'<div class="f" style="font-size:{50*s}px;font-weight:900;color:#9fe870;line-height:1">{i+1:02d}</div>'
        f'<div class="f" style="font-size:{34*s}px;font-weight:700;letter-spacing:-.02em;line-height:1.1">{e(a)}</div>'
        f'<div style="font-size:{22*s}px;color:rgba(248,246,241,.75);line-height:1.35">{e(b)}</div></div>'
        for i, (a, b) in enumerate(L["items"]))
    cols = "1fr 1fr" if not vertical else "1fr"
    gap = 18 if not vertical else 14
    return f"""<div style="width:{w}px;height:{h}px;background:#f8f6f1;color:#0d0c0a;padding:{64*s}px {76*s}px;display:flex;flex-direction:column;gap:{26*s}px">
<div class="lbl" style="font-size:22px;color:#163300">{e(L['label'])} · AI Coach Alex</div>
<h2 class="f" style="font-size:{62 if not vertical else 58}px;font-weight:900;letter-spacing:-.03em;line-height:1.02">{e(L['list_title'])} <em style="color:#163300;font-weight:700">{e(L['list_em'])}</em></h2>
<div style="display:grid;grid-template-columns:{cols};gap:{gap}px;flex:1">{items}</div>
</div>"""


def main(spec_path):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    out = ROOT / spec["out"]
    out.mkdir(parents=True, exist_ok=True)
    logos = {}
    for k, p in spec.get("logos", {}).items():
        if p.endswith(".svg"):
            svg = (ROOT / p).read_text().replace("<svg ", '<svg fill="#0d0c0a" ', 1)
            logos[k] = "svg:" + base64.b64encode(svg.encode()).decode()
            continue
        buf = io.BytesIO(); Image.open(ROOT / p).convert("RGBA").save(buf, "PNG")
        logos[k] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    css = fonts_css(spec["fonts"]) + BASE
    with sync_playwright() as p:
        b = p.chromium.launch()
        def shot(markup, w, h, path, fmt):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(f"<html><head><style>{css}</style></head><body>{markup}</body></html>")
            pg.wait_for_timeout(300)
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": w, "height": h})
            im = Image.open(io.BytesIO(png)).convert("RGB")
            if fmt == "webp":
                im.save(path, "WEBP", quality=86)
            else:
                im.save(path, "PNG", optimize=True)
            pg.close()
        for l, L in spec["langs"].items():
            shot(hero(L, logos, 1600, 900), 1600, 900, out / f"hero-h-{l}.webp", "webp")
            shot(hero(L, logos, 1080, 1350, True), 1080, 1350, out / f"hero-v-{l}.webp", "webp")
            # og: hero scaled to 1200x630
            pg_markup = hero(L, logos, 1600, 840)
            shot(pg_markup, 1600, 840, out / f"og-{l}.tmp.png", "png")
            Image.open(out / f"og-{l}.tmp.png").resize((1200, 630), Image.LANCZOS).save(out / f"og-{l}.png", optimize=True)
            (out / f"og-{l}.tmp.png").unlink()
            if L.get("items"):
                shot(ways(L, 1600, 900), 1600, 900, out / f"ways-h-{l}.webp", "webp")
                shot(ways(L, 1080, 1350, True), 1080, 1350, out / f"ways-v-{l}.webp", "webp")
        b.close()
    print("rendered", out)


if __name__ == "__main__":
    main(sys.argv[1])
