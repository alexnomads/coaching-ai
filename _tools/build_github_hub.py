#!/usr/bin/env python3
"""Build the "GitHub for Business" hub in EN, ES and IT.

Usage: python3 _tools/build_github_hub.py   (artwork: python3 _tools/github_visuals.py)

Same shell as the AI receptionist hub (build_voice_hub.py). Re-running keeps the published guides: the RESOURCES
list is refreshed by publish_video_series.py --series github-series.
"""
import json, re
from build_voice_hub import ROOT, BASE, BOOK, TEMPLATE, CSS, esc, strip

PAGE = {"en": "github-for-business.html", "es": "github-para-empresas.es.html", "it": "github-per-aziende.it.html"}
EXTRA = """<style id="github-hub-css">
  .hub-fig{max-width:1000px;}
  .gh-terms{display:grid;grid-template-columns:repeat(2,1fr);gap:0 40px;margin:26px 0 0;}
  .gh-terms div{display:flex;gap:16px;padding:14px 0;border-top:1px solid var(--rule);align-items:baseline;}
  .gh-terms dt{flex:0 0 128px;font-weight:600;color:var(--green);}
  .gh-terms dd{margin:0;}
  .report-card .gh-go{display:inline-block;margin-top:14px;font-weight:600;color:var(--green);}
  @media(max-width:760px){.gh-terms{grid-template-columns:1fr;}.gh-terms dt{flex-basis:112px;}}
</style>"""

