#!/usr/bin/env python3
"""Download page for the workbook: /ai-marketing-system-workbook.html (EN). Shell and styles come from the GitHub hub.

  python3 _tools/build_workbook_page.py
Emails go to the same Google Form as the AI Superpowers newsletter (see add_subscribe_block.py); the PDF link appears
straight after. Images: assets/workbook/ (cover, three page previews, share image), made from the PDF here.
"""
import json, pathlib, re, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image
import build_github_hub as hub
from add_subscribe_block import FORM_ID, EMAIL_ENTRY

ROOT, BASE, BOOK = hub.ROOT, hub.BASE, hub.BOOK
PAGE, PDF = "ai-marketing-system-workbook.html", "assets/downloads/ai-marketing-system-workbook.pdf"
IMG = ROOT / "assets/workbook"
TITLE = "Free AI Marketing Workbook for Small Business (PDF)"
DESC = "A free 30-day PDF workbook to build an AI marketing system for your small business: six steps, three prompts to copy and fillable worksheets. No coding."
SHOTS = [(1, "cover", "Cover of the free AI marketing workbook: AI Coach Alex points a spotlight at a small flower shop"),
         (5, "lost-customers-worksheet", "Workbook page to work out what lost enquiries cost a small business in a year"),
         (7, "business-brief-prompt", "Workbook page with a prompt that makes AI interview you and write a brief about your business"),
         (13, "30-day-plan", "Workbook page with a 30-day AI marketing plan and a checklist")]
STEPS = [("Find the leak", "Test your business like a stranger and put a number on the customers you lose."), ("Teach AI your business", "A prompt that interviews you and writes a one-page brief."),
         ("Build one useful thing", "A calculator, quiz or planner your customers can try, with sample prices."), ("Get found", "One question answered in four places, and a check of what AI assistants say about you."),
         ("Set the limits", "What AI may do alone, what it drafts, and what stays with people."), ("Read one page a week", "Five numbers every Monday, and one decision.")]
FAQ = [("Is the workbook really free?", "Yes. You subscribe to AI Superpowers, my free weekly email, and the PDF link appears straight away. You can unsubscribe at any time."),
       ("Do I need to know how to code?", "No. The prompts ask an AI assistant to do the technical part. If you build something that handles payments, bookings or personal data, have a technical person check it first."),
       ("Which AI tool do I need?", "ChatGPT, Claude or Gemini all work. The prompts aren't tied to one of them."),
       ("Can I fill it in on my phone?", "The boxes can be filled in with a PDF reader that supports forms, on a computer or a phone. You can also print it."),
       ("Is it for marketers too?", "Yes. If you work for small businesses, you can go through the worksheets with a client. Please don't resell the PDF or remove my name.")]
CSS = """<style id="wb-css">
.wb-hero{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.wb-hero>*{min-width:0}
.wb-cover{display:block;width:100%;max-width:430px;height:auto;margin:0 auto;border:3px solid #0d0c0a;border-radius:14px;box-shadow:12px 12px 0 #9fe870}
.wb-form{margin:26px 0 0;max-width:560px}
.wb-form label{display:block;font-weight:600;margin-bottom:8px}
.wb-row{display:flex;gap:10px}
.wb-row input{flex:1;min-width:0;border:2px solid #0d0c0a;border-radius:10px;padding:14px 16px;font:inherit;font-size:17px;background:#fff;color:#0d0c0a}
.wb-row button,.wb-get{border:0;background:#0d0c0a;color:#9fe870;border-radius:10px;padding:14px 22px;font:inherit;font-size:17px;font-weight:600;cursor:pointer;text-decoration:none;display:inline-block}
.wb-note{font-size:14.5px;line-height:1.5;margin:12px 0 0;color:#5e5a52}
.wb-msg{color:#a5300f;font-weight:600;margin:8px 0 0;min-height:1.2em}
.wb-done{display:none;background:#163300;color:#f8f6f1;border-radius:14px;padding:22px 24px;margin-top:24px;max-width:560px}
.wb-done p{margin:0 0 14px;color:#f8f6f1}.wb-done .wb-get{background:#9fe870;color:#0d0c0a}
.wb-ok .wb-form{display:none}.wb-ok .wb-done{display:block}
.wb-pages{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:28px}
.wb-pages img{width:100%;height:auto;border:2px solid #0d0c0a;border-radius:10px;display:block}
@media(max-width:860px){.wb-hero{grid-template-columns:1fr;gap:34px}.wb-cover{max-width:320px}.wb-pages{grid-template-columns:1fr;max-width:380px}}
@media(max-width:480px){.wb-row{flex-direction:column}}
</style>"""
JS = """<script>
(function(){
var FORM='https://docs.google.com/forms/d/e/%s/formResponse',ENTRY='entry.%s',box=document.getElementById('wb'),f=document.getElementById('wbForm');
function open_(){box.classList.add('wb-ok')}
try{if(localStorage.getItem('atm_subscribed'))open_()}catch(e){}
f.addEventListener('submit',function(e){
  e.preventDefault();var i=f.querySelector('input'),v=i.value.trim(),m=f.querySelector('.wb-msg');
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)){m.textContent="That email doesn't look right.";i.focus();return}
  fetch(FORM,{method:'POST',mode:'no-cors',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:ENTRY+'='+encodeURIComponent(v)}).catch(function(){});
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'newsletter_signup',signup_location:'workbook',page_language:'en'});
  try{localStorage.setItem('atm_subscribed','1')}catch(e){}
  open_();document.getElementById('wbGet').focus();
});
document.getElementById('wbGet').addEventListener('click',function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'workbook_download',page_language:'en'})});
})();
</script>""" % (FORM_ID, EMAIL_ENTRY)


