"""Share image = article cover (rule set by Alessandro, 9 Dec 2026, for every article).

The picture people see when an article is shared (og:image, twitter:image, JSON-LD image) must be
the same picture as the cover inside the article. share_image() finds the article's cover (the first
<img> in the hero figure, else the first <img>), and returns its site path. WebP covers get a JPEG
copy with the same name and the same pixels (WhatsApp/LinkedIn don't reliably show WebP previews).
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def share_image(article_html, fallback):
    m = (re.search(r'hero-figure.*?<img[^>]*\ssrc="(/assets/[^"]+)"', article_html, re.S)
         or re.search(r'<img[^>]*\ssrc="(/assets/[^"]+)"', article_html))
    if not m:
        print("WARNING: no cover <img> in the article; share image falls back to meta.json image")
        return fallback
    src = m.group(1)
    p = ROOT / src.lstrip("/")
    if p.suffix.lower() in (".jpg", ".jpeg", ".png"):
        return src
    if p.suffix.lower() == ".svg" and p.with_suffix(".jpg").exists():  # pre-rendered raster copy
        return src[: -len(p.suffix)] + ".jpg"
    from PIL import Image  # pip install pillow
    out = p.with_suffix(".jpg")
    Image.open(p).convert("RGB").save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return src[: -len(p.suffix)] + ".jpg"
