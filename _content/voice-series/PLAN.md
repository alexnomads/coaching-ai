# Voice AI / AI receptionist series: plan and rules

**Look (Alessandro, 24 Dec 2026): all new images and videos use the cinematic anime house style. Read
`_content/brand/anime/STYLE.md` first; it overrides any older image rule here. Don't re-render finished drafts or live posts.**

Owner: Alessandro Capezza (AI Coach Alex). Started 5 Dec 2026.
Goal: rank in Google and AI answers (SEO/AEO/GEO) for small-business owners looking for a 24/7 AI receptionist,
and send them to the hub, where they book the 49€ entry call (the service then runs from 250€ a month).

Hubs (service pages, done-for-you offer): /ai-receptionist-for-small-business.html,
/recepcionista-ia-para-pymes.es.html, /receptionist-ai-per-piccole-imprese.it.html
(built by `_tools/build_voice_hub.py`; their "Free guides" list is refreshed by the publisher).

## How it runs
- One draft = `_content/voice-series/<NN-dir>/spec.py`, built with `python3 _tools/build_series_draft.py <spec.py>`
  (writes article/meta in EN, ES, IT, renders images, appends to queue.json with approved=false).
- Alessandro approves drafts in the AI COACH chat; approval = set `"approved": true` in queue.json.
- Daily publish: `python3 _tools/publish_video_series.py --series voice-series` (max one per day, EN+ES+IT).
- Keep 2-3 unpublished drafts in the pipeline; write the next one from the list below when it runs low.

## Writing rules (same as the AI Video series)
- First person, Alessandro's voice: plain, direct, no hype, no AI filler. Spain Spanish ("tú"), Italian ("tu").
- Readers are non-technical owners: plumbers, electricians, clinics, law offices, salons, restaurants.
- Every number from a source actually read; cite it inline and in Sources. Max 15 quoted words per source.
- Case studies anonymous: sector + country only, never client or company names. Never invent results.
  Real story available: an electrical contractor in Australia (coaching client) makes ~30% of revenue from
  emergency call-outs; his phones are answered by remote assistants. No voice agent has been built for him (yet).
- Each article: TL;DR, H2s phrased as searched questions, a comparison table or list, early CTA, FAQ (5),
  end CTA to the 49€ diagnostic and a second link to the hub, Sources. Localised slugs for ES/IT.
- Hero: first choice is one of Alessandro's illustrations in `_content/voice-series/library/` via
  `VISUAL_HTML = art("<name>")` (reuse across articles is fine; he supplied them 5 Dec 2026):
  ai-receptionist-robot-and-caller (used in 01), ai-receptionist-and-human-agent (02 and the hub),
  ai-voice-agent-microphone (unused: good for voice assistants / no-code build),
  ai-phone-agent-features-calls-leads-booking-support (unused; has English labels: inbound and outbound calls,
  lead qualification, appointment booking, customer support; good for 05, 08, 12).
  Otherwise a brand illustration from `_tools/voice_visuals.py` (phone / missed / cost) or a free Unsplash photo
  (Unsplash License only, never Unsplash+; credit the photographer). Image names follow the SEO rule
  (`_tools/seo_image_names.py`, enforced by check_seo.py).
- Tell readers the AI should say it's an AI; never claim legal compliance on their behalf.

