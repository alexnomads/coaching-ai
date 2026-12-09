#!/usr/bin/env python3
"""Write article*.html + meta*.json for the 3 Meta Muse articles (EN/ES/IT) from the data below.
Run once; publish_video_series.py --series muse-series then publishes one per day."""
import json, html, pathlib

HERE = pathlib.Path(__file__).parent
BOOK = "https://alessandrocapezza.youcanbook.me/"
HIGGS = "https://higgsfield.ai?fpr=alessandro-8c0b05"
VENICE = "https://venice.ai/chat?ref=05rQoP"
LI = "https://www.linkedin.com/in/alessandrocapezza/"

UI = {
    "en": dict(back="← Back to Blog", min="min read", by="By", short="Short answer", credit="Cover photo: Meta, edited by AI Coach Alex.", faq="FAQ", src="Sources:"),
    "es": dict(back="← Volver al blog", min="min de lectura", by="Por", short="Respuesta corta", credit="Foto de portada: Meta, editada por AI Coach Alex.", faq="Preguntas frecuentes", src="Fuentes:"),
    "it": dict(back="← Torna al blog", min="min di lettura", by="Di", short="Risposta breve", credit="Foto di copertina: Meta, modificata da AI Coach Alex.", faq="Domande frequenti", src="Fonti:"),
}

S_META_EU = '<a href="https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/" target="_blank" rel="noopener">Meta, "Meet Muse: Your Personal AI Agent, Now in the EU"</a> (7 Dec 2026)'
S_PLANS = '<a href="https://www.meta.com/help/subscriptions/1021145227643680/" target="_blank" rel="noopener">Meta Help Center, "About Muse subscriptions"</a>'
S_TNW = '<a href="https://thenextweb.com/news/meta-muse-ai-agent-eu-launch" target="_blank" rel="noopener">The Next Web, EU launch report</a>'
S_SMB = '<a href="https://about.fb.com/news/2026/09/introducing-muse-small-business/" target="_blank" rel="noopener">Meta, "Introducing Muse for Small Business"</a> (29 Sep 2026)'
S_SMT = '<a href="https://www.socialmediatoday.com/news/meta-outlines-muse-ai-use-cases-for-businesses/833308/" target="_blank" rel="noopener">Social Media Today, Muse business use cases</a>'
S_MV = '<a href="https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/" target="_blank" rel="noopener">Meta AI, "Introducing Muse Image and Muse Video"</a> (Jul 2026)'
S_EDITS = '<a href="https://www.unite.ai/?p=505012" target="_blank" rel="noopener">Unite.AI on Edits for Mac and its MCP interface</a> (Nov 2026)'
S_OPUS = '<a href="https://www.opus.pro/blog/meta-muse-prompts-for-creators" target="_blank" rel="noopener">OpusClip, Muse prompts for creators</a>'


def fig(img_dir, stem, alt):
    return f'''    <figure class="post-figure hero-figure">
      <picture>
        <source media="(max-width: 640px)" srcset="/assets/blog/{img_dir}/{stem}-vertical.webp" width="1080" height="1350">
        <img src="/assets/blog/{img_dir}/{stem}.webp" width="1600" height="900" alt="{html.escape(alt)}" fetchpriority="high">
      </picture>
      <figcaption>{{CREDIT}}</figcaption>
    </figure>'''


def cta(cls, h, p, b, tag, second=None):
    s = f'''    <div class="article-cta{(' ' + cls) if cls else ''}">
      <h3>{h}</h3>
      <p>{p}</p>
      <a href="{BOOK}" target="_blank" rel="noopener" data-cta="{tag}-book">{b}</a>'''
    if second:
        s += f'\n      <a href="{second[0]}" class="cta-secondary" data-cta="{tag}-course">{second[1]}</a>'
    return s + "\n    </div>"


def build(d, lang, a):
    u = UI[lang]
    faq = "\n".join(f"      <details><summary>{html.escape(q)}</summary><p>{html.escape(x)}</p></details>" for q, x in a["faq"])
    body = a["body"].replace("{{EARLY}}", cta("inline", *a["early"], f"muse-{d[:2]}-{lang}-early"))
    art = f'''<article>
  <header class="article-header">
    <a href="./" class="article-back">{u["back"]}</a>
    <div class="article-meta">
      <span class="article-tag">{a["tag"]}</span>
      <span>{a["read"]} {u["min"]}</span>
      <span>{{{{DATE}}}}</span>
      <span>{u["by"]} <a class="byline" href="{LI}" target="_blank" rel="noopener author">Alessandro Capezza</a></span>
    </div>
    <h1 class="article-title">{a["h1"]} <em>{a["h1em"]}</em></h1>
    <p class="article-dek">{a["dek"]}</p>
  </header>

  <div class="article-body">

{fig(a["imgdir"], a["stem"], a["alt"]).replace("{CREDIT}", u["credit"])}

    <div class="tldr">
      <span class="tldr-label">{u["short"]}</span>
      <p>{a["tldr"]}</p>
    </div>

{body}

    <h2>{u["faq"]}</h2>
    <div class="faq">
{faq}
    </div>

{cta("", *a["end"], f"muse-{d[:2]}-{lang}-end", a["end2"])}

    <p class="sources"><strong>{u["src"]}</strong> {a["sources"]}</p>

    <div class="related" data-series="muse"></div>

  </div>
</article>
'''
    meta = {"slug": a["en_slug"], "title": a["title"], "og_title": a["og_title"], "description": a["desc"],
            "tag": a["tag"], "read_min": a["read"], "excerpt": a["excerpt"], "keywords": a["keywords"],
            "image": f"/assets/blog/{a['imgdir']}/{a['stem']}-{ {'en': 'guide', 'es': 'guia', 'it': 'guida'}[lang]}.png",
            "faq": a["faq"], "resource_title": a["og_title"]}
    if lang != "en":
        meta["lang"] = lang
        meta["local_slug"] = a["stem"]
    suf = "" if lang == "en" else f".{lang}"
    out = HERE / d
    out.mkdir(exist_ok=True)
    (out / f"article{suf}.html").write_text(art)
    (out / f"meta{suf}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")


from articles import ARTICLES  # noqa: E402

for d, langs in ARTICLES.items():
    for lang, a in langs.items():
        build(d, lang, a)
print("drafts written")