C = {
"en": dict(
 title="GitHub for Business: A Guide for Non-Developers | AI Coach Alex",
 desc="Use GitHub for your business without coding. Guides for marketers, small businesses, agencies and video creators, plus 1:1 lessons with AI Coach Alex.",
 eyebrow="GitHub for business · guides and 1:1 lessons",
 h1="Use GitHub for your <em>business.</em>",
 answer='GitHub is a free library where people share software, templates, automations and instructions for AI. You no longer need to be a developer to use it: an AI assistant can read a project, explain it in plain words and adapt it to your business. <strong>Alessandro Capezza (AI Coach Alex)</strong> teaches owners, marketers and agencies to do this safely, on their own projects, in 1:1 lessons of 50 minutes for <strong><span data-eur="49">49€</span></strong>.',
 book="Book a 49€ lesson", see="Read the guides",
 fig_alt="Use GitHub for your business: pixel-art AI Coach Alex on a branch line connecting a calculator, a dashboard, an AI agent and a video, with contribution squares as a skyline",
 terms_h="GitHub in seven <em>words.</em>", terms_p="That's the vocabulary. Everything else you can ask your AI assistant.",
 terms=[("Repository", "A project folder, or \"repo\""), ("README", "The instructions on its front page"), ("Star", "A bookmark and popularity signal"), ("Fork", "Your own copy on GitHub"), ("Clone", "A copy on your computer"), ("Commit", "A saved change"), ("Pull request", "A change waiting for approval")],
 who_h="Where do you want to <em>start?</em>",
 who=[("Marketers", "Lead magnets, dashboards, landing pages and ready-made marketing skills for your AI.", "marketers", "Read GitHub for marketers"),
      ("Small businesses", "Quote calculators, booking forms and weekly reports that fit how you already work. Start with one task you repeat every week.", "small", "Read GitHub for small business"),
      ("Agencies and freelancers", "Arrive at the sales meeting with a working prototype, and know which licences let you use a tool for clients.", "marketers", "See 10 client ideas"),
      ("Video creators", "Films written as code, rendered on your own computer, and edited without paying again for every attempt.", "video", "See 8 repos for video")],
 use_h="GitHub tools explained on this <em>site.</em>",
 use=[("Newsjack", "Finds news your business can comment on, and the journalists who cover it.", "/use-cases/ai-pr-newsjacking.html", "AI for PR"),
      ("OpenSEO", "Keyword, ranking and AI-visibility data inside Claude, paid per use.", "/use-cases/ai-seo-geo-toolkit.html", "SEO and AI search"),
      ("Agent Skills", "Written instructions that work across different AI tools. Many are shared on GitHub.", "skills", "What Agent Skills are")],
 how_h="How a lesson <em>works.</em>",
 how=[("Bring one real problem", "A quote that takes too long, a report nobody wants to write, a form that gets poor enquiries."),
      ("We choose the repository", "We check what it does, its licence, how recently it was updated and what it costs to run."),
      ("We build with sample data", "You direct the AI, I show you how. No client information goes in at this stage."),
      ("You keep going", "The project stays in your own account, with written next steps. Larger builds can become a fixed-price sprint.")],
 safe_h="Four checks before you use <em>anything.</em>",
 safe=["<strong>The licence.</strong> Free to download doesn't always mean free to use for clients.",
       "<strong>The last update.</strong> A project can be popular and abandoned at the same time.",
       "<strong>The access it asks for.</strong> Passwords and API keys never go in a repository, even a private one.",
       "<strong>The running costs.</strong> A free project may still need paid AI, hosting and maintenance."],
 guides_h="Guides: GitHub for <em>everything.</em>", guides_sub="Start with the one closest to your work.",
 faq_h="Questions people ask <em>first.</em>",
 faq=[("What is GitHub used for in a business?", "Developers use it to store and share code. A business can also use it to find ready-made tools and templates, keep a history of changes to its website or documents, store instructions for its AI assistants, and publish free tools that attract customers."),
      ("Can I use GitHub without knowing how to code?", "Yes. You can search projects, read their instructions and ask an AI assistant such as Claude Code or Codex to explain and adapt them. Have a technical person review anything that handles customer data, payments or logins."),
      ("Is GitHub free for small businesses?", "GitHub has a free plan with unlimited public and private repositories. Paid plans add features for teams. The tools you find there can have their own costs, such as AI usage or hosting."),
      ("Is it safe to use projects from GitHub?", "Check each one. Read the licence, look at recent updates and open problems, and review what access it asks for. Test it with sample data, away from client files. Stars show popularity, not safety."),
      ("Can an agency use GitHub projects for clients?", "Often, but it depends on the licence. MIT and Apache 2.0 allow commercial use. Other licences limit reselling or running the tool as a service for several clients, so read them first."),
      ("What do I get in a 49€ lesson?", "Fifty minutes, one to one and online, in English, Spanish or Italian. We take one problem from your business, choose a repository, check its licence and costs, and start a first version with AI.")],
 final_h="Bring one problem. Start <em>building.</em>", final_p="50 minutes, 1:1, online. In English, Spanish or Italian. 49€.", final_2="Read the guides",
 service="GitHub for Business lessons"),
"es": dict(
 title="GitHub para empresas: guía sin programar | AI Coach Alex",
 desc="Usa GitHub en tu empresa sin programar. Guías para marketing, pymes, agencias y creadores de vídeo, y clases individuales con AI Coach Alex.",
 eyebrow="GitHub para empresas · guías y clases individuales",
 h1="Usa GitHub para tu <em>empresa.</em>",
 answer='GitHub es una biblioteca gratuita donde la gente comparte software, plantillas, automatizaciones e instrucciones para la IA. Ya no hace falta ser programador para aprovecharla: un asistente de IA puede leer un proyecto, explicártelo con palabras sencillas y adaptarlo a tu negocio. <strong>Alessandro Capezza (AI Coach Alex)</strong> enseña a dueños de negocio, equipos de marketing y agencias a hacerlo con seguridad, en sus propios proyectos, en clases individuales de 50 minutos por <strong><span data-eur="49">49€</span></strong>.',
 book="Reserva una clase de 49€", see="Lee las guías",
 fig_alt="Usa GitHub para tu empresa: AI Coach Alex en pixel art sobre una rama que conecta una calculadora, un panel, un agente de IA y un vídeo",
 terms_h="GitHub en siete <em>palabras.</em>", terms_p="Ese es todo el vocabulario. Lo demás se lo puedes preguntar a tu asistente de IA.",
 terms=[("Repositorio", "La carpeta de un proyecto, o «repo»"), ("README", "Las instrucciones de su portada"), ("Estrella", "Un marcador y señal de popularidad"), ("Fork", "Tu propia copia en GitHub"), ("Clone", "Una copia en tu ordenador"), ("Commit", "Un cambio guardado"), ("Pull request", "Un cambio que espera aprobación")],
 who_h="¿Por dónde quieres <em>empezar?</em>",
 who=[("Marketing", "Recursos para captar contactos, paneles, landing pages y skills de marketing listas para tu IA.", "marketers", "Lee GitHub para marketing"),
      ("Pymes", "Calculadoras de presupuesto, formularios de reserva e informes semanales que encajan con tu forma de trabajar. Empieza por una tarea que repites cada semana.", "small", "Lee GitHub para pymes"),
      ("Agencias y freelances", "Llega a la reunión de venta con un prototipo que funciona, y sabiendo qué licencias te dejan usar una herramienta para clientes.", "marketers", "Mira 10 ideas por cliente"),
      ("Creadores de vídeo", "Películas escritas en código, renderizadas en tu ordenador y editadas sin pagar otra vez por cada intento.", "video", "Mira 8 repos para vídeo")],
 use_h="Herramientas de GitHub explicadas en esta <em>web.</em>",
 use=[("Newsjack", "Encuentra noticias que tu negocio puede comentar y los periodistas que las cubren.", "/use-cases/ai-pr-newsjacking.html", "IA para prensa (en inglés)"),
      ("OpenSEO", "Datos de palabras clave, posiciones y visibilidad en IA dentro de Claude, con pago por uso.", "/use-cases/ai-seo-geo-toolkit.html", "SEO y búsqueda con IA (en inglés)"),
      ("Agent Skills", "Instrucciones escritas que funcionan en distintas herramientas de IA. Muchas se comparten en GitHub.", "skills", "Qué son las Agent Skills")],
 how_h="Cómo es una <em>clase.</em>",
 how=[("Trae un problema real", "Un presupuesto que tarda demasiado, un informe que nadie quiere escribir, un formulario que trae malas consultas."),
      ("Elegimos el repositorio", "Miramos qué hace, su licencia, cuándo se actualizó y cuánto cuesta usarlo."),
      ("Construimos con datos de ejemplo", "Tú diriges a la IA y yo te enseño cómo. En esta fase no entra información de clientes."),
      ("Sigues por tu cuenta", "El proyecto se queda en tu propia cuenta, con los siguientes pasos por escrito. Si es más grande, puede ser un sprint a precio cerrado.")],
 safe_h="Cuatro comprobaciones antes de usar <em>nada.</em>",
 safe=["<strong>La licencia.</strong> Que se descargue gratis no siempre significa que puedas usarlo para clientes.",
       "<strong>La última actualización.</strong> Un proyecto puede ser popular y estar abandonado.",
       "<strong>Los accesos que pide.</strong> Las contraseñas y claves API nunca van en un repositorio, ni siquiera privado.",
       "<strong>Lo que cuesta usarlo.</strong> Un proyecto gratuito puede necesitar IA de pago, alojamiento y mantenimiento."],
 guides_h="Guías: GitHub para <em>todo.</em>", guides_sub="Empieza por la más cercana a tu trabajo.",
 faq_h="Lo que la gente pregunta <em>primero.</em>",
 faq=[("¿Para qué sirve GitHub en una empresa?", "Los programadores lo usan para guardar y compartir código. Una empresa también puede encontrar herramientas y plantillas ya hechas, guardar el historial de cambios de su web o sus documentos, tener ordenadas las instrucciones de sus asistentes de IA y publicar herramientas gratuitas que atraigan clientes."),
      ("¿Puedo usar GitHub sin saber programar?", "Sí. Puedes buscar proyectos, leer sus instrucciones y pedir a un asistente de IA como Claude Code o Codex que te los explique y adapte. Si van a manejar datos de clientes, pagos o accesos, que los revise una persona técnica."),
      ("¿GitHub es gratis para pymes?", "GitHub tiene un plan gratuito con repositorios públicos y privados ilimitados. Los planes de pago añaden funciones para equipos. Las herramientas que encuentres pueden tener sus propios costes, como el uso de IA o el alojamiento."),
      ("¿Es seguro usar proyectos de GitHub?", "Hay que revisar cada uno. Lee la licencia, mira las actualizaciones y los problemas abiertos, y comprueba qué accesos pide. Pruébalo con datos de ejemplo, lejos de los archivos de clientes. Las estrellas indican popularidad, no seguridad."),
      ("¿Puede una agencia usar proyectos de GitHub para clientes?", "A menudo sí, pero depende de la licencia. MIT y Apache 2.0 permiten el uso comercial. Otras limitan la reventa o el uso como servicio para varios clientes, así que léelas antes."),
      ("¿Qué incluye una clase de 49€?", "Cincuenta minutos, individual y online, en español, inglés o italiano. Tomamos un problema de tu negocio, elegimos un repositorio, revisamos licencia y costes, y empezamos una primera versión con IA.")],
 final_h="Trae un problema. Empieza a <em>construir.</em>", final_p="50 minutos, individual, online. En español, inglés o italiano. 49€.", final_2="Lee las guías",
 service="Clases de GitHub para empresas"),
"it": dict(
 title="GitHub per aziende: guida senza programmare | AI Coach Alex",
 desc="Usa GitHub nella tua azienda senza programmare. Guide per marketing, PMI, agenzie e video creator, e lezioni individuali con AI Coach Alex.",
 eyebrow="GitHub per aziende · guide e lezioni individuali",
 h1="Usa GitHub per la tua <em>azienda.</em>",
 answer='GitHub è una biblioteca gratuita dove le persone condividono software, modelli, automazioni e istruzioni per l\'IA. Non serve più essere sviluppatori per usarla: un assistente IA può leggere un progetto, spiegartelo con parole semplici e adattarlo alla tua attività. <strong>Alessandro Capezza (AI Coach Alex)</strong> insegna a titolari, team marketing e agenzie a farlo in sicurezza, sui propri progetti, in lezioni individuali di 50 minuti da <strong><span data-eur="49">49€</span></strong>.',
 book="Prenota una lezione da 49€", see="Leggi le guide",
 fig_alt="Usa GitHub per la tua azienda: AI Coach Alex in pixel art su un ramo che collega un calcolatore, una dashboard, un agente AI e un video",
 terms_h="GitHub in sette <em>parole.</em>", terms_p="Il vocabolario è tutto qui. Il resto puoi chiederlo al tuo assistente IA.",
 terms=[("Repository", "La cartella di un progetto, o «repo»"), ("README", "Le istruzioni nella pagina principale"), ("Stella", "Un segnalibro e un segno di popolarità"), ("Fork", "La tua copia su GitHub"), ("Clone", "Una copia sul tuo computer"), ("Commit", "Una modifica salvata"), ("Pull request", "Una modifica in attesa di approvazione")],
 who_h="Da dove vuoi <em>partire?</em>",
 who=[("Marketing", "Risorse per raccogliere contatti, dashboard, landing page e skill di marketing pronte per la tua IA.", "marketers", "Leggi GitHub per il marketing"),
      ("Piccole imprese", "Calcolatori di preventivi, moduli di prenotazione e report settimanali adatti a come lavori già. Parti da un lavoro che ripeti ogni settimana.", "small", "Leggi GitHub per piccole imprese"),
      ("Agenzie e freelance", "Arriva all'incontro di vendita con un prototipo che funziona, sapendo quali licenze ti lasciano usare uno strumento per i clienti.", "marketers", "Guarda 10 idee per cliente"),
      ("Video creator", "Film scritti in codice, renderizzati sul tuo computer e modificati senza pagare di nuovo a ogni tentativo.", "video", "Guarda 8 repo per i video")],
 use_h="Strumenti GitHub spiegati su questo <em>sito.</em>",
 use=[("Newsjack", "Trova notizie che la tua attività può commentare e i giornalisti che le seguono.", "/use-cases/ai-pr-newsjacking.html", "IA per la stampa (in inglese)"),
      ("OpenSEO", "Dati su parole chiave, posizioni e visibilità nell'IA dentro Claude, a consumo.", "/use-cases/ai-seo-geo-toolkit.html", "SEO e ricerca con l'IA (in inglese)"),
      ("Agent Skills", "Istruzioni scritte che funzionano in diversi strumenti IA. Molte sono condivise su GitHub.", "skills", "Cosa sono le Agent Skills")],
 how_h="Com'è una <em>lezione.</em>",
 how=[("Porta un problema vero", "Un preventivo che richiede troppo tempo, un report che nessuno vuole scrivere, un modulo che porta richieste confuse."),
      ("Scegliamo il repository", "Guardiamo cosa fa, la licenza, l'ultimo aggiornamento e quanto costa usarlo."),
      ("Costruiamo con dati di esempio", "Tu guidi l'IA e io ti mostro come. In questa fase non entrano informazioni dei clienti."),
      ("Continui in autonomia", "Il progetto resta nel tuo account, con i prossimi passi per iscritto. Se è più grande, può diventare uno sprint a prezzo fisso.")],
 safe_h="Quattro controlli prima di usare <em>qualcosa.</em>",
 safe=["<strong>La licenza.</strong> Scaricabile gratis non vuol dire sempre utilizzabile per i clienti.",
       "<strong>L'ultimo aggiornamento.</strong> Un progetto può essere popolare e abbandonato allo stesso tempo.",
       "<strong>Gli accessi che chiede.</strong> Password e chiavi API non vanno mai in un repository, nemmeno privato.",
       "<strong>I costi di utilizzo.</strong> Un progetto gratuito può richiedere IA a pagamento, hosting e manutenzione."],
 guides_h="Guide: GitHub per <em>tutto.</em>", guides_sub="Parti da quella più vicina al tuo lavoro.",
 faq_h="Le domande che arrivano <em>per prime.</em>",
 faq=[("A cosa serve GitHub in un'azienda?", "Gli sviluppatori lo usano per conservare e condividere codice. Un'azienda può anche trovare strumenti e modelli già pronti, tenere lo storico delle modifiche del sito o dei documenti, ordinare le istruzioni dei propri assistenti IA e pubblicare strumenti gratuiti che attirano clienti."),
      ("Posso usare GitHub senza saper programmare?", "Sì. Puoi cercare progetti, leggere le istruzioni e chiedere a un assistente IA come Claude Code o Codex di spiegarli e adattarli. Se devono gestire dati di clienti, pagamenti o accessi, falli controllare a una persona tecnica."),
      ("GitHub è gratis per le piccole imprese?", "GitHub ha un piano gratuito con repository pubblici e privati illimitati. I piani a pagamento aggiungono funzioni per i team. Gli strumenti che trovi possono avere costi propri, come l'uso dell'IA o l'hosting."),
      ("È sicuro usare progetti da GitHub?", "Vanno controllati uno per uno. Leggi la licenza, guarda gli aggiornamenti e i problemi aperti, e verifica quali accessi chiede. Provalo con dati di esempio, lontano dai file dei clienti. Le stelle indicano popolarità, non sicurezza."),
      ("Un'agenzia può usare progetti GitHub per i clienti?", "Spesso sì, ma dipende dalla licenza. MIT e Apache 2.0 permettono l'uso commerciale. Altre limitano la rivendita o l'uso come servizio per più clienti, quindi leggile prima."),
      ("Cosa comprende una lezione da 49€?", "Cinquanta minuti, individuale e online, in italiano, inglese o spagnolo. Prendiamo un problema della tua attività, scegliamo un repository, controlliamo licenza e costi e iniziamo una prima versione con l'IA.")],
 final_h="Porta un problema. Inizia a <em>costruire.</em>", final_p="50 minuti, individuale, online. In italiano, inglese o spagnolo. 49€.", final_2="Leggi le guide",
 service="Lezioni di GitHub per aziende"),
}
LINK = {
 "small": {"en": "/blog/github-for-small-business.html", "es": "/blog/github-para-pymes-guia-sin-programar.es.html", "it": "/blog/github-per-piccole-imprese-guida-semplice.it.html"},
 "marketers": {"en": "/blog/github-for-marketers.html", "es": "/blog/github-para-marketing-guia-principiantes.es.html", "it": "/blog/github-per-il-marketing-guida-principianti.it.html"},
 "video": {"en": "/blog/cinematic-ai-video-github-repos-code.html", "es": "/blog/video-cinematografico-ia-repos-github-codigo.es.html", "it": "/blog/video-cinematografici-ia-repo-github-codice.it.html"},
 "skills": {l: f"/blog/agent-skills-open-standard-linux-foundation{s}.html" for l, s in (("en", ""), ("es", ".es"), ("it", ".it"))}}
