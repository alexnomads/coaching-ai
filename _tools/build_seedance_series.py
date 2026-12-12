#!/usr/bin/env python3
"""Build the 3 part Seedance 2.5 guide (EN, ES, IT = 9 pages) from _content/seedance-series/src/*.html.

Each source file is a stand-alone article (own <head>, CSS, <main>). This script wraps the article body,
unchanged, in the site's blog template (nav, footer, article layout, language switcher), uses the
localised "grow with video" post of the same language as the template base, rewrites the series links to
the final slugs, writes blog/<slug>.html and adds the cards to blog/index*.html and the sitemap.

  python3 _tools/build_seedance_series.py
"""
import html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_content/seedance-series/src"
BASE = "https://aicoachalex.com"
DATE = "2026-12-12"
LINKEDIN = "https://www.linkedin.com/in/alessandrocapezza/"
IMG_DIR = "/assets/blog/seedance-2-5/"
BASES = {"en": "blog/grow-with-video-ai-video-production-48-hours.html",
         "es": "blog/crecer-con-video-produccion-video-ia-48-horas.es.html",
         "it": "blog/crescere-con-i-video-produzione-video-ia-48-ore.it.html"}
OLD_BASE_SLUG = {"en": "grow-with-video-ai-video-production-48-hours",
                 "es": "crecer-con-video-produccion-video-ia-48-horas",
                 "it": "crescere-con-i-video-produzione-video-ia-48-ore"}
L10N = {
    "en": dict(back="← Back to Blog", min="min read", by="By", date="12 Dec 2026", index="/blog/", tag="AI Video",
               read="Read article", mon="Dec", crumb="Blog"),
    "es": dict(back="← Volver al Blog", min="min de lectura", by="Por", date="12 dic 2026", index="/blog/index.es.html",
               tag="Vídeo con IA", read="Leer artículo", mon="dic", crumb="Blog"),
    "it": dict(back="← Torna al Blog", min="min di lettura", by="Di", date="12 dic 2026", index="/blog/index.it.html",
               tag="Video IA", read="Leggi l'articolo", mon="dic", crumb="Blog"),
}
# (lang, part) -> source file, final slug, SEO <title> (<=70 incl. the site suffix when it fits), meta description (<=160)
PAGES = {
 ("en", 1): ("part-1-seedance-2-5-for-small-business.html", "seedance-2-5-for-small-business",
             "Seedance 2.5 for small business: costs and Draft mode, part 1",
             "Seedance 2.5 makes 30 second AI videos with sound in one pass. The Draft workflow, real credit costs, and where Venice and Higgsfield fit."),
 ("en", 2): ("part-2-seedance-2-5-prompts-references-sound.html", "seedance-2-5-prompts-references-sound",
             "Seedance 2.5 references, prompts and sound, part 2",
             "Keep the same face, product and room in every AI video shot. Seedance 2.5 references, Elements, camera direction, sound markers and prompt templates."),
 ("en", 3): ("part-3-seedance-2-5-edit-extend-sell-video.html", "seedance-2-5-edit-extend-sell-video",
             "Seedance 2.5 Edit, Extend and client pipelines, part 3",
             "Fix one detail without regenerating the take, extend a clip, and run six Seedance 2.5 pipelines for product ads, avatars and client films."),
 ("es", 1): ("part-1-seedance-2-5-para-pequenas-empresas-es.html", "seedance-2-5-para-pequenas-empresas",
             "Seedance 2.5 para pequeñas empresas: costes y Draft, parte 1",
             "Seedance 2.5 crea vídeos con IA de 30 segundos con sonido en una pasada. El flujo Draft, los costes reales en créditos y dónde encajan Venice y Higgsfield."),
 ("es", 2): ("part-2-seedance-2-5-referencias-prompts-sonido-es.html", "seedance-2-5-referencias-prompts-sonido",
             "Seedance 2.5: referencias, prompts y sonido, parte 2",
             "Mantén la misma cara, producto y espacio en cada plano de vídeo con IA. Referencias de Seedance 2.5, Elements, dirección de cámara, sonido y plantillas."),
 ("es", 3): ("part-3-seedance-2-5-editar-extender-vender-video-es.html", "seedance-2-5-editar-extender-vender-video",
             "Seedance 2.5: Edit, Extend y flujos para clientes, parte 3",
             "Corrige un detalle sin regenerar la toma, extiende un clip y ejecuta seis flujos de Seedance 2.5 para anuncios, avatares y películas para clientes."),
 ("it", 1): ("part-1-seedance-2-5-per-piccole-imprese-it.html", "seedance-2-5-per-piccole-imprese",
             "Seedance 2.5 per piccole imprese: costi e Draft, parte 1",
             "Seedance 2.5 crea video AI di 30 secondi con audio in un solo passaggio. Il flusso Draft, i costi reali in crediti e il ruolo di Venice e Higgsfield."),
 ("it", 2): ("part-2-seedance-2-5-riferimenti-prompt-audio-it.html", "seedance-2-5-riferimenti-prompt-audio",
             "Seedance 2.5: riferimenti, prompt e audio, parte 2",
             "Mantieni lo stesso volto, prodotto e stanza in ogni ripresa video AI. Riferimenti Seedance 2.5, Elements, regia camera, audio e modelli di prompt."),
 ("it", 3): ("part-3-seedance-2-5-modificare-estendere-vendere-video-it.html", "seedance-2-5-modificare-estendere-vendere-video",
             "Seedance 2.5: modifica, estensione e flussi clienti, parte 3",
             "Correggi un dettaglio senza rigenerare la ripresa, estendi una clip e usa sei flussi Seedance 2.5 per pubblicità, avatar e film per clienti."),
}
SRC2SLUG = {v[0]: v[1] for v in PAGES.values()}
URL = lambda lang, part: f"{BASE}/blog/{PAGES[(lang, part)][1]}.html"

