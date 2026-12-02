#!/usr/bin/env python3
"""Monthly internal-linking assistant, driven by Google Search Console data.

SUGGEST (dry run, never edits a page):
    python3 _tools/suggest_internal_links.py \
        --pages gsc/Pages.csv \
        --queries-pages gsc/Queries_and_pages.csv        # query + page export (best)
        [--per-page-dir gsc/per_page/]                    # or: one Queries CSV per page, named <slug>.csv
        [--queries gsc/Queries.csv]                       # or: site-wide Queries tab only (queries get "mapped")
        [--max-per-page 4] [--limit 40] [--out _content/internal-links]
    -> writes <out>-suggestions.csv and <out>-suggestions.md

APPLY (only after Alessandro has approved / trimmed the CSV):
    python3 _tools/suggest_internal_links.py --apply _content/internal-links-suggestions.csv
    -> inserts the <a> tags and appends to _content/internal-links-changelog.csv
       (date, source, anchor, target) so any link can be rolled back.
    python3 _tools/suggest_internal_links.py --rollback _content/internal-links-changelog.csv [--date YYYY-MM-DD]

How anchors are chosen
  A page's anchors are the queries where it ranks in positions 1-20 with >= 10 impressions, plus close
  variants (singular/plural, with/without "AI"/"IA", word order of 2-word queries).
Rules enforced
  - same language only (file suffix .es.html / .it.html / none); a page's data comes from its own URL, so
    EN pages only ever link to EN pages, etc.
  - 3-5 new links per source page max (default 4), at most one per paragraph, each target once per source,
    never itself, never a target already linked.
  - only inside <p>/<li>/<td> of <article> or <main>; never inside headings, <a>, <summary>, nav, footer,
    buttons, CTA boxes (.article-cta), "Keep reading" (.related), TL;DR box, sources, prompt boxes,
    JSON-LD/script/style; never in the first sentence of the page body.
  - anchors never reworded: the exact words already in the sentence become the link.
  - ranking: target avg position 4-15 first, then impressions.
"""
import argparse
import csv
import datetime
import html as H
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://aicoachalex.com"
CHANGELOG = ROOT / "_content" / "internal-links-changelog.csv"

MIN_IMPR, MAX_POS = 10, 20
SKIP_QUERY = re.compile(r"aicoach|alessandro|capezza|alex nomad|coaching-ai", re.I)
STOP = set("a an the of for to in on and or with is are how what do does can i my your you se es el la los las de del y o con para por un una en que como cómo il lo gli le di da e per con una un che come".split())

# ---------------------------------------------------------------- site pages

def url_of(rel):
    if rel == "index.html":
        return BASE + "/"
    if rel.endswith("/index.html"):
        return BASE + "/" + rel[: -len("index.html")]
    return BASE + "/" + rel


def rel_of(url):
    u = re.sub(r"^https?://(www\.)?aicoachalex\.com", "", url.strip()).split("#")[0].split("?")[0]
    u = u.lstrip("/")
    if u == "" or u.endswith("/"):
        u += "index.html"
    return u


def lang_of(rel):
    return "es" if rel.endswith(".es.html") else "it" if rel.endswith(".it.html") else "en"


def indexable_pages():
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        if any(part.startswith((".", "_")) for part in rel.split("/")):
            continue
        head = p.read_text(errors="ignore").split("</head>", 1)[0]
        if re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', head, re.I) or re.search(r'http-equiv=["\']refresh', head, re.I):
            continue
        yield rel, p


def href_for(rel):
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def existing_targets(rel, html):
    here = "/" + rel
    out = set()
    for href in re.findall(r'href=["\']([^"\'#?]+)', html.split("</head>", 1)[-1]):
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
        out.add(href.lstrip("/"))
    return out


def page_text_fields(html):
    def clean(s):
        return H.unescape(re.sub(r"<[^>]+>", " ", s))
    title = (re.search(r"<title>(.*?)</title>", html, re.S) or [None, ""])[1]
    h1 = " ".join(re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S))
    h2 = " ".join(re.findall(r"<h2[^>]*>(.*?)</h2>", html, re.S))
    return clean(title), clean(h1), clean(h2)

