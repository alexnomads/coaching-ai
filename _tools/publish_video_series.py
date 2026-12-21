#!/usr/bin/env python3
"""Publish the next approved article of the AI Video / AI Avatar series (one per day).

Drafts live in _content/video-series/<dir>/ (underscore folder = never served by GitHub Pages):
  meta.json, article.html            English (slug, title, og_title, description, tag, read_min,
                                     excerpt, keywords, image, faq, resource_title)
  meta.es.json, article.es.html      Spanish (local_slug required)
  meta.it.json, article.it.html      Italian (local_slug required)
Order and status: _content/video-series/queue.json
  [{"dir": "...", "approved": true|false, "published": null|"YYYY-MM-DD", "not_before": "YYYY-MM-DD" (optional)}, ...]
  An item with not_before is held until that date and then goes ahead of undated items (earliest date first).

Each run (Europe/Madrid date):
  - stops if a series article was already published today (one per day)
  - takes the first item with approved=true and published=null
  - fills {{DATE}} in the article header and the date in every meta, then builds EN, ES, IT with
    build_blog_post.py / build_blog_translation.py (blog page, blog index card, sitemap, llms.txt, hreflang)
  - adds the article to the "Learn more" resource list on the hub page(s) (series.json "hubs"; AI Video: ai-video-course-booking.html)
  - refreshes the "Keep reading" block of every published series article (only links to live pages)
  - marks the item published and prints the new URLs (feed them to indexnow.py)

Usage: python3 _tools/publish_video_series.py [YYYY-MM-DD] [--dry-run] [--series voice-series] [--only <dir>]
  --only <dir> publishes that one approved draft now, even if another went out today (extras Alessandro asks for;
  never used by the daily task).
  --series picks _content/<series>/ (default video-series). An optional series.json there overrides the AI Video
  hub/guide/course links: {"data_series": "voice-ai", "hubs": {"en": "hub.html", "es": "hub.es.html", ...},
  "guide": {"en": [url, title], ...} or {}, "course": {"en": [url, label], ...}, "start_here": "Start here"}
Exit 0 = published (URLs on stdout, one per line after "URLS:"), 3 = nothing to do.
"""
import json, re, sys, html, pathlib, datetime, subprocess, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "_content/video-series"
QUEUE = SERIES / "queue.json"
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
CFG = {"data_series": "ai-video", "hubs": {"en": "ai-video-course-booking.html"}, "guide": GUIDE,
       "course": {l: ("/ai-video-course-booking.html", COURSE[l]) for l in COURSE}, "start_here": "Start here"}


def use_series(name):
    """Point the module at _content/<name>/ and load its series.json (AI Video defaults otherwise)."""
    global SERIES, QUEUE, CFG
    SERIES = ROOT / "_content" / name
    QUEUE = SERIES / "queue.json"
    f = SERIES / "series.json"
    if f.exists():
        CFG = {**CFG, **json.loads(f.read_text())}


def url_for(item_dir, lang):
    m = json.loads((SERIES / item_dir / ("meta.json" if lang == "en" else f"meta.{lang}.json")).read_text())
    return f"/blog/{m['slug']}.html" if lang == "en" else f"/blog/{m['local_slug']}.{lang}.html", m


def related_block(lang, published_dirs, current):
    links = [tuple(CFG["guide"][lang])] if CFG["guide"].get(lang) else []
    others = [d for d in reversed(published_dirs) if d != current][:3]
    for d in others:
        u, m = url_for(d, lang)
        links.append((u, m["og_title"]))
    links.append(tuple(CFG["course"][lang]))
    a = "\n".join(f'      <a href="{u}">{html.escape(t, quote=False)} →</a>' for u, t in links)
    return (f'<div class="related" data-series="{CFG["data_series"]}">\n      <span class="related-label">{KEEP[lang]}</span>\n'
            f'{a}\n    </div>')


def refresh_related(published_dirs):
    for d in published_dirs:
        for lang in ("en", "es", "it"):
            u, _ = url_for(d, lang)
            p = ROOT / u.lstrip("/")
            if not p.exists():
                continue
            s = p.read_text()
            new = re.sub(rf'<div class="related" data-series="{CFG["data_series"]}">.*?</div>',
                         lambda _: related_block(lang, published_dirs, d), s, count=1, flags=re.S)
            if new != s:
                p.write_text(new)


def update_hub(published_dirs):
    """Refresh the RESOURCES block on every hub page (one per language the series has a hub in).

    AI Video hub: square cards (cover image + tag + title) built by video_cards.py, which also carries the
    one-off video posts (Seedance guide, grow-with-video). Other series (Voice AI) keep the plain list."""
    for lang, hub in CFG["hubs"].items():
        items = []
        if CFG["data_series"] == "ai-video":
            import video_cards
            items = video_cards.cards_html(lang, published_dirs).split("\n")
        else:
            if CFG["guide"].get(lang):
                g = CFG["guide"][lang]
                sh = CFG["start_here"][lang] if isinstance(CFG["start_here"], dict) else CFG["start_here"]
                items.append(f'      <li><a href="{g[0]}">{html.escape(g[1], quote=False)}</a> <span class="res-tag">{sh}</span></li>')
            for d in published_dirs:
                u, m = url_for(d, lang)
                title = (m.get("resource_title") if lang == "en" else None) or m["og_title"]
                items.append(f'      <li><a href="{u}">{html.escape(title, quote=False)}</a>'
                             f' <span class="res-tag">{html.escape(m["tag"])}</span></li>')
        path = ROOT / hub
        s = path.read_text()
        block = "<!-- RESOURCES:START -->\n" + "\n".join(items) + "\n      <!-- RESOURCES:END -->"
        s2 = re.sub(r"<!-- RESOURCES:START -->.*?<!-- RESOURCES:END -->", lambda _: block, s, flags=re.S)
        if "RESOURCES:START" not in s:
            raise SystemExit(f"hub page {hub} has no RESOURCES markers")
        path.write_text(s2)


def bump_lastmod(path_url, day):
    sm = ROOT / "sitemap.xml"
    x = sm.read_text()
    x = re.sub(rf"(<loc>{re.escape(BASE + path_url)}</loc><lastmod>)[^<]*", rf"\g<1>{day}", x)
    sm.write_text(x)


def main(argv):
    dry = "--dry-run" in argv
    if "--series" in argv:
        i = argv.index("--series")
        use_series(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    only = None
    if "--only" in argv:
        i = argv.index("--only")
        only = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    args = [a for a in argv[1:] if not a.startswith("--")]
    day = args[0] if args else datetime.datetime.now(ZoneInfo("Europe/Madrid")).date().isoformat()
    q = json.loads(QUEUE.read_text())
    if not only and any(i.get("published") == day for i in q):
        print(f"Already published a series article on {day}.")
        return 3
    ready = [i for i in q if i.get("approved") and not i.get("published") and i.get("not_before", "") <= day
             and (not only or i["dir"] == only)]
    # dated items (e.g. the monthly "best AI video model" articles) go out on their date; the rest keep queue order
    nxt = min((i for i in ready if i.get("not_before")), key=lambda i: i["not_before"], default=None) \
        or next(iter(ready), None)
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
        art = re.sub(rf'<div class="related" data-series="{CFG["data_series"]}">.*?</div>',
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
    for hub in CFG["hubs"].values():
        bump_lastmod("/" + hub, day)
        urls.append(BASE + "/" + hub)
    print("URLS:")
    print("\n".join(urls))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