CSS = """<style id="seedance-css">
.article-body.sd{--sd-paper:#fffdf8;--sd-line:#ddd5c5;--sd-deep:#12351f;--sd-lime:#9fe870}
.sd h1,.sd h2,.sd h3{font-family:'Fraunces',Georgia,serif}
.sd h3{font-size:1.2rem;font-weight:700;line-height:1.25;margin:1.6rem 0 .5rem}
.sd .post-figure{margin:0 0 2rem}
.sd ul,.sd ol{margin:0 0 1.25rem;padding-left:1.4rem;color:var(--muted);font-size:1.1rem;line-height:1.7}
.sd .short,.sd .cta,.sd .series{border:1px solid var(--black);border-radius:14px;padding:1.1rem 1.25rem;background:var(--sd-paper);margin:1.5rem 0}
.sd .short p:last-child,.sd .cta p:last-child,.sd .series p:last-child{margin-bottom:0}
.sd .short p,.sd .series p,.sd .series li,.sd .cta p{color:var(--black)}
.sd .series ol{margin:.4rem 0 0}
.sd .cta.dark{background:var(--sd-deep);border-color:var(--sd-deep)}
.sd .cta.dark,.sd .cta.dark p{color:#fff}
.sd .cta .small,.sd .cta p.small{color:var(--muted)}
.sd .cta.dark p.small{color:rgba(255,255,255,.75)}
.sd .cta.dark a:not(.button){color:var(--sd-lime)}
.sd .button{display:inline-block;background:var(--sd-lime);color:var(--black)!important;padding:.6rem 1.05rem;border-radius:999px;text-decoration:none!important;font-weight:700;font-size:.95rem;margin:.35rem .4rem .35rem 0;border:1px solid var(--black)}
.sd .button.ghost{background:transparent;color:inherit!important;border-color:currentColor}
.sd .cta.dark .button:not(.ghost){border-color:var(--sd-lime)}
.sd .small,.sd p.small{font-size:.9rem;line-height:1.6;color:var(--muted)}
.sd .sd-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:1rem 0 1.5rem}
.sd table{border-collapse:collapse;width:100%;min-width:520px;font-size:.95rem}
.sd th,.sd td{border:1px solid var(--sd-line);padding:.55rem .65rem;text-align:left;vertical-align:top;background:var(--sd-paper);color:var(--black);line-height:1.5}
.sd th{font-weight:700}
.sd pre{background:var(--black);color:#f3efe4;border-radius:12px;padding:1rem;overflow:auto;font-size:.88rem;line-height:1.55;white-space:pre-wrap;word-break:break-word;margin:1rem 0 1.5rem}
.sd code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.92em}
.sd p code,.sd li code,.sd td code{background:rgba(13,12,10,.07);padding:.05em .3em;border-radius:4px}
.sd .button,.sd .cta .button{white-space:normal}
@media (max-width:520px){.sd .button{display:block;text-align:center;margin-right:0}}
</style>"""


def grab(pat, s, flags=re.S):
    m = re.search(pat, s, flags)
    return m.group(1) if m else None


