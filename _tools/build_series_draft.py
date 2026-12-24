#!/usr/bin/env python3
"""Turn a compact article spec into a ready draft for the AI Video / AI Avatar series.

Usage: python3 _tools/build_series_draft.py _content/<series>/<dir>/spec.py
  Works for every article series (video-series, voice-series, ...). Optional _content/<series>/series.json
  overrides the AI Video defaults: {"cta_prefix": "voice", "data_series": "voice-ai",
  "second_url": {"en": "/hub.html", ...}, "strings": {"en": {"cta_h": ..., "end_2": ...}, ...}}

spec.py defines:
  NUM = "02"; DIR = "02-how-to-create-ai-avatar"; TAG = "AI Avatar"; IMG = "video-02-ai-avatar"
  LOGOS = ["higgsfield"]; BADGES = ["HeyGen"]
  L = {"en": {...}, "es": {...}, "it": {...}} with keys:
    slug (en) / local_slug (es, it), title, h1, h1_em, dek, description, excerpt, keywords, read_min,
    tldr (html), body (list of blocks), faq [[q, a]], end_h, end_p, sources (html),
    chips [[big, small] x4], list_title, list_em, items [[title, text] x4], hero_alt, list_alt,
    resource_title (en only, optional)
  body blocks: ("p", html) ("h2", text) ("h3", text) ("ul", [html]) ("ol", [html])
               ("table", [th...], [[td...]...]) ("deal", "higgsfield"|"venice", optional html)
               ("cta",) early booking box   ("figure",) the list image   ("html", raw)
               ("scene", key) an anime scene card from the spec's SCENES (see _tools/anime_visuals.py)
Writes article(.es|.it).html, meta(.es|.it).json, images.json in the draft dir, renders the images,
and appends the draft to queue.json (approved: false) if it isn't there yet.
"""
import sys, json, html, pathlib, runpy, subprocess

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import anime_visuals
from seo_image_names import seo_image_name  # SEO image naming rule, see that file

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "_content/video-series"
HIGGS = "https://higgsfield.ai?fpr=alessandro-8c0b05"
VENICE = "https://venice.ai/chat?ref=05rQoP"
BOOK = "https://alessandrocapezza.youcanbook.me/"
LOGO_FILES = {"higgsfield": "assets/blog/logos/higgsfield.webp", "venice": "assets/blog/logos/venice.webp",
              "googlegemini": "assets/blog/logos/googlegemini.svg", "tiktok": "assets/blog/logos/tiktok.svg",
              "instagram": "assets/blog/logos/instagram.svg", "whatsapp": "assets/blog/logos/whatsapp.svg",
              "runway": "assets/blog/logos/runway.webp", "heygen": "assets/blog/logos/heygen.webp", "kling": "assets/blog/logos/kling.webp"}
