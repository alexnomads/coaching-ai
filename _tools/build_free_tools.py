#!/usr/bin/env python3
"""Build the five free AI tools: site pages, the tools index (EN/ES/IT) and the GitHub repositories.

  python3 _tools/build_free_tools.py                      site pages only
  python3 _tools/build_free_tools.py --images             also render the share images (needs fonts in /tmp/fontpkg)
  python3 _tools/build_free_tools.py --repos DIR          also write one folder per repository into DIR

Text: _content/free-tools/tools_content.py   Engine: engine.js, engine.css
_content/free-tools/config.json  "github_live": true shows the "See the code on GitHub" links. Keep it false until
the repositories exist, otherwise the links are dead.
"""
import html, json, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_content/free-tools"
sys.path[:0] = [str(SRC), str(ROOT / "_tools")]
from tools_content import TOOLS, UI
SITE, BOOK, ORG = "https://aicoachalex.com", "https://alessandrocapezza.youcanbook.me/", "https://github.com/AICoachAlex"
LIVE = json.loads((SRC / "config.json").read_text())["github_live"]
INDEX = {"en": "free-ai-tools/", "es": "es/herramientas-ia-gratis/", "it": "it/strumenti-ia-gratis/"}
e = lambda s: html.escape(s, quote=True)
OFFER_BTN = {l: UI[l]["book"] for l in UI}


def page(t, repo=False):
    utm = f"?utm_source=github&utm_medium=repo&utm_campaign={t['id']}"
    site = SITE if repo else ""
    langs = {}
    for l, c in t["langs"].items():
        end = utm if repo else ""
        langs[l] = {**c, "ui": UI[l], "href": {"home": site + ("/" if l == "en" else f"/index.{l}.html") + end, "article": site + t["article"][l] + end,
                    "all": site + "/" + INDEX[l] + end, "code": f"{ORG}/{t['id']}", "book": BOOK + utm if repo else BOOK}}
    data = json.dumps({"id": t["id"], "type": t["type"], "langs": langs}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    c, u = langs["en"], UI["en"]
    h = lambda k: e(c["href"][k])
    url = f"{SITE}/free-ai-tools/{t['id']}/"
    img = f"{SITE}/assets/free-ai-tools/{t['id']}.jpg"
    logo = "assets/ai-coach-alex-logo.png" if repo else "/assets/aicoachalex-mark-96.webp"
    if repo:
        head = f'<title>{e(t["title"])}</title>\n<meta name="description" content="{e(t["desc"])}">\n<link rel="icon" href="{logo}">\n<style>{(SRC/"engine.css").read_text()}</style>'
    else:
        shell = (ROOT / "github-for-business.html").read_text()
        track = re.search(r"<!-- Tracking.*?<!-- End tracking -->", shell, re.S).group(0)
        fonts = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?rel="stylesheet">', shell, re.S).group(0)
        ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": c["name"], "url": url, "description": t["desc"], "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
              "isAccessibleForFree": True, "inLanguage": ["en", "es", "it"], "image": img, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "author": {"@type": "Person", "@id": SITE + "/#alessandro", "name": "Alessandro Capezza", "url": SITE + "/about.html"}}
        if LIVE: ld["sameAs"] = f"{ORG}/{t['id']}"
        head = (f'<title>{e(t["title"])}</title>\n<meta name="description" content="{e(t["desc"])}">\n<link rel="canonical" href="{url}">\n<link rel="icon" type="image/png" href="/assets/favicon.png">\n'
                f'<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">'
                f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">\n'
                f'{track}\n{fonts}\n<style>{(SRC/"engine.css").read_text()}</style>\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    code = f'<li><a data-href="code" data-t="code" href="{h("code")}">{u["code"]}</a></li>' if LIVE or repo else ""
    foot = ('' if repo else '<a href="/privacy.html">Privacy</a>')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head}