href = lambda k, lang: LINK[k][lang] if k in LINK else k
name = lambda lang: PAGE[lang].split(".")[0]


FREE = {"en": ("Five free tools to <em>try.</em>", "I built these to show what a small tool can do. No sign-up, and what you enter stays in your browser.", "Open the tool", "All free AI tools", "/free-ai-tools/", "Code on GitHub"),
        "es": ("Cinco herramientas gratis para <em>probar.</em>", "Las he creado para enseñar lo que puede hacer una herramienta pequeña. Sin registro, y lo que escribes se queda en tu navegador.", "Abrir la herramienta", "Todas las herramientas gratuitas", "/es/herramientas-ia-gratis/", "Código en GitHub"),
        "it": ("Cinque strumenti gratis da <em>provare.</em>", "Li ho creati per mostrare cosa può fare un piccolo strumento. Senza registrazione, e quello che scrivi resta nel tuo browser.", "Apri lo strumento", "Tutti gli strumenti gratuiti", "/it/strumenti-ia-gratis/", "Codice su GitHub")}


def free_tools(lang):
    import sys
    sys.path.insert(0, str(ROOT / "_content/free-tools"))
    from tools_content import TOOLS
    live = json.loads((ROOT / "_content/free-tools/config.json").read_text())["github_live"]
    h, p, go, all_, url, code = FREE[lang]
    q = "" if lang == "en" else "?lang=" + lang
    cards = "".join(f'<div class="report-card"><div class="rc-name">{esc(t["langs"][lang]["name"])}</div><div class="rc-body">{esc(t["langs"][lang]["sub"])}<br><a class="gh-go" href="/free-ai-tools/{t["id"]}/{q}">{go} →</a>'
                    + (f'<br><a href="https://github.com/AICoachAlex/{t["id"]}" target="_blank" rel="noopener">{code}</a>' if live else "") + "</div></div>\n" for t in TOOLS)
    return f'''<section id="free-tools">
  <div class="wrap">
    <h2>{h}</h2>
    <p class="lead">{p}</p>
    <div class="report-grid two">
{cards}</div>
    <p style="margin:22px 0 0"><a class="btn btn-out" href="{url}">{all_}</a></p>
  </div>
</section>

'''


