#!/usr/bin/env python3
"""Branded covers for the Meta Muse series: Alessandro's 3 Muse photos (src/) + AI Coach Alex overlay.
EN uses the laptop photo, ES the Spain photo, IT the Italy photo (ES/IT articles lead on the EU launch).
Writes, per article and language: <stem>.webp 1600x900, <stem>-vertical.webp 1080x1350, <stem>-<guide|guia|guida>.png 1200x630.
Usage: python3 _content/muse-series/render_covers.py   (fonts from _tools/fontpkg/node_modules)"""
import base64, io, json, pathlib, sys, html
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "_tools"))
from readable_type import make_readable  # noqa: E402

FP = ROOT / "_tools/fontpkg/node_modules"
PHOTO = {"en": "muse-laptop.webp", "es": "muse-espana.jpg", "it": "muse-italia.jpg"}
OG = {"en": "guide", "es": "guia", "it": "guida"}
EU = {"en": "Now in the EU", "es": "Ya en España y la UE", "it": "Ora in Italia e nella UE"}
CREDIT = {"en": "Photo: Meta", "es": "Foto: Meta", "it": "Foto: Meta"}
COVERS = {
    "01-what-is-meta-muse": {
        "en": ("AI Agents", "What is Meta Muse?", "And how to use it."),
        "es": ("Agentes de IA", "Muse de Meta llega a España:", "qué es y cómo usarlo."),
        "it": ("Agenti IA", "Muse di Meta arriva in Italia:", "cos'è e come usarlo."),
    },
    "02-muse-for-small-business": {
        "en": ("AI Agents", "Muse for small business:", "5 jobs to give it."),
        "es": ("Agentes de IA", "Muse de Meta para pymes:", "5 tareas para darle."),
        "it": ("Agenti IA", "Muse di Meta per piccole imprese:", "5 compiti da affidargli."),
    },
    "03-muse-video-content": {
        "en": ("AI Video", "Meta Muse for video:", "what it can do for your Reels."),
        "es": ("Vídeo con IA", "Muse de Meta para vídeo:", "qué hace por tus Reels."),
        "it": ("Video IA", "Muse di Meta per i video:", "cosa fa per i tuoi Reel."),
    },
}


def b64f(p):
    return base64.b64encode((FP / p).read_bytes()).decode()


FONTS = f"""
@font-face{{font-family:'Fraunces';font-weight:100 900;src:url(data:font/woff2;base64,{b64f('@fontsource-variable/fraunces/files/fraunces-latin-wght-normal.woff2')}) format('woff2');}}
@font-face{{font-family:'Fraunces';font-style:italic;font-weight:100 900;src:url(data:font/woff2;base64,{b64f('@fontsource-variable/fraunces/files/fraunces-latin-wght-italic.woff2')}) format('woff2');}}
@font-face{{font-family:'Instrument Sans';font-weight:500;src:url(data:font/woff2;base64,{b64f('@fontsource/instrument-sans/files/instrument-sans-latin-500-normal.woff2')}) format('woff2');}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:'Instrument Sans',sans-serif;background:#0d0c0a}}
.f{{font-family:'Fraunces',serif}}.lbl{{letter-spacing:.12em;text-transform:uppercase;font-weight:500}}"""


def photo_uri(name, w, h):
    im = Image.open(HERE / "src" / name).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def markup(lang, label, title, em, w, h):
    e = html.escape
    vertical = h > w
    k = w / 1600 if not vertical else w / 1080
    chips = (f'<div style="display:flex;gap:{12*k}px;align-items:center;flex-wrap:wrap">'
             f'<span class="lbl" style="font-size:{22*k}px;background:#9fe870;color:#0d0c0a;padding:{7*k}px {14*k}px">{e(label)}</span>'
             f'<span class="lbl" style="font-size:{22*k}px;color:#f8f6f1;border:{2*k}px solid #9fe870;padding:{5*k}px {12*k}px">{e(EU[lang])}</span></div>')
    head = (f'<h1 class="f" style="font-size:{(68 if not vertical else 82)*k}px;font-weight:800;line-height:1.04;color:#f8f6f1">{e(title)}<br>'
            f'<em style="color:#9fe870;font-weight:700">{e(em)}</em></h1>')
    brand = (f'<div style="display:flex;justify-content:space-between;align-items:center;gap:{16*k}px;flex-wrap:wrap;width:100%">'
             f'<span class="lbl" style="font-size:{22*k}px;color:#f8f6f1">AI Coach Alex · aicoachalex.com</span>'
             f'<span style="font-size:{18*k}px;color:#cfcac2">{CREDIT[lang]}</span></div>')
    if not vertical:
        pw = int(w * 0.52)
        pic = photo_uri(PHOTO[lang], pw, h)
        return f"""<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#0d0c0a">
<div style="position:absolute;top:0;right:0;width:{pw}px;height:{h}px;background:url({pic}) center/cover"></div>
<div style="position:absolute;top:0;right:{pw-int(240*k)}px;width:{int(260*k)}px;height:{h}px;background:linear-gradient(90deg,#0d0c0a 0%,#0d0c0a 30%,rgba(13,12,10,0) 100%)"></div>
<div style="position:absolute;left:{64*k}px;top:{60*k}px;bottom:{56*k}px;width:{int(w*0.43)}px;display:flex;flex-direction:column;justify-content:space-between">
{chips}{head}{brand}</div></div>"""
    ph = int(h * 0.56)
    pic = photo_uri(PHOTO[lang], w, ph)
    return f"""<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#0d0c0a">
<div style="position:absolute;top:0;left:0;width:{w}px;height:{ph}px;background:url({pic}) center/cover"></div>
<div style="position:absolute;top:{ph-int(160*k)}px;left:0;width:{w}px;height:{int(170*k)}px;background:linear-gradient(0deg,#0d0c0a 15%,rgba(13,12,10,0) 100%)"></div>
<div style="position:absolute;left:{60*k}px;right:{60*k}px;top:{ph+10*k}px;bottom:{54*k}px;display:flex;flex-direction:column;justify-content:space-between">
{chips}{head}{brand}</div></div>"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(next(pathlib.Path("/opt/pw-browsers").glob("chromium-*/chrome-linux64/chrome"))))
        for d, langs in COVERS.items():
            for lang, (label, title, em) in langs.items():
                m = json.loads((HERE / d / ("meta.json" if lang == "en" else f"meta.{lang}.json")).read_text())
                stem = m["slug"] if lang == "en" else m["local_slug"]
                out = ROOT / m["image"].lstrip("/")
                out.parent.mkdir(parents=True, exist_ok=True)
                for w, h, name, fmt in [(1600, 900, f"{stem}.webp", "WEBP"), (1080, 1350, f"{stem}-vertical.webp", "WEBP"),
                                        (1200, 630, f"{stem}-{OG[lang]}.png", "PNG")]:
                    pg = b.new_page(viewport={"width": w, "height": h})
                    pg.set_content(f"<html><head><style>{FONTS}</style></head><body>{markup(lang, label, title, em, w, h)}</body></html>")
                    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
                    for c in make_readable(pg, w):
                        print(name, "readable:", c)
                    im = Image.open(io.BytesIO(pg.screenshot(clip={"x": 0, "y": 0, "width": w, "height": h}))).convert("RGB")
                    im.save(out.parent / name, fmt, **({"quality": 86} if fmt == "WEBP" else {"optimize": True}))
                    pg.close()
                print("covers:", out.parent.name, stem)
        b.close()


if __name__ == "__main__":
    main()
