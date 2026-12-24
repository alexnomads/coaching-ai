#!/usr/bin/env python3
"""Lead magnet: "Build your AI marketing system", a 30-day fillable PDF workbook in the house style.

  python3 _tools/build_workbook.py [en es it]   -> assets/downloads/ (all three languages if none is given)
Spanish and Italian text: workbook_i18n.json, keyed by the English text. Change a sentence here and the build stops
until its translation is updated too.
Pages are 1080x1440 (easy to read on a phone, prints on A4). Text lives in PAGES below. Elements with data-f="name"
become fillable fields. Look and artwork rules: _content/brand/anime/STYLE.md (second scene set only).
Fonts: npm install @fontsource-variable/fraunces @fontsource/instrument-sans in /tmp/fontpkg.
"""
import base64, io, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image
from render_video_series_images import fonts_css

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = ROOT / "_content/brand/anime"
PDF = {"en": "ai-marketing-system-workbook.pdf", "es": "plan-marketing-ia-pymes-cuaderno.pdf", "it": "piano-marketing-ai-pmi-workbook.pdf"}
I18N = json.loads((pathlib.Path(__file__).parent / "workbook_i18n.json").read_text())
PATHS = {  # English link -> (es, it)
    "/blog/github-for-marketers.html": ("/blog/github-para-marketing-guia-principiantes.es.html", "/blog/github-per-il-marketing-guida-principianti.it.html"),
    "/blog/get-your-business-found-in-chatgpt-claude-gemini-perplexity.html": ("/blog/como-aparecer-negocio-chatgpt-claude-gemini-perplexity.es.html", "/blog/come-far-trovare-attivita-chatgpt-claude-gemini-perplexity.it.html"),
    "/ai-business-roadmap/": ("/es/hoja-de-ruta-ia-para-negocios/", "/it/roadmap-ai-per-il-business/"),
    "/free-ai-tools/?": ("/es/herramientas-ia-gratis/?", "/it/strumenti-ia-gratis/?"),
    "aicoachalex.com/?utm": ("aicoachalex.com/index.es.html?utm", "aicoachalex.com/index.it.html?utm")}
META = {"en": ("a 30-day workbook", "Free AI marketing workbook for small business owners and marketers", "AI marketing system, AI marketing plan, small business marketing, marketing workbook"),
        "es": ("cuaderno de 30 días", "Cuaderno gratuito de marketing con IA para pymes", "plan de marketing con IA, marketing con IA para pymes, cuaderno de marketing"),
        "it": ("workbook di 30 giorni", "Workbook gratuito di marketing con l'AI per piccole imprese", "piano marketing AI, marketing con l'AI per PMI, workbook marketing")}
TITLE = "Build your AI marketing system"
SITE = "https://aicoachalex.com"
UTM = "utm_source=workbook&utm_medium=pdf&utm_campaign=ai-marketing-system"


def url(path):
    return f"{SITE}{path}{'&' if '?' in path else '?'}{UTM}".replace("&", "&amp;")


def a(path, text):
    return f'<a href="{url(path)}">{text}</a>'


BOOK = f"https://alessandrocapezza.youcanbook.me/?{UTM}".replace("&", "&amp;")


def pic(name, top, h, x=0, w=1024):
    """Crop a 1024x1536 scene from y=top to top+h and return a data URI."""
    im = Image.open(LIB / f"scenes-2x3/{name}.jpg").convert("RGB").crop((x, top, x + w, top + h))
    b = io.BytesIO(); im.save(b, "JPEG", quality=84)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def png(path, height):
    im = Image.open(path).convert("RGBA"); im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


LOGO = png(ROOT / "assets/aicoachalex-mark.png", 220)
corny = lambda n, h: png(LIB / f"poses/corny-{n}.png", h)