def body(lang, resources):
    c = C[lang]
    cta = lambda where: f'<a class="btn btn-lime" href="{BOOK}" target="_blank" rel="noopener" data-cta="github-hub-{lang}-{where}-book">{c["book"]}</a>'
    cards = lambda rows: "".join(f'<div class="report-card"><div class="rc-name">{a}</div><div class="rc-body">{b}<br><a class="gh-go" href="{href(u, lang)}">{t} →</a></div></div>\n' for a, b, u, t in rows)
    terms = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["terms"])
    how = "".join(f'<div class="phase"><div class="p-num">{i}</div><div><div class="p-title">{a}</div><div class="p-body">{b}</div></div></div>\n' for i, (a, b) in enumerate(c["how"], 1))
    safe = "".join(f'    <p class="after">{p}</p>\n' for p in c["safe"])
    faq = "".join(f'    <details>\n      <summary>{q}</summary>\n      <p>{a}</p>\n    </details>\n' for q, a in c["faq"])
    return f"""<header class="hero wrap">
  <div class="eyebrow">{c['eyebrow']}</div>
  <h1>{c['h1']}</h1>
  <p class="answer">{c['answer']}</p>
  <div class="hero-cta">
    {cta('hero')}
    <a class="btn btn-out" href="#guides">{c['see']}</a>
  </div>
  <figure class="hub-fig"><picture><source media="(max-width: 640px)" srcset="/assets/github/{name(lang)}-vertical.webp" width="1080" height="1350"><img src="/assets/github/{name(lang)}.webp" width="1600" height="900" alt="{esc(c['fig_alt'])}" fetchpriority="high"></picture></figure>
</header>

<section id="who">
  <div class="wrap">
    <h2>{c['who_h']}</h2>
    <div class="report-grid two">
{cards(c['who'])}</div>
  </div>
</section>

<section id="guides">
  <div class="wrap">
    <h2>{c['guides_h']}</h2>
    <p class="lead">{c['guides_sub']}</p>
    <ol class="res-list">
      {resources}
    </ol>
  </div>
</section>

{free_tools(lang)}<section id="words">
  <div class="wrap">
    <h2>{c['terms_h']}</h2>
    <p class="lead">{c['terms_p']}</p>
    <dl class="gh-terms">{terms}</dl>
  </div>
</section>

<section id="tools">
  <div class="wrap">
    <h2>{c['use_h']}</h2>
    <div class="report-grid">
{cards(c['use'])}</div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <h2>{c['how_h']}</h2>
{how}    <p style="margin:22px 0 0">{cta('how')}</p>
  </div>
</section>

<section class="honest">
  <div class="wrap">
    <h2>{c['safe_h']}</h2>
{safe}  </div>
</section>

<section>
  <div class="wrap">
    <h2>{c['faq_h']}</h2>
{faq}  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2>{c['final_h']}</h2>
    <p>{c['final_p']}</p>
    {cta('final')}
    <a class="btn btn-out-light" href="#guides" style="margin-left:10px;">{c['final_2']}</a>
  </div>
</section>

"""


