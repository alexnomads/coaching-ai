# OpenAEO audit: aicoachalex.com (2 Dec 2026)

**Verdict.** In 12 buyer questions, Claude (agent with web search) named AI Coach Alex in **0**, cited aicoachalex.com in **0**, and recommended it **0** times. Asked about the brand directly, it said it "couldn't find a page for aicoachalex.com" and mixed it up with two other "Alex" coaches.

This is one engine, one sample, one day. ChatGPT, Gemini and Perplexity were **not measured**: they need the paste pack (`../paste-pack.md`).

## Update 3 Dec, ChatGPT (collected by hand, 11 discovery prompts: p01-p10, p12)
| Metric | Claude (12) | Gemini (8) | ChatGPT (11) |
|---|---|---|---|
| Brand named | 0 | 1 | **5** |
| Recommended | 0 | 1 | **5**, first place every time |
| Site cited | 0 | not measurable | not measurable (link labels only, no URLs) |

- **Named and ranked first in 5:** p01 Barcelona ("Best for 1-to-1 coaching"), p03 learn ChatGPT 1:1 ("Best match for personal coaching"), p05 Preply ("Best overall match"), p07 coach vs consultant (first of three Barcelona options), p09 Spanish ("Mi primera recomendación").
- **Not named in 6:** p02 small-business owners (Rafa Vidal / Isenzo IA first, then BRACAI, Sapinn), p04 coach vs course (no coach named), p06 not technical (no coach), p08 set up with my files (Obinova, file.cat, BRACAI, ProtForge, Unnic AI, Namastech), p10 Italian (Andrea Brugnoli, Vincenzo Barbagallo, Andrea Turrini, Andrea Pirazzini, Stefano Andrello; FormatoriAI.it directory), p12 GEO (no vendor).
- **Facts about you are correct:** 49 EUR, 50-minute diagnostic, EN/ES/IT, Barcelona + online, ChatGPT/Claude/Gemini on your own files, also on Preply.
- **Wrong photos (accuracy problem):** p01 showed the photo of a different "Alessandro" (a Peru-based personal-development coach on superprof.pe, rate S/189-195); p05 showed a different man from a Russian-language AI masterclass page on sunfest.co.il. See `accuracy.md`.
- **Caveat: these ChatGPT answers are probably inflated.** p02, p03, p07 and p08 mention Barcelona although the questions do not, so the prompts were asked in one ongoing conversation (and possibly with ChatGPT memory on), not in a fresh Temporary Chat each. Earlier answers and your account history can push your name up. Re-run p02, p03, p05, p07 and p09 in fresh Temporary Chats before treating 5/11 as the baseline.
- **Local map cards:** ChatGPT added Google-Maps-style cards (SoffIA 5.0/9 reviews, Sapinn 5.0/3, Unnic AI 5.0/5, Namastech 4.6/21, AI Campus Barcelona 4.9, Syntra AI 5.0). Your Google Business Profile, with reviews, is how you get into those cards.

### All engines so far
Discovery answers scored: 31. You were recommended in 6 (ChatGPT 5, Gemini 1, Claude 0); first place 6 times; share of voice 14% against the tracked competitors. **Italian: 0 on every engine.** Most-named competitors overall: BRACAI 4, MentorCruise 4, Sapinn 3, SoffIA 3, Rocky.ai 3, CoachHub 3, memba 2, Isenzo IA 2, Coach IA Pro 2.

## Update, Gemini (collected by hand, 8 discovery prompts: p01-p05, p08-p10)
| Metric | Claude (12) | Gemini (8) |
|---|---|---|
| Brand named | 0 | **1** (p01) |
| Recommended | 0 | **1** (p01) |
| Site cited | 0 | not measurable: the paste has link labels, no URLs |