# ---------------------------------------------------------------- GSC input (ONE function: swap for BigQuery later)

ALIASES = {
    "query": ["top queries", "query", "queries", "consulta", "consultas principales", "consultas", "query principali", "principali query"],
    "page": ["top pages", "page", "pages", "página", "paginas", "páginas principales", "pagina", "pagine principali", "pagine", "url"],
    "clicks": ["clicks", "clics", "clic"],
    "impressions": ["impressions", "impresiones", "impressioni"],
    "position": ["position", "posición", "posicion", "posizione"],
}


def _num(s):
    s = str(s).strip().replace("%", "")
    if not s:
        return 0.0
    if "," in s and "." not in s:
        s = s.replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return 0.0


def _read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(2048)
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t") if sample else csv.excel
        rows = list(csv.reader(f, dialect))
    head = [h.strip().lower() for h in rows[0]]
    idx = {}
    for key, names in ALIASES.items():
        for i, h in enumerate(head):
            if h in names:
                idx[key] = i
                break
    out = []
    for r in rows[1:]:
        if not r:
            continue
        out.append({k: (r[i] if i < len(r) else "") for k, i in idx.items()})
    return out


def load_gsc(args, pages):
    """Return list of dicts {page_rel, query, impressions, clicks, position, mapped}.
    This is the ONLY place that knows where the data comes from. For the Search Console -> BigQuery
    bulk export, add a branch that runs, per month window:
        SELECT url, query, SUM(impressions) impressions, SUM(clicks) clicks,
               SAFE_DIVIDE(SUM(sum_position), SUM(impressions)) + 1 AS position
        FROM `<project>.<dataset>.searchdata_url_impression`
        WHERE data_date >= ... AND query IS NOT NULL GROUP BY url, query
    and return the same dict shape."""
    rows = []
    if args.bigquery:
        raise SystemExit("BigQuery input not wired yet: implement the query documented in load_gsc().")
    if args.queries_pages:
        for r in _read_csv(args.queries_pages):
            rows.append(dict(page_rel=rel_of(r["page"]), query=r["query"].strip().lower(), impressions=_num(r["impressions"]),
                             clicks=_num(r.get("clicks", 0)), position=_num(r["position"]), mapped=False))
    if args.per_page_dir:
        by_stem = {Path(rel).stem.replace(".es", "").replace(".it", ""): rel for rel in pages}
        by_full = {rel: rel for rel in pages}
        for f in sorted(Path(args.per_page_dir).glob("*.csv")):
            stem = f.stem
            rel = by_full.get(stem) or next((p for p in pages if Path(p).name == stem + ".html" or Path(p).name == stem), None)
            if not rel:
                print(f"  ! per-page file {f.name}: no matching page, skipped", file=sys.stderr)
                continue
            for r in _read_csv(f):
                rows.append(dict(page_rel=rel, query=r["query"].strip().lower(), impressions=_num(r["impressions"]),
                                 clicks=_num(r.get("clicks", 0)), position=_num(r["position"]), mapped=False))
    if args.queries:
        rows += map_queries(_read_csv(args.queries), pages)
    return rows


def _toks(s):
    return [t for t in re.findall(r"[a-zà-ÿ0-9]+", s.lower()) if t not in STOP]


def query_lang(q):
    if re.search(r"[¿¡ñáéíóú]|\b(qué|que es|cómo|como|para|negocio|con|una|el|los)\b", q):
        return "es"
    if re.search(r"[àèìòù]|\b(cos'è|come|per|della|piccol\w+|agenti|attivit\w+)\b", q):
        return "it"
    return "en"