def sd_body(src, lang, part):
    main = grab(r"<main>(.*?)</main>", src)
    eyebrow = grab(r'<p class="eyebrow">(.*?)</p>', main)
    h1 = grab(r"<h1>(.*?)</h1>", main)
    img = re.search(r'<p><img class="header-img" src="([^"]+)" alt="([^"]*)" width="(\d+)" height="(\d+)"[^>]*></p>', main)
    assert eyebrow and h1 and img, (lang, part)
    rest = main[img.end():].strip()
    # series navigation and any other sibling link -> final slugs, same language
    for f, slug in SRC2SLUG.items():
        rest = rest.replace(f'href="{f}"', f'href="/blog/{slug}.html"')
    assert not re.search(r'href="part-', rest), (lang, part)
    # booking buttons: keep the URL, add tracking attribute and rel
    rest = re.sub(r'<a class="button" href="(https://alessandrocapezza\.youcanbook\.me/)" target="_blank">',
                  rf'<a class="button" href="\1" target="_blank" rel="noopener" data-cta="seedance-{lang}-part{part}-book">', rest)
    # mobile friendly tables, content untouched
    rest = re.sub(r"(<table>.*?</table>)", r'<div class="sd-scroll">\1</div>', rest, flags=re.S)
    words = len(re.sub(r"<[^>]+>", " ", main).split())
    return dict(eyebrow=eyebrow, h1=h1, src=img.group(1), alt=img.group(2), w=img.group(3), h=img.group(4),
                rest=rest, minutes=max(1, round(words / 200)), words=words)


def faq_pairs(rest):
    blk = re.search(r"<h2>FAQ</h2>(.*?)(?:<p class=\"small\"><strong>(?:Sources|Fuentes|Fonti)|$)", rest, re.S)
    if not blk:
        return []
    return [(html.unescape(re.sub(r"<[^>]+>", "", q)).strip(), html.unescape(re.sub(r"<[^>]+>", "", a)).strip())
            for q, a in re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", blk.group(1), re.S)]


def build(lang, part):
    f, slug, title, desc = PAGES[(lang, part)]
    src = (SRC / f).read_text()
    b = sd_body(src, lang, part)
    L = L10N[lang]
    esc = lambda s: html.escape(s, quote=True)
    url = URL(lang, part)
    og_title = html.unescape(grab(r'og:title" content="([^"]*)"', src))
    og_desc = html.unescape(grab(r'og:description" content="([^"]*)"', src))
    og_img = grab(r'og:image" content="([^"]*)"', src)
    assert og_img == f"{BASE}{b['src']}", (og_img, b["src"])
    assert len(desc) <= 160, (f, len(desc))
    page_title = title + " — AI Coach Alex" if len(title) + 16 <= 70 else title
    assert len(page_title) <= 70, (f, len(page_title))

    t = (ROOT / BASES[lang]).read_text()
    # --- head ---
    t = t.replace(OLD_BASE_SLUG[lang], slug)   # canonical, og:url, switcher, breadcrumbs of the base page
    t = re.sub(r"<title>.*?</title>", lambda _: f"<title>{esc(page_title)}</title>", t, count=1)
    for prop, val in (("description", desc), ("og:description", og_desc), ("twitter:description", og_desc)):
        t = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m, v=val: m.group(1) + esc(v), t)
    for prop in ("og:title", "twitter:title"):
        t = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m: m.group(1) + esc(og_title), t)
    for prop in ("og:image", "twitter:image"):
        t = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m: m.group(1) + og_img, t)
    t = re.sub(r'(<meta property="article:published_time" content=")[^"]*', rf"\g<1>{DATE}", t)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, count=1)
    t = re.sub(r'(<meta property="og:url" content=")[^"]*', rf"\g<1>{url}", t)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL(l, part)}">\n' for l in ("en", "es", "it"))
    alts += f'<link rel="alternate" hreflang="x-default" href="{URL("en", part)}">\n'
    t = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n)+', lambda _: alts, t, count=1)
    # language switcher (desktop + mobile) -> the three versions of this part
    for code in ("en", "es", "it"):
        target = f"/blog/{PAGES[(code, part)][1]}.html"
        t = re.sub(r'<a href="[^"]*"((?: class="on")?) onclick="try\{localStorage\.setItem\(\'preferred-lang\',\'' + code + r'\'\)',
                   lambda m, tg=target: f'<a href="{tg}"{m.group(1)} onclick="try{{localStorage.setItem(\'preferred-lang\',\'' + code + "')", t)
    # --- JSON-LD: the source Article node (kept), plus breadcrumb and FAQ like other posts ---
    sld = json.loads(grab(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', src))
    art = dict(sld)
    art.pop("@context", None)
    art.update({"@id": url + "#article", "image": og_img, "datePublished": DATE, "dateModified": DATE,
                "inLanguage": lang, "mainEntityOfPage": url, "description": desc})
    art["author"] = {"@type": "Person", "name": "Alessandro Capezza", "url": LINKEDIN}
    art["publisher"] = {"@type": "Organization", "name": "AI Coach Alex", "url": BASE + "/",
                        "logo": {"@type": "ImageObject", "url": BASE + "/assets/aicoachalex-mark.png"}}
    graph = [art, {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "AI Coach Alex", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": L["crumb"], "item": BASE + L["index"]},
        {"@type": "ListItem", "position": 3, "name": og_title, "item": url}]}]
    faq = faq_pairs(b["rest"])
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False) + "\n</script>"
    t = re.sub(r'<script type="application/ld\+json">\n.*?\n</script>', lambda _: ld, t, count=1, flags=re.S)
    t = t.replace("</head>", CSS + "\n</head>", 1) if 'id="seedance-css"' not in t else t
    # --- article ---
    header = f"""  <header class="article-header">
    <a href="{L['index']}" class="article-back">{L['back']}</a>
    <div class="article-meta">
      <span class="article-tag">{b['eyebrow']}</span>
      <span>{b['minutes']} {L['min']}</span>
      <span>{L['date']}</span>
      <span>{L['by']} <a class="byline" href="{LINKEDIN}" target="_blank" rel="noopener author">Alessandro Capezza</a></span>
    </div>
    <h1 class="article-title">{b['h1']}</h1>
  </header>"""
    fig = (f'    <figure class="post-figure hero-figure">\n      <img src="{b["src"]}" width="{b["w"]}" height="{b["h"]}" '
           f'alt="{b["alt"]}" fetchpriority="high" decoding="async">\n    </figure>\n\n')
    article = f'<article>\n{header}\n  <div class="article-body sd">\n\n{fig}{b["rest"]}\n\n  </div>\n</article>'
    t = t[:t.index("<article>")] + article + t[t.index("</article>") + len("</article>"):]
    (ROOT / f"blog/{slug}.html").write_text(t)
    return dict(lang=lang, part=part, slug=slug, url=url, og_title=og_title, excerpt=og_desc, minutes=b["minutes"],
                words=b["words"], title=page_title, desc=desc)