- **p01 "best AI coach in Barcelona": Gemini names AI Coach Alex first**, ahead of Xavi Creus (founder/C-suite advisory), Ulises S. Aguila Ledezma (Malt; AI Collective Barcelona), Williams Infinity and AI Barcelona. Its description of you is accurate: 1:1, English/Spanish/Italian, ChatGPT/Claude/Gemini on your own files and workflows, no coding. **No wrong facts about you.**
- **Not named in the other 7 prompts.** Who won instead: p02 iTrepreneur, GlowCoach, GhostCoach, Wave.ai, Rocky.ai; p03 MentorCruise, GrowthMentor, BotPool, FindMyGuru, Armada Training; p05 Preply tutors Anton L., Majid H., Sean M., Euan R., Sneha C. (4.8-4.9 stars, $18-25), plus Wyzant, Codementor, MentorCruise, Superprof; p09 (ES) Coach IA Pro (Patrik Rouault), Juanjo Carin, IA en Accion, Javadex, CoachHub AIMY, EOI, Kit Consulting; p10 (IT) Ambra Piscopo, Tready, CRMpartners, AI Time, CoachHub AIMY; p04 and p08 name no coach.
- **Why Barcelona worked in Gemini and not in Claude:** Gemini leans on Google's index and the site's own wording ("Barcelona", "1:1", languages, tools). The Barcelona phrasing in ai-info.html, llms.txt and the home page matches the question. The same page does not yet exist for ES or IT buyers, and not for "small-business owners" (p02) or "learn ChatGPT 1:1" (p03).
- **Preply (p05):** Gemini lists named Preply AI tutors with 4.8-4.9 stars; your profile (3 lessons) is not among them. Reviews and lesson count are the lever.
- Gemini also gave p04 twice (the second saved as `answers-s2/gemini/p04.md`). The "Yes" replies you typed to its follow-up questions were removed. Not yet run for Gemini: p06, p07, p11, p12 and the five branded prompts.

### What is still open
ChatGPT (17), Perplexity (17), Gemini (p06, p07, p11, p12, b01-b05). See `../paste-pack.md`.

## Assumptions
- Brand: AI Coach Alex (Alessandro Capezza), aicoachalex.com. Sells: 1:1 AI coaching for professionals and small-business owners, EN/ES/IT, online and in Barcelona; entry offer 49 EUR diagnostic. Market: ES.
- Engine: "Claude (agent + web search)", each prompt run with `claude -p` from an empty temp folder (no CLAUDE.md or memory on this machine), WebSearch/WebFetch allowed. Close to, not the same as, claude.ai.
- Prompts: 12 discovery (EN/ES/IT) + 5 branded. I did **not** have your AI Answers Tracker's 10 questions, so I built the set from your examples (Barcelona, small-business owners, learn ChatGPT 1:1, coach vs course) plus Preply/consultant/setup/"get found in AI" angles. Send the tracker and I will re-run with your exact questions.

## Scoreboard (Claude only, 1 sample)
| Metric | Result |
|---|---|
| Brand named (mentions) | 0 / 12 |
| Own site cited (citations) | 0 / 12 |
| Recommended | 0 / 12 |
| First place | 0 / 12 |
| Share of voice | 0% |

Who Claude named in those 12 answers (any role): Rocky.ai 2, BetterUp 2, MentorCruise 2, Beatriz Martin 1, Silvia Bardani 1, Sintra 1, OpenAI Academy 1, Preply 1. Recommended as a good choice: Beatriz Martin and Silvia Bardani (p01 Barcelona), OpenAI Academy (p03), Preply (p05), MentorCruise (p09). Most answers recommended no vendor at all and said "there is no single best AI coach", so these questions are largely **up for grabs**: p02, p04, p06, p07, p08, p10, p11, p12 named no specific coach.

## Why you lost (labels from scoring.md, by prompt)
- **Not found by the engine at all** (all 12): the answers cite blogs, Malt/Toptal/Clutch profiles, MentorCruise, vendor lists. aicoachalex.com is not among them.
- **No Barcelona answer page**: p01 ("best AI coach in Barcelona") was won by freelance profiles on Malt (Beatriz Martin, Silvia Bardani, Marialejandra Garcia Corretjer, Elena H.) and Noomii/AI Superior lists.
- **Wrong category frame**: p05 (Preply) read "AI tutors" as language-learning apps (Speak, Praktika, ELSA). Preply's own "artificial-tutors" pages list human tutors who teach AI, which Claude did not surface.

