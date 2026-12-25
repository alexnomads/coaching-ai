#!/usr/bin/env python3
"""Render AI Coach Alex brand images for the AI Video / AI Avatar series.

Usage: python3 _tools/render_video_series_images.py spec.json
spec = {"out": "assets/blog/video-01-higgsfield", "fonts": "/path/to/node_modules (with @fontsource)",
        "logos": {...},
        "langs": {"en": {"label": "AI Video", "title": "How to use Higgsfield to", "em": "make money with AI videos.",
                         "chips": [["4 ways", "to earn"], ...], "logos": ["higgsfield"], "badges": ["Venice.ai"],
                         "list_title": "...", "list_em": "...", "items": [["One-person agency", "Fixed monthly packages for local businesses"], ...]}}}
spec["slugs"] = {"en": slug, "es": local_slug, "it": local_slug} (required): file names follow the SEO rule in
_tools/seo_image_names.py, e.g. <slug>.webp (1600x900), <slug>-vertical.webp (1080x1350),
<slug>-steps.webp / -steps-vertical.webp (if items), <slug>-guide.png (og, 1200x630); localized descriptors for ES/IT.
"""
import sys as _sys, pathlib as _pl; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from readable_type import make_readable  # readable text in every image (rule, 9 Dec 2026)
import sys, json, base64, pathlib, html, io
from playwright.sync_api import sync_playwright
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from seo_image_names import seo_image_name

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


def hero_visual(L, logos, w, h, vertical, visual):
    """Hero with a picture (photo data-URI or raw HTML illustration) next to / above the headline."""
    if visual.startswith("data:"):
        pic = (f'<div style="position:absolute;inset:0;background:url({visual}) center/cover no-repeat;filter:saturate(.85) contrast(1.05)"></div>'
               '<div style="position:absolute;inset:0;background:#163300;mix-blend-mode:multiply;opacity:.28"></div>'
               '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 30%,rgba(159,232,112,.18),rgba(159,232,112,0) 60%)"></div>')
    else:
        pic = f'<div style="position:absolute;inset:0">{visual}</div>'
    split = "anim-split" in visual  # house-style scenes: whole picture on the right, no fade over the faces
    tsize = L.get("title_size", 66) if not vertical else L.get("title_size_phone", 76)
    big, small = (27, 16) if not vertical else (42, 30)  # phone image: bigger text (rule, 22 Dec 2026)
    chips = "".join(
        f'<div style="border:1.5px solid rgba(248,246,241,.22);border-radius:10px;padding:14px 16px;background:rgba(13,12,10,.55)">'
        f'<div class="f" style="font-size:{big}px;font-weight:700;letter-spacing:-.02em">{e(a)}</div>'
        f'<div style="font-size:{small}px;color:#9fe870;margin-top:4px">{e(b)}</div></div>' for a, b in L["chips"][:4])
    label = (f'<div style="display:flex;gap:16px;align-items:center"><span class="lbl" style="font-size:18px;background:#9fe870;color:#0d0c0a;padding:6px 12px">{e(L["label"])}</span>'
             f'<span class="lbl" style="font-size:18px;color:{"#f8f6f1;background:#0d0c0a;padding:6px 12px" if split else "#a9a59e"}">AI Coach Alex</span></div>')
    logos_html = logo_row(L, logos, 0.85 if not vertical else 0.8)
    if split and (L["logos"] or L["badges"]):
        logos_html = f'<div style="background:rgba(13,12,10,.88);border-radius:14px;padding:10px 14px">{logos_html}</div>'
    title = (f'<h1 class="f" style="font-size:{tsize}px;font-weight:900;line-height:1.02;letter-spacing:-.035em">{e(L["title"])}<br>'
             f'<em style="color:#9fe870;font-weight:700">{e(L["em"])}</em></h1>')
    if split and not vertical:
        return f"""<div style="width:{w}px;height:{h}px;background-color:#0d0c0a;background-image:radial-gradient(rgba(159,232,112,.17) 2px,transparent 2.6px);background-size:44px 44px;color:#f8f6f1;position:relative;overflow:hidden">
<div style="position:absolute;top:0;right:0;width:{int(w*0.47)}px;height:{h}px;border-left:6px solid #9fe870;overflow:hidden">{pic}</div>
<div style="position:absolute;top:36px;right:36px">{logos_html}</div>
<div style="position:absolute;left:64px;top:60px;bottom:60px;width:{int(w*0.53)-100}px;display:flex;flex-direction:column;justify-content:space-between">
{label}{title}<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:12px;max-width:620px">{chips}</div></div></div>"""
    if not vertical:
        return f"""<div style="width:{w}px;height:{h}px;background:#0d0c0a;color:#f8f6f1;position:relative;overflow:hidden">
<div style="position:absolute;top:0;right:0;width:{int(w*0.58)}px;height:{h}px">{pic}<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0d0c0a 0%,rgba(13,12,10,.75) 18%,rgba(13,12,10,0) 48%)"></div></div>
<div style="position:absolute;top:56px;right:60px">{logo_row(L, logos, 0.85)}</div>
<div style="position:absolute;left:72px;top:64px;bottom:64px;width:{int(w*0.52)}px;display:flex;flex-direction:column;justify-content:space-between">
{label}{title}<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:12px;max-width:620px">{chips}</div></div></div>"""
    return f"""<div style="width:{w}px;height:{h}px;background:#0d0c0a;color:#f8f6f1;position:relative;overflow:hidden">
<div style="position:absolute;top:0;left:0;right:0;height:{int(h*0.6)}px">{pic}<div style="position:absolute;inset:0;background:linear-gradient(0deg,#0d0c0a 0%,rgba(13,12,10,.35) 24%,rgba(13,12,10,0) 45%,rgba(13,12,10,0) 78%,rgba(13,12,10,.85) 100%)"></div></div>
<div style="position:absolute;top:44px;left:56px;right:56px;display:flex;justify-content:space-between;align-items:center">{label}{logos_html}</div>
<div style="position:absolute;left:64px;right:64px;bottom:60px;display:flex;flex-direction:column;gap:30px">{title}<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:12px">{chips}</div></div></div>"""