def cards(infos):
    for lang in ("en", "es", "it"):
        L = L10N[lang]
        idx = ROOT / ("blog/index.html" if lang == "en" else f"blog/index.{lang}.html")
        s = idx.read_text()
        new = ""
        for i in sorted([x for x in infos if x["lang"] == lang], key=lambda x: x["part"]):
            href = f"/blog/{i['slug']}.html"
            if href in s:
                continue
            new += f"""
  <!-- NEW {DATE} -->
  <a href="{href}" class="blog-card">
    <div class="blog-card-meta">
      <span class="blog-card-tag">{html.escape(L['tag'])}</span>
      <span>{i['minutes']} {L['min']} · 12 {L['mon']} 2026</span>
    </div>
    <h2 class="blog-card-title">{html.escape(i['og_title'])}</h2>
    <p class="blog-card-excerpt">{html.escape(i['excerpt'])}</p>
    <span class="blog-card-read">{L['read']}</span>
  </a>
"""
        if new:
            idx.write_text(s.replace('<section class="blog-grid">\n', '<section class="blog-grid">\n' + new, 1))
        subprocess.call([sys.executable, str(ROOT / "_tools/build_blog_front.py"), lang])
    sm = ROOT / "sitemap.xml"
    x = sm.read_text()
    for i in infos:
        if i["url"] not in x:
            x = x.replace("</urlset>", f"  <url><loc>{i['url']}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>")
    sm.write_text(x)
    # translations that live at their own slug (no .es/.it suffix): tell check_translations where they are
    mp = ROOT / "_tools/blog_series_pages.json"
    data = json.loads(mp.read_text()) if mp.exists() else {}
    for i in infos:
        if i["lang"] != "en":
            en_slug = PAGES[("en", i["part"])][1]
            data.setdefault(en_slug, {})[i["lang"]] = i["slug"]
    mp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    infos = [build(l, p) for l in ("en", "es", "it") for p in (1, 2, 3)]
    cards(infos)
    for i in infos:
        print(i["lang"], i["part"], i["url"], i["minutes"], "min", i["words"], "words")