def map_queries(qrows, pages):
    """Site-wide Queries tab only: attach each query to the page whose title/H1/H2 matches it best."""
    fields = {}
    for rel, p in pages.items():
        t, h1, h2 = page_text_fields(p.read_text(errors="ignore"))
        fields[rel] = (set(_toks(t)), set(_toks(h1)), set(_toks(h2)), lang_of(rel))
    out = []
    for r in qrows:
        q = r["query"].strip().lower()
        qt = _toks(q)
        if len(qt) < 2:
            continue
        best, bs = None, 0
        qlang = query_lang(q)
        for rel, (t, h1, h2, lg) in fields.items():
            if lg != qlang:
                continue   # a site-wide query has no language tag: map it only to pages in the query's own language
            if rel.endswith("index.html") and rel.count("/") <= 1 and not rel.startswith("blog/"):
                pass
            s = sum((1.0 if w in h1 else 0.8 if w in t else 0.5 if w in h2 else 0) for w in qt) / len(qt)
            if s > bs:
                best, bs = rel, s
        if best and bs >= 0.8:
            out.append(dict(page_rel=best, query=q, impressions=_num(r["impressions"]), clicks=_num(r.get("clicks", 0)),
                            position=_num(r["position"]), mapped=True))
    return out

# ---------------------------------------------------------------- anchors

def variants(q):
    """Close variants of a query, as lowercase strings (original first)."""
    words = q.split()
    out = {q}
    def toggle(ws, a, b):
        return [b if w == a else w for w in ws]
    # with / without AI (IA in es/it)
    for tag in ("ai", "ia"):
        if tag in words and len(words) > 2:
            out.add(" ".join(w for w in words if w != tag))
    # singular / plural of the last word
    last = words[-1]
    if last.endswith("s") and len(last) > 3:
        out.add(" ".join(words[:-1] + [last[:-1]]))
    elif len(last) > 3:
        out.add(" ".join(words[:-1] + [last + "s"]))
    # word order for 2-word queries
    if len(words) == 2:
        out.add(" ".join(reversed(words)))
    return {v for v in out if len(v) >= 8 and len(v.split()) >= 2}

# ---------------------------------------------------------------- body scanning

VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr"}
BLOCK_OK = {"p", "li", "td"}
BAD_TAGS = {"a", "h1", "h2", "h3", "h4", "h5", "h6", "summary", "script", "style", "nav", "footer", "header", "button", "pre", "code", "figcaption", "svg", "select", "textarea", "label", "blockquote", "th"}
BAD_CLASS = re.compile(r"article-cta|(^|\s)cta|related|tldr|sources|prompt-box|faq|stat|byline|article-meta|breadcrumb|footer|banner|chip|card-tag|btn|button", re.I)
TOKEN = re.compile(r"<!--.*?-->|<[^>]+>|[^<]+", re.S)


def body_region(html):
    for tag in ("article", "main"):
        m = re.search(rf"<{tag}[\s>].*?</{tag}>", html, re.S)
        if m:
            return m.start(), m.end()
    return None


def text_nodes(html):
    """Yield (start, end, raw_text, first_in_page) for every linkable text node inside article/main."""
    reg = body_region(html)
    if not reg:
        return
    s0, e0 = reg
    stack = []   # (tag, bad)
    first_p_done = False
    for m in TOKEN.finditer(html, s0, e0):
        tok = m.group(0)
        if tok.startswith("<!--"):
            continue
        if tok.startswith("<"):
            nm = re.match(r"</?([a-zA-Z0-9]+)", tok)
            if not nm:
                continue
            tag = nm.group(1).lower()
            if tok.startswith("</"):
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == tag:
                        del stack[i:]
                        break
            elif tag not in VOID and not tok.endswith("/>"):
                cls = re.search(r'class=["\']([^"\']*)', tok)
                bad = tag in BAD_TAGS or bool(cls and BAD_CLASS.search(cls.group(1)))
                stack.append((tag, bad))
            continue
        if not stack or any(b for _, b in stack):
            continue
        if not any(t in BLOCK_OK for t, _ in stack):
            continue
        is_first = False
        if not first_p_done and stack[-1][0] in BLOCK_OK and tok.strip():
            first_p_done, is_first = True, True
        yield m.start(), m.end(), tok, is_first


