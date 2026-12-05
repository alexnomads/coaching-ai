#!/usr/bin/env python3
"""SEO / AEO / GEO file names for blog images on aicoachalex.com.

THE RULE (enforced for every new blog post by _tools/check_seo.py, rule 7):
  Every image a blog post uses (<img>, <source srcset>, og:image, twitter:image, JSON-LD image)
  and that lives under /assets/blog/ is named after the search query the post targets:

      <page-slug>[-<descriptor>].<ext>

  - <page-slug> is the post's own URL slug in the page's language
    (how-to-create-ai-avatar-higgsfield, como-crear-avatar-ia-higgsfield, ...).
    A translation that reuses the English images may keep the English slug.
  - <descriptor> is optional, lowercase words in the page's language saying what the image shows
    ("steps", "pasos", "passaggi", "vertical", "guide", "comparison-table", ...).
  - only a-z, 0-9 and single hyphens. No dates, no "hero", "og", "img", "image-1", "h"/"v", "en".
  - every <img> also needs a descriptive alt text in the page's language.

  Why: Google Images, Bing, and AI answer engines (ChatGPT search, Perplexity, Gemini, AI Overviews)
  read the file name as a relevance signal. A file called how-to-create-ai-avatar-higgsfield.webp
  matches people searching "how to create an AI avatar in Higgsfield"; hero-h-en.webp matches nobody.

Use seo_image_name() from builders so names never drift:
    seo_image_name("how-to-create-ai-avatar-higgsfield", "hero", "en")      -> how-to-create-ai-avatar-higgsfield.webp
    seo_image_name("como-crear-avatar-ia-higgsfield", "steps", "es", vertical=True)
                                                                           -> como-crear-avatar-ia-higgsfield-pasos-vertical.webp
    seo_image_name("come-creare-avatar-ia-higgsfield", "og", "it", "png")  -> come-creare-avatar-ia-higgsfield-guida.png
"""
import re
import unicodedata

# Role -> descriptor in each language. "hero" has no descriptor: the slug alone is the best match.
DESCRIPTORS = {
    "hero": {"en": "", "es": "", "it": ""},
    "steps": {"en": "steps", "es": "pasos", "it": "passaggi"},
    "og": {"en": "guide", "es": "guia", "it": "guida"},
}
VERTICAL = "vertical"

# File-name stems that say nothing about the content. check_seo.py rejects them.
GENERIC_WORDS = {"hero", "og", "img", "image", "images", "pic", "photo", "cover", "banner", "thumb",
                 "thumbnail", "header", "screenshot", "untitled", "final", "copy", "h", "v", "en", "es", "it",
                 "also-today", "what-we-found", "ways", "flow", "report"}


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-{2,}", "-", re.sub(r"[^a-z0-9]+", "-", text)).strip("-")


def seo_image_name(page_slug: str, role: str = "hero", lang: str = "en", ext: str = "webp",
                   vertical: bool = False, descriptor: str | None = None) -> str:
    """File name (no folder) for an image of the post whose URL slug is page_slug."""
    parts = [slugify(page_slug)]
    d = descriptor if descriptor is not None else DESCRIPTORS.get(role, {}).get(lang, slugify(role))
    if d:
        parts.append(slugify(d))
    if vertical:
        parts.append(VERTICAL)
    return "-".join(parts) + "." + ext.lstrip(".")


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def name_problem(stem: str, allowed_slugs) -> str | None:
    """Why this file stem breaks the rule, or None if it is fine."""
    if not NAME_RE.match(stem):
        return "use only lowercase a-z, 0-9 and single hyphens"
    if stem in GENERIC_WORDS:
        return "generic name"
    if not any(stem == s or stem.startswith(s + "-") for s in allowed_slugs if s):
        return "must start with the post's slug (" + " or ".join(sorted(s for s in allowed_slugs if s)) + ")"
    return None
