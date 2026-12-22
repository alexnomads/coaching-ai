#!/usr/bin/env python3
"""Build the Spanish or Italian version of an existing English blog post on aicoachalex.com.

The English page blog/<slug>.html must already exist (built with build_blog_post.py).
This script reuses it as the base, swaps in the translated <article> fragment, localised
metadata, nav and footer (taken from an existing ES/IT post), then:
  - writes blog/<slug>.<lang>.html
  - links EN/ES/IT versions to each other (hreflang + the EN·ES·IT switcher) on every version
  - adds a card at the top of blog/index.<lang>.html
  - adds the URL to sitemap.xml

Usage:
  python3 _tools/build_blog_translation.py meta.<lang>.json article.<lang>.html

meta keys: slug (the English slug), lang (es|it), local_slug (the translated slug in the
target language, e.g. "terminos-meta-ia-errores"; ALWAYS REQUIRED: the keyword a Spanish/Italian
reader would actually search for, never the English slug), title (translated), og_title,
description, date, tag, read_min, excerpt, keywords, image, faq [[q,a],...]

Output is blog/<local_slug>.<lang>.html. The EN slug -> localised slug map is kept in
_tools/blog_slugs.json so every version can find the others. The build refuses to run without a
translated local_slug (rule set by Alessandro, 9 Dec 2026: every ES/IT article gets a translated
keyword slug, always). Old posts translated before the rule keep blog/<slug>.<lang>.html.
"""
import json, re, sys, html, pathlib, datetime

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_blog_post import add_utm, ensure_ctas, ROOT  # noqa: E402

LOCALE_TEMPLATE_SLUG = "how-to-stay-relevant-ai-era"   # existing post with EN/ES/IT versions
L10N = {
    "es": {"copied": "Copiado", "copy": "Copiar", "read": "Leer artículo", "min": "min de lectura",
           "months": "ene feb mar abr may jun jul ago sep oct nov dic"},
    "it": {"copied": "Copiato", "copy": "Copia", "read": "Leggi l'articolo", "min": "min di lettura",
           "months": "gen feb mar apr mag giu lug ago set ott nov dic"},
}
BASE = "https://aicoachalex.com/blog/"
SLUG_MAP = ROOT / "_tools/blog_slugs.json"


def slug_map():
    return json.loads(SLUG_MAP.read_text()) if SLUG_MAP.exists() else {}


def local_slug(slug, lang):
    return slug_map().get(slug, {}).get(lang, slug)


def page_path(slug, lang):
    return f"/blog/{slug}.html" if lang == "en" else f"/blog/{local_slug(slug, lang)}.{lang}.html"


def page_url(slug, lang):
    return "https://aicoachalex.com" + page_path(slug, lang)


def link_versions(slug):
    """Give every existing language version of <slug> the full hreflang set and a working switcher."""
    langs = ["en"] + [l for l in ("es", "it") if (ROOT / page_path(slug, l).lstrip("/")).exists()]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{page_url(slug, l)}">\n' for l in langs)
    alts += f'<link rel="alternate" hreflang="x-default" href="{page_url(slug, "en")}">\n'
    for l in langs:
        p = ROOT / page_path(slug, l).lstrip("/")
        s = p.read_text()
        s = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n)+', alts, s, count=1)
        # language switcher: point each code at that version of this post
        for code in langs:
            target = page_path(slug, code)
            s = re.sub(r'<a href="[^"]*"((?: class="on")?) onclick="try\{localStorage\.setItem\(\\?\'preferred-lang\\?\',\\?\'' + code + r'\\?\'\)',
                       lambda mm: f'<a href="{target}"' + mm.group(0)[mm.group(0).index('"', 9) + 1:], s)
        p.write_text(s)



TITLE_SUFFIX = " — AI Coach Alex"


def _shorten(text, limit):
    """Cut text to <= limit chars at a sentence/word boundary (used instead of failing the daily job)."""
    if len(text) <= limit:
        return text
    cut = text[:limit - 1]
    for sep in (". ", ": ", " — ", " - ", "; ", ", "):
        i = cut.rfind(sep)
        if i >= 30:
            return cut[:i].rstrip(" .:;,-—")
    return cut.rsplit(" ", 1)[0].rstrip(" .:;,-—") + "…"


def seo_meta(m):
    """Return the <title> text and validate lengths (Ahrefs/Google: title <= 70, description <= 160).

    Over-long values are auto-shortened with a WARNING (a daily job must never fail on length): shorten
    "title" (aim for <= 60 chars; "og_title" can stay long) or "description" (aim for <= 155) in meta.json.
    """
    core = re.sub(r"\s*\((?:AI news|Noticias IA|Notizie IA)?\s*\d{1,2} \w{3,4}\.? 20\d\d\)", "", m["title"]).strip()
    if len(core + TITLE_SUFFIX) <= 70:
        page_title = core + TITLE_SUFFIX
    elif len(core) <= 70:
        page_title = core
    else:
        page_title = _shorten(core, 70)
        print(f'WARNING: meta.json "title" is {len(core)} chars; <title> shortened to "{page_title}". Use <= 60 next time ("og_title" can stay long).')
    if len(m["description"]) > 160:
        m["description"] = _shorten(m["description"], 157)
        print(f'WARNING: meta.json "description" was over 160 chars; shortened. Keep it <= 155 next time.')
    return page_title

