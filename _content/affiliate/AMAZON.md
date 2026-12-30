# Amazon affiliate links: rules for every article

Optional, not a must. Add Amazon links only where a reader would really want to buy the thing (mini PCs, memory,
microphones...). Most news and strategy posts need none. Never bend an article around a product.

## Link format
1. Default, fully automatic: a tagged search for the exact model, `https://www.amazon.it/s?k=GMKtec+EVO-X2+128GB&tag=TAG`
   (`&amp;` in HTML). Needs no ASIN and nothing from Alessandro. Exactly two parameters, `k` then `tag`.
   `k` = brand + model + memory or size, for a product whose name and specs you read on the maker's own page.
   Link text says it is a search: "Search for the GMKtec EVO-X2 on Amazon". Never say it is in stock there.
2. `https://www.amazon.it/dp/ASIN?tag=TAG`, only for a product already confirmed in amazon.json.
- Take store, tag and ASIN from `_content/affiliate/amazon.json`. Never type them from memory.
- No other parameters: no ref, qid, sr, keywords, utm_*. The build script leaves Amazon links without UTMs.
- `amzn.to` links and other shorteners are not used in articles: the tag can't be checked.
- HTML: `<a href="..." target="_blank" rel="sponsored nofollow noopener">Product name on Amazon</a>`. The text must make it
  clear that the link goes to Amazon.

## Tracking IDs
- A tag only earns on the store whose Associates account it belongs to. `-21` does not mean "all of Europe".
- Active today: `aicoachalex-21` on amazon.it. All three languages use it.
- The language tags (`aicoachalex-en-21`, `-es-21`, `-it-21`) are switched on in amazon.json only after Alessandro
  says he has created them. Until then a link with one of them fails the check.

## Products
- A `/dp/` link is allowed only when it is listed in `products`:
  `{"name": "...", "asin": "B0XXXXXXXX", "confirmed": {"www.amazon.it": "YYYY-MM-DD"}, "used_in": ["slug"]}`
- `confirmed` is the day Alessandro opened that page on that store and sent the link. Amazon product pages are blocked for
  Claude's tools: don't open them another way, and don't take an ASIN from another site as confirmed.
- No confirmed ASIN: use the search link. Don't ask Alessandro to look products up.
- When the account has access to Amazon's Creators API (10 qualifying sales in 30 days), product links can be checked automatically.

## In the article
- Before the first Amazon link, a visible line, exactly:
  - EN: As an Amazon Associate I earn from qualifying purchases.
  - ES: En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.
  - IT: In qualità di Affiliato Amazon io ricevo un guadagno dagli acquisti idonei.
- No Amazon prices, availability, star ratings, review quotes or product photos: they need Amazon's API.
  Prices from other sources are fine with source and date.
- Never claim Alessandro tested or owns a product unless he said so. Say what a pick is based on. Include who should not buy it.

## Product guide ideas (buying intent, AI-related)
1. PUBLISHED 30 Dec 2026: Best mini PC to run local LLMs in 2027 (blog/best-mini-pc-local-llm-2027.html, EN/ES/IT)
2. Best graphics card for local AI by memory size (16, 24, 32 GB)
3. Mac mini or Windows mini PC for local AI
4. Microphones for dictation, voice AI and AI meeting notes
5. AI voice recorders: which ones let you export your data
6. External SSDs for storing local models
7. Creator kit for AI avatars and videos: camera, light, microphone
8. Home server kit for a 24/7 AI agent

## Automation log (checked by the weekly task)
Goal: direct product links with no work for Alessandro. Only official routes: Amazon's own API or tools, or a connector Amazon allows.
No proxies, scrapers, caches or other ways around a block.
- 29 Dec 2026: Amazon pages are blocked for Claude's browser; another agent got an Amazon.it error page. Search links are the default.
- 29 Dec 2026: Creators API needs an accepted Associates account and 10 qualifying sales in the past 30 days. To review in 2027.