## Verified facts (checked 5 Dec 2026)
- Invoca, "7 Insights From Analyzing 70 Million Phone Conversations" (13 Jul 2026,
  https://www.invoca.com/blog/5-insights-60-million-phone-conversations): 56% of calls to businesses are answered
  by a person (65% for calls over 15 s); home services 52%, healthcare 54%, business services 56%; only 36% of
  businesses ask the caller to buy or book. Invoca sells AI voice agents: say so.
- Invoca consumer survey press release (9 Jun 2026,
  https://www.marketingdive.com/press-release/20260608-new-invoca-study-finds-consumers-wont-wait-ai-gives-brands-the-speed-to-w/):
  79% will switch to a competitor that responds faster; 75% have hung up after being on hold too long;
  83% say it matters that a brand's AI identifies itself; 59% prefer a human when both are equally available;
  survey of 1,356 US and UK consumers.
- Gemini 3.8 Live (Google speech-to-speech model, released 15 Sep 2026): $3 per million audio input tokens and
  $12 per million audio output tokens, about $0.005/min in and $0.018/min out (third-party conversions:
  https://startupik.com/ai-voice-agent-cost-per-minute-gemini-3-8-live-gpt-live-1-2026/ ,
  https://tokenkarma.app/blog/gemini-live-api-pricing-voice-agents-2026/). OpenAI GPT-Live-1: $0.05/min (Startupik).
  Model cost only: phone line and platform fees come on top.
- Platforms (Retell's own comparison, reviewed 4 Dec 2026, https://www.retellai.com/blog/best-ai-voice-platforms-virtual-receptionists;
  Dupple, Nov 2026, https://dupple.com/learn/vapi-vs-retell-ai; Zeeg, Oct 2026, https://zeeg.me/en/blog/post/ai-voice-agent-pricing-guide):
  Retell AI from $0.07/min, $10 free credit, ~$2/number/month; Vapi $0.05/min hosting + providers, about
  $0.08-0.13/min all-in, developer-first; Bland free Start plan at $0.14/min; Synthflow enterprise only, from
  $30,000/yr; Goodcall $79/month for 100 unique callers, no-code, books in Google Calendar; Smith.ai AI Basic
  $50/month for 25 calls, English and Spanish. Vendor pages about competitors: flag it, and tell readers to check
  live prices.

## Source notes: Greg Isenberg, The Startup Ideas Podcast, voice AI masterclass (Dec 2026, sponsored by Google)
Paraphrase and credit; quote max 15 words. Useful ideas:
- Why now: replies under a second, natural voices, can act during the call (check calendar, book), cheap.
- The stack in layers: models (speech-to-speech vs speech-to-text + LLM + text-to-speech), frameworks
  (LiveKit, Pipecat), managed platforms (Vapi, Retell, Bland), channel (phone, web, app), testing tools that
  run fake calls (Hamming, Cekura, Coval), and vertical products per industry (dentists, trucking, dealerships).
- No-code start: Google AI Studio, Live tab, write a system instruction in 3 parts: who it's for (role, tone),
  how to behave (one or two sentences at a time, one question at a time, collect name/address/problem),
  what it must never do (never quote a price; gas smell = leave the house, call the gas company).
- Real phone number: use a framework or a managed platform; let them handle telephony.
- Personal AI assistants now place calls for consumers (Google "Call for Me" on Pixel, others), so the caller
  may itself be an AI.

## Article list (EN slug / ES slug / IT slug, main keywords)
01 what-is-an-ai-receptionist / que-es-una-recepcionista-con-ia / cos-e-una-receptionist-ai
   AI receptionist for small business, virtual AI receptionist, AI phone agent
02 ai-answering-service-24-7 / contestador-automatico-ia-24-7 / segreteria-telefonica-ai-24-7
   AI answering service, 24/7 AI call answering, after-hours answering service AI
03 how-much-does-an-ai-receptionist-cost / cuanto-cuesta-una-recepcionista-con-ia / quanto-costa-una-receptionist-ai
   AI receptionist cost, AI answering service pricing
04 best-ai-voice-agent-small-business / mejor-agente-de-voz-ia-para-pymes / miglior-agente-vocale-ai-per-pmi
   best AI voice agent for small business (Retell, Vapi, Bland, Goodcall, Smith.ai, Gemini Live)
05 ai-appointment-booking-phone-agent / agente-de-voz-para-agendar-citas / agente-vocale-prenotazione-appuntamenti
   AI appointment booking phone agent
06 ai-answering-service-plumbers-electricians / recepcionista-ia-fontaneros-electricistas / segreteria-ai-idraulici-elettricisti
   AI answering service for plumbers / HVAC / electricians (use the Australian electrical contractor story)
07 ai-receptionist-dental-clinics / recepcionista-ia-clinicas-dentales / segreteria-ai-studi-dentistici
   AI receptionist for dentists and clinics (patient data: privacy and consent)
08 ai-lead-qualification-calls / llamadas-calificacion-leads-ia / chiamate-qualificazione-lead-ai
   AI lead qualification calls
09 replace-ivr-with-conversational-ai / centralita-automatizada-ia-sustituir-ivr / centralino-automatizzato-ai-sostituire-ivr
   conversational IVR replacement, automated phone system for small business
10 ai-receptionist-vs-human-receptionist / recepcionista-ia-vs-recepcionista-humana / receptionist-ai-vs-receptionist-umana
   AI receptionist vs human receptionist (draft 20 Dec 2026; BLS and Indeed Spain wage figures)
13 how-to-build-an-ai-receptionist-no-code / como-crear-recepcionista-ia-sin-codigo / come-creare-receptionist-ai-senza-codice
   build an AI receptionist without code (Google AI Studio + the 3-part system instruction from the podcast)
11 ai-receptionist-law-firms / recepcionista-ia-despachos-abogados / segreteria-ai-studi-legali
   AI receptionist for law firms and professional offices
12 ai-voice-assistant-customer-support / asistente-de-voz-ia-atencion-al-cliente / assistente-vocale-ai-servizio-clienti
   AI voice assistant for customer support

## Extras (outside the 13 numbered articles; they don't count towards the end of the series)
- x1-ai-recruiter-phone-call: Alessandro's own call with Orbio's AI recruiter (21 Dec 2026). He applied for a job there: the disclosure at the top stays.