</head>
<body>
<header class="top"><div class="w"><a class="brand" data-href="home" href="{h("home")}"><img src="{logo}" alt="" width="40" height="40"><span>AI Coach Alex</span></a>
<div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="es" aria-pressed="false">ES</button><button type="button" data-lang="it" aria-pressed="false">IT</button></div></div></header>
<main class="w">
<h1 data-t="h1">{e(c["h1"])}</h1>
<p class="sub" data-t="sub">{e(c["sub"])}</p>
<p class="priv" data-t="priv">{e(u["priv"])}</p>
<form class="card" id="app" novalidate></form>
<div id="result" aria-live="polite"></div>
<noscript><p>This tool needs JavaScript.</p></noscript>
<section class="more">
<div class="offer"><h2 data-t="offer_h">{e(c["offer_h"])}</h2><p data-t="offer">{e(c["offer"])}</p><a class="btn" data-href="book" data-t="book" href="{h("book")}" target="_blank" rel="noopener">{e(u["book"])}</a></div>
<h2 data-t="more">{e(u["more"])}</h2>
<ul class="links"><li><a data-href="article" data-t="article" href="{h("article")}">{e(u["article"])}</a></li>{code}<li><a data-href="all" data-t="all" href="{h("all")}">{e(u["all"])}</a></li></ul>
</section>
</main>
<footer><div class="w"><p data-t="about">{e(u["about"])}</p><a href="https://www.linkedin.com/in/alessandrocapezza/">LinkedIn</a><a href="https://www.youtube.com/@alexislimitless">YouTube</a><a href="https://www.instagram.com/alexislimitless/">Instagram</a>{foot}</div></footer>
<script>window.TOOL={data};</script>
<script>{(SRC/"engine.js").read_text()}</script>
</body>
</html>
'''


IDX = {
 "en": dict(title="Free AI Tools for Small Business | AI Coach Alex", desc="Five free AI tools for small business owners and marketers: marketing audit, AI readiness test, ROI calculator, competitor agent and proposal generator.",
   eyebrow="Free AI tools · no sign-up", h1="Free AI tools for your <em>business.</em>", answer="Five small tools I built for owners and marketers. Each one answers a single question, works on your phone and keeps what you enter in your browser. When you're done, copy the prompt it gives you and carry on with your own AI assistant.",
   use="Pick the question you <em>have.</em>", go="Open the tool", code="Code on GitHub", art="Guide", why="Why they're <em>free.</em>",
   why_p="I teach business owners to build small tools like these with AI. Giving them away shows you what one looks like before you pay for a lesson. If you'd like one made for your own customers, bring the idea to a 50-minute session.", hub="GitHub for your business", hubu="/github-for-business.html"),
 "es": dict(title="Herramientas de IA gratis para pymes | AI Coach Alex", desc="Cinco herramientas de IA gratis para pymes y marketing: auditoría, test de preparación, calculadora de ROI, análisis de competencia y propuestas.",
   eyebrow="Herramientas de IA gratis · sin registro", h1="Herramientas de IA gratis para tu <em>negocio.</em>", answer="Cinco herramientas pequeñas que he creado para dueños de negocio y equipos de marketing. Cada una responde a una sola pregunta, funciona en el móvil y deja en tu navegador lo que escribes. Al terminar, copia el prompt que te da y sigue con tu propio asistente de IA.",
   use="Elige la pregunta que <em>tienes.</em>", go="Abrir la herramienta", code="Código en GitHub", art="Guía", why="Por qué son <em>gratis.</em>",
   why_p="Enseño a dueños de negocio a crear herramientas pequeñas como estas con IA. Al regalarlas, puedes ver cómo es una antes de pagar una clase. Si quieres una para tus propios clientes, trae la idea a una sesión de 50 minutos.", hub="GitHub para tu empresa", hubu="/github-para-empresas.es.html"),
 "it": dict(title="Strumenti IA gratis per piccole imprese | AI Coach Alex", desc="Cinque strumenti IA gratis per piccole imprese e marketing: audit, test di preparazione, calcolatore ROI, analisi dei concorrenti e proposte.",
   eyebrow="Strumenti IA gratis · senza registrazione", h1="Strumenti IA gratis per la tua <em>attività.</em>", answer="Cinque piccoli strumenti che ho creato per titolari e team marketing. Ognuno risponde a una sola domanda, funziona sul telefono e lascia nel tuo browser quello che scrivi. Alla fine copia il prompt che ti dà e continua con il tuo assistente IA.",
   use="Scegli la domanda che <em>hai.</em>", go="Apri lo strumento", code="Codice su GitHub", art="Guida", why="Perché sono <em>gratis.</em>",
   why_p="Insegno ai titolari a creare con l'IA piccoli strumenti come questi. Regalandoli, puoi vedere com'è fatto uno prima di pagare una lezione. Se ne vuoi uno per i tuoi clienti, porta l'idea a una sessione di 50 minuti.", hub="GitHub per la tua azienda", hubu="/github-per-aziende.it.html"),
}


def index(lang):
    from build_github_hub import PAGE, name
    c, u = IDX[lang], UI[lang]
    s = (ROOT / PAGE[lang]).read_text()
    head, rest = s.split('<header class="hero wrap">', 1)
    foot = '<footer class="footer">' + rest.split('<footer class="footer">', 1)[1]
    menu_a = head.index("<nav") if "<nav" in head else head.index("</head>")
    meta, nav = head[:menu_a], head[menu_a:]
    for l in PAGE:   # canonical, hreflang, og:url in the head; language switch in the nav
        meta = meta.replace(f"{SITE}/{PAGE[l]}", f"{SITE}/{INDEX[l]}")
        nav = re.sub(rf'href="/{re.escape(PAGE[l])}"(?=[^>]*>(?:EN|ES|IT)<)', f'href="/{INDEX[l]}"', nav)
    ot = re.search(r"<title>(.*?)</title>", meta).group(1); od = re.search(r'name="description" content="([^"]*)"', meta).group(1)
    meta = meta.replace(ot, e(c["title"])).replace(od, e(c["desc"]))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": f"{SITE}/{INDEX[lang]}", "name": c["title"], "description": c["desc"], "inLanguage": lang, "author": {"@id": SITE + "/#alessandro"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "name": t["langs"][lang]["name"], "url": f"{SITE}/free-ai-tools/{t['id']}/"} for i, t in enumerate(TOOLS, 1)]}}
    meta = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m.group(1) + json.dumps(ld, ensure_ascii=False) + m.group(2), meta, count=1, flags=re.S)
    meta = meta.replace(f"assets/github/{name(lang)}.jpg", "assets/free-ai-tools/free-ai-tools.jpg")
    cards = ""
    for t in TOOLS:
        k = t["langs"][lang]
        code = f'<br><a href="{ORG}/{t["id"]}" target="_blank" rel="noopener">{c["code"]}</a>' if LIVE else ""
        cards += (f'<div class="report-card"><div class="rc-name">{e(k["name"])}</div><div class="rc-body">{e(k["sub"])}<br><a class="gh-go" href="/free-ai-tools/{t["id"]}/{"" if lang == "en" else "?lang=" + lang}">{c["go"]} →</a>'
                  f'<br><a href="{t["article"][lang]}">{c["art"]}</a>{code}</div></div>\n')
    body = f'''<header class="hero wrap">
  <div class="eyebrow">{c["eyebrow"]}</div>
  <h1>{c["h1"]}</h1>
  <p class="answer">{c["answer"]}</p>
  <div class="hero-cta"><a class="btn btn-lime" href="#tools">{re.sub("<.*?>", "", c["use"]).rstrip(".")}</a> <a class="btn btn-out" href="{c["hubu"]}">{c["hub"]}</a></div>
