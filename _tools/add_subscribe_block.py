#!/usr/bin/env python3
"""Adds the "AI Superpowers" subscribe reminder to every blog page (posts and blog index).

What it adds, inside <footer class="footer"> (so build_blog_post.py / build_blog_translation.py,
which copy the footer from a template post, carry it into every new post automatically):
  1. a subscribe band at the top of the footer
  2. a slide-in reminder that appears once the reader is halfway down the page (or after 30s on
     the blog home). Closing it hides it for 7 days; subscribing hides it for good (localStorage).
  3. the submit handler for every .atm-sub-form on the page (also the rail box on the blog home).

Emails go to the "AI SUPERPOWERS" Google Form (same one as the homepage booking interstitial),
which fills the Google Sheet. GA4 gets a non-PII `newsletter_signup` event with the form location.

Idempotent: re-running replaces the block between the ATM:SUB markers.
    python3 _tools/add_subscribe_block.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- ATM:SUB:START -->", "<!-- ATM:SUB:END -->"

FORM_ID = "1FAIpQLSfH0CszjE1gNCxj6CSMX4WQsIQpt6AoHvbGvXo2LheBm6HNoQ"
EMAIL_ENTRY = "1582122762"

S = {
    "en": dict(kick="Ask the Machine · free weekly email", title="Get <em>AI Superpowers</em> every week",
               text="The AI news that matters for your work and business, plus exactly what to do about it. One email a week, no spam.",
               ph="you@email.com", btn="Subscribe", ok="You're in. First email lands next week.",
               bad="That email doesn't look right.", toast="Enjoying this? Get the week's AI news that matters, in one email.",
               close="Close"),
    "es": dict(kick="Ask the Machine · correo semanal gratis", title="Recibe <em>AI Superpowers</em> cada semana",
               text="Las noticias de IA que importan para tu trabajo y tu negocio, y qué hacer exactamente. Un correo a la semana, sin spam.",
               ph="tu@email.com", btn="Suscribirme", ok="¡Listo! El primer correo llega la semana que viene.",
               bad="Ese correo no parece correcto.", toast="¿Te está gustando? Recibe las noticias de IA de la semana en un solo correo.",
               close="Cerrar"),
    "it": dict(kick="Ask the Machine · email settimanale gratuita", title="Ricevi <em>AI Superpowers</em> ogni settimana",
               text="Le notizie IA che contano per il tuo lavoro e la tua attività, e cosa fare esattamente. Una email a settimana, niente spam.",
               ph="tu@email.com", btn="Iscriviti", ok="Fatto! La prima email arriva la settimana prossima.",
               bad="Questa email non sembra corretta.", toast="Ti sta piacendo? Ricevi le notizie IA della settimana in una sola email.",
               close="Chiudi"),
}

CSS = """
.atm-subband{max-width:1200px;margin:0 auto 3rem;padding:0 0 2.5rem;border-bottom:1px solid rgba(255,255,255,.12);display:grid;gap:1.25rem;align-items:center;text-align:left}
@media(min-width:860px){.atm-subband{grid-template-columns:1.1fr 1fr;gap:3rem}}
.atm-subband .atm-sub-kick{font-size:.62rem;letter-spacing:.16em;text-transform:uppercase;color:#9fe870}
.atm-subband h3{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(1.5rem,3vw,2.1rem);line-height:1.08;letter-spacing:-.03em;margin:.4rem 0 .5rem;color:#f8f6f1}
.atm-subband h3 em{font-style:italic;color:#9fe870}
.atm-subband p{color:rgba(248,246,241,.7);line-height:1.55;font-size:.95rem}
.atm-sub-row{display:flex;gap:.4rem}
.atm-sub-row input{flex:1;min-width:0;border:1.5px solid #0d0c0a;background:#f8f6f1;color:#0d0c0a;padding:.7rem .75rem;font:inherit;font-size:.92rem;border-radius:3px}
.atm-sub-row button{border:0;background:#0d0c0a;color:#f8f6f1;padding:.7rem 1rem;font:inherit;font-size:.82rem;font-weight:500;letter-spacing:.04em;cursor:pointer;border-radius:3px;white-space:nowrap}
.atm-subband .atm-sub-row input{border-color:#f8f6f1}
.atm-subband .atm-sub-row button{background:#9fe870;color:#0d0c0a}
.atm-sub-msg{font-size:.82rem;margin-top:.5rem;min-height:1em}
.atm-subband .atm-sub-msg{color:#9fe870}
.atm-sub-done .atm-sub-row{display:none}
.atm-toast{position:fixed;z-index:150;right:1rem;bottom:1rem;left:1rem;max-width:380px;margin-left:auto;background:#9fe870;color:#0d0c0a;padding:1.1rem 1.1rem 1rem;border-radius:6px;box-shadow:0 18px 50px -12px rgba(13,12,10,.5);transform:translateY(130%);transition:transform .45s cubic-bezier(.2,.8,.2,1);text-align:left}
.atm-toast.show{transform:none}
.atm-toast-x{position:absolute;top:.35rem;right:.45rem;background:none;border:0;font-size:1.4rem;line-height:1;cursor:pointer;color:#0d0c0a;padding:.25rem .45rem}
.atm-toast b{display:block;font-family:'Fraunces',serif;font-weight:900;font-size:1.15rem;letter-spacing:-.02em;margin-bottom:.3rem;padding-right:1.5rem}
.atm-toast p{font-size:.86rem;line-height:1.45;margin-bottom:.7rem}
@media(prefers-reduced-motion:reduce){.atm-toast{transition:none}}
"""

JS = """
(function(){
var FORM='https://docs.google.com/forms/d/e/%(form)s/formResponse',ENTRY='entry.%(entry)s';
var SUBK='atm_subscribed',DISK='atm_sub_dismissed_at';
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
function done(f){f.classList.add('atm-sub-done');var m=f.querySelector('.atm-sub-msg');if(m)m.textContent=m.getAttribute('data-ok');}
document.addEventListener('submit',function(e){
  var f=e.target;if(!f.classList||!f.classList.contains('atm-sub-form'))return;e.preventDefault();
  var i=f.querySelector('input[type=email]'),m=f.querySelector('.atm-sub-msg'),v=(i.value||'').trim();
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)){if(m)m.textContent=m.getAttribute('data-bad');i.focus();return;}
  fetch(FORM,{method:'POST',mode:'no-cors',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:ENTRY+'='+encodeURIComponent(v)}).catch(function(){});
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'newsletter_signup',signup_location:f.getAttribute('data-loc')||'blog',page_language:document.documentElement.lang||''});
  ls(SUBK,'1');document.querySelectorAll('.atm-sub-form').forEach(done);
  var t=document.getElementById('atmToast');if(t)setTimeout(function(){t.classList.remove('show')},2200);
});
if(ls(SUBK)){document.querySelectorAll('.atm-sub-form').forEach(function(f){f.classList.add('atm-sub-done')});return;}
var t=document.getElementById('atmToast');if(!t)return;
var dis=parseInt(ls(DISK)||'0',10);if(dis&&Date.now()-dis<7*864e5)return;
var shown=false,home=!!document.querySelector('.atm-mast');
function show(){if(shown)return;shown=true;t.hidden=false;requestAnimationFrame(function(){t.classList.add('show')});
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'newsletter_prompt_shown'});}
function onScroll(){var h=document.documentElement,p=(h.scrollTop+innerHeight)/h.scrollHeight;if(p>(home?0.4:0.5)){show();removeEventListener('scroll',onScroll);}}
addEventListener('scroll',onScroll,{passive:true});
if(home)setTimeout(show,30000);
t.querySelector('.atm-toast-x').addEventListener('click',function(){t.classList.remove('show');ls(DISK,String(Date.now()));});
})();
""" % {"form": FORM_ID, "entry": EMAIL_ENTRY}


def block(lang):
    s = S[lang]
    form = lambda loc, cls: (
        f'<form class="atm-sub-form {cls}" data-loc="{loc}" novalidate>'
        f'<div class="atm-sub-row"><input type="email" name="email" required placeholder="{s["ph"]}" aria-label="Email">'
        f'<button type="submit">{s["btn"]}</button></div>'
        f'<p class="atm-sub-msg" data-ok="{s["ok"]}" data-bad="{s["bad"]}" aria-live="polite"></p></form>')
    return f"""{START}
<style id="atm-sub-css">{CSS}</style>
<div class="atm-subband">
  <div><span class="atm-sub-kick">{s['kick']}</span><h3>{s['title']}</h3><p>{s['text']}</p></div>
  {form('footer_band', '')}
</div>
<div class="atm-toast" id="atmToast" hidden role="dialog" aria-label="AI Superpowers">
  <button class="atm-toast-x" type="button" aria-label="{s['close']}">&times;</button>
  <b>{s['title'].replace('<em>', '').replace('</em>', '')}</b><p>{s['toast']}</p>
  {form('slide_in', '')}
</div>
<script id="atm-sub-js">{JS}</script>
{END}"""


def lang_of(p):
    n = p.name
    return "es" if n.endswith(".es.html") else "it" if n.endswith(".it.html") else "en"


def apply(p):
    s = p.read_text()
    if '<footer class="footer">' not in s:
        return False
    b = block(lang_of(p))
    if START in s:
        new = s[:s.index(START)] + b + s[s.index(END) + len(END):]
    else:
        new = s.replace('<footer class="footer">', '<footer class="footer">\n' + b, 1)
    if new != s:
        p.write_text(new)
        return True
    return False


if __name__ == "__main__":
    n = sum(apply(p) for p in sorted((ROOT / "blog").glob("*.html")))
    print(f"subscribe block added/updated on {n} blog pages")