def sentences(text):
    """(start,end) spans of sentences in a text node."""
    spans, start = [], 0
    for m in re.finditer(r"[.!?…]+(?=\s|$)|\n", text):
        spans.append((start, m.end()))
        start = m.end()
    if start < len(text):
        spans.append((start, len(text)))
    return spans

# ---------------------------------------------------------------- suggest

def suggest(args):
    pages = dict(indexable_pages())
    data = load_gsc(args, pages)
    pagestats = {}
    if args.pages:
        for r in _read_csv(args.pages):
            pagestats[rel_of(r["page"])] = (_num(r.get("impressions", 0)), _num(r.get("position", 0)))
    # target anchors
    anchors = defaultdict(dict)   # target rel -> {variant: (query, position, impressions, mapped)}
    for r in data:
        rel = r["page_rel"]
        if rel not in pages or SKIP_QUERY.search(r["query"]):
            continue
        if r["impressions"] < args.min_impressions or not (1 <= r["position"] <= args.max_position):
            continue
        if not args.allow_hubs and (rel == "index.html" or rel.endswith("/index.html") and rel.count("/") == 1 or Path(rel).name.startswith("index")):
            continue
        for v in variants(r["query"]):
            cur = anchors[rel].get(v)
            if not cur or r["impressions"] > cur[2]:
                anchors[rel][v] = (r["query"], r["position"], r["impressions"], r["mapped"])
    print(f"targets with anchors: {len(anchors)} of {len(pages)} indexable pages", file=sys.stderr)

    results = []
    for srel, sp in sorted(pages.items()):
        html = sp.read_text(errors="ignore")
        lang = lang_of(srel)
        have = existing_targets(srel, html)
        cands = []   # (prio, -impr, target, anchor_text, sentence, node_start, tgt_query, pos, impr, mapped, para_id)
        for ns, ne, raw, is_first in text_nodes(html):
            if "&" in raw and re.search(r"&[#a-z0-9]+;", raw):
                text = raw  # entities are kept raw; anchors never span them
            else:
                text = raw
            for (a, b) in sentences(raw):
                if is_first and a == 0:
                    continue
                sent = raw[a:b]
                low = sent.lower()
                for trel, vs in anchors.items():
                    if trel == srel or lang_of(trel) != lang or trel in have:
                        continue
                    for v, (q, pos, imp, mp) in vs.items():
                        m = re.search(rf"(?<![\w-]){re.escape(v)}(?![\w-])", low)
                        if not m or "&" in sent[max(0, m.start() - 1):m.end() + 1] and re.search(r"&[#a-z0-9]+;", sent[m.start():m.end()]):
                            continue
                        prio = 0 if 4 <= pos <= 15 else 1
                        cands.append((prio, -imp, trel, sent[m.start():m.end()], sent.strip(), ns, q, pos, imp, mp, ns))
        cands.sort()
        chosen, used_t, used_node = [], set(), set()
        for c in cands:
            if len(chosen) >= args.max_per_page:
                break
            if c[2] in used_t or c[10] in used_node:
                continue
            chosen.append(c)
            used_t.add(c[2])
            used_node.add(c[10])
        for c in chosen:
            results.append(dict(source=url_of(srel), source_rel=srel, anchor=c[3], sentence=H.unescape(re.sub(r"\s+", " ", c[4])),
                                target=url_of(c[2]), target_query=c[6], position=round(c[7], 1), impressions=int(c[8]),
                                mapped="mapped" if c[9] else ""))
    # global ranking, then cap
    results.sort(key=lambda r: (0 if 4 <= r["position"] <= 15 else 1, -r["impressions"]))
    if args.limit:
        results = results[: args.limit]
    out = Path(args.out if os.path.isabs(args.out) else ROOT / args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cols = ["source", "anchor", "sentence", "target", "target_query", "position", "impressions", "mapped"]
    with open(f"{out}-suggestions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(results)
    with open(f"{out}-suggestions.md", "w", encoding="utf-8") as f:
        f.write("| # | source page | anchor text | sentence it sits in | target URL | target query | pos | impr |\n|---|---|---|---|---|---|---|---|\n")
        for i, r in enumerate(results, 1):
            s = r["sentence"].replace("|", "\\|")
            s = re.sub(re.escape(r["anchor"]), f"**{r['anchor']}**", s, count=1, flags=re.I)
            f.write(f"| {i} | {r['source'].replace(BASE, '')} | {r['anchor']} | {s} | {r['target'].replace(BASE, '')} | {r['target_query']}{' (mapped)' if r['mapped'] else ''} | {r['position']} | {r['impressions']} |\n")
    print(f"{len(results)} suggestions -> {out}-suggestions.csv / .md  (nothing was edited)")

# ---------------------------------------------------------------- apply / rollback

def apply(args):
    rows = list(csv.DictReader(open(args.apply, newline="", encoding="utf-8")))
    per = defaultdict(list)
    for r in rows:
        per[rel_of(r["source"])].append(r)
    today = datetime.date.today().isoformat()
    log = []
    for srel, rs in per.items():
        p = ROOT / srel
        html = p.read_text()
        for r in rs:
            trel = rel_of(r["target"])
            if trel in existing_targets(srel, html):
                print(f"skip (already linked): {srel} -> {trel}")
                continue
            done = False
            for ns, ne, raw, is_first in text_nodes(html):
                want = re.sub(r"\s+", " ", r["sentence"]).strip()
                if want not in H.unescape(re.sub(r"\s+", " ", raw)) and want not in re.sub(r"\s+", " ", raw):
                    continue
                m = re.search(rf"(?<![\w-]){re.escape(r['anchor'])}(?![\w-])", raw, re.I)
                if not m:
                    continue
                link = f'<a href="{href_for(trel)}">{raw[m.start():m.end()]}</a>'
                html = html[:ns] + raw[:m.start()] + link + raw[m.end():] + html[ne:]
                log.append([today, srel, r["anchor"], href_for(trel)])
                done = True
                break
            if not done:
                print(f"NOT APPLIED (sentence not found): {srel} / {r['anchor']}")
        p.write_text(html)
    CHANGELOG.parent.mkdir(exist_ok=True)
    new = not CHANGELOG.exists()
    with open(CHANGELOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "source", "anchor", "target"])
        w.writerows(log)
    print(f"{len(log)} links added; changelog: {CHANGELOG.relative_to(ROOT)}")


def rollback(args):
    rows = list(csv.DictReader(open(args.rollback, newline="")))
    n = 0
    for r in rows:
        if args.date and r["date"] != args.date:
            continue
        p = ROOT / r["source"]
        html = p.read_text()
        pat = re.compile(rf'<a href="{re.escape(r["target"])}">({re.escape(r["anchor"])})</a>', re.I)
        html2, k = pat.subn(r"\1", html, count=1)
        if k:
            p.write_text(html2)
            n += 1
    print(f"{n} links removed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages")
    ap.add_argument("--queries-pages")
    ap.add_argument("--per-page-dir")
    ap.add_argument("--queries")
    ap.add_argument("--bigquery", help="project.dataset (not wired yet)")
    ap.add_argument("--max-per-page", type=int, default=4)
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--min-impressions", type=int, default=MIN_IMPR)
    ap.add_argument("--max-position", type=float, default=MAX_POS)
    ap.add_argument("--allow-hubs", action="store_true", help="also allow home / blog index pages as targets")
    ap.add_argument("--out", default="_content/internal-links")
    ap.add_argument("--apply")
    ap.add_argument("--rollback")
    ap.add_argument("--date")
    a = ap.parse_args()
    if a.apply:
        apply(a)
    elif a.rollback:
        rollback(a)
    else:
        if not (a.queries_pages or a.per_page_dir or a.queries or a.bigquery):
            ap.error("give at least one of --queries-pages, --per-page-dir, --queries")
        suggest(a)


if __name__ == "__main__":
    main()
