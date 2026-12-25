#!/usr/bin/env python3
"""Build the AI receptionist / voice AI hub for small businesses in EN, ES and IT.

Usage: python3 _tools/build_voice_hub.py

Takes the AI implementation partner pages as the shell (head scripts, nav, footer, CSS) and swaps in this page's
meta, hreflang, JSON-LD and body. Re-running keeps the published guides: the RESOURCES list on each hub is
carried over from the current file (publish_video_series.py --series voice-series refreshes it daily).
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://aicoachalex.com/"
BOOK = "https://alessandrocapezza.youcanbook.me/"
TEMPLATE = {"en": "ai-implementation-partner-barcelona.html", "es": "automatizacion-procesos-ia-barcelona.es.html",
            "it": "partner-implementazione-ai.it.html"}
PAGE = {"en": "ai-receptionist-for-small-business.html", "es": "recepcionista-ia-para-pymes.es.html",
        "it": "receptionist-ai-per-piccole-imprese.it.html"}
GUIDE = {"en": ("/blog/gemini-tasks-free-ai-agent-calls-your-business.html", "Google's free AI agent can now call your business. Who picks up?"),
         "es": ("/blog/gemini-tasks-agente-ia-gratis-llama-tu-negocio.es.html", "Gemini Tasks gratis: el agente de IA de Google ya llama a tu negocio"),
         "it": ("/blog/gemini-tasks-agente-ia-gratis-chiama-tua-attivita.it.html", "Gemini Tasks gratis: l'agente IA di Google ora chiama la tua attività")}
INVOCA = "https://www.invoca.com/blog/5-insights-60-million-phone-conversations"
INVOCA_SURVEY = "https://www.marketingdive.com/press-release/20260608-new-invoca-study-finds-consumers-wont-wait-ai-gives-brands-the-speed-to-w/"
RETELL = "https://www.retellai.com/blog/best-ai-voice-platforms-virtual-receptionists"

C = {
"en": dict(
 title="AI Receptionist for Small Business, 24/7 | AI Coach Alex",
 desc="An AI receptionist that answers your business phone 24/7, books appointments and qualifies leads. Set up for you in English, Spanish or Italian.",
 eyebrow="AI receptionist · 24/7 voice agent for small businesses",
 h1='An AI receptionist that answers every call, <em>24/7.</em>',
 answer='An AI receptionist is a voice agent that picks up your business phone when you can\'t: after hours, at weekends, or while you\'re on a job. It answers questions, books appointments into your calendar, qualifies new leads and sends you a summary of every call. <strong>Alessandro Capezza (AI Coach Alex)</strong> sets one up for small businesses in English, Spanish and Italian, on a voice platform in your own account. The first step is a 50-minute entry call for <strong><span data-eur="49">49€</span></strong>; the service runs from <strong><span data-eur="250">250€</span></strong> a month after that.',
 book="Book the 49€ entry call", see="See what it does",
 note="Done for you, online. For callers in English, Spanish or Italian.",
 why_h='Every missed call is a customer <em>calling someone else.</em>',
 why_lead="Small businesses don't lose most customers on price. They lose them on the phone, to whoever picks up first.",
 stats=[("56%", f'of calls to businesses are answered by a person, across more than 70 million calls <a href="{INVOCA}" target="_blank" rel="noopener">analysed by Invoca</a> in 2026.'),
        ("52%", "in home services such as plumbing, heating and electrical work: roughly a coin flip."),
        ("79%", f'of consumers say they\'ll switch to a competitor that responds faster (<a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">Invoca survey</a>, June 2026).')],
 story='An electrical contractor I coach in Australia makes about 30% of his revenue from emergency call-outs. Those calls come at 9pm, on Sundays, while the team is up a ladder. That is the call an AI receptionist is for. <a href="/who-i-work-with/electricians-and-trades/">How I work with trades businesses</a>.',
 src_note="Invoca sells call tracking and AI voice agents, and its figures are averages across its own customers.",
 what_h='What your AI receptionist <em>does.</em>',
 what=[("Answers 24/7 and after hours", "Picks up on the first ring at night, at weekends and on holidays, or only when nobody answers within a few rings."),
       ("Books appointments", "Checks your calendar during the call and books the slot in Google Calendar, Outlook, Cal.com or your booking software."),
       ("Qualifies new leads", "Asks your questions (job type, address, urgency, budget) and sends you the lead by email, SMS or WhatsApp."),
       ("Handles emergencies your way", "Transfers urgent calls to your mobile and never improvises on safety. You write the rule once; it follows it every time."),
       ("Replaces \"press 1\" menus", "Callers say what they need in their own words. No phone tree, no hold music, no lost callers."),
       ("Speaks your customers' language", "English, Spanish and Italian on the same number. Current voice models can follow a caller who switches language mid-call.")],
 who_h='Built for businesses that live on the <em>phone.</em>',
 who=[("Plumbers, heating and electricians", "Emergency call-outs, quote requests and job bookings while you're on site."),
      ("Dental and medical clinics", "New-patient calls, appointment changes and after-hours questions, without a second receptionist."),
      ("Law firms and professional offices", "First-call intake: who is calling, about what, how urgent, and a callback booked."),
      ("Salons, restaurants and local services", "Bookings, opening hours, prices you approve, and the questions your staff answer twenty times a day.")],
 how_h='How the setup <em>runs.</em>',
 how=[("Entry call: <span data-eur=\"45\">49€</span>, 50 minutes", "Your call volume, when calls get missed, what the agent should and shouldn't do, and which platform fits."),
      ("Script and build", "We write the agent's instructions together: who it is, how it behaves, what it must never do. I connect your phone number and calendar on a voice platform in your own account."),
      ("Test before a customer hears it", "Dozens of test calls: rushed callers, background noise, accents, people who interrupt. It goes live only when it handles them."),
      ("Go live, then tune", "Start with after-hours and overflow calls. Every call arrives as a written summary; we read them and adjust the script.")],
 price_h='What it <em>costs.</em>',
 price=[("Entry call", '<span data-eur="49">49€</span>', "50 minutes, 1:1, online. Your calls, what the agent should handle, and whether it's worth it."),
        ("AI receptionist service", '<span data-eur="250">from 250€/month</span>', "I build it, connect your number and calendar, test it, then review the calls and update the script every month."),
        ("Running costs", "Cents per minute", f'Paid by you, directly to the platform. Retell AI, for example, <a href="{RETELL}" target="_blank" rel="noopener">lists</a> from $0.07 a minute; flat-rate receptionist apps start around $50 to $80 a month.'),
],
 price_note="Platform prices as published by the vendors and checked in December 2026; they change often, so we confirm them in the diagnostic. My prices are in euros; visitors from the United States also see an approximate dollar amount.",
 honest_h='What an AI receptionist <em>shouldn\'t</em> do.',
 honest=[f'<strong>Pretend to be human.</strong> The greeting says it\'s an AI assistant. In <a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">Invoca\'s 2026 survey</a>, 83% of consumers said it matters that a brand\'s AI identifies itself. Check the call-recording rules in your country too.',
         "<strong>Quote prices or diagnose what it can't see.</strong> It collects the details, and you call back with the quote.",
         "<strong>Handle the hard calls alone.</strong> Upset customers and real emergencies go to a person, fast.",
         'Want to build voice agents yourself instead? See the <a href="/voice-ai-agents.html">Voice AI Agents course</a>. Want AI across the whole business? See the <a href="/ai-implementation-partner-barcelona.html">AI implementation partner</a> page.'],
 guides_h='Free guides on AI receptionists and <em>voice agents.</em>',
 guides_sub="A new guide lands here every day: costs, tools, setup and examples by industry.",
 start="Start here",
 faq_h='Questions owners ask <em>first.</em>',
 faq=[("What is an AI receptionist?", "An AI receptionist is a voice agent that answers your business phone, talks to callers in natural language, answers common questions, books appointments and takes messages or qualifies leads, then sends you a summary of each call. It works 24/7 and can take several calls at once."),
      ("How much does an AI receptionist cost for a small business?", "Platforms charge cents per minute or a flat monthly fee: Retell AI lists from $0.07 a minute, and flat-rate receptionist apps start around $50 to $80 a month. With AI Coach Alex you start with a 49€ entry call; the done-for-you service then runs from 250€ a month, and you pay the platform minutes directly."),
      ("Can an AI receptionist book appointments?", "Yes. During the call it checks your calendar or booking software, offers free slots and books the one the caller picks, then sends a confirmation. Google Calendar, Outlook and Cal.com are the most common connections."),
      ("Will callers know they are talking to an AI?", "They should, and the greeting tells them. Current voice models reply in under a second and sound natural, but being upfront builds trust: in Invoca's 2026 survey, 83% of consumers said it matters that a brand's AI identifies itself."),
      ("What happens with emergencies or calls it can't handle?", "You decide the rules. Urgent calls can be transferred to your mobile, safety situations get one fixed instruction, and anything the agent can't answer becomes a message with the caller's details, sent to you straight away."),
      ("Do I keep my phone number?", "Yes. Your existing number forwards calls to the AI receptionist: all calls, only after hours, or only when nobody picks up. Nothing changes for your customers."),
      ("Does it work in Spanish and Italian?", "Yes. The receptionist can answer in English, Spanish and Italian, and the setup is done with you in any of the three languages.")],
 final_h='Stop losing calls <em>this month.</em>',
 final_p="49€ entry call, then from 250€ a month. In English, Spanish or Italian. Online.",
 final_2="Read the free guides",
 service="AI receptionist setup for small businesses",
 service_desc="Done-for-you AI receptionist and voice agent setup for small businesses: 24/7 call answering, appointment booking, lead qualification and call summaries, in English, Spanish and Italian.",
 offer_names=["Entry call (50 minutes)", "AI receptionist service, per month, from"],
 webname="AI Receptionist for Small Business, 24/7",
 fig_alt="AI receptionist for small business: an AI voice agent and a human receptionist with headsets, answering calls 24/7",
),
"es": dict(
 title="Recepcionista con IA para pymes, 24/7 | AI Coach Alex",
 desc="Una recepcionista con IA que atiende el teléfono de tu negocio 24/7, agenda citas y califica leads. Te la configuro en español, inglés o italiano.",
 eyebrow="Recepcionista con IA · agente de voz 24/7 para pymes",
 h1='Una recepcionista con IA que atiende cada llamada, <em>24/7.</em>',
 answer='Una recepcionista con IA es un agente de voz que coge el teléfono de tu negocio cuando tú no puedes: fuera de horario, el fin de semana o mientras estás en un trabajo. Responde preguntas, agenda citas en tu calendario, califica a los nuevos clientes y te envía un resumen de cada llamada. <strong>Alessandro Capezza (AI Coach Alex)</strong> la configura para pequeñas empresas en español, inglés e italiano, en una plataforma de voz a nombre de tu empresa. El primer paso es una primera llamada de 50 minutos por <strong><span data-eur="49">49€</span></strong>; después, el servicio cuesta desde <strong><span data-eur="250">250€</span></strong> al mes.',
 book="Reserva la primera llamada de 49€", see="Mira lo que hace",
 note="Llave en mano, online. Para llamadas en español, inglés o italiano.",
 why_h='Cada llamada perdida es un cliente <em>llamando a otro.</em>',
 why_lead="Las pymes no pierden a la mayoría de sus clientes por el precio. Los pierden al teléfono, frente a quien contesta primero.",
 stats=[("56%", f'de las llamadas a empresas las atiende una persona, según más de 70 millones de llamadas <a href="{INVOCA}" target="_blank" rel="noopener">analizadas por Invoca</a> en 2026.'),
        ("52%", "en servicios del hogar como fontanería, climatización y electricidad: casi a cara o cruz."),
        ("79%", f'de los consumidores dice que se irá a un competidor que responda más rápido (<a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">encuesta de Invoca</a>, junio de 2026).')],
 story='Un contratista eléctrico al que acompaño en Australia factura cerca del 30% con urgencias. Esas llamadas llegan a las nueve de la noche, en domingo, mientras el equipo está subido a una escalera. Para esa llamada existe una recepcionista con IA. <a href="/who-i-work-with/electricians-and-trades/">Cómo trabajo con oficios y reformas</a> (en inglés).',
 src_note="Invoca vende seguimiento de llamadas y agentes de voz con IA, y sus cifras son medias de sus propios clientes.",
 what_h='Lo que hace tu recepcionista <em>con IA.</em>',
 what=[("Atiende 24/7 y fuera de horario", "Contesta al primer tono de noche, en fin de semana y en festivos, o solo cuando nadie coge el teléfono a los pocos tonos."),
       ("Agenda citas", "Consulta tu calendario durante la llamada y reserva el hueco en Google Calendar, Outlook, Cal.com o tu software de reservas."),
       ("Califica a los nuevos clientes", "Hace tus preguntas (tipo de trabajo, dirección, urgencia, presupuesto) y te envía el contacto por email, SMS o WhatsApp."),
       ("Gestiona las urgencias a tu manera", "Pasa las llamadas urgentes a tu móvil y nunca improvisa con la seguridad. Escribes la regla una vez y la sigue siempre."),
       ("Sustituye los menús de \"pulse 1\"", "Quien llama dice lo que necesita con sus palabras. Sin árbol de opciones, sin música de espera, sin llamadas perdidas."),
       ("Habla el idioma de tus clientes", "Español, inglés e italiano en el mismo número. Los modelos de voz actuales siguen a quien cambia de idioma a mitad de llamada.")],
 who_h='Para negocios que viven del <em>teléfono.</em>',
 who=[("Fontaneros, climatización y electricistas", "Urgencias, peticiones de presupuesto y reservas de trabajos mientras estás en la obra."),
      ("Clínicas dentales y médicas", "Llamadas de pacientes nuevos, cambios de cita y preguntas fuera de horario, sin una segunda recepcionista."),
      ("Despachos de abogados y oficinas profesionales", "Primera llamada ordenada: quién llama, para qué, con qué urgencia, y una llamada de vuelta agendada."),
      ("Peluquerías, restaurantes y servicios locales", "Reservas, horarios, precios que tú apruebas y las preguntas que tu equipo responde veinte veces al día.")],
 how_h='Cómo es la <em>puesta en marcha.</em>',
 how=[("Primera llamada: <span data-eur=\"45\">49€</span>, 50 minutos", "Cuántas llamadas recibes, cuándo se pierden, qué debe y qué no debe hacer el agente y qué plataforma encaja."),
      ("Guion y configuración", "Escribimos juntos las instrucciones del agente: quién es, cómo se comporta y qué no debe hacer nunca. Conecto tu número y tu calendario en una plataforma de voz a nombre de tu empresa."),
      ("Pruebas antes de que llame un cliente", "Decenas de llamadas de prueba: gente con prisa, ruido de fondo, acentos, personas que interrumpen. Solo sale en vivo cuando las resuelve."),
      ("En vivo, y después afinar", "Empezamos con las llamadas fuera de horario y las que no puedes coger. Cada llamada llega como resumen escrito; los leemos y ajustamos el guion.")],
 price_h='Lo que <em>cuesta.</em>',
 price=[("Primera llamada", '<span data-eur="49">49€</span>', "50 minutos, 1:1, online. Tus llamadas, qué debería atender el agente y si te compensa."),
        ("Servicio de recepcionista con IA", '<span data-eur="250">desde 250€/mes</span>', "La configuro, conecto tu número y tu calendario, la pruebo y cada mes reviso las llamadas y actualizo el guion."),
        ("Coste de uso", "Céntimos por minuto", f'Lo pagas tú, directamente a la plataforma. Retell AI, por ejemplo, <a href="{RETELL}" target="_blank" rel="noopener">indica</a> desde 0,07 $ por minuto; las apps de recepcionista con tarifa plana empiezan en unos 50 a 80 $ al mes.'),
],
 price_note="Precios de las plataformas según sus propias webs, revisados en diciembre de 2026; cambian a menudo, así que los confirmamos en el diagnóstico. Mis precios son en euros.",
 honest_h='Lo que una recepcionista con IA <em>no debe</em> hacer.',
 honest=[f'<strong>Hacerse pasar por una persona.</strong> El saludo dice que es un asistente de IA. En la <a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">encuesta de Invoca de 2026</a>, el 83% de los consumidores dijo que importa que la IA de una marca se identifique. Revisa también las normas de grabación de llamadas de tu país.',
         "<strong>Dar precios o diagnosticar lo que no ve.</strong> Recoge los datos y tú devuelves la llamada con el presupuesto.",
         "<strong>Resolver sola las llamadas difíciles.</strong> Los clientes enfadados y las urgencias de verdad pasan a una persona, rápido.",
         '¿Prefieres aprender a crear agentes de voz tú mismo? Mira el <a href="/voice-ai-agents.html">curso de Voice AI Agents</a> (en inglés). ¿Quieres IA en todo el negocio? Mira la página de <a href="/automatizacion-procesos-ia-barcelona.es.html">automatización de procesos con IA</a>.'],
 guides_h='Guías gratis sobre recepcionistas con IA y <em>agentes de voz.</em>',
 guides_sub="Cada día llega aquí una guía nueva: costes, herramientas, configuración y ejemplos por sector.",
 start="Empieza aquí",
 faq_h='Lo que preguntan los dueños <em>primero.</em>',
 faq=[("¿Qué es una recepcionista con IA?", "Una recepcionista con IA es un agente de voz que atiende el teléfono de tu negocio, habla con quien llama en lenguaje natural, responde las preguntas habituales, agenda citas y toma mensajes o califica contactos, y después te envía un resumen de cada llamada. Funciona 24/7 y puede atender varias llamadas a la vez."),
      ("¿Cuánto cuesta una recepcionista con IA para una pyme?", "Las plataformas cobran céntimos por minuto o una cuota mensual fija: Retell AI indica desde 0,07 $ por minuto y las apps con tarifa plana empiezan en unos 50 a 80 $ al mes. Con AI Coach Alex empiezas con una primera llamada de 49 €; después el servicio llave en mano cuesta desde 250 € al mes, y los minutos de la plataforma los pagas tú directamente."),
      ("¿Puede una recepcionista con IA agendar citas?", "Sí. Durante la llamada consulta tu calendario o tu software de reservas, ofrece huecos libres y reserva el que elige quien llama, y luego envía una confirmación. Google Calendar, Outlook y Cal.com son las conexiones más habituales."),
      ("¿Sabrá quien llama que habla con una IA?", "Debería, y el saludo se lo dice. Los modelos de voz actuales responden en menos de un segundo y suenan naturales, pero ser transparente genera confianza: en la encuesta de Invoca de 2026, el 83% de los consumidores dijo que importa que la IA de una marca se identifique."),
      ("¿Qué pasa con las urgencias o las llamadas que no sabe resolver?", "Tú decides las reglas. Las urgencias pueden pasarse a tu móvil, las situaciones de seguridad reciben una instrucción fija y todo lo que el agente no sabe responder se convierte en un mensaje con los datos de quien llama, que te llega al momento."),
      ("¿Mantengo mi número de teléfono?", "Sí. Tu número actual desvía las llamadas a la recepcionista con IA: todas, solo fuera de horario o solo cuando nadie contesta. Para tus clientes no cambia nada."),
      ("¿Funciona en español e italiano?", "Sí. La recepcionista puede atender en español, inglés e italiano, y la configuración la hacemos contigo en cualquiera de los tres idiomas.")],
 final_h='Deja de perder llamadas <em>este mes.</em>',
 final_p="Primera llamada de 49€, después desde 250€ al mes. En español, inglés o italiano. Online.",
 final_2="Lee las guías gratis",
 service="Recepcionista con IA para pymes",
 service_desc="Configuración llave en mano de una recepcionista con IA y agente de voz para pymes: atención telefónica 24/7, citas, calificación de contactos y resúmenes de llamadas, en español, inglés e italiano.",
 offer_names=["Primera llamada (50 minutos)", "Servicio de recepcionista con IA, al mes, desde"],
 webname="Recepcionista con IA para pymes, 24/7",
 fig_alt="Recepcionista con IA para pymes: un agente de voz con IA y una recepcionista con auriculares atendiendo llamadas 24/7",
),
"it": dict(
 title="Receptionist AI per piccole imprese, 24/7 | AI Coach Alex",
 desc="Una receptionist AI che risponde al telefono della tua attività 24/7, prenota appuntamenti e qualifica i contatti. Configurata per te in italiano o inglese.",
 eyebrow="Receptionist AI · agente vocale 24/7 per piccole imprese",
 h1='Una receptionist AI che risponde a ogni chiamata, <em>24/7.</em>',
 answer='Una receptionist AI è un agente vocale che risponde al telefono della tua attività quando tu non puoi: fuori orario, nel weekend o mentre sei su un lavoro. Risponde alle domande, prenota appuntamenti nel tuo calendario, qualifica i nuovi contatti e ti manda un riepilogo di ogni chiamata. <strong>Alessandro Capezza (AI Coach Alex)</strong> la configura per le piccole imprese in italiano, inglese e spagnolo, su una piattaforma vocale intestata alla tua azienda. Il primo passo è una prima call di 50 minuti da <strong><span data-eur="49">49€</span></strong>; dopo, il servizio parte da <strong><span data-eur="250">250€</span></strong> al mese.',
 book="Prenota la prima call da 49€", see="Guarda cosa fa",
 note="Chiavi in mano, online. Per chiamate in italiano, inglese o spagnolo.",
 why_h='Ogni chiamata persa è un cliente <em>che chiama un altro.</em>',
 why_lead="Le piccole imprese non perdono la maggior parte dei clienti sul prezzo. Li perdono al telefono, a favore di chi risponde per primo.",
 stats=[("56%", f'delle chiamate alle aziende riceve risposta da una persona, su oltre 70 milioni di chiamate <a href="{INVOCA}" target="_blank" rel="noopener">analizzate da Invoca</a> nel 2026.'),
        ("52%", "nei servizi per la casa come idraulica, climatizzazione e impianti elettrici: quasi testa o croce."),
        ("79%", f'dei consumatori dice che passerà a un concorrente che risponde più in fretta (<a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">sondaggio Invoca</a>, giugno 2026).')],
 story='Un elettricista che seguo in Australia fattura circa il 30% con gli interventi urgenti. Quelle chiamate arrivano alle nove di sera, di domenica, mentre la squadra è su una scala. Una receptionist AI serve proprio per quella chiamata. <a href="/who-i-work-with/electricians-and-trades/">Come lavoro con artigiani e impiantisti</a> (in inglese).',
 src_note="Invoca vende tracciamento delle chiamate e agenti vocali AI, e i suoi dati sono medie dei propri clienti.",
 what_h='Cosa fa la tua <em>receptionist AI.</em>',
 what=[("Risponde 24/7 e fuori orario", "Risponde al primo squillo di notte, nel weekend e nei festivi, oppure solo quando nessuno risponde dopo qualche squillo."),
       ("Prenota appuntamenti", "Controlla il tuo calendario durante la chiamata e prenota lo slot su Google Calendar, Outlook, Cal.com o il tuo gestionale."),
       ("Qualifica i nuovi contatti", "Fa le tue domande (tipo di lavoro, indirizzo, urgenza, budget) e ti manda il contatto via email, SMS o WhatsApp."),
       ("Gestisce le urgenze come vuoi tu", "Passa le chiamate urgenti al tuo cellulare e non improvvisa mai sulla sicurezza. Scrivi la regola una volta e la segue sempre."),
       ("Sostituisce i menu \"premi 1\"", "Chi chiama dice cosa gli serve con parole sue. Niente albero di opzioni, niente musica d'attesa, niente chiamate perse."),
       ("Parla la lingua dei tuoi clienti", "Italiano, inglese e spagnolo sullo stesso numero. I modelli vocali attuali seguono chi cambia lingua a metà chiamata.")],
 who_h='Per le attività che vivono al <em>telefono.</em>',
 who=[("Idraulici, climatizzazione ed elettricisti", "Urgenze, richieste di preventivo e prenotazioni di lavori mentre sei in cantiere."),
      ("Studi dentistici e medici", "Chiamate di nuovi pazienti, spostamenti di appuntamento e domande fuori orario, senza una seconda segretaria."),
      ("Studi legali e studi professionali", "Primo contatto in ordine: chi chiama, per cosa, quanto è urgente, e una richiamata già fissata."),
      ("Parrucchieri, ristoranti e servizi locali", "Prenotazioni, orari, prezzi che approvi tu e le domande a cui il personale risponde venti volte al giorno.")],
 how_h='Come funziona la <em>configurazione.</em>',
 how=[("Prima call: <span data-eur=\"45\">49€</span>, 50 minuti", "Quante chiamate ricevi, quando si perdono, cosa deve e non deve fare l'agente e quale piattaforma è adatta."),
      ("Copione e configurazione", "Scriviamo insieme le istruzioni dell'agente: chi è, come si comporta, cosa non deve fare mai. Collego il tuo numero e il tuo calendario su una piattaforma vocale intestata alla tua azienda."),
      ("Test prima che chiami un cliente", "Decine di chiamate di prova: persone di fretta, rumore di fondo, accenti, chi interrompe. Va in produzione solo quando le gestisce."),
      ("In produzione, poi si affina", "Partiamo dalle chiamate fuori orario e da quelle a cui non riesci a rispondere. Ogni chiamata arriva come riepilogo scritto; li leggiamo e sistemiamo il copione.")],
 price_h='Quanto <em>costa.</em>',
 price=[("Prima call", '<span data-eur="49">49€</span>', "50 minuti, 1:1, online. Le tue chiamate, cosa dovrebbe gestire l'agente e se ti conviene."),
        ("Servizio di receptionist AI", '<span data-eur="250">da 250€/mese</span>', "La configuro, collego numero e calendario, la provo e ogni mese rivedo le chiamate e aggiorno il copione."),
        ("Costi di utilizzo", "Centesimi al minuto", f'Li paghi tu, direttamente alla piattaforma. Retell AI, per esempio, <a href="{RETELL}" target="_blank" rel="noopener">indica</a> da 0,07 $ al minuto; le app di receptionist a canone fisso partono da circa 50-80 $ al mese.'),
],
 price_note="Prezzi delle piattaforme come pubblicati dai fornitori e verificati a dicembre 2026; cambiano spesso, quindi li confermiamo nell\'analisi iniziale. I miei prezzi sono in euro.",
 honest_h='Cosa una receptionist AI <em>non deve</em> fare.',
 honest=[f'<strong>Fingersi una persona.</strong> Il saluto dice che è un assistente AI. Nel <a href="{INVOCA_SURVEY}" target="_blank" rel="noopener">sondaggio Invoca del 2026</a>, l\'83% dei consumatori ha detto che conta che l\'AI di un marchio si presenti come tale. Verifica anche le regole sulla registrazione delle chiamate nel tuo paese.',
         "<strong>Dare prezzi o fare diagnosi su ciò che non vede.</strong> Raccoglie i dettagli e tu richiami con il preventivo.",
         "<strong>Gestire da sola le chiamate difficili.</strong> Clienti arrabbiati ed emergenze vere passano a una persona, subito.",
         'Preferisci imparare a costruire agenti vocali da solo? Guarda il <a href="/voice-ai-agents.html">corso Voice AI Agents</a> (in inglese). Vuoi l\'AI in tutta l\'azienda? Guarda la pagina <a href="/partner-implementazione-ai.it.html">partner per l\'implementazione AI</a>.'],
 guides_h='Guide gratuite su receptionist AI e <em>agenti vocali.</em>',
 guides_sub="Ogni giorno arriva qui una guida nuova: costi, strumenti, configurazione ed esempi per settore.",
 start="Inizia da qui",
 faq_h='Le domande che i titolari fanno <em>per prime.</em>',
 faq=[("Cos'è una receptionist AI?", "Una receptionist AI è un agente vocale che risponde al telefono della tua attività, parla con chi chiama in linguaggio naturale, risponde alle domande frequenti, prenota appuntamenti e prende messaggi o qualifica i contatti, poi ti manda un riepilogo di ogni chiamata. Funziona 24/7 e può gestire più chiamate insieme."),
      ("Quanto costa una receptionist AI per una piccola impresa?", "Le piattaforme fanno pagare centesimi al minuto o un canone mensile fisso: Retell AI indica da 0,07 $ al minuto e le app a canone fisso partono da circa 50-80 $ al mese. Con AI Coach Alex si parte da una prima call da 49 €; poi il servizio chiavi in mano parte da 250 € al mese, e i minuti della piattaforma li paghi tu direttamente."),
      ("Una receptionist AI può prenotare appuntamenti?", "Sì. Durante la chiamata controlla il calendario o il gestionale, propone gli orari liberi e prenota quello scelto da chi chiama, poi invia una conferma. Google Calendar, Outlook e Cal.com sono i collegamenti più comuni."),
      ("Chi chiama saprà di parlare con un'AI?", "Dovrebbe, e il saluto glielo dice. I modelli vocali attuali rispondono in meno di un secondo e suonano naturali, ma la trasparenza crea fiducia: nel sondaggio Invoca del 2026, l'83% dei consumatori ha detto che conta che l'AI di un marchio si presenti come tale."),
      ("Cosa succede con le urgenze o le chiamate che non sa gestire?", "Le regole le decidi tu. Le urgenze possono passare al tuo cellulare, le situazioni di sicurezza ricevono un'istruzione fissa e tutto ciò a cui l'agente non sa rispondere diventa un messaggio con i dati di chi chiama, che ti arriva subito."),
      ("Mantengo il mio numero di telefono?", "Sì. Il tuo numero attuale inoltra le chiamate alla receptionist AI: tutte, solo fuori orario o solo quando nessuno risponde. Per i tuoi clienti non cambia nulla."),
      ("Funziona in italiano e spagnolo?", "Sì. La receptionist può rispondere in italiano, inglese e spagnolo, e la configurazione la facciamo insieme in una delle tre lingue.")],
 final_h='Smetti di perdere chiamate <em>questo mese.</em>',
 final_p="Prima call da 49€, poi da 250€ al mese. In italiano, inglese o spagnolo. Online.",
 final_2="Leggi le guide gratuite",
 service="Receptionist AI per piccole imprese",
 service_desc="Configurazione chiavi in mano di una receptionist AI e di un agente vocale per piccole imprese: risposta telefonica 24/7, appuntamenti, qualificazione dei contatti e riepiloghi delle chiamate, in italiano, inglese e spagnolo.",
 offer_names=["Prima call (50 minuti)", "Servizio di receptionist AI, al mese, da"],
 webname="Receptionist AI per piccole imprese, 24/7",
 fig_alt="Receptionist AI per piccole imprese: un agente vocale AI e una receptionist con cuffie che rispondono alle chiamate 24/7",
),
}

CSS = """<style id="voice-css">
  .stat-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:8px;}
  .stat{border:1px solid var(--rule);padding:24px 22px;background:#fff;}
  .stat .num{font-family:var(--serif);font-size:46px;font-weight:700;line-height:1;letter-spacing:-.02em;}
  .stat .num em{color:var(--green);}
  .stat p{margin:10px 0 0;font-size:15px;color:var(--muted);}
  .stat a,.story a,.report-card .rc-body a{color:var(--green);font-weight:600;}
  .story{margin:26px 0 0;max-width:68ch;font-size:17px;}
  .src-note{font-size:13px;color:var(--muted);margin:10px 0 0;}
  .report-card .pb-cost{font-size:26px;margin:6px 0 8px;line-height:1.15;font-family:var(--serif);}
  .report-grid.two{grid-template-columns:repeat(2,1fr);}
  .res-list{list-style:none;counter-reset:r;margin:8px 0 0;padding:0;border-top:1px solid var(--rule);}
  .res-list li{counter-increment:r;padding:16px 0;border-bottom:1px solid var(--rule);display:flex;gap:14px;align-items:baseline;flex-wrap:wrap;}
  .res-list li::before{content:counter(r,decimal-leading-zero);font-family:var(--serif);font-style:italic;color:var(--green);font-size:18px;min-width:30px;}
  .res-list a{color:var(--ink);text-decoration:none;font-size:17px;font-weight:600;}
  .res-list a:hover{text-decoration:underline;text-decoration-color:var(--lime);}
  .res-tag{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--green);border:1px solid var(--rule);padding:3px 8px;border-radius:20px;}
  .hub-fig{margin:40px 0 0;max-width:860px;}
  .hub-fig img{display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--rule);}
  @media(max-width:760px){.stat-grid,.report-grid.two{grid-template-columns:1fr;}}
