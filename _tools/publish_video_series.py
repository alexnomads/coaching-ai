#!/usr/bin/env python3
"""Publish the next approved article of the AI Video / AI Avatar series (one per day).

Drafts live in _content/video-series/<dir>/ (underscore folder = never served by GitHub Pages):
  meta.json, article.html            English (slug, title, og_title, description, tag, read_min,
                                     excerpt, keywords, image, faq, resource_title)
  meta.es.json, article.es.html      Spanish (local_slug required)
  meta.it.json, article.it.html      Italian (local_slug required)
Order and status: _content/video-series/queue.json
  [{"dir": "...", "approved": true|false, "published": null|"YYYY-MM-DD"}, ...]

Each run (Europe/Madrid date):
  - stops if a series article was already published today (one per day)
  - takes the first item with approved=true and published=null
  - fills {{DATE}} in the article header and the date in every meta, then builds EN, ES, IT with
    build_blog_post.py / build_blog_translation.py (blog page, blog index card, sitemap, llms.txt, hreflang)
  - adds the article to the "Learn more" resource list on ai-video-course-booking.html
  - refreshes the "Keep reading" block of every published series article (only links to live pages)
  - marks the item published and prints the new URLs (feed them to indexnow.py)

Usage: python3 _tools/publish_video_series.py [YYYY-MM-DD] [--dry-run]
Exit 0 = published (URLs on stdout, one per line after "URLS:"), 3 = nothing to do.
"""
import json, re, sys, html, pathlib, datetime, subprocess, tempfile
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "_content/video-series"
QUEUE = SERIES / "queue.json"
HUB = ROOT / "ai-video-course-booking.html"
BASE = "https://aicoachalex.com"
MONTHS = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
          "es": "ene feb mar abr may jun jul ago sep oct nov dic".split(),
          "it": "gen feb mar apr mag giu lug ago set ott nov dic".split()}
# The series' anchor: always first in the hub list and in every "Keep reading" block.
GUIDE = {"en": ("/blog/how-to-make-ai-videos-beginners.html", "How to make AI videos: the beginner's guide"),
         "es": ("/blog/how-to-make-ai-videos-beginners.es.html", "Cómo hacer vídeos con IA: guía para principiantes"),
         "it": ("/blog/how-to-make-ai-videos-beginners.it.html", "Come fare video con l'IA: guida per principianti")}
COURSE = {"en": "AI VideoGen course: 6 one-to-one sessions",
          "es": "Curso AI VideoGen: 6 sesiones individuales",
          "it": "Corso AI VideoGen: 6 sessioni individuali"}
KEEP = {"en": "Keep reading", "es": "Sigue leyendo", "it": "Continua a leggere"}


def url_for(item_dir, lang):
    m = json.loads((SERIES / item_dir / ("meta.json" if lang == "en" else f"meta.{lang}.json")).read_text())
    return f"/blog/{m['slug']}.html" if lang == "en" else f"/blog/{m['local_slug']}.{lang}.html", m


def related_block(lang, published_dirs, current):
    links = [GUIDE[lang]]
    others = [d for d in reversed(published_dirs) if d != current][:3]
    for d in others:
        u, m = url_for(d, lang)
        links.append((u, m["og_title"]))
    links.append(("/ai-video-course-booking.html", COURSE[lang]))
    a = "\n".join(f'      <a href="{u}">{html.escape(t, quote=False)} →</a>' for u, t in links)
    return (f'<div class="related" data-series="ai-video">\n      <span class="related-label">{KEEP[lang]}</span>\n'
            f'{a}\n    </div>')


def refresh_related(published_dirs):
    for d in published_dirs:
        for lang in ("en", "es", "it"):
            u, _ = url_for(d, lang)
            p = ROOT / u.lstrip("/")
            if not p.exists():
                continue
            s = p.read_text()
            new = re.sub(r'<div class="related" data-series="ai-video">.*?</div>',
                         lambda _: related_block(lang, published_dirs, d), s, count=1, flags=re.S)
            if new != s:
                p.write_text(new)


def update_hub(published_dirs):
    items = [f'      <li><a href="{GUIDE["en"][0]}">{GUIDE["en"][1]}</a> <span class="res-tag">Start here</span></li>']
    for d in published_dirs:
        u, m = url_for(d, "en")
        items.append(f'      <li><a href="{u}">{html.escape(m.get("resource_title") or m["og_title"], quote=False)}</a>'
                     f' <span class="res-tag">{html.escape(m["tag"])}</span></li>')
    s = HUB.read_text()
    block = "<!-- RESOURCES:START -->\n" + "\n".join(items) + "\n      <!-- RESOURCES:END -->"
    s2 = re.sub(r"<!-- RESOURCES:START -->.*?<!-- RESOURCES:END -->", lambda _: block, s, flags=re.S)
    if s2 == s and "RESOURCES:START" not in s:
        raise SystemExit("hub page has no RESOURCES markers")
    # keep the hub's sitemap lastmod fresh
    HUB.write_text(s2)


def bump_lastmod(path_url, day):
    sm = ROOT / "sitemap.xml"
    x = sm.read_text()
    x = re.sub(rf"(<loc>{re.escape(BASE + path_url)}</loc><lastmod>)[^<]*", rf"\g<1>{day}", x)
    sm.write_text(x)


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv[1:] if not a.startswith("--")]
    day = args[0] if args else datetime.datetime.now(ZoneInfo("Europe/Madrid")).date().isoformat()
    q = json.loads(QUEUE.read_text())
    if any(i.get("published") == day for i in q):
        print(f"Already published a series article on {day}.")
        return 3
    nxt = next((i for i in q if i.get("approved") and not i.get("published")), None)
    if not nxt:
        print("Nothing approved left in the queue.")
        return 3
    d = nxt["dir"]
    print("Publishing", d, "for", day)
    if dry:
        return 0
    dt = datetime.date.fromisoformat(day)
    tmp = pathlib.Path(tempfile.mkdtemp())
    published = [i["dir"] for i in q if i.get("published")] + [d]
    urls = []
    for lang in ("en", "es", "it"):
        suf = "" if lang == "en" else f".{lang}"
        m = json.loads((SERIES / d / f"meta{suf}.json").read_text())
        m["date"] = day
        art = (SERIES / d / f"article{suf}.html").read_text()
        art = art.replace("{{DATE}}", f"{dt.day} {MONTHS[lang][dt.month - 1]} {dt.year}")
        art = re.sub(r'<div class="related" data-series="ai-video">.*?</div>',
                     lambda _: related_block(lang, published, d), art, count=1, flags=re.S)
        (tmp / f"meta{suf}.json").write_text(json.dumps(m, ensure_ascii=False))
        (tmp / f"article{suf}.html").write_text(art)
        tool = "build_blog_post.py" if lang == "en" else "build_blog_translation.py"
        subprocess.run([sys.executable, str(ROOT / "_tools" / tool), str(tmp / f"meta{suf}.json"),
                        str(tmp / f"article{suf}.html")], check=True)
        urls.append(BASE + (f"/blog/{m['slug']}.html" if lang == "en" else f"/blog/{m['local_slug']}.{lang}.html"))
    nxt["published"] = day
    QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    update_hub(published)
    refresh_related(published)
    bump_lastmod("/ai-video-course-booking.html", day)
    urls.append(BASE + "/ai-video-course-booking.html")
    print("URLS:")
    print("\n".join(urls))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
