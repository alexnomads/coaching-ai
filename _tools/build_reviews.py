# -*- coding: utf-8 -*-
"""Writes the student-review blocks into the pages below, between <!-- reviews:ID --> markers.

Safe to re-run: existing blocks are replaced, the rest of the page is untouched.
Run it again after build_who_i_work_with.py, which rewrites the client-city hubs.
Edit the reviews themselves in reviews_data.py.

    python3 _tools/build_reviews.py
"""
import html, os, re
from reviews_data import REVIEWS, L, PREPLY, label

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "1"
A = "/assets/reviews/"
CSS = f'<link rel="stylesheet" href="{A}reviews.css?v={V}">'
JS = f'<script src="{A}reviews.js?v={V}" defer></script>'
STAR = "M10 .8l2.5 6.2 6.7.4-5.1 4.3 1.6 6.5L10 14.6l-5.7 3.6 1.6-6.5L.8 7.4l6.7-.4z"
SIL = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" fill="#f3f1f6"/><circle cx="24" cy="18" r="6.5" fill="#121117"/>'
       '<path d="M14.5 35v-3.5a4 4 0 0 1 4-4h11a4 4 0 0 1 4 4V35z" fill="#121117"/></svg>')

ALL = ["francesco", "grace", "matthew", "harold", "yousif", "bertoncello", "leonardo", "enrico", "sam"]
CAREER = ["bertoncello", "yousif", "sam", "grace", "matthew", "enrico", "harold", "francesco", "leonardo"]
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


def fan(lang, keys, cta, tag="section", extra=""):
    u = L[lang]
    return f"""{CSS}
<{tag} class="rv rv-sec rv-fan{extra}" id="reviews" aria-label="{u['carousel']}">
<div class="rv-head"><p class="rv-eye">{u['eyebrow']}</p><h2>{u['h2']}</h2><p class="rv-lead">{u['lead']}</p></div>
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
    <div class="eyebrow">{u['eyebrow']}</div>
    <h2>{u['hc_h2']}</h2>
    <div class="hc-grid">
{chr(10).join(card(k, lang, 'hc-card') for k in CAREER)}
    </div>
    {link(lang, 'career-reviews-preply')}
  </section>
  {JS}"""


def row(lang, keys, first, last):
    return ((CSS + "\n" if first else "") + '<div class="rv rv-row">' + "\n".join(card(k, lang, "rv-card") for k in keys) + "</div>"
            + ("\n" + JS if last else ""))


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
    edit("about.html", lambda s: put(s, "about", fan("en", ALL, "about-reviews-preply"), r"<!-- ===== /Real cases ===== -->"))
    for lang in ("es", "it"):
        edit(f"about.{lang}.html", lambda s: put(s, "about", fan(lang, ALL, "about-reviews-preply", "div", " rv-bleed"),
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


if __name__ == "__main__":
    main()
