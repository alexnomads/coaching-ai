# AI Era Career Coach Website

**For: Alessandro Capezza**

---

## Setup Instructions

### 1. Download Hero Video

The hero video requires manual download from Google Drive:

1. Go to: https://drive.google.com/file/d/1KvRR_ZokByt5x-grKnIu9T5FM5fwYjww/view
2. Download the video file
3. Compress for web (max 8MB, 1920px wide):
   ```bash
   ffmpeg -i input.mp4 -vcodec h264 -acodec aac -vf scale=1920:-2 -crf 28 assets/hero.mp4
   ```
4. Save to: `assets/hero.mp4`

### 2. Install Dependencies (if needed)
```bash
pip install -r requirements.txt
```

### 3. Run Locally
```bash
# Using Python
python -m http.server 8000

# Then open http://localhost:8000
```

---

## Project Structure

```
career-coach/
├── index.html                    ← Landing page
├── career-risk-assessment.html   ← Quiz page
├── assets/
│   └── hero.mp4                 ← [TODO: Download from Drive]
├── AGENT_BRIEF.md               ← Build instructions
├── LITEPAPER.md                 ← Full project spec
├── README.md                    ← This file
└── requirements.txt             ← Dependencies
```

---

## Deployment

### Option A: Vercel / Netlify
Drag and drop the `career-coach` folder to vercel.com or netlify.com

### Option B: Hostinger VPS
```bash
scp -r career-coach/ user@187.124.39.207:/var/www/
# Then configure nginx (see AGENT_BRIEF.md)
```

---

## Outstanding Items

- [ ] Download hero video from Google Drive
- [ ] Replace `mailto:` links with Calendly when available
- [ ] Configure domain
- [ ] Add analytics script
- [ ] Test on mobile devices

---

## Links to Verify

### index.html
- [x] Nav "Risk Quiz" → `career-risk-assessment.html`
- [ ] Quiz strip CTA → (Calendly when available)
- [ ] Book Diagnostic buttons → (Calendly when available)
- [x] LinkedIn footer → https://linkedin.com/in/alessandrocapezza
- [x] X/Twitter footer → https://x.com/alexNomads

### career-risk-assessment.html
- [x] Nav "← Back to Coaching" → `index.html`
- [ ] Result CTA → (Calendly when available)

---

*Generated April 10, 2026*

## Indexing guardrail (Google Search Console)

`_tools/check_seo.py` runs automatically after `build_blog_post.py` / `build_blog_translation.py`
and on every push to `main` (`.github/workflows/seo-check.yml`). It fails if any public page has
a missing or wrong canonical (must point to itself on https://aicoachalex.com), is missing from
`sitemap.xml`, is not linked from any other page, or if a noindex/redirect page is in the sitemap.

- New hand-built page? Give it `<link rel="canonical" href="https://aicoachalex.com/<path>">`, link it from the nav or an index page, then run `python3 _tools/check_seo.py --fix` (adds it to the sitemap and refreshes every `lastmod` from git).
- Retiring a page? Turn it into a redirect stub (meta refresh + noindex + canonical to the new URL) — the checker removes it from the sitemap on `--fix`.
- Never copy a `<head>` from another page without changing the canonical and `og:url`.

## Image and video style

Every new image and video uses the cinematic anime house style: `_content/brand/anime/STYLE.md`, built with
`_tools/anime_visuals.py`. Published images stay as they are.

## Blog image names (SEO / AEO / GEO)

Every image a blog post uses is named after the search query the post targets, so Google Images,
Bing and AI answer engines (ChatGPT search, Perplexity, Gemini, AI Overviews) can match it:

    /assets/blog/<folder>/<page-slug>[-<descriptor>].<ext>

- `<page-slug>` = the post's URL slug in the page's language (`how-to-create-ai-avatar-higgsfield.webp`,
  `como-crear-avatar-ia-higgsfield-pasos.webp`, `come-creare-avatar-ia-higgsfield-guida.png`).
  A translation that reuses the English images may keep the English slug.
- `<descriptor>` (optional) = lowercase words in the page's language for what the image shows (`steps`, `pasos`,
  `passaggi`, `vertical`, `comparison-table`). Only a-z, 0-9, hyphens.
- Never `hero.webp`, `og.png`, `also-today.webp`, `hero-h-en.webp`, `image-1.png`, dates or language codes.
- Every `<img>` has a descriptive alt text in the page's language.

Use `seo_image_name()` from `_tools/seo_image_names.py` when generating names. `check_seo.py` (rule 7) fails
every blog post that breaks the rule, except the older posts listed in `_tools/legacy_image_names.txt`
(still to be renamed: remove a line once fixed, never add a new post there).

## Amazon affiliate links

Rules in `_content/affiliate/AMAZON.md`, tags and confirmed products in `_content/affiliate/amazon.json`.
`check_seo.py` (rule 8) fails any page with a wrong tag, an unconfirmed product or no disclosure.
