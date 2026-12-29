#!/usr/bin/env python3
"""Indexing guardrail for aicoachalex.com.

Run before every push (and automatically on GitHub, see .github/workflows/seo-check.yml):

    python3 _tools/check_seo.py            # report problems, exit 1 if any
    python3 _tools/check_seo.py --fix      # also rewrite sitemap.xml lastmod from git history
                                           # and add any indexable page missing from the sitemap

Rules it enforces (each one maps to a Google Search Console "not indexed" reason):
  1. Every indexable page has exactly one <link rel="canonical"> pointing to itself on
     https://aicoachalex.com  -> prevents "Duplicate without user-selected canonical" and
     "Alternative page with proper canonical tag" caused by copy-paste canonicals.
  2. Pages with noindex or a meta-refresh redirect are NOT in sitemap.xml
     -> prevents "Excluded by noindex" / "Page with redirect" reports on URLs we asked Google to index.
  3. Every indexable page IS in sitemap.xml, and every sitemap URL exists as a file.
  4. ES/IT pages declare hreflang alternates.
  5. Every indexable page has at least one internal link pointing to it (no orphans).
  6. <title> <= 70 chars and meta description present and <= 160 chars (Ahrefs site-audit limits).
  7. Blog post images (Google Images / AI search): every /assets/blog/ image a post uses (img, source,
     og:image, twitter:image, JSON-LD image) exists, has an SEO file name that starts with the post's slug
     (see _tools/seo_image_names.py for the rule and the helper), and every <img> has alt text.
     Applies to every blog post except the ones listed in _tools/legacy_image_names.txt (older posts still to be
     renamed; remove a line once its post is fixed, never add new posts to it).
  8. Amazon affiliate links: format, tag, confirmed product, disclosure (_tools/check_amazon_links.py).
"""
import urllib.parse
import collections
import html as htmllib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_tools"))
from seo_image_names import name_problem  # noqa: E402
from check_amazon_links import load as amazon_config, page_problems as amazon_problems  # noqa: E402

LEGACY_IMAGE_PAGES = {l.strip() for l in (ROOT / "_tools/legacy_image_names.txt").read_text().splitlines()
                      if l.strip() and not l.startswith("#")} if (ROOT / "_tools/legacy_image_names.txt").exists() else set()
BASE = "https://aicoachalex.com/"
SITEMAP = ROOT / "sitemap.xml"

# Pages that are deliberately not indexed. Keep this list short.
INTENTIONAL_NOINDEX = {"thank-you.html", "404.html", "index-old.html", "index-old.es.html"}  # pre-redesign homepage backups
# Roadmap iframes embedded in the EN/ES/IT homepages and career pages: noindex on purpose, and no Ads tag
# (the parent page already loads it; loading it again inside the iframe would double-count).
EMBED_PAGES = {"ai-business-roadmap/embed.html", "es/hoja-de-ruta-ia-para-negocios/embed.html",
               "it/roadmap-ai-per-il-business/embed.html",
               # career roadmap iframes on the EN/ES/IT career pages
               "career-roadmap-embed.html", "career-roadmap-embed.es.html", "career-roadmap-embed.it.html"}
INTENTIONAL_NOINDEX |= EMBED_PAGES


def url_of(rel: str) -> str:
    if rel == "index.html":
        return BASE
    if rel.endswith("/index.html"):
        return BASE + rel[: -len("index.html")]
    return BASE + rel


def public_pages():
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        if any(part.startswith((".", "_")) for part in rel.split("/")):
            continue
        yield rel, p


def head_of(html: str) -> str:
    return html.split("</head>", 1)[0]


def canonical_of(head: str):
    found = re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', head, re.I)
    hrefs = [re.search(r'href=["\']([^"\']+)', tag).group(1) for tag in found if "href=" in tag]
    return hrefs