CSS = """
@page{size:1080px 1440px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Instrument Sans',sans-serif;color:#0d0c0a;-webkit-print-color-adjust:exact}
a{color:#163300;font-weight:500}
.p{width:1080px;height:1440px;position:relative;overflow:hidden;page-break-after:always;background-color:#f8f6f1;background-image:radial-gradient(rgba(22,51,0,.10) 1.6px,transparent 2.2px);background-size:36px 36px}
.p:last-child{page-break-after:auto}
.dark{background-color:#0d0c0a;background-image:radial-gradient(rgba(159,232,112,.17) 1.8px,transparent 2.4px);color:#f8f6f1}
.dark a{color:#9fe870}
.in{position:absolute;left:64px;right:64px;top:124px;bottom:88px;display:flex;flex-direction:column;gap:26px}
.hd{position:absolute;left:64px;right:64px;top:36px;display:flex;align-items:center;gap:16px;font-size:24px;font-weight:500}
.hd img{width:56px;height:56px;border-radius:8px}
.ft{position:absolute;left:64px;right:64px;bottom:32px;display:flex;justify-content:space-between;font-size:23px;color:#5e5a52}
.dark .ft{color:#c9c5bc}.ft a{text-decoration:none;color:inherit}
h1,h2,h3{font-family:'Fraunces',serif;font-weight:900;line-height:1.03;letter-spacing:-.015em;font-variation-settings:"SOFT" 0,"WONK" 0}
h2{font-size:74px}h3{font-size:39px;line-height:1.12}
em{font-style:italic;font-weight:700;color:#2c5a08}.dark em{color:#9fe870}
p,li{font-size:31px;line-height:1.4}
.step{display:inline-block;align-self:flex-start;background:#0d0c0a;color:#9fe870;font-size:26px;font-weight:500;padding:9px 18px;border-radius:8px}
.dark .step{background:#9fe870;color:#0d0c0a}
.art{border:3px solid #0d0c0a;border-radius:16px;background-size:cover;background-position:center;box-shadow:9px 9px 0 #9fe870;flex:none}
.card{background:#fff;border:3px solid #0d0c0a;border-radius:14px;padding:24px 28px;box-shadow:8px 8px 0 #9fe870}
.dark .card{color:#0d0c0a}.dark .card a{color:#163300}.dark .card em{color:#2c5a08}
.ink{background:#163300;color:#f8f6f1;box-shadow:none}
table{width:100%;border-collapse:collapse;background:#fff;border:3px solid #0d0c0a}
th{background:#0d0c0a;color:#f8f6f1;text-align:left;font-size:26px;font-weight:500;padding:12px 16px}
td{font-size:28px;line-height:1.28;padding:13px 16px;border-top:2px solid #d9d4c8;vertical-align:top}
td:first-child{font-weight:500}
.f{display:block;background:#eef9e5;border:2px dashed #2c5a08;border-radius:8px}
.lbl{font-size:27px;font-weight:500;margin-bottom:8px;line-height:1.25}
.sm{font-size:25px;line-height:1.35;color:#4d4a44}.dark .sm{color:#c9c5bc}
.pr{background:#f8f6f1;color:#0d0c0a;border:3px solid #9fe870;border-radius:14px;padding:28px 32px}
.pr p{font-size:29px;line-height:1.42;margin-bottom:12px}.pr p:last-child{margin:0}
ul,ol{padding-left:36px}li{margin-bottom:9px}
.row{display:flex;gap:26px}
"""


def field(name, h, style="", kind="text"):
    return f'<span class="f" data-f="{name}" data-k="{kind}" style="height:{h}px;{style}"></span>'


def page(body, dark=False, extra=""):
    page.n += 1
    return (f'<section class="p{" dark" if dark else ""}">{extra}<div class="hd"><img src="{LOGO}"><span>{TITLE}</span></div>'
            f'<div class="in">{body}</div><div class="ft"><a href="{url("/")}">aicoachalex.com</a><span>{page.n}</span></div></section>')


def art(name, top, h_src, h, style=""):
    return f'<div class="art" style="height:{h}px;background-image:url({pic(name, top, h_src)});{style}"></div>'


