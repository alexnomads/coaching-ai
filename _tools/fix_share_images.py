#!/usr/bin/env python3
"""Point og:image / twitter:image / JSON-LD image of blog posts at the article's own cover picture.
Usage: python3 _tools/fix_share_images.py [--since YYYY-MM-DD]   (default: posts from 2026-12-09)"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from share_image import share_image, ROOT  # noqa: E402

since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else "2026-12-09"
n = 0
for f in sorted((ROOT / "blog").glob("*.html")):
    s = f.read_text()
    d = re.search(r'article:published_time" content="(\d{4}-\d{2}-\d{2})', s)
    og = re.search(r'property="og:image" content="(https://aicoachalex\.com)?(/assets/[^"]+)"', s)
    if not d or d.group(1) < since or not og or "<article>" not in s:
        continue
    new = share_image(s[s.index("<article>"):], og.group(2))
    if new == og.group(2):
        continue
    s2 = s.replace("https://aicoachalex.com" + og.group(2), "https://aicoachalex.com" + new)
    s2 = re.sub(r'(<meta (?:property|name)="(?:og|twitter):image" content=")/assets/[^"]+', rf"\g<1>{new}", s2)
    f.write_text(s2)
    n += 1
    print(f.name, "->", new)
print("pages fixed:", n)
