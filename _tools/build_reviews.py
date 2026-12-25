# -*- coding: utf-8 -*-
"""Writes the student-review blocks into the pages below, between <!-- reviews:ID --> markers.

Safe to re-run: existing blocks are replaced, the rest of the page is untouched.
Run it again after build_who_i_work_with.py, which rewrites the client-city hubs.
Edit the reviews themselves in reviews_data.py.

    python3 _tools/build_reviews.py
"""
import glob, html, json, os, re
from reviews_data import REVIEWS, COUNT, L, PREPLY, label, GOOGLE, GOOGLE_REVIEWS, HOME_TXT, FAQ, FAQ_H, LANGNAME

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "7"
A = "/assets/reviews/"
CSS = f'<link rel="stylesheet" href="{A}reviews.css?v={V}">'
JS = f'<script src="{A}reviews.js?v={V}" defer></script>'
STAR = "M10 .8l2.5 6.2 6.7.4-5.1 4.3 1.6 6.5L10 14.6l-5.7 3.6 1.6-6.5L.8 7.4l6.7-.4z"
SIL = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" fill="#f3f1f6"/><circle cx="24" cy="18" r="6.5" fill="#121117"/>'
       '<path d="M14.5 35v-3.5a4 4 0 0 1 4-4h11a4 4 0 0 1 4 4V35z" fill="#121117"/></svg>')

ALL = ["francesco", "grace", "matthew", "harold", "yousif", "bertoncello", "leonardo", "enrico", "sam"]
# the first three show; the rest open with a button
CAREER = ["bertoncello", "harold", "grace", "yousif", "matthew", "enrico", "francesco", "leonardo", "sam"]
STUDENTS = ["yousif", "grace", "harold", "bertoncello", "matthew", "leonardo", "enrico", "sam", "francesco"]
# Client city: reviews sit at district level and never next to a workshop, because the workshops are anonymous.
# The Station has a single workshop, so its review is picked by theme (starting out), not by client.
DISTRICTS = {"old-town": ["matthew", "leonardo"], "business-district": ["enrico"], "market-square": ["francesco"], "the-station": ["yousif"]}


def stars(lang):
    return (f'<svg class="rv-stars" viewBox="0 0 116 20" role="img" aria-label="{L[lang]["stars"]}">'
            + "".join(f'<path d="{STAR}" transform="translate({i*24} 0)"/>' for i in range(5)) + "</svg>")


def tag(key, lang):
    """One short line: 'Student review', or 'Translated from Italian' on translations."""
    t = label(key, lang).split(" · ")[-1]
    return t[0].upper() + t[1:]


def card(key, lang, cls):
    r, u = REVIEWS[key], L[lang]
    n = len(r[lang])
    size = "s" if n < 175 else "m" if n < 380 else "l"
    face = (f'<img src="{A}preply-student-{key}.webp" alt="{r["name"]}" width="112" height="112" loading="lazy">' if r["photo"] else SIL)
    more = f'<button type="button" class="rv-more" data-close="{u["close"]}">{u["more"]}</button>' if size == "l" else ""
    core = (f'{stars(lang)}<blockquote cite="{PREPLY}"><p>“{html.escape(r[lang], quote=False)}”</p></blockquote>{more}'
            f'<figcaption class="rv-who">{face}<span><b>{r["name"]}</b><small>{tag(key, lang)}</small></span></figcaption>')
    if cls == "hc-card":
        return f'<figure class="hc-card {size}">{core}</figure>'
    return (f'<figure class="rv-card {size}"><div class="rv-in">{core}</div>'
            f'<img class="rv-logo" src="{A}preply-logo.webp" alt="Preply" width="258" height="79" loading="lazy">'
            f'<img class="rv-chip" src="{A}preply-tutor-alessandro-c.webp" alt="Alessandro C." width="380" height="91" loading="lazy">'
            f'<img class="rv-bub" src="{A}preply-teaching-ai-{lang}.webp" alt="" width="396" height="224" loading="lazy"></figure>')


def link(lang, cta):
    return f'<p class="rv-all"><a href="{PREPLY}" target="_blank" rel="noopener" data-cta="{cta}">{L[lang]["all"]} ↗</a></p>'


def fan(lang, keys, cta, tag="section", extra="", h2=None, eye=None):
    u = L[lang]
    return f"""{CSS}
<{tag} class="rv rv-sec rv-fan{extra}" id="reviews" aria-label="{u['carousel']}">
<div class="rv-head"><p class="rv-eye">{eye or u['eyebrow']}</p><h2>{h2 or u['h2']}</h2><p class="rv-lead">{u['lead']}</p></div>
<div class="rv-deck">
{chr(10).join(card(k, lang, 'rv-card') for k in keys)}
</div>
<div class="rv-ctrl"><button type="button" class="rv-prev" aria-label="{u['prev']}">←</button><div class="rv-dots" aria-hidden="true"></div><button type="button" class="rv-next" aria-label="{u['next']}">→</button></div>
{link(lang, cta)}
</{tag}>
{JS}"""