T = {
 "en": dict(back="← Back to Blog", min="min read", by="By", short="Short answer", faq="FAQ", src="Sources:",
            h_label="Try Higgsfield", h_text="Start on the free plan to learn the studios, then upgrade when you need commercial rights or more credits.", h_btn="Open Higgsfield →",
            v_label="Start on Venice · $10 bonus", v_text="Sign up with my link and get $10 in credits when you upgrade to Pro: enough to test the premium models before spending your own money.", v_btn="Claim $10 on Venice →",
            disc="Affiliate link: if you sign up through it I may earn a commission, at no extra cost to you.",
            cta_h="Want a guide through the tools?", cta_p="In one-to-one lessons we pick the right tool for your goal, build your first result together and skip months of wasted credits.", cta_b="Book a 49€ first lesson →",
            end_b="Book a 49€ first lesson →", end_2="AI VideoGen course"),
 "es": dict(back="← Volver al blog", min="min de lectura", by="Por", short="Respuesta corta", faq="Preguntas frecuentes", src="Fuentes:",
            h_label="Prueba Higgsfield", h_text="Empieza con el plan gratuito para aprender los estudios y pasa a un plan de pago cuando necesites derechos comerciales o más créditos.", h_btn="Abrir Higgsfield →",
            v_label="Empieza en Venice · 10 $ de regalo", v_text="Regístrate con mi enlace y recibe 10 $ en créditos al pasar a Pro: suficiente para probar los modelos premium antes de gastar tu dinero.", v_btn="Consigue 10 $ en Venice →",
            disc="Enlace de afiliado: si te registras a través de él puedo recibir una comisión, sin coste extra para ti.",
            cta_h="¿Quieres que alguien te guíe entre las herramientas?", cta_p="En clases individuales elegimos la herramienta adecuada para tu objetivo, creamos juntos tu primer resultado y te ahorras meses de créditos desperdiciados.", cta_b="Reservar primera clase de 49 € →",
            end_b="Reservar primera clase de 49 € →", end_2="Curso AI VideoGen"),
 "it": dict(back="← Torna al blog", min="min di lettura", by="Di", short="Risposta breve", faq="Domande frequenti", src="Fonti:",
            h_label="Prova Higgsfield", h_text="Parti dal piano gratuito per imparare gli studi e passa a un piano a pagamento quando ti servono diritti commerciali o più crediti.", h_btn="Apri Higgsfield →",
            v_label="Inizia su Venice · bonus di 10 $", v_text="Iscriviti con il mio link e ricevi 10 $ di crediti quando passi a Pro: abbastanza per provare i modelli premium prima di spendere i tuoi soldi.", v_btn="Ottieni 10 $ su Venice →",
            disc="Link di affiliazione: se ti iscrivi tramite questo link potrei ricevere una commissione, senza costi in più per te.",
            cta_h="Vuoi qualcuno che ti guidi tra gli strumenti?", cta_p="Nelle lezioni individuali scegliamo lo strumento giusto per il tuo obiettivo, creiamo insieme il primo risultato e ti risparmi mesi di crediti sprecati.", cta_b="Prenota la prima lezione da 49 € →",
            end_b="Prenota la prima lezione da 49 € →", end_2="Corso AI VideoGen"),
}


def tx(lang, ctx):
    return {**T[lang], **ctx.get("strings", {}).get(lang, {})}


