#!/usr/bin/env python3
"""Cinematic-anime artwork for aicoachalex.com (house style for all new images from 24 Dec 2026).

Rules and prompts: _content/brand/anime/STYLE.md. Artwork: _content/brand/anime/.

art(scene)          VISUAL_HTML for a hero: full-bleed scene (use in spec.py: VISUAL_HTML = art("treasure-chest"))
pose(name)          VISUAL_HTML for a hero: a cut-out Alex on the dark dotted brand background
figure(...)         <figure> HTML for a scene card, SEO file names included
render(spec_path)   renders every card in the spec's SCENES, 1600x900 and 1080x1350, in EN, ES and IT.
                    It never touches the article's other images.

In spec.py:
  SCENES = {"demo": {"scene": "construction-client",
                     "en": dict(file="renovation-calculator", alt="...", label="...", title="...", em="...",
                                note="...", ui=dict(tag="Sample data", title="...", meta="...", value="...")),
                     "es": {...}, "it": {...}}}
  body block: ("scene", "demo")
A card with "scenes": [a, b] shows two pictures; give each language names=["...", "..."] for them.
Text is drawn here in the brand fonts, never inside the artwork. Any figures shown must be marked as sample data.

Usage: python3 _tools/anime_visuals.py _content/<series>/<dir>/spec.py   (fonts: npm install
       @fontsource-variable/fraunces @fontsource/instrument-sans in /tmp/fontpkg)
"""
import base64, html, io, pathlib, runpy, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from seo_image_names import seo_image_name

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = "_content/brand/anime"
SCENES_1 = ("pitch-deck-chaos", "treasure-chest", "construction-client", "gym-client", "restaurant-client", "builders-win")
# second set (24 Dec 2026), full 1024x1536 pictures: (focus in wide cards, focus in phone cards), 0 = top
SCENES_2 = {
    "missed-call-tradesman": (55, 53),
    "clinic-reception-chaos": (29, 29),
    "lawyer-paper-mountain": (42, 42),
    "real-estate-open-door": (35, 35),
    "shop-in-the-spotlight": (37, 24),
    "ai-colleague-first-day": (38, 32),
    "money-on-the-table": (51, 43),
    "choose-your-tool": (33, 33),
    "video-set-action": (31, 23),
    "alex-video-host": (24, 20),
    "alex-cafe-laptop": (40, 33),
    "alex-green-folder": (7, 6),
}
SCENES = SCENES_1 + tuple(SCENES_2)
POSES = ("alex-running", "alex-pointing", "alex-celebrating", "alex-phone-demo",
         "corny-front", "corny-three-quarter", "corny-side", "corny-running", "corny-laughing", "corny-surprised")
# vertical focus of each picture when it is cropped (0% = top)
FOCUS = {"pitch-deck-chaos": 12, "treasure-chest": 18, "construction-client": 22, "gym-client": 12,
         "restaurant-client": 22, "builders-win": 30}
FOCUS_X = {"restaurant-client": 62}  # horizontal focus, 50 unless listed
DOTS = "background-color:#0d0c0a;background-image:radial-gradient(rgba(159,232,112,.17) 2px,transparent 2.6px);background-size:44px 44px"
e = lambda s: html.escape(s, quote=False)


def _file(scene):
    return f"{LIB}/scenes-2x3/{scene}.jpg" if scene in SCENES_2 else f"{LIB}/scenes-4x5/{scene}.jpg"


def _pos(scene, tall):
    y = SCENES_2[scene][1 if tall else 0] if scene in SCENES_2 else FOCUS[scene]
    return f"{FOCUS_X.get(scene, 50)}% {y}%"


def _check(name, known):
    if name not in known:
        raise SystemExit(f"unknown artwork '{name}'; choose from: {', '.join(known)}")


def art(scene, tiles=""):
    """tiles: optional HTML (e.g. model_visuals.logo_tile) in a row over the lower part of the picture."""
    _check(scene, SCENES)
    row = (f'<style>.anim-tiles{{position:absolute;left:0;right:0;bottom:32px;display:flex;justify-content:center;gap:9px;z-index:2}}'
           f'@media (orientation:portrait){{.anim-tiles{{bottom:80px}}}}</style><div class="anim-tiles">{tiles}</div>') if tiles else ""
    split = " anim-split" if scene in SCENES_2 else ""
    return (f'<style>.anim-art{{position:absolute;inset:0;background:url({{{{IMG:{_file(scene)}}}}}) {_pos(scene, False)}/cover no-repeat}}'
            f'@media (orientation:portrait){{.anim-art{{background-position:{_pos(scene, True)}}}}}</style><div class="anim-art{split}"></div>{row}')


def pose(name):
    _check(name, POSES)
    return (f'<div style="position:absolute;inset:0;{DOTS}"></div>'
            f'<img src="{{{{IMG:{LIB}/poses/{name}.png}}}}" style="position:absolute;left:62%;bottom:0;height:88%;transform:translateX(-50%)">')


def names(slug, lang, card):
    d = card[lang]["file"]
    return seo_image_name(slug, lang=lang, descriptor=d), seo_image_name(slug, lang=lang, descriptor=d, vertical=True)


def figure(slug, lang, img_dir, card):
    h, v = names(slug, lang, card)
    return (f'    <figure class="post-figure">\n      <picture>\n        <source media="(max-width: 640px)" srcset="/assets/blog/{img_dir}/{v}" width="1080" height="1350">\n'
            f'        <img src="/assets/blog/{img_dir}/{h}" width="1600" height="900" alt="{html.escape(card[lang]["alt"])}" loading="lazy">\n      </picture>\n    </figure>\n')


