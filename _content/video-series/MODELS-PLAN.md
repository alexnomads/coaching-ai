# "Best AI video model" series: plan and rules

Owner: Alessandro Capezza (AI Coach Alex). Requested 6 Dec 2026. Part of the AI Video series: same queue
(`queue.json`), same daily publisher (`_tools/publish_video_series.py`), same hub (`ai-video-course-booking.html`),
tag `AI Video`. Folders are named `M<NN>-<slug>` so they sort apart from the numbered guides (01-16).

Goal: rank in Google and in AI answers for "best AI video model / generator / for X", and send readers to the hub
(AI VideoGen course, 6 one-to-one sessions) and the booking buttons.

## Calendar (the drafting task runs on the 8th and the 22nd at 23:59 Europe/Madrid; first run Tue 8 Dec 2026)
- Written in month X-1, about month X. Title: "Best AI video model in <Month> <Year>" (e.g. "in January 2027").
  Published from the 20th of month X-1 (`NOT_BEFORE` in spec.py); the publisher lets a dated item go ahead of the guides.
- 8th of each month: the general article for NEXT month. 8 Dec 2026 -> January 2027 (M01).
- 22nd of each month: a second article.
  - Dec and Jun: the evergreen "Best AI video model of <Year>" (no month). 22 Dec 2026 -> "of 2027", NOT_BEFORE 2026-12-28.
    22 Jun 2027: do not write a new article. Refresh the live 2027 one in place (new "Updated" date, table, verdicts,
    sources) through a PR, and add it to the notification. 22 Dec 2027 -> new "of 2028".
  - Other months: an audience edition for NEXT month, from the rotation below, NOT_BEFORE the 1st of that month.
    Title: "Best AI video model for <audience> in <Month> <Year>". First one: 22 Jan 2027 (February 2027, Meta Ads).
- Audience rotation (one per run, in this order, then repeat with fresh angles): 1 Meta Ads / performance marketers,
  2 small-business owners, 3 design students, 4 bloggers, 5 influencers and creators, 6 e-commerce product video,
  7 real-estate agents, 8 coaches and course creators, 9 YouTubers and Shorts/Reels makers, 10 musicians (music
  videos), 11 short-film makers, 12 restaurants and hospitality, 13 marketing agencies, 14 teachers.
  Alessandro can add or reorder audiences in the chat.
- Skip an edition only if a draft with that slug already exists in the queue.

## Approval flow (same as the other series)
Draft -> PR "AI Video series: draft M<NN> <slug>" (approved=false, merged by the task; folder is not served) -> push
notification -> Alessandro reviews in the AI COACH chat -> on his OK a PR "AI Video series: approve M<NN>" sets
`approved: true` (body says Alessandro approved) -> the 10:11 daily task merges it and the publisher releases it on
its `not_before` date (or the next free day).

## Every article must
- Compare current models on what a reader can check: max clip length, resolution, native audio/lip-sync, reference
  inputs (images/video/audio), multi-shot control, price per second or per plan, free tier, where to use it (the
  official app and platforms such as Higgsfield). Start with 4-6 models (Kling, Seedance, Veo, Runway, Sora,
  Hailuo/MiniMax, Luma, Wan ...: whatever is current, check names and versions first). Name the version and the date.
- Open with a TL;DR that names one pick per use case, then a "What changed since last month" section (for the first
  edition: "How I compare AI video models").
- Have a comparison table, a "which one for which job" list, an audience section ("if you're making X, pick Y"),
  an FAQ (5) phrased like questions people ask ChatGPT, Gemini, Perplexity and Google AI Mode, and Sources.
- Include 1-2 YouTube embeds (youtube_embed in `_tools/model_visuals.py`; the video must be a real comparison or demo
  of the models in the article; first candidate from Alessandro: https://www.youtube.com/watch?v=1qmbgwVOJZQ, read its
  title and channel before using it) and the best community input from r/aivideomaking (paraphrase; reddit.com cannot
  be fetched, so work from search snippets and say "users on r/aivideomaking report ..."; never quote more than
  15 words, one quote per source).
- Early CTA + end CTA to the hub and the booking buttons (series.json strings), a short AI-coach pitch, and the
  anonymised Francesco case history as in the other articles (no name, no company, no Triennale/Terra Solida).
