# House style: cinematic anime (from 24 Dec 2026)

Alessandro, 24 Dec 2026: every new video and image for AI Coach Alex (channel, website, articles, social) follows
this style. **Images and videos already published, and drafts already rendered, stay as they are. Never re-render them.**
Where an older plan or playbook says something else (pixel-art Alex, typography-only cards, "no people", Unsplash photo
heroes, voice-series library illustrations), this file wins for new work.

## The look
- Hand-drawn 2D anime / motion comic: warm ink outlines, rich cel shading, painterly real places (office, building site,
  gym, restaurant), expressive adults, natural light. Playful and professional.
- **Alex**: same man every time. Short dark curls, warm skin, open smile, black crew-neck T-shirt, charcoal trousers,
  white sneakers. He is doing something physical that solves the problem.
- **Corny**: golden-yellow unicorn sidekick, one comic action, never explains the business point. In NEW artwork he has a
  corn cob on his forehead, not a horn. The supplied artwork keeps the horn; don't edit it.
- Colours: cream #F8F6F1, ink #0D0C0A, forest #163300, lime #9FE870, Corny yellow #FBD75A (small accents).
- Type: Fraunces Bold with one Bold Italic lime/green phrase for headlines, Instrument Sans for the rest. Dotted dark or
  cream background, cream cards with an ink outline and a hard offset shadow.
- Never: pixel art, flat corporate vectors, chibi, glossy 3D, photorealism, text or logos generated inside the artwork,
  invented dashboards or growth figures. Sample figures always say "sample data".

## Images for articles
Use `_tools/anime_visuals.py`. It draws the text in brand fonts over the artwork, in EN/ES/IT, 1600x900 and 1080x1350.
- Hero in a series `spec.py`: `from anime_visuals import art, pose` then `VISUAL_HTML = art("treasure-chest")`.
- Cards inside an article: `SCENES = {...}` plus `("scene", "<key>")` blocks. Working example:
  `_content/github-series/01-github-for-marketers/spec.py`.
- Diagrams, tables and comparison cards are still fine: brand colours and fonts, dotted background, cream cards with the
  offset shadow, and an Alex pose where it helps.
- Pick the picture that matches the point, and don't use the same scene for the hero of two articles in a row.
- Existing rules still apply: readable on a phone, SEO file names, alt text, share image = cover image, no client names.

| File (`scenes-4x5/`) | Use it for |
|---|---|
| pitch-deck-chaos | old way of working, boring meetings, a wake-up call |
| treasure-chest | discovering a tool, a library, a new release |
| construction-client | trades, building, quotes, showing a demo |
| gym-client | fitness, small local business, bookings |
| restaurant-client | hospitality, menus, reservations |
| builders-win | result, celebration, final call to action |

`poses/`: alex-running (urgency), alex-pointing (talking to the reader), alex-celebrating (win), alex-phone-demo (demo).
`hero-16x9/`: the scenes with empty space on the left for a web headline. `scenes-original/`: untouched source panels.

## New artwork
Generate one scene at a time, at least 1600px high, with `reference/` as image references (portrait for the face, the
sheets for the style). Look at it before using it: same face, correct hands, no text, corn cob on Corny. If the tool can't
take reference images, or nobody can check the result, use the library instead. Add approved new scenes to `scenes-4x5/`
and to SCENES and FOCUS in the tool. The full image and video prompts are in the AI COACH project doc
`claude/creative-system-playbook.md`.

## Videos
35-45 s, 9:16, 1080x1920, 24 fps. Hook, reveal, proof, method, call to action, then the real logo for at least 1 s.
Voice starts on frame one, captions follow the recorded voice, cut silences. Text and real screenshots are separate
layers. Start from `video-source/`. About -14 LUFS, peak -1 dBTP or lower. **No whoosh or noise-type transition sounds**, even though the original kit
mentions them: use paper, steps, taps and clicks. Don't publish without Alessandro's approval.
