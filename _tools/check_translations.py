#!/usr/bin/env python3
"""Fail if a recent English blog post has no Spanish and/or Italian version.

The daily blog job must build EN + ES + IT in the same run (build_blog_post.py, then
build_blog_translation.py for es and it). This catches a run that skipped them.

  python3 _tools/check_translations.py            # list every EN post missing ES/IT; exit 1 only
                                                  # for posts dated ENFORCE_FROM or later and at
                                                  # least GRACE_DAYS old (so a same-day run in
                                                  # progress is not flagged)
  python3 _tools/check_translations.py --all      # also exit 1 for the older backlog
"""
import datetime, json, os, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENFORCE_FROM = datetime.date(2026, 11, 26)   # posts before this are a known backlog (listed, not failing)
GRACE_DAYS = 3   # gradual language publishing: EN, ES and IT can land on consecutive days
SLUG_RULE_FROM = datetime.date(2026, 12, 7)   # ES/IT posts from here on must have translated slugs
slug_fail = []

slugs = json.loads((ROOT / "_tools/blog_slugs.json").read_text())
# Series published at their own plain slug (no .es/.it suffix), see _tools/build_seedance_series.py
series = json.loads((ROOT / "_tools/blog_series_pages.json").read_text()) if (ROOT / "_tools/blog_series_pages.json").exists() else {}
series_pages = {f"{v}.html" for d in series.values() for v in d.values()}
today = datetime.date.today()
rows = []
for f in sorted((ROOT / "blog").glob("*.html")):
    n = f.name
    if re.search(r"\.(es|it)\.html$", n) or n.startswith("index") or n in series_pages:
        continue
    slug = f.stem
    m = re.search(r'article:published_time" content="(\d{4}-\d{2}-\d{2})', f.read_text())
    d = datetime.date.fromisoformat(m.group(1)) if m else None
    miss = [l for l in ("es", "it") if not (ROOT / f"blog/{slugs.get(slug, {}).get(l, slug)}.{l}.html").exists()
            and not (slug in series and (ROOT / f"blog/{series[slug].get(l, '')}.html").exists())]
    if miss:
        rows.append((d, slug, miss))
    # Rule (9 Dec 2026): every ES/IT version needs a translated keyword slug, never the English one.
    if d and d >= SLUG_RULE_FROM:
        for l in ("es", "it"):
            if (ROOT / f"blog/{slug}.{l}.html").exists() and slugs.get(slug, {}).get(l, slug) == slug:
                slug_fail.append(f"FAIL {d} {slug}: {l.upper()} version must use a translated slug (meta.json local_slug)")

fail = len(slug_fail)
for line in slug_fail:
    print(line)
for d, slug, miss in sorted(rows, key=lambda r: (r[0] or datetime.date.min), reverse=True):
    enforced = sys.argv.count("--all") or (d and d >= ENFORCE_FROM and (today - d).days >= GRACE_DAYS)
    print(("FAIL " if enforced else "backlog ") + f"{d} {slug}: missing {', '.join(miss)}")
    fail += bool(enforced)
if not rows:
    print("OK: every English post has ES and IT versions")
elif not fail:
    print(f"OK: {len(rows)} older post(s) still untranslated (backlog), none newer than {ENFORCE_FROM}")
sys.exit(1 if fail else 0)