def block(b, lang, ctx):
    t, k = tx(lang, ctx), b[0]
    if k == "p": return f"    <p>{b[1]}</p>\n"
    if k == "h2": return f"    <h2>{b[1]}</h2>\n"
    if k == "h3": return f"    <h3>{b[1]}</h3>\n"
    if k == "html": return b[1] + "\n"
    if k in ("ul", "ol"):
        return f"    <{k}>\n" + "".join(f"      <li>{x}</li>\n" for x in b[1]) + f"    </{k}>\n"
    if k == "table":
        head = "".join(f"<th>{x}</th>" for x in b[1])
        rows = "".join("        <tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in b[2])
        return f'    <table class="risk-table">\n      <thead><tr>{head}</tr></thead>\n      <tbody>\n{rows}      </tbody>\n    </table>\n'
    if k == "deal":
        which = b[1]
        url, lab, txt, btn = ((HIGGS, t["h_label"], t["h_text"], t["h_btn"]) if which == "higgsfield"
                              else (VENICE, t["v_label"], t["v_text"], t["v_btn"]))
        if len(b) > 2: txt = b[2]
        return (f'    <div class="deal">\n      <div class="deal-text">\n        <span class="deal-label">{lab}</span>\n'
                f'        <p>{txt}</p>\n      </div>\n      <a class="deal-btn" href="{url}" target="_blank" rel="noopener sponsored" '
                f'data-cta="{ctx["prefix"]}-{ctx["num"]}-{lang}-{which}-ref">{btn}</a>\n    </div>\n    <p class="disclosure">{t["disc"]}</p>\n')
    if k == "scene":
        return anime_visuals.figure(ctx["slugs"][lang], lang, ctx["img"], ctx["scenes"][b[1]])
    if k == "cta":
        return (f'    <div class="article-cta inline">\n      <h3>{t["cta_h"]}</h3>\n      <p>{t["cta_p"]}</p>\n'
                f'      <a href="{BOOK}" target="_blank" rel="noopener" data-cta="{ctx["prefix"]}-{ctx["num"]}-{lang}-early-book">{t["cta_b"]}</a>\n    </div>\n')
    if k == "figure":
        d = ctx["img"]
        return (f'    <figure class="post-figure">\n      <picture>\n        <source media="(max-width: 640px)" srcset="/assets/blog/{d}/{seo_image_name(ctx["slugs"][lang], "steps", lang, vertical=True)}" width="1080" height="1350">\n'
                f'        <img src="/assets/blog/{d}/{seo_image_name(ctx["slugs"][lang], "steps", lang)}" width="1600" height="900" alt="{html.escape(ctx["L"]["list_alt"])}" loading="lazy">\n      </picture>\n    </figure>\n')
    raise ValueError(k)


def credit(ctx, lang):
    c = ctx.get("credit")
    if not c: return ""
    import ast, re as _re
    m = _re.match(r' (\{.*?\}): (.*)', c)
    d = ast.literal_eval(m.group(1)); rest = m.group(2)
    on = {"en": "on Unsplash", "es": "en Unsplash", "it": "su Unsplash"}[lang]
    return f" {d[lang]}: " + rest.replace("on Unsplash", on)


def article(lang, L, ctx):
    t = tx(lang, ctx)
    body = "".join(block(b, lang, dict(ctx, L=L)) for b in L["body"])
    faq = "".join(f"      <details><summary>{q}</summary><p>{a}</p></details>\n" for q, a in L["faq"])
    d = ctx["img"]
    return f"""<article>
  <header class="article-header">
    <a href="./" class="article-back">{t['back']}</a>
    <div class="article-meta">
      <span class="article-tag">{ctx['tag']}</span>
      <span>{L['read_min']} {t['min']}</span>
      <span>{{{{DATE}}}}</span>
      <span>{t['by']} <a class="byline" href="https://www.linkedin.com/in/alessandrocapezza/" target="_blank" rel="noopener author">Alessandro Capezza</a></span>
    </div>
    <h1 class="article-title">{L['h1']} <em>{L['h1_em']}</em></h1>
    <p class="article-dek">{L['dek']}</p>
  </header>

  <div class="article-body">

    <figure class="post-figure hero-figure">
      <picture>
        <source media="(max-width: 640px)" srcset="/assets/blog/{d}/{seo_image_name(ctx["slugs"][lang], "hero", lang, vertical=True)}" width="1080" height="1350">
        <img src="/assets/blog/{d}/{seo_image_name(ctx["slugs"][lang], "hero", lang)}" width="1600" height="900" alt="{html.escape(L['hero_alt'])}" fetchpriority="high">
      </picture>
    </figure>

    <div class="tldr">
      <span class="tldr-label">{t['short']}</span>
      <p>{L['tldr']}</p>
    </div>

{body}
    <h2>{t['faq']}</h2>
    <div class="faq">
{faq}    </div>

    <div class="article-cta">
      <h3>{L['end_h']}</h3>
      <p>{L['end_p']}</p>
      <a href="{BOOK}" target="_blank" rel="noopener" data-cta="{ctx['prefix']}-{ctx['num']}-{lang}-end-book">{t['end_b']}</a>
      <a href="{ctx['second_url'][lang]}" class="cta-secondary" data-cta="{ctx['prefix']}-{ctx['num']}-{lang}-end-course">{t['end_2']}</a>
    </div>

    <p class="sources"><strong>{t['src']}</strong> {L['sources']}{credit(ctx, lang)}</p>

    <div class="related" data-series="{ctx['data_series']}"></div>

  </div>
</article>
"""


def strip(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def main(spec_path):
    S = runpy.run_path(spec_path)
    series = pathlib.Path(spec_path).resolve().parent.parent
    cfg = json.loads((series / "series.json").read_text()) if (series / "series.json").exists() else {}
    out = series / S["DIR"]
    out.mkdir(parents=True, exist_ok=True)
    ctx = {"num": S["NUM"], "tag": S["TAG"], "img": S["IMG"],
           "prefix": cfg.get("cta_prefix", "video"), "scenes": S.get("SCENES", {}), "data_series": cfg.get("data_series", "ai-video"),
           "second_url": cfg.get("second_url", {l: "/ai-video-course-booking.html" for l in ("en", "es", "it")}),
           "strings": cfg.get("strings", {}),
           "slugs": {l: (L["slug"] if l == "en" else L["local_slug"]) for l, L in S["L"].items()}}
    if S.get("PHOTO_CREDIT"):
        name, url = S["PHOTO_CREDIT"]
        ctx["credit"] = f' {{"en": "Header photo", "es": "Foto de cabecera", "it": "Foto di copertina"}}: <a href="{url}" target="_blank" rel="noopener">{name}</a> on Unsplash.'
    langs = {}
    for lang, L in S["L"].items():
        suf = "" if lang == "en" else f".{lang}"
        (out / f"article{suf}.html").write_text(article(lang, L, ctx))
        m = {"slug": S["L"]["en"]["slug"], "title": L["title"], "og_title": L["title"], "description": L["description"],
             "tag": S["TAG"], "read_min": L["read_min"], "excerpt": L["excerpt"], "keywords": L["keywords"],
             "image": f"/assets/blog/{S['IMG']}/{seo_image_name(ctx['slugs'][lang], 'og', lang, 'png')}", "faq": [[strip(q), strip(a)] for q, a in L["faq"]]}
        if lang == "en":
            m["resource_title"] = L.get("resource_title", L["title"])
        else:
            m["lang"], m["local_slug"] = lang, L["local_slug"]
        for k, lim in (("title", 60), ("description", 160)):
            if len(m[k]) > lim: print(f"WARN {lang} {k} {len(m[k])} chars")
        (out / f"meta{suf}.json").write_text(json.dumps(m, ensure_ascii=False, indent=1))
        langs[lang] = {"label": S["TAG"], "title": L["h1"] if not L.get("img_title") else L["img_title"],
                       "em": strip(L["h1_em"]) + ".", "chips": L["chips"], "logos": S.get("LOGOS", []),
                       "badges": S.get("BADGES", []), "list_title": L["list_title"], "list_em": L["list_em"], "items": L["items"]}
    imgs = {"out": f"assets/blog/{S['IMG']}", "fonts": "/tmp/fontpkg/node_modules",
            "logos": {k: LOGO_FILES[k] for k in S.get("LOGOS", [])}, "langs": langs, "slugs": ctx["slugs"]}
    if S.get("PHOTO"): imgs["photo"] = S["PHOTO"]
    if S.get("VISUAL_HTML"): imgs["visual_html"] = S["VISUAL_HTML"]
    (out / "images.json").write_text(json.dumps(imgs, ensure_ascii=False, indent=1))
    subprocess.run([sys.executable, str(ROOT / "_tools/render_video_series_images.py"), str(out / "images.json")], check=True)
    if S.get("SCENES"):
        anime_visuals.render(spec_path)
    q = json.loads((series / "queue.json").read_text())
    if not any(i["dir"] == S["DIR"] for i in q):
        item = {"dir": S["DIR"], "approved": False, "published": None}
        if S.get("NOT_BEFORE"):  # optional spec variable: hold publishing until this date (YYYY-MM-DD)
            item["not_before"] = S["NOT_BEFORE"]
        q.append(item)
        (series / "queue.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    print("draft ready:", out)


if __name__ == "__main__":
    main(sys.argv[1])