def jsonld(lang, person):
    c, url = C[lang], BASE + PAGE[lang]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": lang,
         "dateModified": "2026-12-23", "isPartOf": {"@id": "https://aicoachalex.com/#website"}, "about": {"@id": url + "#service"},
         "image": f"{BASE}assets/github/{name(lang)}.webp", "author": {"@id": "https://aicoachalex.com/#alessandro"},
         "hasPart": [{"@type": "BlogPosting", "url": BASE.rstrip("/") + LINK[k][lang]} for k in ("marketers", "small", "video", "skills")]},
        person,
        {"@type": "Service", "@id": url + "#service", "name": c["service"], "description": c["desc"], "serviceType": "1:1 GitHub and AI lessons for non-developers",
         "provider": {"@id": "https://aicoachalex.com/#alessandro"}, "areaServed": "Worldwide (online)", "availableLanguage": ["English", "Spanish", "Italian"],
         "offers": {"@type": "Offer", "price": "49", "priceCurrency": "EUR", "url": BOOK}},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in c["faq"]]}]}


def build(lang):
    c = C[lang]
    head, rest = (ROOT / TEMPLATE[lang]).read_text().split('<header class="hero wrap">', 1)
    foot = rest.split('<footer class="footer">', 1)[1]
    for l in ("en", "es", "it"):
        head = head.replace(TEMPLATE[l], PAGE[l])
    old_title = re.search(r"<title>(.*?)</title>", head).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    head = head.replace(old_title, esc(c["title"])).replace(old_desc, esc(c["desc"]))
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    person = next(n for n in json.loads(ld.group(1))["@graph"] if n["@type"] == "Person")
    head = head.replace(ld.group(1), json.dumps(jsonld(lang, person), ensure_ascii=False))
    head = head.replace("https://aicoachalex.com/ALEXAICOACH-SHAREv2.png", f"{BASE}assets/github/{name(lang)}.jpg")
    head = re.sub(r'<style id="impl-css">.*?</style>', lambda _: CSS + "\n" + EXTRA, head, flags=re.S)
    out, res = ROOT / PAGE[lang], None
    if out.exists():
        m = re.search(r"<!-- RESOURCES:START -->.*?<!-- RESOURCES:END -->", out.read_text(), re.S)
        res = m and m.group(0)
    out.write_text(head + body(lang, res or "<!-- RESOURCES:START -->\n      <!-- RESOURCES:END -->") + '<footer class="footer">' + foot)
    print("built", out.name, len(c["title"]), "title chars,", len(c["desc"]), "desc chars")


if __name__ == "__main__":
    for lang in PAGE:
        build(lang)
