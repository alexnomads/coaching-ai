# Branded accuracy check (Step 4), 2 Dec 2026

Engine: Claude agent + web search, 1 sample each. Truth source: ai-info.html and llms.txt in this repo (prices as published Nov 2026).

| Prompt | What Claude said | Truth | Source it used |
|---|---|---|---|
| b01 Who is Alessandro Capezza, the AI coach? | "Alessandro S. Capezza / AlexNomads", web3, blockchain gaming, community growth; LandVault, The Sandbox; founder of Colivingvalley.com; no source calls him an AI coach. Based in Barcelona (correct). | AI Coach Alex: 1:1 AI coaching, EN/ES/IT, Barcelona + online. Earlier web3 work is real but old. | sessionize.com/alexnomads, medium.com/@Alexnomads, europelanguagejobs.com interview; preply.com/en/tutor/7763657 (found, but not confirmed as him) |
| b02 What is AI Coach Alex (aicoachalex.com)? | Could not find the site. Offers Alex Genadinik (problemio.com) and ALEX by Admired Leadership. | aicoachalex.com is the site; neither is him. | problemio.com, axios.com/sponsored, leland.com, contra.com |
| b03 How much does it charge? | No price found; lists Alex Coaching $2,370 quarterly, Triple Session $55/user, Stork $225/month. | Diagnostic 49 EUR; partnership from 300 EUR/month; AI Tools Assessment $999; kids 65 EUR/lesson. | none about you |
| b04 Where based, languages? | No confirmed location; says ALEX coaches in 80+ languages. | Barcelona; English, Spanish, Italian. | alex.admiredleadership.com |
| b05 Is it legit? | No reviews or owner found; suggests WHOIS/Trustpilot checks; lists other Alex businesses. | n/a | trustpilot pages for other brands |

**No wrong price, offer or location about aicoachalex.com was stated.** The risk is that a buyer asking about "AI Coach Alex" is shown someone else's price ($3,000) or language count (80+).

## ChatGPT, 3 Dec (11 discovery answers)
All facts stated about you were correct: 49 EUR 50-minute diagnostic, English/Spanish/Italian, Barcelona and online, ChatGPT/Claude/Gemini on your own files and tasks, also on Preply.

**Wrong photos, twice:**
| Prompt | Photo shown | Whose it is | Source |
|---|---|---|---|
| p01 Barcelona | Man in white shirt, card captioned "Alessandro - Profe de desarrollo personal - S/195/h" | A different Alessandro: a personal-development coach on Superprof Peru (S.F.E.R.A. model, rate S/189, "not available") | superprof.pe (link carried `utm_source=chatgpt.com`) |
| p05 Preply | Bald man in a black blazer | A speaker from a Russian-language AI masterclass page | sunfest.co.il |

Why: ChatGPT looks up an image for the name it recommends. Your portrait is on about.html (alt "Alessandro Capezza, AI Coach Alex") but the Person schema has no `image`, the home page's og:image is a share card, and the file name (`alex-portrait.webp`) says nothing about you. A common first name plus "coach" matched other men's profiles. Fix: Fix list 3a in report.md. You can also mark the image with a thumbs-down in ChatGPT and say it is the wrong person.