def main(meta_path, article_path):
    m = json.loads(pathlib.Path(meta_path).read_text())
    slug, lang = m["slug"], m["lang"]
    ls = (m.get("local_slug") or "").strip()
    en_words = set(slug.split("-"))
    if (not ls or ls == slug or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ls)
            or len(set(ls.split("-")) - en_words) < 2):
        sys.exit(f'ERROR: meta.json needs "local_slug": the {lang.upper()} keyword slug a reader would search for '
                 f'(lowercase ASCII, hyphens, no accents), translated, not the English slug "{slug}". '
                 f'Example: "como-usar-grok-para-hacer-crecer-tu-negocio" / "come-usare-grok-per-far-crescere-la-tua-attivita".')
    sm_ = slug_map()
    sm_.setdefault(slug, {})[lang] = ls
    SLUG_MAP.write_text(json.dumps(sm_, indent=1, ensure_ascii=False) + "\n")
    L = L10N[lang]
    esc = lambda s: html.escape(s, quote=True)
    en_url, url = page_url(slug, "en"), page_url(slug, lang)

    base = (ROOT / f"blog/{slug}.html").read_text()
    loc = (ROOT / f"blog/{LOCALE_TEMPLATE_SLUG}.{lang}.html").read_text()
    article = add_utm(pathlib.Path(article_path).read_text(), f"{slug}-{lang}").strip()
    # translations mirror the English post; only guarantee the end booking block exists
    article = ensure_ctas(article, lang, f"news-{m['date']}-{slug}-{lang}", early=False).strip()
    from share_image import share_image
    m["image"] = share_image(article, m["image"])   # share preview = the article's cover (rule, 9 Dec 2026)
    img = f"https://aicoachalex.com{m['image']}"

    s = base
    s = s.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    s = s[:s.index("<article>")] + article + s[s.index("</article>") + len("</article>"):]
    # nav and footer from the localised template
    loc_nav = loc[loc.index("<body>"):loc.index("<article>")].replace(LOCALE_TEMPLATE_SLUG, slug)
    s = s[:s.index("<body>")] + loc_nav + s[s.index("<article>"):]
    loc_footer = loc[loc.index("<footer"):loc.index("</footer>") + len("</footer>")]
    s = s[:s.index("<footer")] + loc_footer + s[s.index("</footer>") + len("</footer>"):]
    s = s.replace("b.textContent='Copied';setTimeout(function(){b.textContent='Copy'}",
                  f"b.textContent='{L['copied']}';setTimeout(function(){{b.textContent='{L['copy']}'}}")

    # head metadata
    s = re.sub(r"<title>.*?</title>", lambda _: f"<title>{esc(seo_meta(m))}</title>", s, count=1)
    for prop in ["og:title", "twitter:title"]:
        s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf"\g<1>{esc(m['og_title'])}", s)
    for prop in ["description", "og:description", "twitter:description"]:
        s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda x: x.group(1) + esc(m["description"]), s)
    for prop in ["og:image", "twitter:image"]:
        s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf"\g<1>{img}", s)
    s = s.replace(f'<link rel="canonical" href="{en_url}">', f'<link rel="canonical" href="{url}">')
    s = s.replace(f'<meta property="og:url" content="{en_url}">', f'<meta property="og:url" content="{url}">')

    # JSON-LD
    def fix_ld(match):
        ld = json.loads(match.group(1))
        for node in ld["@graph"]:
            if node["@type"] == "NewsArticle":
                node.update({"@id": url + "#article", "headline": m["og_title"], "description": m["description"],
                             "image": img, "inLanguage": lang, "keywords": m["keywords"], "mainEntityOfPage": url})
            elif node["@type"] == "BreadcrumbList":
                node["itemListElement"][1]["item"] = f"{BASE}index.{lang}.html"
                node["itemListElement"][2].update({"name": m["og_title"], "item": url})
        ld["@graph"] = [n for n in ld["@graph"] if n["@type"] != "FAQPage"]
        if m.get("faq"):
            ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in m["faq"]]})
        return '<script type="application/ld+json">\n' + json.dumps(ld, indent=1, ensure_ascii=False) + "\n</script>"
    s = re.sub(r'<script type="application/ld\+json">\n(.*?)\n</script>', fix_ld, s, count=1, flags=re.S)

    out = ROOT / page_path(slug, lang).lstrip("/")
    from build_reviews import with_blog_review  # one student review in the closing booking block
    s = with_blog_review(s, lang)
    out.write_text(s)
    link_versions(slug)

    # blog index card
    idx = ROOT / f"blog/index.{lang}.html"
    t = idx.read_text()
    href = page_path(slug, lang)
    if href not in t:
        d = datetime.date.fromisoformat(m["date"])
        mon = L["months"].split()[d.month - 1]
        card = f"""
  <!-- NEW {m['date']} -->
  <a href="{href}" class="blog-card">
    <div class="blog-card-meta">
      <span class="blog-card-tag">{esc(m['tag'])}</span>
      <span>{m['read_min']} {L['min']} · {d.day} {mon} {d.year}</span>
    </div>
    <h2 class="blog-card-title">{esc(m['og_title'])}</h2>
    <p class="blog-card-excerpt">{esc(m['excerpt'])}</p>
    <span class="blog-card-read">{L['read']}</span>
  </a>
"""
        t = t.replace('<section class="blog-grid">\n', '<section class="blog-grid">\n' + card, 1)
        idx.write_text(t)
    # refresh the "Ask the Machine" news front page (lead story, desks, video rail) from the card list
    import subprocess as _sp
    _sp.call([sys.executable, str(ROOT / "_tools/build_blog_front.py"), lang])

    sm = ROOT / "sitemap.xml"
    x = sm.read_text()
    if url not in x:
        x = x.replace("</urlset>", f"  <url><loc>{url}</loc><lastmod>{m['date']}</lastmod></url>\n</urlset>")
        sm.write_text(x)
    print("built", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    # Indexing guardrail: fail loudly if this build left a bad canonical,
    # a page missing from sitemap.xml, or an orphan page.
    import subprocess
    sys.exit(subprocess.call([sys.executable, str(pathlib.Path(__file__).with_name("check_seo.py"))]))