def happy(lang):
    u = L[lang]
    return f"""{CSS}
  <section class="rv" id="reviews">
    <h2>{u['hc_h2']}</h2>
    <p class="cc-lead">{HOME_TXT[lang]['hp']}</p>
    <div class="hc-grid">
{chr(10).join(card(k, lang, 'hc-card') for k in CAREER)}
    </div>
    <div class="hc-foot"><button type="button" class="btn btn-line" id="hcMore" hidden>{u['hc_more'].format(COUNT)}</button>{link(lang, 'career-reviews-preply')}</div>
  </section>
  {JS}"""


def row(lang, keys, first, last):
    return ((CSS + "\n" if first else "") + '<div class="rv rv-row">' + "\n".join(card(k, lang, "rv-card") for k in keys) + "</div>"
            + ("\n" + JS if last else ""))


ABOUT_H2 = {"en": "What my clients <em>say.</em>", "es": "Qué dicen mis <em>clientes.</em>", "it": "Cosa dicono i miei <em>clienti.</em>"}
ABOUT_EYE = {"en": f"Reviews · 5.0 on Preply · {COUNT} reviews", "es": f"Reseñas · 5,0 en Preply · {COUNT} reseñas", "it": f"Recensioni · 5,0 su Preply · {COUNT} recensioni"}
HOME = ["matthew", "leonardo", "francesco"]


def google_card(r, lang):
    u, t = L[lang], HOME_TXT[lang]
    n = len(r[lang])
    more = f'<button type="button" class="rv-more" data-close="{u["close"]}">{u["more"]}</button>' if n > 420 else ""
    sub = t["g"] if lang == "en" else f'{t["g"]} · {u["tr"].format(LANGNAME[lang]["en"])}'
    return (f'<figure class="hc-card g{" l" if more else ""}">{stars(lang)}<blockquote cite="{GOOGLE}"><p>“{html.escape(r[lang], quote=False)}”</p></blockquote>{more}'
            f'<figcaption class="rv-who"><span class="rv-ini" aria-hidden="true">{r["name"][0]}</span><span><b>{r["name"]}</b><small>{sub}</small></span></figcaption></figure>')


def home(lang):
    u, t = L[lang], HOME_TXT[lang]
    return f"""{CSS}
<section class="rv rv-home" id="reviews" data-video-label="{t['vid']}" data-nav="light" aria-label="{u['carousel']}">
  <div class="rv-head"><h2>{t['h2']}</h2></div>
  <h3 class="rv-src">{t['hp']}</h3>
  <div class="rv-trio">
{chr(10).join(card(k, lang, 'rv-card') for k in HOME)}
  </div>
  <h3 class="rv-src">{t['hg']}</h3>
  <div class="rv-trio rv-google">
{chr(10).join(google_card(r, lang) for r in GOOGLE_REVIEWS)}
  </div>
  <p class="rv-all"><a href="{PREPLY}" target="_blank" rel="noopener" data-cta="home-reviews-preply">{u['all']} ↗</a> <a href="{GOOGLE}" target="_blank" rel="noopener" data-cta="home-reviews-google">{t['all']} ↗</a></p>
</section>
{JS}"""


def proof(lang):
    t = HOME_TXT[lang]
    return (f'<a class="hero-proof" href="#reviews" data-cta="home-proof-line" style="display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;color:#f8f6f1;text-decoration:none;font-size:16px;line-height:1.4">'
            f'<svg viewBox="0 0 116 20" width="104" height="18" aria-hidden="true" style="fill:#9fe870;flex:none">'
            + "".join(f'<path d="{STAR}" transform="translate({i*24} 0)"/>' for i in range(5))
            + f'</svg><span>{t["p"]}</span><span>{t["q"]}</span><span>{t["n"]}</span></a>')


