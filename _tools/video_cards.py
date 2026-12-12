#!/usr/bin/env python3
"""Square-box ("card") grid of all the AI video articles, shared by:

  - ai-video-course-booking.html  "Free guides" block (kept fresh by publish_video_series.update_hub)
  - ai-video-production.html / produccion-video-ia.es.html / produzione-video-ia.it.html  (build_video_production.py)

Every card = the article's cover image (its og:image), a tag and the title. Add a new video article to the
series queue (or to EXTRA below for one-off posts) and it appears on both pages.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "_content/video-series"

START = {"en": "Start here", "es": "Empieza aquí", "it": "Parti da qui"}
GUIDE = {"en": ("/blog/how-to-make-ai-videos-beginners.html", "How to make AI videos: the beginner's guide"),
         "es": ("/blog/how-to-make-ai-videos-beginners.es.html", "Cómo hacer vídeos con IA: guía para principiantes"),
         "it": ("/blog/how-to-make-ai-videos-beginners.it.html", "Come fare video con l'IA: guida per principianti")}
PART = {"en": "Seedance guide · {n} of 3", "es": "Guía Seedance · {n} de 3", "it": "Guida Seedance · {n} di 3"}
# One-off video posts that live outside the daily series queue (shown right after the beginner's guide).
EXTRA = {
    "en": [("/blog/seedance-2-5-for-small-business.html", "Seedance 2.5 for small business: real costs and Draft mode", PART["en"].format(n=1)),
           ("/blog/seedance-2-5-prompts-references-sound.html", "Seedance 2.5 references, prompts and sound", PART["en"].format(n=2)),
           ("/blog/seedance-2-5-edit-extend-sell-video.html", "Seedance 2.5 Edit, Extend and client pipelines", PART["en"].format(n=3)),
           ("/blog/grow-with-video-ai-video-production-48-hours.html", "Grow with video: AI video production in 48 hours", "AI Video")],
    "es": [("/blog/seedance-2-5-para-pequenas-empresas.html", "Seedance 2.5 para pequeñas empresas: costes reales y modo Draft", PART["es"].format(n=1)),
           ("/blog/seedance-2-5-referencias-prompts-sonido.html", "Seedance 2.5: referencias, prompts y sonido", PART["es"].format(n=2)),
           ("/blog/seedance-2-5-editar-extender-vender-video.html", "Seedance 2.5: Edit, Extend y flujos para clientes", PART["es"].format(n=3)),
           ("/blog/crecer-con-video-produccion-video-ia-48-horas.es.html", "Crecer con vídeo: producción de vídeo IA en 48 horas", "Vídeo con IA")],
    "it": [("/blog/seedance-2-5-per-piccole-imprese.html", "Seedance 2.5 per piccole imprese: costi reali e modalità Draft", PART["it"].format(n=1)),
           ("/blog/seedance-2-5-riferimenti-prompt-audio.html", "Seedance 2.5: riferimenti, prompt e audio", PART["it"].format(n=2)),
           ("/blog/seedance-2-5-modificare-estendere-vendere-video.html", "Seedance 2.5: modifica, estensione e flussi clienti", PART["it"].format(n=3)),
           ("/blog/crescere-con-i-video-produzione-video-ia-48-ore.it.html", "Crescere con i video: produzione video IA in 48 ore", "Video IA")],
}

CSS = """
.vc-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:26px 0 0}
@media(max-width:900px){.vc-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.vc-grid{grid-template-columns:1fr}}
.vc-card{display:flex;flex-direction:column;background:var(--bg-card,#fffdf8);border:1px solid var(--line,rgba(13,12,10,.14));border-radius:14px;overflow:hidden;text-decoration:none!important;color:var(--text,#0d0c0a)!important;transition:transform .15s ease,border-color .15s ease}
.vc-card:hover{transform:translateY(-3px);border-color:var(--accent,#3d6b22)}
.vc-img{display:block;aspect-ratio:1200/630;background:#e9e4d6;overflow:hidden}
.vc-img img{display:block;width:100%;height:100%;object-fit:cover}
.vc-body{display:flex;flex-direction:column;gap:10px;padding:16px 18px 20px;flex:1}
.vc-tag{align-self:flex-start;font-family:var(--font-mono,"IBM Plex Mono",monospace);font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:var(--accent,#3d6b22);border:1px solid rgba(61,107,34,.4);padding:3px 9px;border-radius:20px}
.vc-tag.start{background:#9fe870;color:#0d0c0a;border-color:#0d0c0a}
.vc-title{font-family:var(--font-display,Fraunces,Georgia,serif);font-weight:700;font-size:18px;line-height:1.25}
"""


def og_image(href):
    p = ROOT / href.split("#")[0].lstrip("/")
    try:
        m = re.search(r'property="og:image" content="https://aicoachalex\.com([^"]+)"', p.read_text())
        return m.group(1) if m else None
    except OSError:
        return None


def card(href, title, tag, start=False):
    img = og_image(href)
    pic = (f'<span class="vc-img"><img src="{img}" alt="" width="1200" height="630" loading="lazy" decoding="async"></span>'
           if img else '<span class="vc-img"></span>')
    return (f'<a class="vc-card" href="{href}">{pic}<span class="vc-body">'
            f'<span class="vc-tag{" start" if start else ""}">{html.escape(tag)}</span>'
            f'<span class="vc-title">{html.escape(title, quote=False)}</span></span></a>')


def series_items(lang, published_dirs):
    out = []
    for d in published_dirs:
        try:
            m = json.loads((SERIES / d / ("meta.json" if lang == "en" else f"meta.{lang}.json")).read_text())
        except OSError:
            continue
        href = f"/blog/{m['slug']}.html" if lang == "en" else f"/blog/{m['local_slug']}.{lang}.html"
        if not (ROOT / href.lstrip("/")).exists():
            continue
        title = (m.get("resource_title") if lang == "en" else None) or m["og_title"]
        out.append((href, title, m["tag"]))
    return out


def published_dirs():
    q = json.loads((SERIES / "queue.json").read_text())
    return [i["dir"] for i in q if i.get("published")]


def cards_html(lang, dirs=None):
    """All video article cards for one language: start here, one-off posts, then the series (oldest first)."""
    dirs = published_dirs() if dirs is None else dirs
    g = GUIDE[lang]
    parts = [card(g[0], g[1], START[lang], start=True)]
    parts += [card(*x) for x in EXTRA[lang] if (ROOT / x[0].lstrip("/")).exists()]
    parts += [card(*x) for x in series_items(lang, dirs)]
    return "\n".join("      " + p for p in parts)
