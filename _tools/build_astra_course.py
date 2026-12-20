#!/usr/bin/env python3
"""Build the GPT-6.3 Astra course pages (EN / ES / IT) inside the site template.

  python3 _tools/build_astra_course.py

Template (head tracking, fonts, site nav, footer, contact modal, language switcher) comes from the "grow with
video" blog post of the same language; the course body, scoped CSS and scoped JS are generated from
_tools/astra_content.py. Illustrations are 6 WebP tiles in /assets/courses/gpt-6-3-astra/.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_tools"))
from astra_content import SPEC, PANELS, KICK, SEC, X  # noqa: E402

BASE = "https://aicoachalex.com"
BASES = {"en": "blog/grow-with-video-ai-video-production-48-hours.html",
         "es": "blog/crecer-con-video-produccion-video-ia-48-horas.es.html",
         "it": "blog/crescere-con-i-video-produzione-video-ia-48-ore.it.html"}
OLD_SLUG = {"en": "grow-with-video-ai-video-production-48-hours", "es": "crecer-con-video-produccion-video-ia-48-horas",
            "it": "crescere-con-i-video-produzione-video-ia-48-ore"}
IMG = "/assets/courses/gpt-6-3-astra/"
OG = BASE + IMG + "og-gpt-6-3-astra-course.jpg"
BOOK = "https://alessandrocapezza.youcanbook.me/"
DATE = "2026-12-20"
esc = lambda s: html.escape(s, quote=True)

CSS = """<style id="astra-css">
.astra{--a-bg:#f8f6f1;--a-ink:#100e0b;--a-lime:#a5e978;--a-moss:#375528;--a-line:#d6d3cb;--a-mute:#585650;--a-top:58px;
 color:var(--a-ink);font-family:'Instrument Sans',Inter,Arial,sans-serif;font-size:18px;line-height:1.58;width:min(90%,880px);margin:0 auto;padding-bottom:40px}