def pages():
    page.n = 1
    P = []
    # 1 cover
    P.append(f"""<section class="p dark"><div style="position:absolute;left:0;right:0;top:0;height:890px;background:url({pic('shop-in-the-spotlight', 130, 844)}) center/cover"></div>
<div style="position:absolute;left:0;right:0;top:890px;height:8px;background:#9fe870"></div>
<img src="{LOGO}" style="position:absolute;right:56px;top:812px;width:156px;height:156px;border-radius:18px;border:4px solid #9fe870">
<div style="position:absolute;left:64px;right:64px;top:938px"><div style="font-size:29px;color:#9fe870;font-weight:500">Free 30-day workbook · 2027 edition</div>
<h1 style="font-size:94px;margin:18px 0 22px;white-space:nowrap">Build your<br><em>AI marketing system</em></h1>
<p style="font-size:33px;color:#e4e0d8">Six steps, three prompts to copy and the worksheets to fill in. For small business owners and the marketers who work with them. No coding needed.</p></div>
<div class="ft"><span>Alessandro Capezza · AI Coach Alex</span><a href="{url('/')}">aicoachalex.com</a></div></section>""")
    # 2 start
    steps = [("Find the leak", "where customers go missing", 4), ("Teach AI your business", "one brief, used everywhere", 6), ("Build one useful thing", "a tool customers can try", 8),
             ("Get found", "in search and AI answers", 10), ("Set the limits", "what AI may do without you", 11), ("Read one page a week", "then decide", 12)]
    li = "".join(f'<tr><td style="width:62px"><b style="font-family:Fraunces;font-weight:900;font-size:36px;color:#2c5a08">{i}</b></td><td><b>{t}</b><br><span style="font-weight:400;color:#4d4a44">{d}</span></td><td style="width:110px;text-align:right;white-space:nowrap">p. {n}</td></tr>' for i, (t, d, n) in enumerate(steps, 1))
    P.append(page(f"""<h2>Tools don't bring customers. <em>A system does.</em></h2>
<p>You may already pay for an AI tool or two. One writes captions, another makes pictures, and nothing connects. Every Monday starts from zero.</p>
<p>A system is smaller than it sounds: what you know about your customers, written down once, and a few jobs that run on it every week.</p>
<table>{li}</table>
<p>Do one step at a time. The plan on page 13 spreads them over 30 days. Type in the green boxes, or print the pages.</p>"""))
    # 3 role
    bars = [("AI agents and workflows", 85), ("Marketing skills", 78), ("Measurement", 65), ("Some code", 62), ("Search and AI visibility", 20)]
    b = "".join(f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:13px"><span style="width:350px;font-size:28px">{t}</span><span style="display:block;height:36px;width:{v*4.4:.0f}px;background:{"#9fe870" if v == 20 else "#163300"};border:2px solid #0d0c0a"></span><b style="font-size:28px">{v}%</b></div>' for t, v in bars)
    P.append(page(f"""<h2>There's a new job title. <em>You can skip the title.</em></h2>
<p>Companies have started hiring "marketing engineers": marketers who also build the systems their marketing runs on. The role is still rare. In the year to August 2026, 173 people started one, up from 98 the year before.<sup>1</sup></p>
<div class="card"><p class="lbl" style="font-size:29px">What 709 job ads ask for<sup>2</sup></p>{b}</div>
<p>Two things here matter to a small business. Marketing skill still counts almost as much as AI skill, and that's the part you can't download. And few ads ask for search and AI visibility, so it's an easy place to get ahead.</p>
<div class="row" style="align-items:center"><div class="card ink" style="flex:1"><p>You don't need an engineer to start. You need one clear problem, a written brief and the habit of checking the work.</p></div><img src="{corny('three-quarter', 320)}" style="height:215px"></div>"""))
    # 4 leak
    P.append(page(f"""<span class="step">Step 1 · Days 1 to 3</span><h2>Find the <em>leak</em></h2>
{art('missed-call-tradesman', 385, 420, 372)}
<p>Before you look for more customers, look for the ones you already lost. Nobody sends you a report about them. Test your own business as if you were a stranger:</p>
<table><tr><th>Try this</th><th>It's a leak if</th></tr>
<tr><td>Call at lunch and after closing</td><td>No answer, and no call back the same day</td></tr>
<tr><td>Open your site on a phone</td><td>You can't book or ask a price in one minute</td></tr>
<tr><td>Read your last 20 messages</td><td>Some waited more than a day</td></tr>
<tr><td>Check your last 10 quotes</td><td>Nobody followed up on the silent ones</td></tr>
<tr><td>List last year's best customers</td><td>You haven't written to them since</td></tr></table>"""))
    # 5 worksheet
    def fl(n, l): return f'<div style="flex:1"><p class="lbl">{l}</p>{field(n, 72)}</div>'
    P.append(page(f"""<span class="step">Worksheet 1</span><h2>Put a <em>number</em> on it</h2>
<p>A rough number is enough. You only need one you believe.</p>
<div class="card"><p class="lbl">My biggest leak (choose one from page 4)</p>{field("leak", 64)}
<div class="row" style="margin-top:22px">{fl("lost", "Lost a week")}{fl("share", "Would buy, %")}{fl("value", "Average sale, €")}</div>
<p style="margin:24px 0 10px;font-weight:500">Lost × share × average sale × 48 weeks =</p>{field("year", 70)}</div>
<div class="card ink"><p><b>Example, with invented figures:</b> 5 lost enquiries a week × 30% × €400 × 48 weeks = €28,800 a year.</p></div>
<h3>A true story from my coaching</h3>
<p>An electrical contractor in Sydney has eight technicians, and about 70% of his enquiries come in on WhatsApp. We connected AI to his systems. The first tests turned up an overdue payment nobody had flagged and a lead nobody had worked.</p>
<p class="sm">Want a second opinion? The {a("/free-ai-tools/ai-marketing-audit/", "free marketing audit")} on my site takes a few minutes, with no sign-up.</p>"""))
    # 6 teach
    P.append(page(f"""<span class="step">Step 2 · Days 4 to 7</span><h2>Teach AI <em>your business</em></h2>
{art('ai-colleague-first-day', 275, 455, 398)}
<p>Treat AI like someone on their first day. You wouldn't hand a new colleague a customer and hope. You'd explain who buys, what you promise and what you never say.</p>
<h3>200 prompts, one form</h3>
<p>The operations director of a UK building contractor spent about 11 hours and more than 200 prompts trying to fix one safety form. A better prompt wasn't the answer. We gave the AI his real documents, his house rules and a place to remember them. After that, a voice note from a site visit became a written report with a list of actions.</p>
<p><b>Do this:</b> open one project in ChatGPT, Claude or Gemini. Use the prompt on the next page to write your brief, then keep it there.</p>"""))
    # 7 prompt+brief
    def bf(n, l, h=62): return f'<div><p class="lbl">{l}</p>{field(n, h, kind="multi")}</div>'
    P.append(page(f"""<span class="step">Prompt 1 · Copy it</span><h2 style="font-size:62px">Let AI <em>interview you</em></h2>
<div class="pr"><p>Act as a new marketing assistant on your first day in my business. Interview me before you write anything.</p>
<p>Ask one question at a time, ten at most: who buys, what made the last three customers choose us, what they were worried about, what we charge, what we never promise, and how we sound.</p>
<p>If an answer is vague, ask for a real example. Then write a one-page brief in my words. Mark anything you guessed with [CHECK].</p></div>
<div class="card" style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><h3 style="font-size:35px">Worksheet 2 · My brief in five lines</h3>
{bf("who", "Our best customer is")}{bf("why", "They choose us because")}{bf("words", "The words they use for the problem")}{bf("never", "We never say or promise")}{bf("sample", "A message we were proud of")}</div>""", dark=True))
    # 8 build
    P.append(page(f"""<span class="step">Step 3 · Days 8 to 14</span><h2>Build one <em>useful thing</em></h2>
{art('choose-your-tool', 262, 450, 398)}
<p>People forget posts. They remember the page that answered their question. Pick something your customers keep asking you:</p>
<table><tr><th>If you run</th><th>Build</th></tr>
<tr><td>A building company</td><td>A renovation cost calculator</td></tr>
<tr><td>A gym</td><td>A "which plan suits me?" quiz</td></tr>
<tr><td>A restaurant</td><td>An event menu builder</td></tr>
<tr><td>An estate agency</td><td>A buying costs simulator</td></tr>
<tr><td>An online shop</td><td>A product finder</td></tr></table>
<p><b>Good first idea?</b> A customer asked it this month, it gives an answer within a minute, and it works on a phone.</p>"""))
    # 9 prompt 2
    P.append(page(f"""<span class="step">Prompt 2 · Copy it</span><h2 style="font-size:66px">Make the <em>first version</em></h2>
<div class="pr"><p>Build a small web tool for my business: [WHAT IT DOES].</p>
<p>It is for [WHO], usually on a phone. Ask three to five easy questions, one per line, with large buttons. Show the answer straight away, with a short explanation of how it was worked out.</p>
<p>Use invented prices and label them "sample prices". End with one button: [BOOK / ASK FOR A QUOTE].</p>
<p>Put everything in one HTML file. Don't collect or send any personal data. Then list what a developer should check before real customers use it.</p></div>
<div class="card"><p class="lbl">The question my customers keep asking</p>{field("question", 74)}<p class="lbl" style="margin-top:18px">The tool that would answer it</p>{field("tool", 74)}</div>
<p>Show it to five customers before you polish it. Watch where they stop. Anything that takes payments, bookings or personal data needs a technical person to review it first.</p>
<p class="sm">You'll find ready-made starting points in {a("/blog/github-for-marketers.html", "GitHub for marketers")} and {a("/free-ai-tools/", "five free tools")} you can copy.</p>""", dark=True))
    # 10 found
    P.append(page(f"""<span class="step">Step 4 · Days 15 to 19</span><h2>Get <em>found</em></h2>
{art('alex-video-host', 176, 288, 252)}
<p>Take one real customer question and answer it four times: on your site, in a one-minute video, in a post and on your Google Business Profile. Keep the facts and prices the same.</p>
<h3>Then ask the assistants about you</h3>
<p>Put these questions to ChatGPT, Claude, Gemini and Perplexity. Save the answers and the date.</p>
<div class="card"><ol style="padding-left:40px"><li>What do you know about [my business] in [my city]?</li><li>Who are the best [my service] providers in [my city]?</li><li>How much does [my service] cost in [my city]?</li></ol>
<p class="lbl" style="margin-top:14px">What they got wrong, or left out</p>{field("wrong", 72, kind="multi")}</div>
<p class="sm">Nobody can promise you a place in an AI answer. The full checklist is in {a("/blog/get-your-business-found-in-chatgpt-claude-gemini-perplexity.html", "how to get your business found")}.</p>"""))
    # 11 limits
    dot = lambda c: f'<span style="display:inline-block;width:26px;height:26px;border-radius:50%;background:{c};border:2px solid #0d0c0a;vertical-align:-3px;margin-right:12px"></span>'
    P.append(page(f"""<span class="step">Step 5 · Days 20 to 23</span><h2>Set the <em>limits</em></h2>
<div class="row" style="align-items:center"><p style="flex:1">Decide what AI may do alone before you give it access to anything. Where a tool lets you block an action in its settings, block it there. An instruction in a prompt can be missed.</p><img src="{corny('surprised', 330)}" style="height:188px"></div>
<table><tr><th style="width:300px">Light</th><th>Jobs</th></tr>
<tr><td>{dot('#9fe870')}Go alone</td><td>Sort enquiries, summarise reviews, collect the weekly numbers</td></tr>
<tr><td>{dot('#fbd75a')}Draft, then ask</td><td>Posts, replies, quotes, emails, new pages</td></tr>
<tr><td>{dot('#d9512c')}People only</td><td>Discounts, refunds, complaints, contracts, ad budgets</td></tr></table>
<div class="card"><p class="lbl">One job I'll move to green, once it has been right ten times</p>{field("green", 60)}</div>
<h3>The discount nobody had written down</h3>
<p>An events company in Italy runs about 420 events a year. We built an agent that turns a site visit into a client quote. It couldn't apply discounts, because nobody had ever written the rules down. So the business had to do that first.</p>"""))
    # 12 monday
    rows = "".join(f'<tr><td>{t}</td><td style="padding:7px 10px">{field(f"m{i}a", 48)}</td><td style="padding:7px 10px">{field(f"m{i}b", 48)}</td></tr>' for i, t in enumerate(["New enquiries", "Answered the same day", "New customers", "Money spent on marketing, €", "Sales from new customers, €"]))
    P.append(page(f"""<span class="step">Step 6 · Days 24 to 28</span><h2>Read one page <em>a week</em></h2>
<div class="row"><p style="flex:1">Five numbers, ten minutes, one decision. Expect gaps at first. In Sydney, most jobs had no customer type, so we wrote the categories before we built the report.</p><div class="art" style="width:380px;height:222px;background-image:url({pic('money-on-the-table', 300, 385, 175, 660)})"></div></div>
<table><tr><th>Every Monday</th><th style="width:220px">Last week</th><th style="width:220px">This week</th></tr>{rows}</table>
<div class="pr" style="border-color:#0d0c0a;padding:22px 28px"><p><b>Prompt 3.</b> Here are this week's numbers and last week's. In five lines, tell me what changed, what might explain it, and the one thing to do next. If the data can't support a conclusion, say so. Don't fill gaps with guesses.</p></div>
<div class="card" style="padding:18px 28px"><p class="lbl">This week I will keep, change or stop</p>{field("decide", 58)}</div>"""))
    # 13 plan
    wk = [("Days 1–3", "Find the leak", ["Test your business as a stranger", "Fill in worksheet 1"]), ("Days 4–7", "Teach AI", ["Do the interview in prompt 1", "Correct every [CHECK]"]),
          ("Days 8–14", "Build", ["Make one tool with prompt 2", "Show it to five customers"]), ("Days 15–19", "Get found", ["Answer one question four times", "Ask four AI assistants about you"]),
          ("Days 20–23", "Set limits", ["Sort your jobs into three lights", "Change the settings to match"]), ("Days 24–28", "Measure", ["Fill in your first Monday page", "Choose: keep, change or stop"]),
          ("Days 29–30", "Decide", ["Redo worksheet 1 with new numbers", "Pick the next leak"])]
    n, tr = 0, ""
    for d, t, it in wk:
        c = ""
        for x in it:
            c += f'<div style="display:flex;align-items:center;gap:14px;margin:4px 0"><span class="f" data-f="c{n}" data-k="check" style="width:34px;height:34px;flex:none"></span><span>{x}</span></div>'; n += 1
        tr += f'<tr><td style="width:196px;white-space:nowrap">{d}</td><td style="width:235px;white-space:nowrap;font-family:Fraunces;font-weight:900;font-size:31px">{t}</td><td>{c}</td></tr>'
    P.append(page(f"""<h2>Your <em>30 days</em></h2><p>Behind schedule? Skip nothing, just move the dates. A finished step 2 is worth more than six half-done ones.</p>
<table>{tr}</table><div class="row" style="align-items:center"><div class="card" style="flex:1"><p class="lbl">I start on</p>{field("start", 66)}</div><img src="{corny('running', 300)}" style="height:160px"></div>"""))
    # 14 score
    q = ["I know where most of my lost customers go", "Every enquiry gets an answer within a day", "AI has a written brief about my business", "The brief includes our prices and limits", "My site answers the questions customers ask most",
         "Customers can try or work out something on my site", "I know what AI assistants say about us", "My team knows what AI may not do", "I look at the same few numbers every week", "I stopped something last month because it didn't work"]
    qs = "".join(f'<tr><td style="font-weight:400">{x}</td><td style="width:84px"><span class="f" data-f="q{i}" data-k="check" style="width:40px;height:40px;margin:auto"></span></td></tr>' for i, x in enumerate(q))
    P.append(page(f"""<h2>Score <em>yourself</em></h2><p>Tick what's true today. Do it again on day 30.</p><table>{qs}</table>
<table><tr><th style="width:190px">Ticks</th><th>Where to start</th></tr><tr><td>0 to 3</td><td>Steps 1 and 2. Leave new tools for later.</td></tr><tr><td>4 to 7</td><td>The first step in the plan with nothing ticked.</td></tr><tr><td>8 to 10</td><td>Step 6, then move one job to green.</td></tr></table>"""))
    # 15 cta
    P.append(page(f"""<div class="art" style="height:300px;background-image:url({pic('alex-cafe-laptop', 240, 323)})"></div>
<h2 style="font-size:70px">Bring me <em>your leak</em></h2>
<p>I'm Alessandro Capezza, AI Coach Alex. I spent years in growth and marketing for startups. Now I teach business owners to use AI, one to one, in English, Spanish and Italian.</p>
<div class="card"><h3>Book a 49€ diagnostic</h3><p style="margin:8px 0 14px">In 50 minutes we go through worksheet 1 and choose what to fix first. If you continue within 7 days, the 49€ comes off the price.</p>
<a href="{BOOK}" style="display:inline-block;background:#0d0c0a;color:#9fe870;text-decoration:none;font-size:32px;padding:16px 26px;border-radius:10px">Choose a time →</a></div>
<p>Not ready? Walk through the {a("/ai-business-roadmap/", "Business Roadmap")}, or try the {a("/free-ai-tools/", "free AI tools")}.</p>
<p class="sm" style="font-size:22px;margin-top:auto">This workbook was prompted by Greg Isenberg's <i>How to Become a Marketing Engineer</i> (2027 edition), which is worth reading. The steps, worksheets, prompts and stories here are my own. Client stories are real and anonymised. <b>1.</b> Live Data Technologies via The Wall Street Journal, reported by CXL. <b>2.</b> CXL, <a href="https://cxl.com/blog/what-is-a-marketing-engineer/">What is a marketing engineer?</a>, ads found since 21 October 2026. Both read on 24 December 2026. The chart shows five of the skills listed. © 2026 Alessandro Capezza.</p>""", dark=True))
    return P


TAGS = re.compile(r"(</?(?:p|h1|h2|h3|li|ul|ol|td|th|tr|table|div|section|span|img)\b[^>]*>)")


def translate(html, lang):
    if lang == "en": return html
    out = []
    for seg in TAGS.split(html):
        links = re.findall(r"<a [^>]*>", seg)
        key = re.sub(r"<a [^>]*>", "<a>", seg).strip()
        if not TAGS.fullmatch(seg) and re.search("[A-Za-z]{2}", re.sub("<[^>]*>", "", key)):
            if key not in I18N: raise SystemExit(f"no {lang} translation for: {key}")
            seg = I18N[key][lang]
            for l in links: seg = seg.replace("<a>", l, 1)
        out.append(seg)
    html = "".join(out)
    for en, loc in PATHS.items(): html = html.replace(en, loc[lang == "it"])
    return html.replace("utm_medium=pdf", f"utm_medium=pdf&amp;utm_content={lang}")


# Translations run longer: shrink the picture, then the gaps, then the text a little, only on pages that need it.
FIT = """()=>{for(const e of document.querySelectorAll('.p .in')){const over=()=>{const b=e.getBoundingClientRect().bottom;return [...e.children].some(c=>c.getBoundingClientRect().bottom>b+.5)};
const a=e.querySelector(':scope>.art');if(a){let h=a.offsetHeight,m=h*.72;while(over()&&h>m){h-=6;a.style.height=h+'px'}}
let g=26;while(over()&&g>16){g-=1;e.style.gap=g+'px'}
const t=[...e.querySelectorAll('p,li,td')].map(x=>[x,parseFloat(getComputedStyle(x).fontSize)]);let k=1;while(over()&&k>.88){k-=.01;for(const [x,f] of t)x.style.fontSize=f*k+'px'}}
for(const h of document.querySelectorAll('h1')){let f=94;while(h.scrollWidth>h.clientWidth&&f>70){f-=2;h.style.fontSize=f+'px'}}}"""


def main(lang="en"):
    import pymupdf
    from playwright.sync_api import sync_playwright
    OUT = ROOT / "assets/downloads" / PDF[lang]
    title = TITLE if lang == "en" else I18N[TITLE][lang]
    kind, subject, keywords = META[lang]
    html = f"<html lang='{lang}'><head><meta charset='utf-8'><title>{title}</title><style>{fonts_css('/tmp/fontpkg/node_modules')}{CSS}</style></head><body>{translate(''.join(pages()), lang)}</body></html>"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1440}); pg.set_content(html); pg.wait_for_timeout(800)
        if lang != "en": pg.evaluate(FIT)
        for w in pg.evaluate("""()=>[...document.querySelectorAll('.p .in')].map((e,i)=>{const r=e.getBoundingClientRect();let m=0;for(const c of e.children)m=Math.max(m,c.getBoundingClientRect().bottom);return [i+2,Math.round(r.bottom-m)]})"""):
            print("page", w[0], "OVERFLOW" if w[1] < 0 else "free", w[1])
        F = pg.evaluate("""()=>[...document.querySelectorAll('[data-f]')].map(e=>{const r=e.getBoundingClientRect(),y=r.top+scrollY,n=Math.floor(y/1440);return [n,e.dataset.f,e.dataset.k,r.left,y-n*1440,r.width,r.height]})""")
        raw = pg.pdf(width="1080px", height="1440px", print_background=True, prefer_css_page_size=True); b.close()
    d = pymupdf.open(stream=raw, filetype="pdf"); k = d[0].rect.width / 1080
    for n, name, kind, x, y, w, h in F:
        f = pymupdf.Widget(); f.field_name = name; f.rect = pymupdf.Rect(x * k + 2, y * k + 2, (x + w) * k - 2, (y + h) * k - 2)
        if kind == "check":
            f.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX; f.field_value = False
        else:
            f.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT; f.text_fontsize = 17
            if kind == "multi": f.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
        f.text_color = (0.05, 0.05, 0.04)
        d[n].add_widget(f)
    d.set_metadata({"title": f"{title}: {kind}", "author": "Alessandro Capezza, AI Coach Alex", "subject": subject, "keywords": keywords})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    d.save(OUT, garbage=4, deflate=True); print(OUT, len(d), "pages", OUT.stat().st_size // 1024, "KB,", len(F), "fields")


if __name__ == "__main__":
    for l in sys.argv[1:] or PDF: main(l)