</style>"""


def img_name(lang):
    """Hub hero image, one copy per language named after that page's slug (SEO image-name rule)."""
    return PAGE[lang].split(".")[0]


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def body(lang, resources):
    c = C[lang]
    url = PAGE[lang]
    cta = lambda where: f'<a class="btn btn-lime" href="{BOOK}" target="_blank" rel="noopener" data-cta="voice-hub-{lang}-{where}-book">{c["book"]}</a>'
    stats = "".join(f'<div class="stat"><div class="num"><em>{n}</em></div><p>{t}</p></div>' for n, t in c["stats"])
    what = "".join(f'<div class="report-card"><div class="rc-num">{i:02d}</div><div class="rc-name">{a}</div><div class="rc-body">{b}</div></div>\n'
                   for i, (a, b) in enumerate(c["what"], 1))
    who = "".join(f'<div class="report-card"><div class="rc-name">{a}</div><div class="rc-body">{b}</div></div>\n' for a, b in c["who"])
    how = "".join(f'<div class="phase"><div class="p-num">{i}</div><div><div class="p-title">{a}</div><div class="p-body">{b}</div></div></div>\n'
                  for i, (a, b) in enumerate(c["how"], 1))
    price = "".join(f'<div class="report-card"><div class="rc-name">{a}</div><div class="pb-cost">{p}</div><div class="rc-body">{b}</div></div>\n'
                    for a, p, b in c["price"])
    honest = "".join(f'    <p class="after">{p}</p>\n' for p in c["honest"])
    faq = "".join(f'    <details>\n      <summary>{q}</summary>\n      <p>{a}</p>\n    </details>\n' for q, a in c["faq"])
    return f"""<header class="hero wrap">
  <div class="eyebrow">{c['eyebrow']}</div>
  <h1>{c['h1']}</h1>
  <p class="answer">{c['answer']}</p>
  <div class="hero-cta">
    {cta('hero')}
    <a class="btn btn-out" href="#what">{c['see']}</a>
  </div>
  <p class="hero-note">{c['note']}</p>
  <figure class="hub-fig"><img src="/assets/voice/{img_name(lang)}.webp" width="1200" height="675" alt="{esc(c['fig_alt'])}" fetchpriority="high"></figure>
</header>

<section id="why">
  <div class="wrap">
    <h2>{c['why_h']}</h2>
    <p class="lead">{c['why_lead']}</p>
    <div class="stat-grid">{stats}</div>
    <p class="story">{c['story']}</p>
    <p class="src-note">{c['src_note']}</p>
  </div>
</section>

<section id="what">
  <div class="wrap">
    <h2>{c['what_h']}</h2>
    <div class="report-grid">
{what}</div>
  </div>
</section>

<section id="who">
  <div class="wrap">
    <h2>{c['who_h']}</h2>
    <div class="report-grid two">
{who}</div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <h2>{c['how_h']}</h2>
{how}  </div>
</section>

<section id="price">
  <div class="wrap">
    <h2>{c['price_h']}</h2>
    <div class="report-grid">
{price}</div>
    <p class="small-note">{c['price_note']}</p>
    <p style="margin:22px 0 0">{cta('price')}</p>
  </div>
</section>

<section class="honest">
  <div class="wrap">
    <h2>{c['honest_h']}</h2>
{honest}  </div>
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
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": lang,
         "dateModified": "2026-12-05", "isPartOf": {"@id": "https://aicoachalex.com/#website"}, "about": {"@id": url + "#service"},
         "author": {"@id": "https://aicoachalex.com/#alessandro"}},
        person,
        {"@type": "Service", "@id": url + "#service", "name": c["service"], "description": c["service_desc"],
         "serviceType": "AI receptionist and voice agent setup", "provider": {"@id": "https://aicoachalex.com/#alessandro"},
         "areaServed": ["Worldwide (online)", {"@type": "Country", "name": "Spain"}, {"@type": "Country", "name": "Italy"}],
         "availableLanguage": ["English", "Spanish", "Italian"],
         "offers": [{"@type": "Offer", "name": c["offer_names"][0], "price": "49", "priceCurrency": "EUR", "url": BOOK},
                    {"@type": "Offer", "name": c["offer_names"][1], "price": "250", "priceCurrency": "EUR", "url": BOOK}]},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in c["faq"]]}]}


def build(lang):
    c = C[lang]
    t = (ROOT / TEMPLATE[lang]).read_text()
    head, rest = t.split('<header class="hero wrap">', 1)
    _, foot = rest.split('<footer class="footer">', 1)
    # page URLs: hreflang, canonical, og:url, language switcher
    for l in ("en", "es", "it"):
        head = head.replace(TEMPLATE[l], PAGE[l])
    old_title = re.search(r"<title>(.*?)</title>", head).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    head = head.replace(old_title, esc(c["title"])).replace(old_desc, esc(c["desc"]))
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    person = next(n for n in json.loads(ld.group(1))["@graph"] if n["@type"] == "Person")
    head = head.replace(ld.group(1), json.dumps(jsonld(lang, person), ensure_ascii=False))
    head = head.replace("https://aicoachalex.com/ALEXAICOACH-SHAREv2.png", f"{BASE}assets/voice/{img_name(lang)}.jpg")  # JPG: LinkedIn/Facebook previews
    head = re.sub(r'<style id="impl-css">.*?</style>', lambda _: CSS, head, flags=re.S)
    # keep already-published guides
    out = ROOT / PAGE[lang]
    res = None
    if out.exists():
        m = re.search(r"<!-- RESOURCES:START -->.*?<!-- RESOURCES:END -->", out.read_text(), re.S)
        res = m.group(0) if m else None
    if not res:
        g = GUIDE[lang]
        res = (f'<!-- RESOURCES:START -->\n      <li><a href="{g[0]}">{esc(g[1])}</a> <span class="res-tag">{c["start"]}</span></li>\n'
               f'      <!-- RESOURCES:END -->')
    out.write_text(head + body(lang, res) + '<footer class="footer">' + foot)
    print("built", out.name, len(c["title"]), "title chars,", len(c["desc"]), "desc chars")


if __name__ == "__main__":
    for lang in ("en", "es", "it"):
        build(lang)
