#!/usr/bin/env python3
"""Download pages for the workbook in EN, ES and IT. Shell and styles come from the GitHub hub.

  python3 _tools/build_workbook_page.py
Emails go to the same Google Form as the AI Superpowers newsletter (see add_subscribe_block.py); the PDF link appears
straight after. Images: assets/workbook/ (cover, three page previews, share image), made from the PDF here.
"""
import json, pathlib, re, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image
import build_github_hub as hub
from add_subscribe_block import FORM_ID, EMAIL_ENTRY
from build_workbook import PDF as PDF_NAMES

ROOT, BASE, BOOK = hub.ROOT, hub.BASE, hub.BOOK
PAGE = {"en": "ai-marketing-system-workbook.html", "es": "plan-marketing-ia-pymes-gratis.es.html", "it": "piano-marketing-ai-pmi-gratis.it.html"}
PDF = {l: f"assets/downloads/{f}" for l, f in PDF_NAMES.items()}
IMG = ROOT / "assets/workbook"
C = {'en': {'title': 'Free AI Marketing Workbook for Small Business (PDF)',
        'desc': 'A free 30-day PDF workbook to build an AI marketing system for your small business: six steps, three prompts to copy and fillable worksheets. No '
                'coding.',
        'img': 'free-ai-marketing-workbook',
        'shots': [(1, 'cover', 'Cover of the free AI marketing workbook: AI Coach Alex points a spotlight at a small flower shop'),
                  (5, 'lost-customers-worksheet', 'Workbook page to work out what lost enquiries cost a small business in a year'),
                  (7, 'business-brief-prompt', 'Workbook page with a prompt that makes AI interview you and write a brief about your business'),
                  (13, '30-day-plan', 'Workbook page with a 30-day AI marketing plan and a checklist')],
        'eyebrow': 'Free PDF workbook · 15 pages · 2027 edition',
        'h1': 'Build your AI marketing <em>system.</em>',
        'name': 'Build your AI marketing system',
        'answer': 'A 30-day workbook for small business owners and the marketers who work with them. Find where you lose customers, teach AI your business, and build '
                  'something people can try. Six steps, three prompts to copy and worksheets you can fill in. No coding needed.',
        'label': 'Where should I send the weekly email?',
        'ph': 'you@email.com',
        'btn': 'Subscribe and get the PDF',
        'bad': "That email doesn't look right.",
        'note': "You're subscribing to AI Superpowers, my free weekly email about AI for work and business. The first issue hasn't gone out yet. The PDF link appears "
                'straight away. Unsubscribe any time. <a href="/privacy.html">Privacy</a>',
        'ready': "<strong>It's ready.</strong> Start with page 4. It shows you where to look first.",
        'get': 'Download the workbook',
        'inside': "What's <em>inside</em>",
        'look': 'A look at the <em>pages</em>',
        'where': 'Where it comes <em>from</em>',
        'src': ['The steps come from my one-to-one coaching with business owners. The client stories in it are real and anonymous, and invented figures are labelled as '
                'invented.',
                'The idea of a workbook was prompted by Greg Isenberg\'s "How to Become a Marketing Engineer". His is a textbook about the job. Mine is for owners who '
                'want the result. To see each part working in an example shop, walk through the <a href="/ai-business-roadmap/">Business Roadmap</a>.'],
        'q': 'Questions',
        'final': 'Rather do it <em>together?</em>',
        'final_p': 'Bring worksheet 1 to a 50-minute diagnostic. We choose what to fix first. The 49€ is credited if you continue within 7 days.',
        'book': 'Book a 49€ diagnostic',
        'share': ('Free 30-day workbook', 'Build your<br><em>AI marketing<br>system</em>'),
        'steps': [('Find the leak', 'Test your business like a stranger and put a number on the customers you lose.'),
                  ('Teach AI your business', 'A prompt that interviews you and writes a one-page brief.'),
                  ('Build one useful thing', 'A calculator, quiz or planner your customers can try, with sample prices.'),
                  ('Get found', 'One question answered in four places, and a check of what AI assistants say about you.'),
                  ('Set the limits', 'What AI may do alone, what it drafts, and what stays with people.'),
                  ('Read one page a week', 'Five numbers every Monday, and one decision.')],
        'faq': [('Is the workbook really free?',
                 "Yes. You subscribe to AI Superpowers, my free weekly email (the first issue hasn't gone out yet), and the PDF link appears straight away. You can "
                 'unsubscribe at any time.'),
                ('Do I need to know how to code?',
                 'No. The prompts ask an AI assistant to do the technical part. If you build something that handles payments, bookings or personal data, have a '
                 'technical person check it first.'),
                ('Which AI tool do I need?', "ChatGPT, Claude or Gemini all work. The prompts aren't tied to one of them."),
                ('Can I fill it in on my phone?', 'The boxes can be filled in with a PDF reader that supports forms, on a computer or a phone. You can also print it.'),
                ('Is it for marketers too?',
                 "Yes. If you work for small businesses, you can go through the worksheets with a client. Please don't resell the PDF or remove my name.")]},
 'es': {'title': 'Plan de marketing con IA para pymes: cuaderno gratis (PDF)',
        'desc': 'Cuaderno gratuito de 30 días para crear el sistema de marketing con IA de tu pyme: seis pasos, tres prompts para copiar y fichas para rellenar. Sin '
                'programar.',
        'img': 'plan-marketing-ia-pymes',
        'shots': [(1, 'cuaderno-portada', 'Portada del cuaderno gratuito de marketing con IA: AI Coach Alex ilumina una pequeña floristería con un foco'),
                  (5, 'ficha-clientes-perdidos', 'Página del cuaderno para calcular cuánto le cuestan a una pyme las consultas perdidas en un año'),
                  (7, 'prompt-resumen-negocio', 'Página del cuaderno con un prompt para que la IA te entreviste y escriba un resumen de tu negocio'),
                  (13, 'plan-30-dias', 'Página del cuaderno con un plan de marketing con IA de 30 días y una lista de tareas')],
        'eyebrow': 'Cuaderno gratis en PDF · 15 páginas · Edición 2027',
        'h1': 'Crea tu sistema de marketing con <em>IA.</em>',
        'name': 'Crea tu sistema de marketing con IA',
        'answer': 'Un cuaderno de 30 días para dueños de pequeños negocios y los profesionales de marketing que trabajan con ellos. Descubre dónde pierdes clientes, '
                  'enséñale tu negocio a la IA y crea algo que la gente pueda probar. Seis pasos, tres prompts para copiar y fichas para rellenar. Sin programar.',
        'label': '¿Dónde te envío el correo semanal?',
        'ph': 'tu@email.com',
        'btn': 'Suscribirme y ver el PDF',
        'bad': 'Ese correo no parece correcto.',
        'note': 'Te suscribes a AI Superpowers, mi correo semanal gratuito sobre IA para el trabajo y los negocios. Será en inglés y aún no ha salido el primero. El '
                'enlace al PDF aparece al momento. Puedes darte de baja cuando quieras. <a href="/politica-de-privacidad.es.html">Privacidad</a>',
        'ready': '<strong>Ya lo tienes.</strong> Empieza por la página 4. Te enseña dónde mirar primero.',
        'get': 'Descargar el cuaderno',
        'inside': 'Qué hay <em>dentro</em>',
        'look': 'Un vistazo a <em>las páginas</em>',
        'where': 'De dónde <em>sale</em>',
        'src': ['Los pasos vienen de mis clases individuales con dueños de negocios. Las historias de clientes son reales y anónimas, y las cifras inventadas están '
                'marcadas como inventadas.',
                'La idea surgió de «How to Become a Marketing Engineer», de Greg Isenberg. El suyo es un manual sobre ese trabajo. El mío es para dueños que quieren el '
                'resultado. Para ver cada parte en una tienda de ejemplo, recorre la <a href="/es/hoja-de-ruta-ia-para-negocios/">hoja de ruta para negocios</a>.'],
        'q': 'Preguntas',
        'final': '¿Mejor <em>juntos?</em>',
        'final_p': 'Trae la ficha 1 a un diagnóstico de 50 minutos. Elegimos qué arreglar primero. Los 49 € se descuentan si continúas en un plazo de 7 días.',
        'book': 'Reservar un diagnóstico de 49 €',
        'share': ('Cuaderno gratis de 30 días', 'Crea tu<br><em>sistema de<br>marketing con IA</em>'),
        'steps': [('Encuentra la fuga', 'Prueba tu negocio como si no lo conocieras y calcula cuánto te cuestan los clientes que pierdes.'),
                  ('Enséñale tu negocio a la IA', 'Un prompt que te entrevista y escribe un resumen de una página.'),
                  ('Crea algo útil', 'Una calculadora, un test o un simulador que tus clientes puedan probar, con precios de ejemplo.'),
                  ('Haz que te encuentren', 'Una pregunta respondida en cuatro sitios, y una revisión de lo que la IA dice de ti.'),
                  ('Pon los límites', 'Qué puede hacer la IA sola, qué prepara y qué se queda en manos de personas.'),
                  ('Lee una página por semana', 'Cinco números cada lunes y una decisión.')],
        'faq': [('¿El cuaderno es gratis de verdad?',
                 'Sí. Te suscribes a AI Superpowers, mi correo semanal gratuito en inglés (aún no ha salido el primero), y el enlace al PDF aparece al momento. Puedes '
                 'darte de baja cuando quieras.'),
                ('¿Tengo que saber programar?',
                 'No. Los prompts le piden a un asistente de IA que haga la parte técnica. Si creas algo que gestione pagos, reservas o datos personales, que lo revise '
                 'antes un técnico.'),
                ('¿Qué herramienta de IA necesito?', 'Sirven ChatGPT, Claude o Gemini. Los prompts no dependen de ninguna.'),
                ('¿Puedo rellenarlo en el móvil?',
                 'Los recuadros se rellenan con un lector de PDF que admita formularios, en el ordenador o en el móvil. También puedes imprimirlo.'),
                ('¿Sirve también para profesionales de marketing?',
                 'Sí. Si trabajas para pequeños negocios, puedes hacer las fichas con un cliente. Por favor, no revendas el PDF ni quites mi nombre.')]},
 'it': {'title': "Piano marketing con l'AI per PMI: workbook gratuito (PDF)",
        'desc': "Workbook gratuito di 30 giorni per creare il sistema di marketing con l'AI della tua piccola impresa: sei passi, tre prompt da copiare e schede da "
                'compilare.',
        'img': 'piano-marketing-ai-pmi',
        'shots': [(1, 'workbook-copertina', "Copertina del workbook gratuito di marketing con l'AI: AI Coach Alex illumina un piccolo negozio di fiori con un faro"),
                  (5, 'scheda-clienti-persi', 'Pagina del workbook per calcolare quanto costano in un anno le richieste perse a una piccola impresa'),
                  (7, 'prompt-scheda-attivita', "Pagina del workbook con un prompt per farti intervistare dall'AI e scrivere una scheda sulla tua attività"),
                  (13, 'piano-30-giorni', "Pagina del workbook con un piano di marketing con l'AI di 30 giorni e una lista di attività")],
        'eyebrow': 'Workbook gratuito in PDF · 15 pagine · Edizione 2027',
        'h1': "Crea il tuo sistema di marketing con <em>l'AI.</em>",
        'name': "Crea il tuo sistema di marketing con l'AI",
        'answer': 'Un workbook di 30 giorni per titolari di piccole imprese e per chi si occupa del loro marketing. Scopri dove perdi clienti, spiega la tua attività '
                  "all'AI e crea qualcosa che le persone possano provare. Sei passi, tre prompt da copiare e schede da compilare. Senza programmare.",
        'label': "Dove ti mando l'email settimanale?",
        'ph': 'tu@email.com',
        'btn': 'Iscriviti e apri il PDF',
        'bad': 'Questa email non sembra corretta.',
        'note': "Ti iscrivi ad AI Superpowers, la mia email settimanale gratuita sull'AI per il lavoro e le imprese. Sarà in inglese e il primo numero non è ancora "
                'uscito. Il link al PDF appare subito. Puoi annullare l\'iscrizione quando vuoi. <a href="/informativa-privacy.it.html">Privacy</a>',
        'ready': '<strong>È pronto.</strong> Inizia da pagina 4. Ti mostra dove guardare per prima cosa.',
        'get': 'Scarica il workbook',
        'inside': "Cosa c'è <em>dentro</em>",
        'look': 'Uno sguardo <em>alle pagine</em>',
        'where': 'Da dove <em>nasce</em>',
        'src': ["I passi vengono dalle mie lezioni individuali con titolari d'azienda. Le storie dei clienti sono vere e anonime, e le cifre inventate sono indicate "
                'come tali.',
                "L'idea nasce da «How to Become a Marketing Engineer» di Greg Isenberg. Il suo è un manuale su quel mestiere. Il mio è per titolari che vogliono il "
                'risultato. Per vedere ogni parte in un negozio di esempio, percorri la <a href="/it/roadmap-ai-per-il-business/">roadmap per il business</a>.'],
        'q': 'Domande',
        'final': 'Meglio farlo <em>insieme?</em>',
        'final_p': 'Porta la scheda 1 a un\'analisi iniziale di 50 minuti. Scegliamo cosa sistemare per primo. I 49 € vengono scalati se continui entro 7 giorni.',
        'book': 'Prenota un\'analisi iniziale da 49 €',
        'share': ('Workbook gratuito di 30 giorni', "Crea il tuo<br><em>sistema di<br>marketing con l'AI</em>"),
        'steps': [('Trova la falla', 'Prova la tua attività come se non la conoscessi e calcola quanto ti costano i clienti persi.'),
                  ("Spiega la tua attività all'AI", 'Un prompt che ti intervista e scrive una scheda di una pagina.'),
                  ('Crea una cosa utile', 'Un calcolatore, un quiz o un simulatore che i clienti possono provare, con prezzi di esempio.'),
                  ('Fatti trovare', "Una domanda con risposta in quattro posti, e un controllo di cosa dice l'AI di te."),
                  ('Metti i limiti', "Cosa può fare l'AI da sola, cosa prepara e cosa resta alle persone."),
                  ('Leggi una pagina a settimana', 'Cinque numeri ogni lunedì e una decisione.')],
        'faq': [('Il workbook è davvero gratuito?',
                 'Sì. Ti iscrivi ad AI Superpowers, la mia email settimanale gratuita in inglese (il primo numero non è ancora uscito), e il link al PDF appare subito. '
                 "Puoi annullare l'iscrizione quando vuoi."),
                ('Devo saper programmare?',
                 'No. I prompt chiedono a un assistente AI di fare la parte tecnica. Se crei qualcosa che gestisce pagamenti, prenotazioni o dati personali, fallo prima '
                 'controllare da un tecnico.'),
                ('Quale strumento AI mi serve?', 'Vanno bene ChatGPT, Claude o Gemini. I prompt non dipendono da uno in particolare.'),
                ('Posso compilarlo dal telefono?', 'I riquadri si compilano con un lettore PDF che supporta i moduli, da computer o da telefono. Puoi anche stamparlo.'),
                ('Va bene anche per chi lavora nel marketing?',
                 'Sì. Se lavori per piccole imprese, puoi compilare le schede con un cliente. Per favore, non rivendere il PDF e non togliere il mio nome.')]}}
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
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)){m.textContent=@BAD@;i.focus();return}
  fetch(FORM,{method:'POST',mode:'no-cors',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:ENTRY+'='+encodeURIComponent(v)}).catch(function(){});
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'newsletter_signup',signup_location:'workbook',page_language:'@L@'});
  try{localStorage.setItem('atm_subscribed','1')}catch(e){}
  open_();document.getElementById('wbGet').focus();
});
document.getElementById('wbGet').addEventListener('click',function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'workbook_download',page_language:'@L@'})});
})();
</script>""" % (FORM_ID, EMAIL_ENTRY)


def images(lang):
    c = C[lang]; pre = c["img"]
    IMG.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for n, name, _ in c["shots"]:
            subprocess.run(["pdftoppm", "-r", "80", "-f", str(n), "-l", str(n), "-singlefile", "-png", str(ROOT / PDF[lang]), f"{t}/x"], check=True)
            Image.open(f"{t}/x.png").convert("RGB").save(IMG / f"{pre}-{name}.webp", quality=86)
        subprocess.run(["pdftoppm", "-r", "80", "-f", "1", "-l", "1", "-singlefile", "-png", str(ROOT / PDF[lang]), f"{t}/x"], check=True)
        from playwright.sync_api import sync_playwright
        import base64
        from render_video_series_images import fonts_css
        b64 = base64.b64encode(open(f"{t}/x.png", "rb").read()).decode()
        h = (f"<style>{fonts_css('/tmp/fontpkg/node_modules')}*{{margin:0;box-sizing:border-box}}</style><div style=\"width:1200px;height:630px;background-color:#0d0c0a;"
             "background-image:radial-gradient(rgba(159,232,112,.17) 2px,transparent 2.6px);background-size:40px 40px;color:#f8f6f1;display:flex;align-items:center;gap:56px;padding:0 64px;font-family:'Instrument Sans'\">"
             f"<div style='flex:1'><div style='font-size:30px;color:#9fe870'>{c['share'][0]}</div><div style=\"font-family:Fraunces;font-weight:900;font-size:{78 if lang == 'en' else 68}px;line-height:1.03;margin:18px 0 26px\">{c['share'][1].replace('<em>', '<em style=color:#9fe870;font-weight:700>')}</div>"
             f"<div style='font-size:28px;color:#c9c5bc'>AI Coach Alex · aicoachalex.com</div></div><img src='data:image/png;base64,{b64}' style='height:550px;border-radius:12px;box-shadow:12px 12px 0 #9fe870'></div>")
        with sync_playwright() as p:
            b = p.chromium.launch(); g = b.new_page(viewport={"width": 1200, "height": 630}); g.set_content(h); g.wait_for_timeout(400)
            g.screenshot(path=str(IMG / f"{pre}-share.jpg"), type="jpeg", quality=88); b.close()


def body(lang):
    c = C[lang]
    img = lambda n: f"/assets/workbook/{c['img']}-{n}.webp"
    (_, cover, cover_alt), rest = c["shots"][0], c["shots"][1:]
    steps = "".join(f'<div class="phase"><div class="p-num">{i}</div><div><div class="p-title">{a}</div><div class="p-body">{b}</div></div></div>\n' for i, (a, b) in enumerate(c["steps"], 1))
    faq = "".join(f"    <details>\n      <summary>{q}</summary>\n      <p>{a}</p>\n    </details>\n" for q, a in c["faq"])
    prev = "".join(f'<img src="{img(n)}" width="900" height="1200" alt="{a}" loading="lazy">' for _, n, a in rest)
    src = "".join(f'    <p class="after">{p}</p>\n' for p in c["src"])
    js = JS.replace("@BAD@", json.dumps(c["bad"], ensure_ascii=False)).replace("@L@", lang)
    return f"""<header class="hero wrap">
  <div class="wb-hero"><div>
  <div class="eyebrow">{c['eyebrow']}</div>
  <h1>{c['h1']}</h1>
  <p class="answer">{c['answer']}</p>
  <div id="wb"><form class="wb-form" id="wbForm" novalidate><label for="wbEmail">{c['label']}</label>
  <div class="wb-row"><input id="wbEmail" type="email" autocomplete="email" placeholder="{c['ph']}" required><button type="submit">{c['btn']}</button></div><p class="wb-msg" role="alert"></p>
  <p class="wb-note">{c['note']}</p></form>
  <div class="wb-done"><p>{c['ready']}</p><a class="wb-get" id="wbGet" href="/{PDF[lang]}" target="_blank" rel="noopener">{c['get']}</a></div></div>
  </div><img class="wb-cover" src="{img(cover)}" width="900" height="1200" alt="{cover_alt}" fetchpriority="high"></div>