## Accuracy check (branded prompts b01-b05)
No wrong **price, offer or location** was stated, because Claude had nothing about you. The problems are identity:
1. **b01** describes "Alessandro S. Capezza / AlexNomads" as a web3, blockchain-gaming and community person (Sessionize: LandVault; The Sandbox; Colivingvalley; 2020 Medium) and says it found "no source that calls him an AI coach". It does find a Preply tutor "Alessandro C." AI career coach in Barcelona, but cannot say it is you. **Fix:** out-of-date Sessionize/Medium/Europe Language Jobs bios are the sources.
2. **b02/b03/b04/b05** say they cannot find aicoachalex.com. They substitute **Alex Genadinik "AI Coach"** (problemio.com, 8-week $3,000 programme), **ALEX by Admired Leadership** (80+ languages) and other "Alex coaches" ($125-150/h). A user asking about "AI Coach Alex" may get their price and language list, not yours. **Name collision.**
3. **b05** ("is it legit?") finds no reviews, no owner, no company details, and suggests checking WHOIS and Trustpilot. There are no third-party reviews to cite.

## Why competitors win
- **Barcelona:** Malt profiles (Beatriz Martin 900 EUR/day), Barcelona Activa's Cibernarium ChatGPT course, UAB DigiAdvance, and independent 1:1 offers (Adrian Gonzalez 50 EUR/60 min via cal.com, Lluis CM). A web search for "AI coach Barcelona small business ChatGPT one-to-one" returned none of your pages.
- **Preply "artificial tutors":** 12+ pages of human tutors, $17-60 per 50 min. Your Preply profile (tutor 7763657, "Alessandro C.", 3 lessons) is thin on reviews.
- **Generic "AI coach for small business":** vendor-written lists (Sintra, RankMyAI, Slashdot, FitGap, Lilach Bullock, GrowthMentor).
- **ES/IT:** MentorCruise directory, Upliora ranking, public programmes (Kit Consulting, Camere di commercio, SME AI Accelerator). No independent coach is named in Italian.
- Details: `competitors.md`.

## Site checks (from the repo, not live)
The live crawler `site_check.py` could not run: this sandbox cannot reach aicoachalex.com or preply.com. From the files in the repo: robots.txt allows all crawlers (including OAI-SearchBot, Claude-SearchBot, PerplexityBot); only AI **training** is excluded for internal notes; sitemap present; llms.txt and ai-info.html present with prices, languages, Barcelona; Organization JSON-LD with `sameAs` incl. the ChatGPT business profile; hreflang on ES/IT. **Not verified:** live HTTP status, CDN bot blocking, rendered text, sitemap lastmod freshness. Run `python3 .../site_check.py aicoachalex.com --crawl 40 --out aeo/site-check.json` from your computer for that.

## Ranked fix list (done items marked)
| # | Fix | Ties to | Status |
|---|---|---|---|
| 1 | **Get indexed and crawled.** 240 pages indexed, 15 "Discovered - not indexed", ~40 impressions/day; Claude's search did not find the domain. Keep internal links and sitemaps current, request indexing for key pages, submit via IndexNow (`_tools/indexnow.py`, run from your machine). | all 12 answers, b02-b05 | **In progress** (tools exist; IndexNow not yet run) |
| 2 | **Barcelona landing page**: "AI coach in Barcelona: 1:1 for small-business owners", with price, address-level location, languages, FAQ, LocalBusiness/ProfessionalService schema. Barcelona is a passing mention on about 8 pages only. | p01 | **Not done** |
| 3 | **Fix the name collision.** Use "Alessandro Capezza, AI Coach Alex, Barcelona" together everywhere; add a short "not to be confused with" line on ai-info.html. Add `alternateName` and `sameAs` links (LinkedIn, Preply, Malt, Medium) to the Person schema. | b01-b04 | **Partly done** (ai-info, llms.txt, Organization sameAs) |
| 4 | **Update old profiles** that Claude reads as you: Sessionize, Medium, Europe Language Jobs, LinkedIn headline. Make them say "AI coach, Barcelona, aicoachalex.com". | b01 | **Not done** (your action) |
| 5 | **Third-party presence**: Malt profile (it dominates Barcelona answers), MentorCruise/Leland/Contra listing, Google Business Profile for Barcelona, Crunchbase. Preply: more lessons and reviews, add aicoachalex.com in the bio. | p01, p03, p05, b05 | **Not done** (your action) |
| 6 | **Reviews and proof**: 3-5 named client quotes with company/role, on the site and on Google/Preply/LinkedIn, so "is it legit?" has something to cite. Anonymised case studies exist on the site; they are not independent. | b05 | **Partly done** (case studies) |
| 7 | **Comparison/answer pages for the open questions**: p02 (AI coach for small business owners), p04 (coach vs course), p07 (consultant vs coach), p12 (get found in AI). | p02, p04, p07, p12 | **Done for coach vs course / ChatGPT vs Claude vs Gemini** (EN/ES/IT). p07, p12: posts exist (`get-your-business-found-in-chatgpt-claude-gemini-perplexity`); add an explicit "AI coach vs AI consultant" page. |
| 8 | **ES and IT "best coach" pages** with funded-training angle (Kit Consulting in Spain, fondi interprofessionali in Italy). | p09, p10 | **Not done** |
| 9 | **ChatGPT business profile** (claim and link). | p12 | **Done** (footer badge, sameAs, Business Hub post) |
| 10 | **ai-info.html / llms.txt / schema** with prices, languages, Barcelona. | b03, b04 | **Done** (Nov 2026) |
| 11 | **AI referral tracking in GA4** (see below). | measurement | **Not done** |