def is_noindex(head: str) -> bool:
    return bool(re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', head, re.I))


SHARE_RULE_FROM = "2026-12-09"   # posts from here on: share image must be the article's cover picture


def clean_asset(ref: str) -> str:
    """Normalise an asset reference to a site path.

    Share previews route the cover SVG through the weserv image proxy so
    WhatsApp gets a 1200x630 JPG. Validate the underlying asset, not the proxy.
    """
    ref = htmllib.unescape(ref)
    m = re.search(r"images\.weserv\.nl/\?url=([^&]+)", ref)
    if m:
        ref = "https://" + urllib.parse.unquote(m.group(1))  # the proxied url is percent-encoded (…svg%3Fv%3D4)
    ref = re.sub(r"^https?://(www\.)?aicoachalex\.com", "", ref)
    return ref.split("?")[0].split("&")[0]


def share_image_problem(rel, html):
    """Rule (9 Dec 2026): og:image shows the same picture as the article's cover."""
    if not rel.startswith("blog/") or "<article>" not in html:
        return None
    d = re.search(r'article:published_time" content="(\d{4}-\d{2}-\d{2})', html)
    if not d or d.group(1) < SHARE_RULE_FROM:
        return None
    og = re.search(r'property="og:image" content="[^"]*?(/assets/[^"]+)"', html)
    art = html[html.index("<article>"):]
    cov = (re.search(r'hero-figure.*?<img[^>]*\ssrc="(/assets/[^"]+)"', art, re.S)
           or re.search(r'<img[^>]*\ssrc="(/assets/[^"]+)"', art))
    if og and cov and clean_asset(og.group(1)).rsplit(".", 1)[0] != clean_asset(cov.group(1)).rsplit(".", 1)[0]:
        return f"{rel}: share image {og.group(1)} is not the article's cover {cov.group(1)} (rebuild with build_blog_post.py)"
    return None


def is_redirect(head: str) -> bool:
    return bool(re.search(r'http-equiv=["\']refresh', head, re.I))


def internal_targets(rel: str, html: str):
    body = html.split("</head>", 1)[-1]
    here = "/" + rel
    for href in re.findall(r'href=["\']([^"\'#?]+)', body):
        if href.startswith(("mailto:", "tel:", "javascript:")):
            continue
        if href.startswith("http"):
            if "aicoachalex.com" not in href:
                continue
            href = re.sub(r"^https?://(www\.)?aicoachalex\.com", "", href)
        elif not href.startswith("/"):
            href = os.path.normpath(os.path.join(os.path.dirname(here), href))
        if href.endswith("/") or href == "":
            href = href.rstrip("/") + "/index.html"
        yield url_of(href.lstrip("/"))


def image_problems(rel: str, html: str):
    """Rule 7: SEO file names + alt text for blog post images."""
    if not rel.startswith("blog/") or Path(rel).name.startswith("index"):
        return []
    if Path(rel).name in LEGACY_IMAGE_PAGES:
        return []
    own = re.sub(r"(\.(es|it))?\.html$", "", Path(rel).name)
    en = re.search(r'hreflang=["\']en["\'][^>]*href=["\'][^"\']*/blog/([^"\'/]+?)\.html', html) or \
        re.search(r'href=["\'][^"\']*/blog/([^"\'/]+?)\.html["\'][^>]*hreflang=["\']en["\']', html)
    allowed = {own, en.group(1) if en else ""}
    refs = re.findall(r'(?:src|srcset|content)=["\']([^"\'\s]*/assets/blog/[^"\'\s]+)', html)
    refs += re.findall(r'"image":\s*"([^"]*/assets/blog/[^"]+)"', html)
    out = []
    for ref in sorted(set(refs)):
        path = clean_asset(ref)
        if "/assets/blog/logos/" in path:
            continue
        if not (ROOT / path.lstrip("/")).exists():
            out.append(f"{rel}: image {path} does not exist")
        why = name_problem(Path(path).stem, allowed)
        if why:
            out.append(f"{rel}: image {Path(path).name} - {why} (see _tools/seo_image_names.py)")
    for tag in re.findall(r"<img\b[^>]*/assets/blog/[^>]*>", html):
        if "/assets/blog/logos/" in tag:
            continue
        alt = re.search(r'alt=(["\'])(.*?)\1', tag)
        if not alt or len(alt.group(2).strip()) < 5:
            out.append(f"{rel}: <img> without a descriptive alt text: {tag[:90]}")
    return out


def git_lastmod(path: Path):
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(path)],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip()
    return out or None


