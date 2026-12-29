# Amazon affiliate links: rules for every article

Optional, not a must. Add Amazon links only where a reader would really want to buy the thing (mini PCs, memory,
microphones...). Most news and strategy posts need none. Never bend an article around a product.

## Link format
`https://www.amazon.it/dp/ASIN?tag=TAG`
- Take store, tag and ASIN from `_content/affiliate/amazon.json`. Never type them from memory.
- Exactly one parameter, `tag`. No ref, qid, sr, keywords, utm_*. The build script leaves Amazon links without UTMs.
- `amzn.to` links and other shorteners are not used in articles: the tag can't be checked.
- HTML: `<a href="..." target="_blank" rel="sponsored nofollow noopener">Product name on Amazon</a>`. The text must make it
  clear that the link goes to Amazon.

## Tracking IDs
- A tag only earns on the store whose Associates account it belongs to. `-21` does not mean "all of Europe".
- Active today: `aicoachalex-21` on amazon.it. All three languages use it.
- The language tags (`aicoachalex-en-21`, `-es-21`, `-it-21`) are switched on in amazon.json only after Alessandro
  says he has created them. Until then a link with one of them fails the check.

## Products
- A product can be linked only when it is listed in `products`:
  `{"name": "...", "asin": "B0XXXXXXXX", "confirmed": {"www.amazon.it": "YYYY-MM-DD"}, "used_in": ["slug"]}`
- `confirmed` is the day Alessandro opened that page on that store and sent the link. Amazon product pages are blocked for
  Claude's tools: don't open them another way, and don't take an ASIN from another site as confirmed.
- No confirmed ASIN: name the product without a link and report `[VERIFY LINK: reason]` to Alessandro. Never put that
  marker in a published page.

## In the article
- Before the first Amazon link, a visible line, exactly:
  - EN: As an Amazon Associate I earn from qualifying purchases.
  - ES: En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.
  - IT: In qualità di Affiliato Amazon io ricevo un guadagno dagli acquisti idonei.
- No Amazon prices, availability, star ratings, review quotes or product photos: they need Amazon's API.
  Prices from other sources are fine with source and date.
- Never claim Alessandro tested or owns a product unless he said so. Say what a pick is based on. Include who should not buy it.

## Product guide ideas (buying intent, AI-related)
1. Best mini PC to run local LLMs in 2027 (scheduled 30 Dec 2026)
2. Best graphics card for local AI by memory size (16, 24, 32 GB)
3. Mac mini or Windows mini PC for local AI
4. Microphones for dictation, voice AI and AI meeting notes
5. AI voice recorders: which ones let you export your data
6. External SSDs for storing local models
7. Creator kit for AI avatars and videos: camera, light, microphone
8. Home server kit for a 24/7 AI agent