### Fix list update, 3 Dec
| # | Fix | Status |
|---|---|---|
| 3a | **Tie your face to your name.** Add `"image"` (your portrait) to the Person schema on index, about and ai-info; show the portrait on ai-info.html with a descriptive file name (e.g. `alessandro-capezza-ai-coach-alex-barcelona.webp`) and alt text; use the same photo on Preply, Superprof, LinkedIn, Medium, about.me and Google Business Profile. ChatGPT picked other men's photos because nothing strongly links this face to "Alessandro Capezza, AI Coach Alex". | Site part **not done** (needs your go-ahead); profiles: your action |
| 3b | **sameAs links to the new profiles**: Superprof (2 listings), Medium, about.me, Google Business Profile, and the canonical Preply URL `https://preply.com/en/tutor/7763657` (the schema now uses the `preply.in` referral short link). | **Not done** (needs your go-ahead) |
| 4 | Update old profiles (Medium, about.me). | **Done by you** (2 Dec, not verified from here) |
| 5 | Preply profile confirmed as yours; Superprof ES listings x2; Google Business Profile with more reviews. | **Done by you** (not verified from here) |
| 8 | **Italian.** No IT page says "coach di IA in italiano, online, per piccole imprese"; index.it.html never mentions "piccole imprese" or "Italia", and there is no about or ai-info page in Italian. Add an Italian ai-info/about page, get listed on FormatoriAI.it (cited by ChatGPT) and on Superprof Italia. | **Not done** |
| 12 | **"Set up ChatGPT/Claude with my files" (p08)**: you lose to implementation firms. Your "Your Own AI setup call" (49 EUR) fits the question exactly; give it its own page with that wording. | **Not done** |
| 13 | **"Best AI coach for small business owners" (p02)**: Rafa Vidal (99 EUR diagnostic + written plan, 15 years with SMEs) wins. A page answering that question in plain words, with small-business case studies, is the gap. | **Not done** |

## Measurement (what OpenAEO would add; nothing was changed)
OpenAEO's measurement step would have you: (a) create a GA4 custom channel group "AI assistants" (Admin > Data display > Channel groups) with Source matching `chatgpt\.com|chat\.openai\.com|perplexity\.ai|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai|openai`, placed above "Referral", in property **G-KL6X6FVDWQ**; (b) add "ChatGPT / AI assistant" to the "How did you find me?" popup (already done on /120-prompts.html); (c) mark the booking event as a key event and compare it by channel. It needs **no change to GTM-T93CHX6Z**: it is a GA4 admin setting. I did not change GA4 or GTM.

## Limits
Claude only; one sample per prompt; one day; run from a US-based tool, not Spain; no country or claude.ai app spot-checks; no ChatGPT, Gemini, Perplexity, Google AI Mode or Copilot; live site check not run; my prompt set is not your tracker's 10 questions. A one-sample difference between brands is noise. Bing/Copilot and Google AI Overview behaviour is unmeasured.

## About the tool
Run with the free OpenAEO skill (MIT). The optional Jam hand-off script was **not** run (it prepares data for a paid third-party service).