</header>
<section id="tools"><div class="wrap"><h2>{c["use"]}</h2><div class="report-grid two">
{cards}</div></div></section>
<section class="final"><div class="wrap"><h2>{c["why"]}</h2><p>{c["why_p"]}</p><a class="btn btn-lime" href="{BOOK}" target="_blank" rel="noopener" data-cta="free-tools-{lang}-book">{u["book"]}</a></div></section>

'''
    out = ROOT / INDEX[lang] / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(meta + nav + body + foot)


def images():
    import io
    from playwright.sync_api import sync_playwright
    from PIL import Image
    from render_video_series_images import fonts_css, BASE
    from github_visuals import alex, skyline, ICON, brand
    icons = {**ICON, "ai-marketing-audit": '<circle cx="11" cy="11" r="7"/><path d="m16.5 16.5 4 4M8 11h.01M11 8v6M14 10v2"/>', "small-business-ai-readiness-test": '<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="m8 9 1.5 1.5L12 8M8 15.5l1.5 1.5 2.500-2.500M14.500 9.500h2M14.500 16h2"/>',
             "ai-automation-roi-calculator": ICON["calc"], "competitor-analysis-agent": ICON["agent"], "marketing-proposal-generator": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h4"/>'}
    out = ROOT / "assets/free-ai-tools"; out.mkdir(parents=True, exist_ok=True)
    css = fonts_css("/tmp/fontpkg/node_modules") + BASE
    def art(title, ks):
        w, h, base = 1200, 630, 540
        size = 150 if len(ks) == 1 else 92
        ic = "".join(f'<div style="width:{size}px;height:{size}px;border-radius:22px;background:#f8f6f1;border:5px solid #9fe870;display:flex;align-items:center;justify-content:center"><svg width="{int(size*.62)}" height="{int(size*.62)}" viewBox="0 0 24 24" fill="none" stroke="#163300" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg></div>' for k in ks)
        return (f'<div style="position:relative;width:{w}px;height:{h}px;background:radial-gradient(ellipse at 78% 60%,#1c3310 0%,#0d0c0a 70%);color:#f8f6f1;overflow:hidden"><div style="position:absolute;left:640px;top:0;width:560px;height:{h}px;overflow:hidden">{skyline(560, base, seed=9, lo=4, hi=10)}</div>'
                f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0"><path d="M0 {base}H{w}" stroke="#9fe870" stroke-width="10"/></svg><div style="position:absolute;right:70px;top:{base-23*17+11}px">{alex(17)}</div>'
                f'<div style="position:absolute;left:60px;top:60px;width:780px"><div style="display:flex;gap:14px;margin-bottom:30px">{ic}</div><h1 class="f" style="font-size:76px;line-height:1.05;font-weight:800">{title}</h1></div>{brand(60, 566, 34)}</div>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        def shot(m, f):
            pg = b.new_page(viewport={"width": 1200, "height": 630}); pg.set_content(f"<html><head><style>{css}</style></head><body>{m}</body></html>"); pg.wait_for_timeout(250)
            Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(out / f, quality=88); pg.close()
        for t in TOOLS: shot(art(e(t["langs"]["en"]["name"]) + ' <em style="color:#9fe870">free</em>', [t["id"]]), t["id"] + ".jpg")
        shot(art('Five free AI tools for your <em style="color:#9fe870">business</em>', [t["id"] for t in TOOLS]), "free-ai-tools.jpg")
        b.close()


if __name__ == "__main__":
    for t in TOOLS:
        d = ROOT / "free-ai-tools" / t["id"]; d.mkdir(parents=True, exist_ok=True); (d / "index.html").write_text(page(t))
    for l in INDEX: index(l)
    if "--images" in sys.argv: images()
    if "--repos" in sys.argv:
        from free_tools_repos import write_repos
        write_repos(pathlib.Path(sys.argv[sys.argv.index("--repos") + 1]))
    print("built", len(TOOLS), "tools; github links", "ON" if LIVE else "OFF")
