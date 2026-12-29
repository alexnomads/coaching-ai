#!/usr/bin/env python3
"""Checks every Amazon affiliate link on the site. Rules: _content/affiliate/AMAZON.md.

Run on its own, or through check_seo.py (every push):  python3 _tools/check_amazon_links.py
"""
import html as H
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

ROOT = Path(__file__).resolve().parent.parent
AMAZON_HOST = re.compile(r"(^|\.)(amazon\.(com?(\.[a-z]{2})?|[a-z]{2})|amzn\.(to|eu|com))$")
DISCLOSURE = {
    "en": "As an Amazon Associate I earn from qualifying purchases",
    "es": "En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables",
    "it": "In qualità di Affiliato Amazon io ricevo un guadagno dagli acquisti idonei",
}


def is_amazon(url):
    try:
        return bool(AMAZON_HOST.search((urlsplit(url).hostname or "").lower()))
    except ValueError:
        return False


def page_problems(rel, page, cfg):
    page = re.sub(r"<!--.*?-->|<(script|style)\b.*?</\1>", "", page, flags=re.S | re.I)
    m = re.search(r'<html[^>]*\blang=["\'](\w\w)', page)
    lang = m.group(1) if m else "en"
    products = {p["asin"]: p for p in cfg["products"]}
    want, first, out = cfg["link_for_language"].get(lang), None, []
    for a in re.finditer(r"<a\b[^>]*>", page, re.I):
        href = re.search(r'\bhref=["\']([^"\']+)', a.group(0))
        url = H.unescape(href.group(1)) if href else ""
        if not is_amazon(url):
            continue
        first = a.start() if first is None else first
        p, why = urlsplit(url), []
        asin = re.fullmatch(r"/dp/([A-Z0-9]{10})", p.path)
        q = parse_qsl(p.query, keep_blank_values=True)
        search = p.path == "/s" and [k for k, _ in q] == ["k", "tag"] and len(q[0][1].split()) >= 2
        tag = q[-1][1] if search or [k for k, _ in q] == ["tag"] else None
        if p.scheme != "https" or p.fragment or not (asin or search) or not tag or url.count("?") != 1:
            why.append("must be https://<store>/dp/<ASIN>?tag=<TAG> or https://<store>/s?k=<exact+model>&tag=<TAG>")
        else:
            if tag not in cfg["stores"].get(p.hostname, []):
                why.append(f"tag {tag} is not active on {p.hostname}")
            elif not want or (p.hostname, tag) != (want["store"], want["tag"]):
                why.append(f"wrong store or tag for a page in '{lang}'")
            if asin and p.hostname not in products.get(asin.group(1), {}).get("confirmed", {}):
                why.append(f"ASIN {asin.group(1)} is not confirmed on {p.hostname}")
        rel_attr = re.search(r'\brel=["\']([^"\']*)', a.group(0))
        if "sponsored" not in (rel_attr.group(1).split() if rel_attr else []):
            why.append('rel must include "sponsored"')
        out += [f"{rel}: Amazon link {url} - {w} (see _content/affiliate/AMAZON.md)" for w in why]
    if first is not None:
        body = page.find("<body")
        before = H.unescape(re.sub(r"<[^>]+>", " ", page[max(body, 0):first]))
        if DISCLOSURE.get(lang, DISCLOSURE["en"]) not in re.sub(r"\s+", " ", before):
            out.append(f"{rel}: Amazon disclosure in '{lang}' missing before the first Amazon link")
    if "[VERIFY LINK" in page:
        out.append(f"{rel}: [VERIFY LINK] marker left in a public page")
    return out


def load():
    return json.loads((ROOT / "_content/affiliate/amazon.json").read_text())


def main():
    cfg, bad = load(), []
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT)
        if not any(x.startswith((".", "_")) for x in rel.parts):
            bad += page_problems(rel.as_posix(), p.read_text(errors="ignore"), cfg)
    print("\n".join(bad) or "OK: Amazon links")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