def faq(lang):
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[lang]]}
    items = "\n".join(f'    <details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ[lang]))
    return f"""<section class="rv rv-faq" id="faq" data-nav="light">
  <div class="rv-faq-in">
    <h2>{FAQ_H[lang]}</h2>
    <div>
{items}
    </div>
  </div>
</section>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>"""


def quote(key, lang, left=False):
    """Small quote for dark booking blocks. Inline styles, so it adds no request to the page."""
    r = REVIEWS[key]
    svg = stars(lang).replace('class="rv-stars"', 'width="104" height="18" style="fill:#9fe870;display:block;margin:0 auto 12px"')
    face = (f'<span aria-hidden="true" style="flex:none;width:40px;height:40px;border-radius:50%;'  # not an <img>: check_seo.py reads the first one as the cover
            f'background:url({A}preply-student-{key}.webp) center/cover"></span>') if r["photo"] else ""
    out = (f'<figure style="margin:30px auto 0;padding:24px 0 0;max-width:34rem;border-top:1px solid rgba(159,232,112,.3);text-align:center">{svg}'
            f'<blockquote cite="{PREPLY}" style="margin:0;padding:0;border:0;background:none;font-style:normal"><p style="margin:0;max-width:none;color:#f8f6f1;font-size:18px;line-height:1.5">“{html.escape(r[lang], quote=False)}”</p></blockquote>'
            f'<figcaption style="display:flex;justify-content:center;align-items:center;gap:10px;margin-top:14px;color:#f8f6f1;font-size:15px;line-height:1.35;text-align:left">{face}<span><b>{r["name"]}</b><br>{tag(key, lang)} · Preply</span></figcaption></figure>')
    if left:
        out = (out.replace("margin:30px auto 0", "margin:34px 0 0").replace("text-align:center", "text-align:left")
               .replace("margin:0 auto 12px", "margin:0 0 12px").replace("justify-content:center;", ""))
    return out


def with_blog_review(page, lang):
    """Puts one review inside the closing booking block of a blog post (also called by the blog build tools)."""
    block = "<!-- reviews:blog -->" + quote("harold", lang) + "<!-- /reviews:blog -->"
    old = re.compile(r"<!-- reviews:blog -->.*?<!-- /reviews:blog -->", re.S)
    if old.search(page):
        return old.sub(lambda m: block, page, count=1)
    hits = [m for m in re.finditer(r'<div class="(?:article-cta|cta dark)">(?:(?!<div|</div>).)*(?=</div>)', page, re.S) if "youcanbook.me" in m.group(0)]
    return page[:hits[-1].end()] + block + page[hits[-1].end():] if hits else page


def put(page, rid, block, anchor):
    """anchor: regex; the block goes right after its match."""
    block = f"<!-- reviews:{rid} -->\n{block}\n<!-- /reviews:{rid} -->"
    old = re.compile(rf"<!-- reviews:{rid} -->.*?<!-- /reviews:{rid} -->", re.S)
    if old.search(page):
        return old.sub(lambda m: block, page, count=1)
    m = re.search(anchor, page, re.S)
    if not m:
        raise SystemExit(f"anchor not found for {rid}")
    return page[:m.end()] + "\n" + block + page[m.end():]


def edit(rel, fn):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf-8").read()
    n = fn(s)
    if n != s:
        open(p, "w", encoding="utf-8").write(n)
    print(("updated  " if n != s else "same     ") + rel)


def main():
    edit("about.html", lambda s: put(s, "about", fan("en", ALL, "about-reviews-preply", h2=ABOUT_H2["en"], eye=ABOUT_EYE["en"]), r"<!-- ===== /Real cases ===== -->"))
    for lang in ("es", "it"):
        edit(f"about.{lang}.html", lambda s: put(s, "about", fan(lang, ALL, "about-reviews-preply", "div", " rv-bleed", ABOUT_H2[lang], ABOUT_EYE[lang]),
                                                 r"<main class=\"ai\">.*?<h2>[^<]*</h2>\s*<ul>.*?</ul>"))
    for lang, f in (("en", "ai-career-coach.html"), ("es", "coach-ia-para-tu-carrera.es.html"), ("it", "coach-ia-per-la-carriera.it.html")):
        edit(f, lambda s: put(s, "career", happy(lang), r'<section id="how">.*?</section>'))
    for lang, f in (("en", "ai-for-students.html"), ("es", "ai-para-estudiantes.es.html"), ("it", "ia-per-studenti.it.html")):
        edit(f, lambda s: put(s, "students", fan(lang, STUDENTS, "students-reviews-preply"), r'<section class="stu-sec[^"]*" aria-label="Preply">.*?</section>'))
    for lang, f in (("en", "who-i-work-with/index.html"), ("es", "es/con-quien-trabajo/index.html"), ("it", "it/con-chi-lavoro/index.html")):
        def hub(s):
            for i, (d, keys) in enumerate(DISTRICTS.items()):
                s = put(s, d, row(lang, keys, i == 0, i == len(DISTRICTS) - 1), rf'<section class="district wrap" id="{d}".*?(?=\n</section>)')
            return s
        edit(f, hub)
    for lang, f in (("en", "index.html"), ("es", "index.es.html"), ("it", "index.it.html")):
        edit(f, lambda s: put(put(put(s, "home", home(lang), r'<section class="sec pricing".*?</section>'),
                                  "proof", proof(lang), r'<p class="hero-text">.*?</div>'),
                              "faq", faq(lang), r'<section class="sec about.*?</section>'))
    edit("ai-video-course-booking.html", lambda s: put(
        s, "video", CSS + '\n<div class="rv rv-one">' + card("francesco", "en", "rv-card") + "</div>\n" + JS,
        r'<div class="wrap final-cta" id="book">.*?<div class="cta-row">.*?</div>'))
    edit("courses.html", lambda s: put(s, "courses", quote("grace", "en", left=True), r'<a class="btn btn-lime"[^>]*data-cta="courses-book">.*?</a>'))
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, "blog", "*.html"))):
        s = open(p, encoding="utf-8").read()
        m = re.search(r'<html[^>]*lang="(\w\w)', s)
        t = with_blog_review(s, m.group(1)) if m and m.group(1) in L else s
        n += "<!-- reviews:blog -->" in t
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
    print(f"blog posts with a review: {n}")


if __name__ == "__main__":
    main()