.astra *{box-sizing:border-box}
.astra a{color:inherit;text-underline-offset:4px}.astra a:hover{text-decoration:underline}
.astra h1,.astra h2,.astra h3{font-family:'Fraunces',Georgia,serif;font-weight:900;line-height:1.04;letter-spacing:-.04em;margin:.4em 0;color:var(--a-ink)}
.astra h1{font-size:clamp(40px,6vw,72px)}.astra h2{font-size:clamp(32px,4vw,46px)}
.astra em{color:var(--a-moss)}.astra p{color:var(--a-mute);max-width:730px;margin:0 0 1em}
.astra p b,.astra p strong{color:var(--a-ink)}
.astra small{font:13px/1.4 'IBM Plex Mono',ui-monospace,monospace;letter-spacing:.04em}
.astra mark{background:var(--a-lime);color:var(--a-ink);padding:4px 9px}
.astra code{font-family:'IBM Plex Mono',ui-monospace,monospace;font-size:.9em;overflow-wrap:anywhere;background:rgba(16,14,11,.07);padding:.05em .3em;border-radius:4px}
.astra .a-nav{position:sticky;top:var(--a-top);z-index:20;background:var(--a-bg);display:flex;flex-wrap:wrap;gap:3px;padding:9px 0;border-bottom:1px solid var(--a-line)}
.astra .a-nav a{font-size:13px;font-weight:700;padding:8px 11px;border-radius:30px;text-decoration:none;color:var(--a-ink);white-space:nowrap}
.astra .a-nav::-webkit-scrollbar{display:none}
.astra .a-nav a:hover,.astra .a-nav a.active{background:var(--a-lime);text-decoration:none}
.astra section{padding:42px 0;border-bottom:1px solid var(--a-line);scroll-margin-top:calc(var(--a-top) + 70px)}
.astra details{scroll-margin-top:calc(var(--a-top) + 70px)}
.astra .a-cta,.astra button{cursor:pointer;padding:11px 16px;border:0;border-radius:30px;font:700 14px/1.2 'Instrument Sans',Arial,sans-serif;color:var(--a-ink);background:#eae7df;text-decoration:none;display:inline-block}
.astra .a-cta{background:var(--a-lime)}.astra .a-cta:hover,.astra button:hover{background:var(--a-lime);text-decoration:none}
.astra details button,.astra aside button{background:var(--a-lime);margin-bottom:6px}
.astra a:focus-visible,.astra button:focus-visible,.astra select:focus-visible{outline:3px solid #db932b}
.astra .a-panel{display:grid;grid-template-columns:57% 43%;align-items:center;overflow:hidden;position:relative;background:#100e0b;color:#faf8f3;border-radius:14px;margin:25px 0}
.astra .a-panel>div{padding:8% 0 8% 8%;position:relative;z-index:1}
.astra .a-panel h2{font-size:clamp(28px,4vw,44px);color:#faf8f3}.astra .a-panel h2 em,.astra .a-panel small{color:var(--a-lime)}
.astra .a-panel p{font-size:16px;color:#e3e1dc;margin:10px 0}.astra .a-panel p b{color:#acf080}
.astra .a-panel small{font-size:11px}.astra .a-panel mark{background:var(--a-lime);color:#100e0b}
.astra .a-panel .a-ill{display:block;width:100%;height:auto;aspect-ratio:1;-webkit-mask-image:radial-gradient(ellipse,#000 58%,transparent 73%);mask-image:radial-gradient(ellipse,#000 58%,transparent 73%)}
.astra .a-panel:after{content:'';position:absolute;top:-60%;right:-18%;width:65%;aspect-ratio:1;border:1px solid #ffffff17;border-radius:100%;pointer-events:none}
.astra aside{background:#eeece5;padding:22px;border-left:4px solid #91d965;margin:22px 0}
.astra pre{white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.6 'IBM Plex Mono',ui-monospace,monospace;margin:.6em 0;color:var(--a-ink)}
.astra details,.astra label{display:block;border-top:1px solid #ccc9c2;padding:16px 0}
.astra summary{cursor:pointer;font-weight:700;font-size:18px}.astra label{font-size:16px;cursor:pointer;color:var(--a-ink)}
.astra details[open] summary{color:#38582c}.astra details p{margin-top:.8em}
.astra input[type=checkbox]{accent-color:#447727;width:18px;height:18px;vertical-align:middle;margin-right:6px}
.astra select{font:inherit;padding:5px;margin-left:8px;max-width:100%}.astra progress{accent-color:#416529;width:122px}.astra output{font-weight:700}
.astra li{margin:10px 0}
.astra .a-foot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:17px 0;font-size:14px}
@media(max-width:620px){.astra{font-size:16px}.astra .a-panel{display:block}.astra .a-panel>div{padding:24px 22px 0}.astra .a-panel .a-ill{width:63%;margin:auto}
 .astra .a-nav{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}.astra .a-nav a{font-size:12px;padding:6px 8px;flex:none}.astra section{padding:30px 0}.astra h1{letter-spacing:-.05em}.astra aside{padding:14px}.astra small{font-size:11px}.astra .a-panel small{font-size:10px}}
@media(max-width:700px){.atm-subband{grid-template-columns:minmax(0,1fr)!important}.atm-subband>*{min-width:0}}
</style>"""

JS = """<script id="astra-js">
(function(){var R=document.querySelector('.astra');if(!R)return;
var q=function(s){return R.querySelector(s)},all=function(s){return Array.prototype.slice.call(R.querySelectorAll(s))};
var sel=q('select'),boxes=all('input[type=checkbox]'),key='alex-night-road-v1',D=R.dataset;
var hdr=document.getElementById('siteNav');
function setTop(){var h=hdr?hdr.offsetHeight:58;R.style.setProperty('--a-top',h+'px')}setTop();addEventListener('resize',setTop);
function update(){var v=sel.value,n=boxes.filter(function(b){return b.checked}).length;
q('#route').textContent=D.route.replace('{x}',D['r'+v]);
q('#jump').href='#s'+v;q('progress').value=n;
q('output').textContent=n===5?D.done:D.n.replace('{n}',n);
try{localStorage.setItem(key,JSON.stringify([v,boxes.map(function(b){return b.checked})]))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(key));sel.value=s[0];boxes.forEach(function(b,i){b.checked=!!s[1][i]})}catch(e){}
sel.onchange=function(){boxes.slice(2).forEach(function(b){b.checked=false});update()};
boxes.forEach(function(b){b.onchange=update});update();
all('button[data-copy]').forEach(function(b){var label=b.textContent;b.onclick=function(){var p=b.previousElementSibling;
 var done=function(t){b.textContent=t;setTimeout(function(){b.textContent=label},2500)};
 var manual=function(){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);done(D.manual)};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(p.textContent).then(function(){done(D.copied)},manual)}else manual()}});
function active(){var off=(hdr?hdr.offsetHeight:58)+(q('.a-nav').offsetHeight)+30;var s=all('section').filter(function(el){return el.getBoundingClientRect().top<=off}).pop()||q('section');
 all('.a-nav a').forEach(function(a){a.classList.toggle('active',a.hash==='#'+s.id)})}
addEventListener('scroll',active,{passive:true});active();
})();
</script>"""


def panel(lang, i):
    kick, h2, rows = PANELS[lang][i]
    rows_html = "".join(f"<p><b>{esc(b)}</b>　{esc(t)}</p>" for b, t in rows)
    alt = ""  # decorative: the panel text already carries the meaning
    return (f'<article class="a-panel"><div><small><mark>AI COACH ALEX</mark>　/　{kick}</small><h2>{h2}</h2>{rows_html}</div>'
            f'<img class="a-ill" src="{IMG}astra-illustration-{i+1:02d}.webp" alt="{esc(X[lang]["img_alts"][i])}" width="512" height="512" loading="{"eager" if i == 0 else "lazy"}" decoding="async"></article>')


def details_prompt(lang, summary, text, copy_label):
    return f'<details><summary>{summary}</summary><pre>{esc(text)}</pre><button type="button" data-copy>{esc(copy_label)}</button></details>'


def body(lang):
    S, T = SPEC[lang], X[lang]
    n = S["nav"]
    sec = SEC[lang]
    kick, by = KICK[lang]
    nav = "".join(f'<a href="#{h}">{esc(t)}</a>' for h, t in zip(["s0", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "book"], n))
    opts = "".join(f'<option value="{v}">{esc(o)}</option>' for v, o in zip((3, 4, 5), T["opts"]))
    chk = lambda t: f'<label><input type="checkbox"> {esc(t)}</label>'
    prompts = "".join(details_prompt(lang, f"{i+1:02d}　{esc(t)}", p, S["copy"]) for i, (t, p) in enumerate(T["prompts"]))
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in T["faq"])
    ro = S["route_opts"]
    return f"""<main class="astra" id="astra" data-route="{esc(S['route'])}" data-r3="{esc(ro[3])}" data-r4="{esc(ro[4])}" data-r5="{esc(ro[5])}" data-done="{esc(S['prog_done'])}" data-n="{esc(S['prog_n'])}" data-copied="{esc(S['copied'])}" data-manual="{esc(S['manual'])}">
<nav class="a-nav" aria-label="{esc(S['nav_label'])}">{nav}</nav>
<section id="s0"><small><mark>{kick}</mark>　GPT-6.3 ASTRA　/　{by}</small>
<h1>{T['h1']}</h1>
<p>{T['intro1']}</p>
<p>{T['intro2']}</p>
<a class="a-cta" href="#s1">{esc(T['start'])}</a>　<a href="#s7">{esc(T['get10'])}</a>
{panel(lang, 0)}
<label>{esc(T['choose'])}　<select>{opts}</select></label><p id="route"></p><progress max="5" value="0"></progress>　<output aria-live="polite"></output></section>
<section id="s1"><small><mark>01</mark>　{sec[0]}</small><h2>{T['s1_h']}</h2>
<p>{T['s1_p1']}</p>
{panel(lang, 1)}
<p>{T['s1_p2']}</p>
{details_prompt(lang, esc(T['s1_d1']), T['s1_pr1'], S['copy'])}{details_prompt(lang, esc(T['s1_d2']), T['s1_pr2'], S['copy'])}{chk(T['s1_chk'])}</section>
<section id="s2"><small><mark>02</mark>　{sec[1]}</small><h2>{T['s2_h']}</h2>
<p>{T['s2_p1']}</p>
<aside><b>{esc(T['brief_title'])}</b><pre>{esc(T['brief'])}</pre><button type="button" data-copy>{esc(S['copy_brief'])}</button></aside>
<p>{T['s2_p2']}</p>
{panel(lang, 2)}
<p>{T['s2_p3']}</p>
{chk(T['s2_chk'])}<a id="jump" class="a-cta" href="#s3">{esc(T['jump'])}</a></section>
<section id="s3"><small><mark>03</mark>　{sec[2]}</small><h2>{T['s3_h']}</h2>
<p>{T['s3_p1']}</p><p>{T['s3_p2']}</p>
{details_prompt(lang, esc(T['s3_d']), T['s3_pr'], S['copy'])}
<p>{T['s3_p3']}</p></section>
<section id="s4"><small><mark>04</mark>　{sec[3]}</small><h2>{T['s4_h']}</h2>
<p>{T['s4_p1']}</p>
{panel(lang, 3)}
<p>{T['s4_p2']}</p>
<aside><pre>{esc(T['cmd'])}</pre><button type="button" data-copy>{esc(S['copy_cmd'])}</button></aside>
<p>{T['s4_p3']}</p></section>
<section id="s5"><small><mark>05</mark>　{sec[4]}</small><h2>{T['s5_h']}</h2>
<p>{T['s5_p1']}</p>
{panel(lang, 4)}
<p>{T['s5_p2']}</p><p>{T['s5_p3']}</p><p>{T['s5_p4']}</p></section>
<section id="s6"><small><mark>06</mark>　{sec[5]}</small><h2>{T['s6_h']}</h2>
<p>{T['s6_p1']}</p>
{panel(lang, 5)}
{chk(T['s6_chk1'])}{chk(T['s6_chk2'])}
<p>{T['s6_p2']}</p>
<p>{T['s6_p3'].replace('{persist}', T['persist'])}</p></section>
<section id="s7"><small><mark>07</mark>　{sec[6]}</small><h2>{T['s7_h']}</h2>
<p>{T['s7_p']}</p>
{prompts}
<h2>{T['evening_h']}</h2>
<p>{T['evening_p']}</p>
{faq}{chk(T['final_chk'])}</section>
<section id="book"><small><mark>{T['book_k'].split('　')[0]}</mark>　{T['book_k'].split('　')[1]}</small><h2>{T['book_h']}</h2>
<p>{T['book_p']}</p>
<a class="a-cta" href="{BOOK}" target="_blank" rel="noopener" data-cta="astra-course-{lang}-book">{esc(T['book_cta'])}</a></section>
<p><small>{T['src']}</small></p>
<div class="a-foot"><a href="{S['catalog']}">{esc(S['back'])}</a><span>AI Coach Alex</span><a href="#s0">{esc(S['top'])}</a></div>
</main>"""


def schema(lang):
    S, T = SPEC[lang], X[lang]
    url = BASE + S["url"]
    course = {"@type": "Course", "@id": url + "#course", "name": f"GPT-6.3 Astra: {re.sub('<[^>]+>', '', T['h1'])}",
              "description": S["desc"], "url": url, "inLanguage": lang, "image": OG, "datePublished": DATE, "dateModified": DATE,
              "isAccessibleForFree": True,
              "provider": {"@type": "Person", "name": "Alessandro Capezza", "url": BASE + "/about.html"},
              "author": {"@type": "Person", "name": "Alessandro Capezza"},
              "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT3H"}}
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "AI Coach Alex", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": S["crumb_courses"], "item": BASE + S["catalog"]},
        {"@type": "ListItem", "position": 3, "name": "GPT-6.3 Astra", "item": url}]}
    faq = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in T["faq"]]}
    return '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": [course, bc, faq]}, indent=1, ensure_ascii=False) + "\n</script>"


def build(lang):
    S = SPEC[lang]
    t = (ROOT / BASES[lang]).read_text()
    url = BASE + S["url"]
    t = t.replace(OLD_SLUG[lang] + ".es.html", "@@").replace(OLD_SLUG[lang] + ".it.html", "@@")  # placeholder safety
    t = t.replace("@@", OLD_SLUG[lang])
    # head
    t = re.sub(r"<title>.*?</title>", lambda _: f"<title>{esc(S['title'])}</title>", t, count=1)
    for prop, val in (("description", S["desc"]), ("og:description", S["desc"]), ("twitter:description", S["desc"]),
                      ("og:title", S["og_title"]), ("twitter:title", S["og_title"]), ("og:image", OG), ("twitter:image", OG)):
        t = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m, v=val: m.group(1) + esc(v), t)
    t = re.sub(r'(<meta property="og:type" content=")[^"]*', r"\g<1>website", t)
    t = re.sub(r'<meta property="article:published_time"[^>]*>\n?', "", t)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, count=1)
    t = re.sub(r'(<meta property="og:url" content=")[^"]*', rf"\g<1>{url}", t)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{SPEC[l]["url"]}">\n' for l in ("en", "es", "it"))
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}{SPEC["en"]["url"]}">\n'
    t = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n)+', lambda _: alts, t, count=1)
    t = re.sub(r'<script type="application/ld\+json">\n.*?\n</script>', lambda _: schema(lang), t, count=1, flags=re.S)
    t = re.sub(r'<meta name="author"[^>]*>\n?<link rel="author"[^>]*>\n?', "", t)
    # language switcher -> the three course pages
    for code in ("en", "es", "it"):
        t = re.sub(r'<a href="[^"]*"((?: class="on")?) onclick="try\{localStorage\.setItem\(\'preferred-lang\',\'' + code + r'\'\)',
                   lambda m, c=code: f'<a href="{SPEC[c]["url"]}"{m.group(1)} onclick="try{{localStorage.setItem(\'preferred-lang\',\'{c}\')', t)
    t = re.sub(r' class="sn-cur"', '', t)
    t = t.replace("</head>", CSS + "\n</head>", 1)
    # body
    a, b = t.index("<article>"), t.index("</article>") + len("</article>")
    t = t[:a] + body(lang) + t[b:]
    t = t.replace("</body>", JS + "\n</body>", 1)
    out = ROOT / S["url"].lstrip("/")
    out.write_text(t)
    return out


if __name__ == "__main__":
    for l in ("en", "es", "it"):
        print("built", build(l))