def images():
    IMG.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for n, name, _ in SHOTS:
            subprocess.run(["pdftoppm", "-r", "80", "-f", str(n), "-l", str(n), "-singlefile", "-png", str(ROOT / PDF), f"{t}/x"], check=True)
            Image.open(f"{t}/x.png").convert("RGB").save(IMG / f"free-ai-marketing-workbook-{name}.webp", quality=86)
        subprocess.run(["pdftoppm", "-r", "80", "-f", "1", "-l", "1", "-singlefile", "-png", str(ROOT / PDF), f"{t}/x"], check=True)
        from playwright.sync_api import sync_playwright
        import base64
        from render_video_series_images import fonts_css
        b64 = base64.b64encode(open(f"{t}/x.png", "rb").read()).decode()
        h = (f"<style>{fonts_css('/tmp/fontpkg/node_modules')}*{{margin:0;box-sizing:border-box}}</style><div style=\"width:1200px;height:630px;background-color:#0d0c0a;"
             "background-image:radial-gradient(rgba(159,232,112,.17) 2px,transparent 2.6px);background-size:40px 40px;color:#f8f6f1;display:flex;align-items:center;gap:56px;padding:0 64px;font-family:'Instrument Sans'\">"
             "<div style='flex:1'><div style='font-size:30px;color:#9fe870'>Free 30-day workbook</div><div style=\"font-family:Fraunces;font-weight:900;font-size:78px;line-height:1.03;margin:18px 0 26px\">Build your<br><em style='color:#9fe870;font-weight:700'>AI marketing<br>system</em></div>"
             f"<div style='font-size:28px;color:#c9c5bc'>AI Coach Alex · aicoachalex.com</div></div><img src='data:image/png;base64,{b64}' style='height:550px;border-radius:12px;box-shadow:12px 12px 0 #9fe870'></div>")
        with sync_playwright() as p:
            b = p.chromium.launch(); g = b.new_page(viewport={"width": 1200, "height": 630}); g.set_content(h); g.wait_for_timeout(400)
            g.screenshot(path=str(IMG / "free-ai-marketing-workbook-share.jpg"), type="jpeg", quality=88); b.close()