def ways(L, w, h, vertical=False):
    s = 1.0
    num, head, txt, lab, big = (50, 34, 22, 22, 62) if not vertical else (56, 50, 37, 34, 84)  # phone image: bigger text (rule, 22 Dec 2026)
    items = "".join(
        f'<div style="background:#0d0c0a;color:#f8f6f1;border-radius:{12*s}px;padding:{26*s}px {28*s}px;display:flex;flex-direction:column;gap:{10*s}px">'
        f'<div class="f" style="font-size:{num}px;font-weight:900;color:#9fe870;line-height:1">{i+1:02d}</div>'
        f'<div class="f" style="font-size:{head}px;font-weight:700;letter-spacing:-.02em;line-height:1.1">{e(a)}</div>'
        f'<div style="font-size:{txt}px;color:rgba(248,246,241,.75);line-height:1.35">{e(b)}</div></div>'
        for i, (a, b) in enumerate(L["items"]))
    cols = "1fr 1fr" if not vertical else "1fr"
    gap = 18 if not vertical else 14
    return f"""<div style="width:{w}px;height:{h}px;background:#f8f6f1;color:#0d0c0a;padding:{64*s}px {76*s}px;display:flex;flex-direction:column;gap:{26*s}px">
<div class="lbl" style="font-size:{lab}px;color:#163300">{e(L['label'])} · AI Coach Alex</div>
<h2 class="f" style="font-size:{big}px;font-weight:900;letter-spacing:-.03em;line-height:1.02">{e(L['list_title'])} <em style="color:#163300;font-weight:700">{e(L['list_em'])}</em></h2>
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
            for c in make_readable(pg, w): print(path, "readable:", c)
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": w, "height": h})
            im = Image.open(io.BytesIO(png)).convert("RGB")
            if fmt == "webp":
                im.save(path, "WEBP", quality=86)
            else:
                im.save(path, "PNG", optimize=True)
            pg.close()
        visual = None
        if spec.get("photo"):
            buf = io.BytesIO(); Image.open(ROOT / spec["photo"]).convert("RGB").save(buf, "JPEG", quality=95)
            visual = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        elif spec.get("visual_html"):
            visual = spec["visual_html"]
        slugs = spec.get("slugs") or {}
        for l, L in spec["langs"].items():
            vis = visual.get(l) if isinstance(visual, dict) else visual  # visual_html may be one per language
            if vis and "{{IMG:" in vis:  # {{IMG:repo/path.jpg}} -> data URI, so images.json stays small
                import re as _re, mimetypes as _mt
                vis = _re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: f"data:{_mt.guess_type(m.group(1))[0] or 'image/jpeg'};base64,"
                              + base64.b64encode((ROOT / m.group(1)).read_bytes()).decode(), vis)
            H = ((lambda L, w, h, v=False, vis=vis: hero_visual(L, logos, w, h, v, vis)) if vis
                 else (lambda L, w, h, v=False: hero(L, logos, w, h, v)))
            if not slugs.get(l):
                raise SystemExit(f'images.json needs "slugs": {{"{l}": "<page slug>"}} for SEO image names')
            n = lambda role, ext="webp", v=False: out / seo_image_name(slugs[l], role, l, ext, vertical=v)
            shot(H(L, 1600, 900), 1600, 900, n("hero"), "webp")
            shot(H(L, 1080, 1350, True), 1080, 1350, n("hero", v=True), "webp")
            # og: hero scaled to 1200x630
            tmp = out / f"_og-{l}.tmp.png"
            shot(H(L, 1600, 840), 1600, 840, tmp, "png")
            Image.open(tmp).resize((1200, 630), Image.LANCZOS).save(n("og", "png"), optimize=True)
            tmp.unlink()
            if L.get("items"):
                shot(ways(L, 1600, 900), 1600, 900, n("steps"), "webp")
                shot(ways(L, 1080, 1350, True), 1080, 1350, n("steps", v=True), "webp")
        b.close()
    print("rendered", out)


if __name__ == "__main__":
    main(sys.argv[1])