def _uri(rel):
    p = ROOT / rel
    mime = {"jpg": "jpeg", "png": "png", "webp": "webp"}[p.suffix[1:]]
    return f"data:image/{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def _pic(scene, style, tag="", big=40, tall=False):
    _check(scene, SCENES)
    t = (f'<div style="position:absolute;left:28px;right:28px;bottom:28px;text-align:center;background:#f8f6f1;color:#0d0c0a;border:3px solid #0d0c0a;'
         f'border-radius:12px;box-shadow:8px 8px 0 #9fe870;padding:16px 14px;font-size:{big}px;line-height:1.1;font-weight:900" class="f">{e(tag)}</div>') if tag else ""
    return (f'<div style="position:relative;overflow:hidden;{style}"><div style="position:absolute;inset:0;'
            f'background:url({_uri(_file(scene))}) {_pos(scene, tall)}/cover no-repeat"></div>{t}</div>')


def _ui(u, v):
    a, b, c, d = (30, 46, 32, 46) if not v else (34, 52, 40, 54)
    return (f'<div style="background:#f8f6f1;color:#0d0c0a;border:3px solid #0d0c0a;border-radius:14px;box-shadow:9px 9px 0 #9fe870;padding:22px 26px">'
            f'<div style="font-size:{a}px;color:#163300;font-weight:500">{e(u["tag"])}</div>'
            f'<div class="f" style="font-size:{b}px;font-weight:900;line-height:1.15;margin:4px 0">{e(u["title"])}</div>'
            f'<div style="font-size:{c}px;color:#4d4a44">{e(u["meta"])}</div>'
            f'<div style="margin-top:14px;background:#9fe870;border-radius:8px;padding:10px 16px;font-size:{d}px;font-weight:500">{e(u["value"])}</div></div>')


def card_html(card, lang, v):
    L = card[lang]
    lab, head, note = (30, 92, 36) if not v else (34, 90, 44)
    label = f'<div class="lbl" style="font-size:{lab}px;color:#9fe870;letter-spacing:.08em">{e(L["label"])}</div>'
    title = (f'<h2 class="f" style="font-size:{L.get("size", head)}px;font-weight:900;line-height:1.02">{e(L["title"])}<br>'
             f'<em style="color:#9fe870;font-weight:700">{e(L["em"])}</em></h2>')
    extra = _ui(L["ui"], v) if L.get("ui") else (f'<p style="font-size:{note}px;line-height:1.35;color:#e4e0d8">{e(L["note"])}</p>' if L.get("note") else "")
    brand = f'<div style="font-size:{lab}px;color:#c9c5bc">AI Coach Alex · aicoachalex.com</div>'
    pics = card.get("scenes") or [card["scene"]]
    tags = L.get("names") or [""] * len(pics)
    if not v:
        w = 850 if len(pics) == 1 else 960
        row = "".join(_pic(s, "flex:1;border-left:6px solid #9fe870", t, 40) for s, t in zip(pics, tags))
        return (f'<div style="width:1600px;height:900px;display:flex;color:#f8f6f1;{DOTS}">'
                f'<div style="flex:1;padding:60px 44px 52px 68px;display:flex;flex-direction:column;justify-content:space-between">{label}'
                f'<div style="display:flex;flex-direction:column;gap:32px">{title}{extra}</div>{brand}</div>'
                f'<div style="width:{w}px;display:flex">{row}</div></div>')
    row = "".join(_pic(s, "flex:1;" + ("border-left:6px solid #9fe870" if i else ""), t, 44, True) for i, (s, t) in enumerate(zip(pics, tags)))
    return (f'<div style="width:1080px;height:1350px;display:flex;flex-direction:column;color:#f8f6f1;{DOTS}">'
            f'<div style="flex:1;min-height:0;display:flex;border-bottom:6px solid #9fe870">{row}</div>'
            f'<div style="padding:36px 60px 40px;display:flex;flex-direction:column;gap:24px">{label}{title}{extra}{brand}</div></div>')


def render(spec_path, fonts="/tmp/fontpkg/node_modules"):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    from readable_type import make_readable
    from render_video_series_images import fonts_css, BASE
    S = runpy.run_path(str(spec_path))
    out = ROOT / "assets/blog" / S["IMG"]
    out.mkdir(parents=True, exist_ok=True)
    css = fonts_css(fonts) + BASE
    with sync_playwright() as p:
        b = p.chromium.launch()
        for key, card in S["SCENES"].items():
            for lang, L in S["L"].items():
                slug = L["slug"] if lang == "en" else L["local_slug"]
                for v, name in zip((False, True), names(slug, lang, card)):
                    w, h = (1080, 1350) if v else (1600, 900)
                    pg = b.new_page(viewport={"width": w, "height": h})
                    pg.set_content(f"<html><head><style>{css}</style></head><body>{card_html(card, lang, v)}</body></html>")
                    pg.wait_for_timeout(200)
                    for c in make_readable(pg, w): print(name, "readable:", c)
                    if pg.evaluate("[...document.querySelectorAll('h2,p,.lbl,.f')].some(x=>x.scrollWidth>x.clientWidth+2)||"
                                   f"document.documentElement.scrollHeight>{h}||document.documentElement.scrollWidth>{w}"):
                        print("WARN overflow:", name)
                    Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(out / name, "WEBP", quality=86)
                    pg.close()
        b.close()


if __name__ == "__main__":
    render(sys.argv[1])