def main():
    fix = "--fix" in sys.argv
    sitemap_xml = SITEMAP.read_text()
    in_sitemap = set(re.findall(r"<loc>(.*?)</loc>", sitemap_xml))

    pages = {}
    inbound = collections.Counter()
    for rel, p in public_pages():
        html = p.read_text(errors="ignore")
        pages[url_of(rel)] = (rel, p, html)
        for t in internal_targets(rel, html):
            if t != url_of(rel):
                inbound[t] += 1

    problems = []
    amazon_cfg = amazon_config()
    indexable = {}
    for url, (rel, p, html) in sorted(pages.items()):
        head = head_of(html)
        if "AW-18591414066" not in head and "</head>" in html and rel not in EMBED_PAGES:
            problems.append(f"{rel}: Google Ads tag (AW-18591414066) missing from <head>")
        canon = canonical_of(head)
        noindex, redirect = is_noindex(head), is_redirect(head)
        if noindex or redirect:
            if url in in_sitemap:
                problems.append(f"{rel}: noindex/redirect page is listed in sitemap.xml - remove it")
            if noindex and not redirect and rel not in INTENTIONAL_NOINDEX:
                problems.append(f"{rel}: has noindex but is not in INTENTIONAL_NOINDEX - remove the tag or allowlist it")
            continue
        indexable[url] = p
        if len(canon) != 1:
            problems.append(f"{rel}: expected 1 canonical tag, found {len(canon)}")
        elif canon[0] != url:
            problems.append(f"{rel}: canonical points to {canon[0]} - should be {url}")
        if url not in in_sitemap:
            problems.append(f"{rel}: indexable but missing from sitemap.xml")
        t = re.search(r"<title>(.*?)</title>", head, re.S)
        t = htmllib.unescape(t.group(1).strip()) if t else ""
        if not t or len(t) > 70:
            problems.append(f"{rel}: <title> is {len(t)} chars (max 70, aim for 60)")
        d = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)', head)
        if not d:
            problems.append(f"{rel}: missing meta description")
        elif len(htmllib.unescape(d.group(1))) > 160:
            problems.append(f"{rel}: meta description is {len(htmllib.unescape(d.group(1)))} chars (max 160, aim for 155)")
        if re.search(r"\.(es|it)\.html$|^(es|it)/", rel) and "hreflang=" not in head:
            problems.append(f"{rel}: ES/IT page without hreflang alternates")
        problems.extend(image_problems(rel, html))
        problems.extend(amazon_problems(rel, html, amazon_cfg))
        sp = share_image_problem(rel, html)
        if sp:
            problems.append(sp)
        if inbound[url] == 0 and url != BASE:
            problems.append(f"{rel}: orphan - no internal page links to it")

    for loc in sorted(in_sitemap):
        if loc not in pages:
            problems.append(f"sitemap.xml: {loc} has no matching file")

    if fix:
        missing = [u for u in indexable if u not in in_sitemap]
        entries = []
        for url, p in sorted(indexable.items()):
            lm = git_lastmod(p)
            entries.append(f"  <url><loc>{url}</loc>" + (f"<lastmod>{lm}</lastmod>" if lm else "") + "</url>")
        SITEMAP.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(entries) + "\n</urlset>\n"
        )
        print(f"sitemap.xml rewritten: {len(entries)} URLs, lastmod from git, {len(missing)} added")
        problems = [x for x in problems if "sitemap.xml" not in x]

    if problems:
        print(f"{len(problems)} indexing problem(s):")
        for x in problems:
            print("  -", x)
        sys.exit(1)
    print(f"OK: {len(indexable)} indexable pages, all canonical, in sitemap, linked.")


if __name__ == "__main__":
    main()