- Higgsfield deal box (https://higgsfield.ai?fpr=alessandro-8c0b05) and Venice box (https://venice.ai/chat?ref=05rQoP)
  with the affiliate disclosure, only where the article says something true about them (e.g. which of the compared
  models Higgsfield actually offers: check its model page). The verdict must not bend to the affiliate link: if
  another tool is better for a job, say so.

## Images
**Look (Alessandro, 24 Dec 2026): all new images and videos use the cinematic anime house style. Read
`_content/brand/anime/STYLE.md` first; it overrides any older image rule here. Don't re-render finished drafts or live posts.**
- Hero = the audience: a free Unsplash photo (Unsplash License, never Unsplash+; credit the photographer in Sources)
  of the people this edition is for (agency team at a desk for Meta Ads, a student at a laptop for design students...),
  re-skinned with the brand treatment, plus a row of the compared models' logos. For general editions use a creator or
  small-team scene. If no suitable photo can be downloaded, draw a brand illustration instead (HTML/SVG in spec.py).
- Share image ("ways"): logo tiles of the models with a one-line verdict each.
- Logos: `from model_visuals import logo_row, logo_tile` (`_tools/model_visuals.py`). Files in `assets/blog/logos/`
  are used automatically (kling, runway, higgsfield, venice, heygen, googlegemini, bytedance, minimax, alibabacloud).
  Missing ones fall back to a clean wordmark tile; if a model keeps showing as a wordmark, tell Alessandro in the
  notification so he can supply the file. Never download or redraw a logo from a site that blocks the sandbox.
- Image names follow the SEO rule (`_tools/seo_image_names.py`, enforced by check_seo.py). Look at the rendered hero and
  share images (EN plus one vertical) and fix overflow or typos before committing.

## Facts rules (stricter here: this topic changes monthly)
- Every number and version comes from a page you opened this run. Prefer official pages (the model maker's site,
  pricing page, release notes) over comparison blogs. Many "X vs Y" blogs are written by resellers of one model, or
  by AI-generated sites: use them only as a second source, flag who publishes them, and never copy their figures alone.
- Alessandro's seed text of 6 Dec 2026 (Kling 3.0 vs Seedance 2.5: clip length 3-15 s vs up to 30 s, up to 30 images
  + 10 videos + 10 audio references, Kling cheaper per second) is UNVERIFIED and may be out of date: article 08 of
  the guide series already cites Kling 4.0 (Nov 2026). Re-check which versions are current before writing.
- Date every price ("checked <date>") and tell readers to confirm on the live pricing page.
- Do not write "I tested" unless Alessandro supplied his own test results in the chat. Otherwise: "reports show",
  "the maker states", "on the pricing page (checked ...)".
- Same style rules as the other series: first person, plain, no hype, no AI filler; Spain Spanish ("tú"), Italian
  ("tu"); localised ES/IT slugs; internal links only to pages that exist.

## How to build one
1. `python3 _tools/build_series_draft.py _content/video-series/M<NN>-<slug>/spec.py`, with spec.py modelled on
   `08-higgsfield-vs-runway-vs-kling/spec.py` plus `NOT_BEFORE = "YYYY-MM-DD"` and `VISUAL_HTML` from model_visuals.
2. Run `python3 _tools/check_seo.py` and `python3 _tools/check_translations.py` on a throwaway copy with a real
   publish dry run (copy the repo to /tmp, run `publish_video_series.py <not_before date>` there) before opening the PR.

## Lessons from 22-24 Dec 2026 (read before researching)
- Page reader refuses a URL that didn't come from a search: run WebSearch with `allowed_domains` for the official site first,
  then open the URL it returned. Higgsfield plans: https://higgsfield.ai/pricing.md (the normal pricing page renders empty).
  Google Flow credits: support.google.com/flow/answer/16526234. Google AI plans: gemini.google/subscriptions.
- YouTube blocks the page reader. Check title, channel, date and paid-promotion flag with the Apify actor
  `streamers/youtube-scraper` (startUrls, maxResults 1). Say in the caption when the video is a paid promotion.
- Images: anime house style (`_content/brand/anime/STYLE.md`, `anime_visuals.art`), not Unsplash. Keep each share-image item to
  one line (about 40 characters) or the vertical image is cut off at the bottom.
- ES/IT `local_slug` must be translated; the publisher stops on an English slug. Before the PR, dry-run every waiting draft.
- Re-read the drafts still waiting in the queue: models change in weeks. The monthly edition is about what changed and what it
  costs to try; the yearly page is about which model for which job. Don't publish the same table twice.