def body():
    img = lambda n: f"/assets/workbook/free-ai-marketing-workbook-{n}.webp"
    alt = {n: a for _, n, a in SHOTS}
    steps = "".join(f'<div class="phase"><div class="p-num">{i}</div><div><div class="p-title">{a}</div><div class="p-body">{b}</div></div></div>\n' for i, (a, b) in enumerate(STEPS, 1))
    faq = "".join(f"    <details>\n      <summary>{q}</summary>\n      <p>{a}</p>\n    </details>\n" for q, a in FAQ)
    prev = "".join(f'<img src="{img(n)}" width="900" height="1200" alt="{alt[n]}" loading="lazy">' for _, n, _ in SHOTS[1:])
    return f"""<header class="hero wrap">
  <div class="wb-hero"><div>
  <div class="eyebrow">Free PDF workbook · 15 pages · 2027 edition</div>
  <h1>Build your AI marketing <em>system.</em></h1>
  <p class="answer">A 30-day workbook for small business owners and the marketers who work with them. Find where you lose customers, teach AI your business, and build something people can try. Six steps, three prompts to copy and worksheets you can fill in. No coding needed.</p>
  <div id="wb"><form class="wb-form" id="wbForm" novalidate><label for="wbEmail">Where should I send the weekly email?</label>
  <div class="wb-row"><input id="wbEmail" type="email" autocomplete="email" placeholder="you@email.com" required><button type="submit">Subscribe and get the PDF</button></div><p class="wb-msg" role="alert"></p>
  <p class="wb-note">You're subscribing to AI Superpowers, my free weekly email about AI for work and business. The PDF link appears straight away. Unsubscribe any time. <a href="/privacy.html">Privacy</a></p></form>
  <div class="wb-done"><p><strong>It's ready.</strong> Start with page 4. It shows you where to look first.</p><a class="wb-get" id="wbGet" href="/{PDF}" target="_blank" rel="noopener">Download the workbook</a></div></div>
  </div><img class="wb-cover" src="{img('cover')}" width="900" height="1200" alt="{alt['cover']}" fetchpriority="high"></div>
</header>

<section><div class="wrap"><h2>What's <em>inside</em></h2>
{steps}</div></section>

<section><div class="wrap"><h2>A look at the <em>pages</em></h2><div class="wb-pages">{prev}</div></div></section>

<section class="honest"><div class="wrap"><h2>Where it comes <em>from</em></h2>
    <p class="after">The steps come from my one-to-one coaching with business owners. The client stories in it are real and anonymous, and invented figures are labelled as invented.</p>
    <p class="after">The idea of a workbook was prompted by Greg Isenberg's "How to Become a Marketing Engineer". His is a textbook about the job. Mine is for owners who want the result. To see each part working in an example shop, walk through the <a href="/ai-business-roadmap/">Business Roadmap</a>.</p></div></section>

<section><div class="wrap"><h2>Questions</h2>
{faq}</div></section>

<section class="final"><div class="wrap"><h2>Rather do it <em>together?</em></h2><p>Bring worksheet 1 to a 50-minute diagnostic. We choose what to fix first. The 49€ is credited if you continue within 7 days.</p>
    <a class="btn btn-lime" href="{BOOK}" target="_blank" rel="noopener" data-cta="workbook-en-final-book">Book a 49€ diagnostic</a></div></section>

{JS}
"""


def main():
    images()
    head, rest = (ROOT / hub.PAGE["en"]).read_text().split('<header class="hero wrap">', 1)
    foot = rest.split('<footer class="footer">', 1)[1]
    head = re.sub(r'\s*<link rel="alternate" hreflang[^>]*>', "", head)
    head = head.replace(hub.esc(hub.C["en"]["title"]), TITLE).replace(hub.esc(hub.C["en"]["desc"]), DESC)
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    person = next(n for n in json.loads(ld.group(1))["@graph"] if n["@type"] == "Person")
    url, share = BASE + PAGE, f"{BASE}assets/workbook/free-ai-marketing-workbook-share.jpg"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": TITLE, "description": DESC, "inLanguage": "en", "dateModified": "2026-12-24", "isPartOf": {"@id": BASE + "#website"}, "image": share},
        person,
        {"@type": "DigitalDocument", "@id": url + "#workbook", "name": "Build your AI marketing system", "description": DESC, "inLanguage": "en", "isAccessibleForFree": True, "datePublished": "2026-12-24", "image": share, "author": {"@id": BASE + "#alessandro"}},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    head = head.replace(ld.group(1), json.dumps(graph, ensure_ascii=False)).replace(hub.PAGE["en"], "@@NAV@@")
    # canonical and og:url point here; menu links keep pointing to the GitHub page
    cut = head.index("</head>")
    head = head[:cut].replace("@@NAV@@", PAGE) + CSS + head[cut:].replace("@@NAV@@", hub.PAGE["en"]).replace(f'<a href="/{hub.PAGE["en"]}" class="sn-cur">', f'<a href="/{hub.PAGE["en"]}">')
    head = re.sub(r'<div class="sn-lang">.*?</div>', "", head, flags=re.S)
    head = re.sub(re.escape(BASE) + r'assets/github/[a-z0-9-]+\.jpg', share, head)
    (ROOT / PAGE).write_text(head + body() + '<footer class="footer">' + foot)
    sm = ROOT / "sitemap.xml"; x = sm.read_text()
    if url not in x:
        sm.write_text(x.replace("</urlset>", f"  <url><loc>{url}</loc><lastmod>2026-12-24</lastmod></url>\n</urlset>"))
    print("built", PAGE, len(TITLE), len(DESC))


if __name__ == "__main__":
    main()