</header>

<section><div class="wrap"><h2>{c['inside']}</h2>
{steps}</div></section>

<section><div class="wrap"><h2>{c['look']}</h2><div class="wb-pages">{prev}</div></div></section>

<section class="honest"><div class="wrap"><h2>{c['where']}</h2>
{src}</div></section>

<section><div class="wrap"><h2>{c['q']}</h2>
{faq}</div></section>

<section class="final"><div class="wrap"><h2>{c['final']}</h2><p>{c['final_p']}</p>
    <a class="btn btn-lime" href="{BOOK}" target="_blank" rel="noopener" data-cta="workbook-{lang}-final-book">{c['book']}</a></div></section>

{js}
"""


def build(lang):
    c = C[lang]
    images(lang)
    head, rest = (ROOT / hub.PAGE[lang]).read_text().split('<header class="hero wrap">', 1)
    foot = rest.split('<footer class="footer">', 1)[1]
    head = head.replace(hub.esc(hub.C[lang]["title"]), c["title"]).replace(hub.esc(hub.C[lang]["desc"]), hub.esc(c["desc"]))
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    person = next(n for n in json.loads(ld.group(1))["@graph"] if n["@type"] == "Person")
    url, share = BASE + PAGE[lang], f"{BASE}assets/workbook/{c['img']}-share.jpg"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": lang, "dateModified": "2026-12-24", "isPartOf": {"@id": BASE + "#website"}, "image": share},
        person,
        {"@type": "DigitalDocument", "@id": url + "#workbook", "name": c["name"], "description": c["desc"], "inLanguage": lang, "isAccessibleForFree": True, "datePublished": "2026-12-24", "image": share, "author": {"@id": BASE + "#alessandro"}},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}]}
    head = head.replace(ld.group(1), json.dumps(graph, ensure_ascii=False))

    def mine(html):  # canonical, hreflang and the language switch point to the workbook pages
        for l in PAGE: html = html.replace(hub.PAGE[l], PAGE[l])
        return html
    cut = head.index("</head>")
    nav = re.sub(r'<div class="sn-lang">.*?</div>', lambda m: mine(m.group(0)), head[cut:], flags=re.S).replace(' class="sn-cur"', "")
    head = mine(head[:cut]) + CSS + nav
    head = re.sub(re.escape(BASE) + r"assets/github/[a-z0-9-]+\.jpg", share, head)
    (ROOT / PAGE[lang]).write_text(head + body(lang) + '<footer class="footer">' + foot)
    sm = ROOT / "sitemap.xml"; x = sm.read_text()
    if url not in x:
        sm.write_text(x.replace("</urlset>", f"  <url><loc>{url}</loc><lastmod>2026-12-24</lastmod></url>\n</urlset>"))
    print("built", PAGE[lang], len(c["title"]), len(c["desc"]))


if __name__ == "__main__":
    for l in PAGE: build(l)
