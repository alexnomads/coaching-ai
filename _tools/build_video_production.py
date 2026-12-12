#!/usr/bin/env python3
"""Build the AI video production landing page in EN, ES and IT.

  python3 _tools/build_video_production.py

Pages: /ai-video-production.html, /produccion-video-ia.es.html, /produzione-video-ia.it.html
Shell (head tracking, site menu, footer, contact modal, nav JS) is taken from the AI implementation
partner page of the same language, so the page always matches the site template. The page body is
scoped under .vp with vp- classes so the template's own CSS never leaks in.
Source of the copy and figures: the AI video portfolio handoff (11 Dec 2026, figures in
data/FIGURES-AND-SOURCES.md). Do not change a figure, date or source line without a new check.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://aicoachalex.com"
BOOK = "https://alessandrocapezza.youcanbook.me/"
MODIFIED = "2026-12-11"
SLUG = {"en": "ai-video-production.html", "es": "produccion-video-ia.es.html", "it": "produzione-video-ia.it.html"}
TEMPLATE = {"en": "ai-implementation-partner-barcelona.html", "es": "automatizacion-procesos-ia-barcelona.es.html",
            "it": "partner-implementazione-ai.it.html"}
OG = "/assets/video-portfolio/og-ai-video-portfolio-en.jpg"
COURSE = "/ai-video-course-booking.html"
REPOS = {"en": "/blog/cinematic-ai-video-github-repos-code.html", "es": "/blog/video-cinematografico-ia-repos-github-codigo.es.html",
         "it": "/blog/video-cinematografici-ia-repo-github-codice.it.html"}
HIGGS = {"en": "/blog/how-to-use-higgsfield-make-money-ai-videos.html", "es": "/blog/como-usar-higgsfield-ganar-dinero-videos-ia.es.html",
         "it": "/blog/come-usare-higgsfield-guadagnare-video-ia.it.html"}
CASE = {"en": "/who-i-work-with/video-for-apps-and-media/", "es": "/es/con-quien-trabajo/video-para-apps-y-medios/",
        "it": "/it/con-chi-lavoro/video-per-app-e-media/"}
SHORTS = "https://www.youtube.com/@alexislimitless/shorts"
IG = "https://www.instagram.com/p/DgzdIG0DjK2/"
LOCALE = {"en": "en-GB", "es": "es-ES", "it": "it-IT"}

C = {
"en": dict(
 title="AI Video Production in 48 Hours | Barcelona and worldwide",
 desc="48 hour AI video production for companies and small businesses: story, avatar, edit and captions in English, Spanish and Italian. Barcelona and worldwide.",
 og_desc="48 hour video production. Real films, real numbers, one system, built in public from Barcelona.",
 eyebrow="48 hour AI video production · Barcelona and worldwide",
 h1='Brief me Monday morning. Your video is online <em>Wednesday</em>.',
 lead="I produce short business videos with AI in 48 hours: story, avatar, edit, captions, ready for YouTube and Instagram, in English, Spanish and Italian. No agency queue, no film crew, no credit bonfire. I run the same system on my own channel in public, and the numbers below prove it moves.",
 small="The 48 hour promise covers a standard short video up to 60 seconds, one concept, with your brief and brand assets in on Monday morning and approvals back the same day. The clock pauses while a decision waits with you. Bigger films get a dated plan on the first call.",
 chips=[("2212", "YouTube views · 28 days"), ("14150", "Instagram views · 28 days"), ("792", "views · last 48 hours")],
 chip_lang="<b>EN · ES · IT</b> one build, three languages",
 cta="Book the Diagnostic Call", quiet="See the work first",
 stage_alt="Montage of eight AI Coach Alex films", stage_tag="8 films · One system", stage_live="Film preview",
 tl_label="Your 48 hours", tl=[("Mon 09:00", "Brief and story locked"), ("Tue", "Stills, motion, voice"), ("Wed", "Captions, render, online")],
 ticker=["Story first", "Stills before animation", "Motion in code", "Zero overlap gate", "English · Spanish · Italian", "YouTube and Instagram"],
 speed=[("30 seconds, live", "The Higgsfield avatar explainer below went from brief to published Short in one production pass."),
        ("14 films, one week", "My current test week ships two films a day, English and Spanish, from one build each."),
        ("Change a word, render again", "Motion lives in code, so edits take minutes. A new price or headline never means a new production.")],
 film_eyebrow="The owner film · Competitor watch", film_h2='Monday, 08:00. The report is already <em>there</em>.',
 film_iframe="Monday 08:00: an AI competitor watch for business owners",
 film_p="A short film for owners who learn about competitors from their customers. Three 2D characters tell it: the Employee who researches by hand, the Boss who wants answers, and AI Coach Alex who hands over the system.",
 film_link="See the real engagement behind it",
 work_eyebrow="Start here · The avatar film", work_h2='One face, every <em>shot</em>.',
 work_iframe="Clone Yourself in Higgsfield AI. 30 seconds explainer",
 work_p=["<strong>The problem.</strong> Ask an AI video tool for your presenter twice and you get two different people. Brands cannot ship that.",
         "<strong>The fix.</strong> Train one identity first. Route one clones you with a Soul ID from 20 plus photos. Route two invents a character you own. Then every prompt keeps the same face.",
         "<strong>The result.</strong> This 30 second explainer, published 8 December 2026, holds 170 public views and counting, and it carries the full written guide on my blog."],
 work_link="Read the full Higgsfield guide", work_src="Source: YouTube public count, checked 11 December 2026",
 proof_eyebrow="Proof · 28 days, checked", proof_h2='Small base. Fast <em>movement</em>.',
 proof=[("2,212", "YouTube views in 28 days, up about 2,100 against the prior 28 days. The last 48 hours alone brought 792 views.", "YouTube Studio · 10 December 2026"),
        ("14,150", "Aggregated account level views from IG and FB in 28 days, against 3,608 in the prior 28 days. Viewers reached 8,534 accounts.", "Instagram insights · 11 December 2026"),
        ("440", "Profile visits in 28 days, against 49 in the prior 28 days. People find the work, then come to check who made it.", "Instagram insights · 11 December 2026")],
 bars_h3="Instagram views, prior 28 days against current 28 days", bars=[("Prior", "3,608"), ("Current", "14,150")],
 bars_small="Views from non followers: 12,805 of 13,939 views, 91.9 percent. Discovery carries the growth, not the follower base.",
 bars_src="Method: Instagram account insights, last 28 days against prior 28 days, checked 11 December 2026. Instagram counts Views including ads. No paid promotion ran on this account in the period shown.",
 how_eyebrow="How it works", how_h2='Four stations. One <em>system</em>.',
 how=[("1 · Story first", "Every film follows a five beat arc: normal, break, climb, turn, land. The ending gets decided before the first frame."),
      ("2 · Stills before animation", "Characters and scenes get approved as stills first. You reject a still for cents, not a finished clip for credits."),
      ("3 · Motion in code", "Camera moves, captions and cuts render from code. Change one word, render again. English, Spanish, Italian, vertical and horizontal come from one build."),
      ("4 · The quality gate", "A layout check must report zero overlapping or clipped text before render. Frames get checked at phone size. Nothing ships unverified.")],
 how_link="Read the full stack breakdown: 8 GitHub repos",
 how_link2='Selling video to clients? <a href="/blog/seedance-2-5-edit-extend-sell-video.html">Part 3 of my Seedance 2.5 guide: Edit, Extend and six client pipelines</a>.',
 show_eyebrow="Showcase", show_h2='Watch the <em>work</em>.',
 show=[("YouTube Shorts", "Six vertical films from my channel: avatars, career risk, owner systems. Built with the same workflow on this page.", SHORTS, "Watch on YouTube"),
       ("The carousel", "Nine animated slides on cinematic video without burning credits. The full repo breakdown lives on the blog.", IG, "Open on Instagram"),
       ("The course gallery", "Prompts you can watch before you copy, plus the model ranking I refresh every month.", COURSE, "Open the course page"),
       ("The full story", "How the 48 hour system grew my own channels: the numbers, where the growth leaked, and five moves to copy. With the video.", "/blog/grow-with-video-ai-video-production-48-hours.html", "Read the article")],
 client_eyebrow="Client proof", client_h2='Built for real <em>teams</em>.',
 clients=[("9s", "A split screen sponsor film for Terra Solida, a sustainable building materials company, shown to the CEO and approved in nine seconds. Two tools tested head to head.", "Terra Solida sponsor film"),
          ("550k", "Organic views for a GenLayer explainer built on an AI assisted video pipeline, with zero ad spend.", "GenLayer video"),
          ("7M", "YouTube views across 1,300 plus videos produced for BlueStacks and Game.tv.", "BlueStacks and Game.tv video"),
          ("8.4%", "Engagement rate for Qubit Wallet: brand and go to market video from scratch, with 500 plus beta testers.", "Qubit Wallet video")],
 case_line='In progress now: video for a football analytics app with a 100K+ subscriber YouTube channel. <a href="{case}">Read the anonymised case</a>.',
 two_eyebrow="Two ways to work with me", two_h2='Have it built, or learn to build <em>it</em>.',
 two=["<strong>Done with you.</strong> I set the video system up inside your accounts: story, characters, motion, quality gate, publishing rhythm. Your team keeps the system.",
      "<strong>Learn it.</strong> The AI VideoGen course walks the six stations on your own project, one session at a time."],
 two_course="See the course",
 faq_eyebrow="Questions owners ask", faq_h2='Before you <em>book</em>.',
 faq=[("How fast is fast?", "48 hours for a standard short video: brief Monday morning, stills and motion approved Tuesday, captions and render Wednesday, online the same day. The clock pauses while an approval waits with you, and your first film gets its exact dates on the Diagnostic Call."),
      ("What does a first film cost?", "The Diagnostic Call maps your first film, the stack and the budget before you spend on generation."),
      ("Which languages?", "English, Spanish and Italian from one build. Italian is my native language, Spanish and English are my working languages every day, so your film sounds native in all three."),
      ("Who owns the output?", "You do. The system, the prompts and the renders live in your accounts."),
      ("What do you need from me?", "One product or process to feature, your logo and colours, and thirty minutes of decisions.")],
 foot_note="AI Coach Alex · Alessandro Capezza · Barcelona. Figures on this page carry their source and date, and get refreshed monthly. Instagram counts Views including ads. No paid promotion ran on this account in the period shown.",
 foot_links=[(COURSE, "AI VideoGen course"), ("REPOS", "Cinematic AI video repos"), (SHORTS, "YouTube Shorts"), (IG, "Instagram carousel")],
 svc_name="AI video production in 48 hours", svc_type="AI video production",
 crumb="AI Video Production", home="Home"),

"es": dict(
 title="Producción de vídeo con IA en 48 horas | Barcelona y todo el mundo",
 desc="Producción de vídeo con IA en 48 horas para empresas y pymes: historia, avatar, edición y subtítulos en inglés, español e italiano. Barcelona y online.",
 og_desc="Producción de vídeo en 48 horas. Películas reales, números reales, un solo sistema, construido en público desde Barcelona.",
 eyebrow="Producción de vídeo con IA en 48 horas · Barcelona y todo el mundo",
 h1='Mándame el brief el lunes por la mañana. Tu vídeo está online el <em>miércoles</em>.',
 lead="Produzco vídeos cortos de empresa con IA en 48 horas: historia, avatar, edición y subtítulos, listos para YouTube e Instagram, en inglés, español e italiano. Sin colas de agencia, sin equipo de rodaje, sin quemar créditos. Uso el mismo sistema en mi propio canal, en público, y los números de abajo demuestran que funciona.",
 small="La promesa de 48 horas cubre un vídeo corto estándar de hasta 60 segundos, una sola idea, con tu brief y los recursos de marca entregados el lunes por la mañana y las aprobaciones devueltas el mismo día. El reloj se para mientras una decisión espera de tu lado. Las películas más grandes reciben un plan con fechas en la primera llamada.",
 chips=[("2212", "visualizaciones en YouTube · 28 días"), ("14150", "visualizaciones en Instagram · 28 días"), ("792", "visualizaciones · últimas 48 horas")],
 chip_lang="<b>EN · ES · IT</b> una construcción, tres idiomas",
 cta="Reservar la llamada de diagnóstico", quiet="Ver el trabajo primero",
 stage_alt="Montaje de ocho películas de AI Coach Alex", stage_tag="8 películas · Un sistema", stage_live="Avance",
 tl_label="Tus 48 horas", tl=[("Lun 09:00", "Brief e historia cerrados"), ("Mar", "Imágenes, movimiento, voz"), ("Mié", "Subtítulos, render, online")],
 ticker=["Primero la historia", "Imágenes fijas antes de animar", "Movimiento en código", "Control sin solapamientos", "Inglés · Español · Italiano", "YouTube e Instagram"],
 speed=[("30 segundos, publicado", "El vídeo explicativo con avatar de Higgsfield de abajo pasó del brief a un Short publicado en una sola pasada de producción."),
        ("14 películas, una semana", "Mi semana de prueba actual saca dos películas al día, en inglés y en español, cada una desde una sola construcción."),
        ("Cambia una palabra, renderiza otra vez", "El movimiento vive en código, así que los cambios llevan minutos. Un precio o un titular nuevo nunca significa una producción nueva.")],
 film_eyebrow="La película para dueños · Vigilancia de competidores", film_h2='Lunes, 08:00. El informe ya está <em>ahí</em>.',
 film_iframe="Lunes 08:00: vigilancia de competidores con IA para dueños de negocio",
 film_p="Una película corta para dueños que se enteran de lo que hace la competencia por sus clientes. La cuentan tres personajes 2D: el Empleado que investiga a mano, el Jefe que quiere respuestas y AI Coach Alex, que entrega el sistema.",
 film_link="Ver el caso real detrás (en inglés)",
 work_eyebrow="Empieza aquí · La película con avatar", work_h2='Una cara, en cada <em>plano</em>.',
 work_iframe="Clónate en Higgsfield AI. Explicación de 30 segundos",
 work_p=["<strong>El problema.</strong> Pide dos veces tu presentador a una herramienta de vídeo con IA y obtienes dos personas distintas. Una marca no puede publicar eso.",
         "<strong>La solución.</strong> Primero se entrena una identidad. La vía uno te clona con un Soul ID a partir de más de 20 fotos. La vía dos crea un personaje que es tuyo. Después cada prompt mantiene la misma cara.",
         "<strong>El resultado.</strong> Esta explicación de 30 segundos, publicada el 8 de diciembre de 2026, suma 170 visualizaciones públicas y sigue creciendo, y lleva a la guía completa escrita en mi blog."],
 work_link="Leer la guía completa de Higgsfield", work_src="Fuente: contador público de YouTube, revisado el 11 de diciembre de 2026",
 proof_eyebrow="Pruebas · 28 días, revisadas", proof_h2='Base pequeña. Movimiento <em>rápido</em>.',
 proof=[("2.212", "Visualizaciones en YouTube en 28 días, unas 2.100 más que en los 28 días anteriores. Solo las últimas 48 horas trajeron 792 visualizaciones.", "YouTube Studio · 10 de diciembre de 2026"),
        ("14.150", "Visualizaciones agregadas de la cuenta en IG y FB en 28 días, frente a 3.608 en los 28 días anteriores. Los espectadores llegaron a 8.534 cuentas.", "Estadísticas de Instagram · 11 de diciembre de 2026"),
        ("440", "Visitas al perfil en 28 días, frente a 49 en los 28 días anteriores. La gente encuentra el trabajo y luego viene a ver quién lo hizo.", "Estadísticas de Instagram · 11 de diciembre de 2026")],
 bars_h3="Visualizaciones en Instagram, 28 días anteriores frente a los 28 días actuales", bars=[("Antes", "3.608"), ("Ahora", "14.150")],
 bars_small="Visualizaciones de no seguidores: 12.805 de 13.939, el 91,9 por ciento. El crecimiento viene del descubrimiento, no de la base de seguidores.",
 bars_src="Método: estadísticas de la cuenta de Instagram, últimos 28 días frente a los 28 anteriores, revisado el 11 de diciembre de 2026. Instagram cuenta las visualizaciones incluyendo anuncios. En el periodo mostrado no hubo promoción de pago en esta cuenta.",
 how_eyebrow="Cómo funciona", how_h2='Cuatro estaciones. Un <em>sistema</em>.',
 how=[("1 · Primero la historia", "Cada película sigue un arco de cinco tiempos: normalidad, ruptura, subida, giro, aterrizaje. El final se decide antes del primer fotograma."),
      ("2 · Imágenes fijas antes de animar", "Personajes y escenas se aprueban primero como imágenes fijas. Rechazas una imagen por céntimos, no un clip terminado por créditos."),
      ("3 · Movimiento en código", "Movimientos de cámara, subtítulos y cortes se renderizan desde código. Cambia una palabra y renderiza otra vez. Inglés, español, italiano, vertical y horizontal salen de una sola construcción."),
      ("4 · El control de calidad", "Una comprobación de diseño debe informar de cero textos solapados o recortados antes del render. Los fotogramas se revisan a tamaño de móvil. Nada sale sin verificar.")],
 how_link="Leer el desglose completo de la pila: 8 repos de GitHub",
 show_eyebrow="Escaparate", show_h2='Mira el <em>trabajo</em>.',
 show=[("YouTube Shorts", "Seis películas verticales de mi canal: avatares, riesgo profesional, sistemas para dueños. Hechas con el mismo flujo de esta página.", SHORTS, "Ver en YouTube"),
       ("El carrusel", "Nueve diapositivas animadas sobre vídeo cinematográfico sin quemar créditos. El desglose completo de los repos está en el blog.", IG, "Abrir en Instagram"),
       ("La galería del curso", "Prompts que puedes ver antes de copiar, más la clasificación de modelos que actualizo cada mes.", COURSE, "Abrir la página del curso"),
       ("La historia completa", "Cómo el sistema de 48 horas hizo crecer mis canales: los números, dónde se perdió el crecimiento y cinco movimientos para copiar. Con el vídeo.", "/blog/crecer-con-video-produccion-video-ia-48-horas.es.html", "Leer el artículo")],
 client_eyebrow="Pruebas con clientes", client_h2='Hecho para equipos <em>reales</em>.',
 clients=[("9s", "Una película de patrocinio en pantalla dividida para Terra Solida, empresa de materiales de construcción sostenibles, mostrada al CEO y aprobada en nueve segundos. Dos herramientas probadas cara a cara.", "Película de patrocinio de Terra Solida"),
          ("550k", "Visualizaciones orgánicas para un vídeo explicativo de GenLayer hecho con un pipeline de vídeo asistido por IA, sin gasto en anuncios.", "Vídeo de GenLayer"),
          ("7M", "Visualizaciones en YouTube en más de 1.300 vídeos producidos para BlueStacks y Game.tv.", "Vídeo de BlueStacks y Game.tv"),
          ("8,4%", "Tasa de interacción para Qubit Wallet: vídeo de marca y de lanzamiento desde cero, con más de 500 beta testers.", "Vídeo de Qubit Wallet")],
 case_line='En marcha ahora: vídeo para una app de análisis de fútbol con un canal de YouTube de más de 100.000 suscriptores. <a href="{case}">Leer el caso anónimo</a>.',
 two_eyebrow="Dos formas de trabajar conmigo", two_h2='Que te lo construya, o aprende a <em>hacerlo</em>.',
 two=["<strong>Hecho contigo.</strong> Monto el sistema de vídeo dentro de tus cuentas: historia, personajes, movimiento, control de calidad, ritmo de publicación. El sistema se queda en tu equipo.",
      "<strong>Apréndelo.</strong> El curso AI VideoGen recorre las seis estaciones sobre tu propio proyecto, una sesión cada vez."],
 two_course="Ver el curso",
 faq_eyebrow="Lo que preguntan los dueños", faq_h2='Antes de <em>reservar</em>.',
 faq=[("¿Qué significa rápido?", "48 horas para un vídeo corto estándar: brief el lunes por la mañana, imágenes y movimiento aprobados el martes, subtítulos y render el miércoles, online ese mismo día. El reloj se para mientras una aprobación espera de tu lado, y tu primera película recibe sus fechas exactas en la llamada de diagnóstico."),
      ("¿Cuánto cuesta una primera película?", "La llamada de diagnóstico define tu primera película, la pila y el presupuesto antes de gastar en generación."),
      ("¿En qué idiomas?", "Inglés, español e italiano desde una sola construcción. El italiano es mi lengua materna, el español y el inglés son mis idiomas de trabajo de cada día, así que tu película suena nativa en los tres."),
      ("¿De quién es el resultado?", "Tuyo. El sistema, los prompts y los renders viven en tus cuentas."),
      ("¿Qué necesitas de mí?", "Un producto o proceso que mostrar, tu logo y tus colores, y treinta minutos de decisiones.")],
 foot_note="AI Coach Alex · Alessandro Capezza · Barcelona. Las cifras de esta página llevan su fuente y su fecha, y se actualizan cada mes. Instagram cuenta las visualizaciones incluyendo anuncios. En el periodo mostrado no hubo promoción de pago en esta cuenta.",
 foot_links=[(COURSE, "Curso AI VideoGen"), ("REPOS", "Repos de vídeo cinematográfico con IA"), (SHORTS, "YouTube Shorts"), (IG, "Carrusel de Instagram")],
 svc_name="Producción de vídeo con IA en 48 horas", svc_type="Producción de vídeo con IA",
 crumb="Producción de vídeo con IA", home="Inicio"),

"it": dict(
 title="Produzione video con IA in 48 ore | Barcellona e nel mondo",
 desc="Produzione video con IA in 48 ore per aziende e piccole imprese: storia, avatar, montaggio e sottotitoli in inglese, spagnolo e italiano. Barcellona e online.",
 og_desc="Produzione video in 48 ore. Film veri, numeri veri, un unico sistema, costruito in pubblico da Barcellona.",
 eyebrow="Produzione video con IA in 48 ore · Barcellona e nel mondo",
 h1='Mandami il brief lunedì mattina. Il tuo video è online <em>mercoledì</em>.',
 lead="Produco brevi video aziendali con l'IA in 48 ore: storia, avatar, montaggio e sottotitoli, pronti per YouTube e Instagram, in inglese, spagnolo e italiano. Niente code da agenzia, niente troupe, niente crediti bruciati. Uso lo stesso sistema sul mio canale, in pubblico, e i numeri qui sotto dimostrano che funziona.",
 small="La promessa delle 48 ore copre un video breve standard fino a 60 secondi, un solo concetto, con brief e materiali del brand consegnati lunedì mattina e approvazioni restituite in giornata. L'orologio si ferma mentre una decisione aspetta da parte tua. I film più grandi ricevono un piano con date alla prima chiamata.",
 chips=[("2212", "visualizzazioni YouTube · 28 giorni"), ("14150", "visualizzazioni Instagram · 28 giorni"), ("792", "visualizzazioni · ultime 48 ore")],
 chip_lang="<b>EN · ES · IT</b> una build, tre lingue",
 cta="Prenota la chiamata diagnostica", quiet="Guarda prima il lavoro",
 stage_alt="Montaggio di otto film di AI Coach Alex", stage_tag="8 film · Un sistema", stage_live="Anteprima",
 tl_label="Le tue 48 ore", tl=[("Lun 09:00", "Brief e storia fissati"), ("Mar", "Immagini, movimento, voce"), ("Mer", "Sottotitoli, render, online")],
 ticker=["Prima la storia", "Immagini fisse prima dell'animazione", "Movimento in codice", "Zero sovrapposizioni", "Inglese · Spagnolo · Italiano", "YouTube e Instagram"],
 speed=[("30 secondi, online", "Il video esplicativo con avatar di Higgsfield qui sotto è passato dal brief a uno Short pubblicato in un solo passaggio di produzione."),
        ("14 film, una settimana", "La mia settimana di test attuale produce due film al giorno, in inglese e spagnolo, ciascuno da un'unica build."),
        ("Cambi una parola, renderizzi di nuovo", "Il movimento vive nel codice, quindi le modifiche richiedono minuti. Un nuovo prezzo o un nuovo titolo non significano mai una nuova produzione.")],
 film_eyebrow="Il film per imprenditori · Monitoraggio dei concorrenti", film_h2='Lunedì, 08:00. Il report è già <em>lì</em>.',
 film_iframe="Lunedì 08:00: monitoraggio dei concorrenti con l'IA per imprenditori",
 film_p="Un film breve per imprenditori che scoprono cosa fanno i concorrenti dai propri clienti. Lo raccontano tre personaggi 2D: il Dipendente che cerca a mano, il Capo che vuole risposte e AI Coach Alex, che consegna il sistema.",
 film_link="Guarda il caso reale dietro al film (in inglese)",
 work_eyebrow="Inizia da qui · Il film con avatar", work_h2='Un volto, in ogni <em>inquadratura</em>.',
 work_iframe="Clonati in Higgsfield AI. Spiegazione in 30 secondi",
 work_p=["<strong>Il problema.</strong> Chiedi due volte il tuo presentatore a uno strumento video IA e ottieni due persone diverse. Un brand non può pubblicarlo.",
         "<strong>La soluzione.</strong> Prima si addestra un'identità. La prima strada ti clona con un Soul ID da oltre 20 foto. La seconda inventa un personaggio di tua proprietà. Poi ogni prompt mantiene lo stesso volto.",
         "<strong>Il risultato.</strong> Questa spiegazione di 30 secondi, pubblicata l'8 dicembre 2026, conta 170 visualizzazioni pubbliche e continua a crescere, e porta alla guida completa sul mio blog."],
 work_link="Leggi la guida completa a Higgsfield", work_src="Fonte: contatore pubblico di YouTube, controllato l'11 dicembre 2026",
 proof_eyebrow="Prove · 28 giorni, verificate", proof_h2='Base piccola. Movimento <em>veloce</em>.',
 proof=[("2.212", "Visualizzazioni YouTube in 28 giorni, circa 2.100 in più rispetto ai 28 giorni precedenti. Le sole ultime 48 ore hanno portato 792 visualizzazioni.", "YouTube Studio · 10 dicembre 2026"),
        ("14.150", "Visualizzazioni aggregate dell'account su IG e FB in 28 giorni, contro 3.608 nei 28 giorni precedenti. Gli spettatori hanno raggiunto 8.534 account.", "Insights di Instagram · 11 dicembre 2026"),
        ("440", "Visite al profilo in 28 giorni, contro 49 nei 28 giorni precedenti. Le persone trovano il lavoro e poi vengono a vedere chi l'ha fatto.", "Insights di Instagram · 11 dicembre 2026")],
 bars_h3="Visualizzazioni Instagram, 28 giorni precedenti contro gli ultimi 28 giorni", bars=[("Prima", "3.608"), ("Ora", "14.150")],
 bars_small="Visualizzazioni da non follower: 12.805 su 13.939, il 91,9 per cento. La crescita arriva dalla scoperta, non dalla base di follower.",
 bars_src="Metodo: insights dell'account Instagram, ultimi 28 giorni contro i 28 precedenti, controllato l'11 dicembre 2026. Instagram conta le visualizzazioni includendo le inserzioni. Nel periodo indicato non è stata fatta alcuna promozione a pagamento su questo account.",
 how_eyebrow="Come funziona", how_h2='Quattro stazioni. Un <em>sistema</em>.',
 how=[("1 · Prima la storia", "Ogni film segue un arco in cinque battute: normalità, rottura, salita, svolta, atterraggio. Il finale si decide prima del primo fotogramma."),
      ("2 · Immagini fisse prima dell'animazione", "Personaggi e scene si approvano prima come immagini fisse. Scarti un'immagine per pochi centesimi, non un clip finito per crediti."),
      ("3 · Movimento in codice", "Movimenti di camera, sottotitoli e tagli si renderizzano dal codice. Cambi una parola e renderizzi di nuovo. Inglese, spagnolo, italiano, verticale e orizzontale escono da un'unica build."),
      ("4 · Il controllo qualità", "Un controllo di layout deve segnalare zero testi sovrapposti o tagliati prima del render. I fotogrammi si controllano a dimensione telefono. Niente esce senza verifica.")],
 how_link="Leggi l'analisi completa dello stack: 8 repo GitHub",
 show_eyebrow="Vetrina", show_h2='Guarda il <em>lavoro</em>.',
 show=[("YouTube Shorts", "Sei film verticali dal mio canale: avatar, rischio di carriera, sistemi per imprenditori. Fatti con lo stesso flusso di questa pagina.", SHORTS, "Guarda su YouTube"),
       ("Il carosello", "Nove slide animate sui video cinematografici senza bruciare crediti. L'analisi completa dei repo è sul blog.", IG, "Apri su Instagram"),
       ("La galleria del corso", "Prompt che puoi guardare prima di copiarli, più la classifica dei modelli che aggiorno ogni mese.", COURSE, "Apri la pagina del corso"),
       ("La storia completa", "Come il sistema da 48 ore ha fatto crescere i miei canali: i numeri, dove la crescita si è persa e cinque mosse da copiare. Con il video.", "/blog/crescere-con-i-video-produzione-video-ia-48-ore.it.html", "Leggi l'articolo")],
 client_eyebrow="Prove con i clienti", client_h2='Fatto per team <em>veri</em>.',
 clients=[("9s", "Un film sponsor in split screen per Terra Solida, azienda di materiali edili sostenibili, mostrato al CEO e approvato in nove secondi. Due strumenti testati a confronto.", "Film sponsor di Terra Solida"),
          ("550k", "Visualizzazioni organiche per un video esplicativo di GenLayer costruito con una pipeline video assistita dall'IA, senza spesa pubblicitaria.", "Video di GenLayer"),
          ("7M", "Visualizzazioni YouTube su oltre 1.300 video prodotti per BlueStacks e Game.tv.", "Video di BlueStacks e Game.tv"),
          ("8,4%", "Tasso di engagement per Qubit Wallet: video di brand e di lancio da zero, con oltre 500 beta tester.", "Video di Qubit Wallet")],
 case_line='In corso adesso: video per un\'app di analisi calcistica con un canale YouTube da oltre 100.000 iscritti. <a href="{case}">Leggi il caso anonimo</a>.',
 two_eyebrow="Due modi di lavorare con me", two_h2='Fattelo costruire, o impara a <em>farlo</em>.',
 two=["<strong>Fatto con te.</strong> Imposto il sistema video dentro i tuoi account: storia, personaggi, movimento, controllo qualità, ritmo di pubblicazione. Il sistema resta al tuo team.",
      "<strong>Imparalo.</strong> Il corso AI VideoGen percorre le sei stazioni sul tuo progetto, una sessione alla volta."],
 two_course="Vedi il corso",
 faq_eyebrow="Le domande degli imprenditori", faq_h2='Prima di <em>prenotare</em>.',
 faq=[("Quanto è veloce?", "48 ore per un video breve standard: brief lunedì mattina, immagini e movimento approvati martedì, sottotitoli e render mercoledì, online in giornata. L'orologio si ferma mentre un'approvazione aspetta da parte tua, e il tuo primo film riceve le date esatte nella chiamata diagnostica."),
      ("Quanto costa un primo film?", "La chiamata diagnostica definisce il tuo primo film, lo stack e il budget prima di spendere in generazione."),
      ("In quali lingue?", "Inglese, spagnolo e italiano da un'unica build. L'italiano è la mia lingua madre, spagnolo e inglese sono le mie lingue di lavoro di ogni giorno, così il tuo film suona nativo in tutte e tre."),
      ("Di chi è il risultato?", "Tuo. Il sistema, i prompt e i render vivono nei tuoi account."),
      ("Cosa ti serve da me?", "Un prodotto o un processo da mostrare, il tuo logo e i tuoi colori, e trenta minuti di decisioni.")],
 foot_note="AI Coach Alex · Alessandro Capezza · Barcellona. Le cifre di questa pagina riportano fonte e data, e vengono aggiornate ogni mese. Instagram conta le visualizzazioni includendo le inserzioni. Nel periodo indicato non è stata fatta alcuna promozione a pagamento su questo account.",
 foot_links=[(COURSE, "Corso AI VideoGen"), ("REPOS", "Repo per video cinematografici con IA"), (SHORTS, "YouTube Shorts"), (IG, "Carosello Instagram")],
 svc_name="Produzione video con IA in 48 ore", svc_type="Produzione video con IA",
 crumb="Produzione video con IA", home="Home"),
}

import video_cards  # noqa: E402
CSS = """<style id="vp-css">
.vp{--cream:#f8f6f1;--ink:#0d0c0a;--lime:#9fe870;--deep:#163300;--moss:#3d6b22;--line:#e3ded2;--card:#fffdf8;background:var(--cream);color:var(--ink);font-family:"Instrument Sans",system-ui,sans-serif;font-size:17px;line-height:1.55}
.vp *{box-sizing:border-box}
.vp .vp-wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.vp .vp-eyebrow{font-family:"IBM Plex Mono",monospace;text-transform:uppercase;letter-spacing:.12em;font-size:12px;color:var(--moss);margin:0 0 14px}
.vp h1,.vp h2,.vp h3{font-family:Fraunces,serif;font-weight:900;line-height:1.08;margin:0 0 16px;letter-spacing:-.01em;color:inherit}
.vp h1{font-size:clamp(36px,6vw,64px)}
.vp h2{font-size:clamp(28px,4vw,44px)}
.vp h3{font-size:22px}
.vp em{color:var(--moss)}
.vp p{margin:0 0 14px;max-width:62ch}
.vp .vp-sec{padding:64px 0;border-top:1px solid var(--line)}
.vp .vp-hero{padding:56px 0 56px}
.vp .vp-chips{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0}
.vp .vp-chip{font-family:"IBM Plex Mono",monospace;font-size:12px;text-transform:uppercase;letter-spacing:.06em;border:1px solid var(--ink);border-radius:999px;padding:8px 14px;background:var(--card)}
.vp .vp-chip b{font-size:15px}
.vp .vp-cta{display:inline-block;background:var(--lime);color:var(--deep);font-weight:700;border:1px solid var(--deep);border-radius:999px;padding:14px 26px;text-decoration:none}
.vp .vp-cta:hover{background:#b3f08c}
.vp .vp-quiet{color:var(--ink);margin-left:16px}
.vp .vp-grid{display:grid;gap:20px}
.vp .vp-cols2{grid-template-columns:1fr 1fr}
.vp .vp-cols3{grid-template-columns:repeat(3,1fr)}
.vp .vp-cols4{grid-template-columns:repeat(2,1fr)}
@media(min-width:1000px){.vp .vp-cols4{grid-template-columns:repeat(4,1fr)}}
@media(max-width:820px){.vp .vp-cols2,.vp .vp-cols3,.vp .vp-cols4{grid-template-columns:1fr}}
.vp .vp-card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px}
.vp .vc-grid{margin-top:24px}
.vp .vc-title{font-size:17px}
.vp .vp-deep{background:var(--deep);color:#f2f7e9;border-radius:14px;padding:28px}
.vp .vp-deep em{color:var(--lime)}
.vp .vp-video{position:relative;width:100%;aspect-ratio:16/9;background:#111;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
.vp .vp-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vp .vp-vertical{aspect-ratio:9/16;max-width:340px;margin:0 auto}
.vp .vp-bar-row{display:grid;grid-template-columns:110px 1fr 90px;gap:12px;align-items:center;margin:10px 0;font-size:14px}
.vp .vp-bar{height:16px;background:#eee7d8;border-radius:8px;overflow:hidden}
.vp .vp-bar i{display:block;height:100%;background:var(--lime);border-right:2px solid var(--deep)}
.vp .vp-big{font-family:Fraunces,serif;font-weight:900;font-size:40px;line-height:1;margin-bottom:10px}
.vp .vp-small{font-size:13px;color:#5c574c}
.vp .vp-src{font-family:"IBM Plex Mono",monospace;font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--moss);margin-top:10px}
.vp a{color:var(--moss)}
.vp .vp-deep a.vp-light{color:var(--lime);margin-left:14px}
.vp ul.vp-faq{margin:0 0 24px;padding-left:20px}
.vp ul.vp-faq li{margin:10px 0;max-width:70ch}
.vp .vp-hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:36px;align-items:center}
@media(max-width:900px){.vp .vp-hero-grid{grid-template-columns:1fr}}
.vp .vp-stage{position:relative;border:1px solid var(--deep);border-radius:14px;overflow:hidden;background:#101408;box-shadow:10px 10px 0 var(--lime)}
.vp .vp-stage video{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.vp .vp-stage-tag{position:absolute;top:12px;left:12px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;background:var(--lime);color:var(--deep);border-radius:999px;padding:6px 12px}
.vp .vp-stage-live{position:absolute;top:12px;right:12px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;background:rgba(13,12,10,.75);color:#fff;border-radius:999px;padding:6px 12px}
.vp .vp-stage-live i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--lime);margin-right:6px;animation:vpPulse 1.4s infinite}
@keyframes vpPulse{0%,100%{opacity:1}50%{opacity:.25}}
.vp .vp-timeline{margin-top:22px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
.vp .vp-track{position:relative;height:8px;background:#eee7d8;border-radius:99px;margin:14px 4px 10px}
.vp .vp-fill{position:absolute;left:0;top:0;height:100%;width:0;background:var(--lime);border-right:3px solid var(--deep);border-radius:99px;animation:vpFill 5s ease forwards}
@keyframes vpFill{to{width:100%}}
.vp .vp-stops{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center}
.vp .vp-stop b{font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.08em;text-transform:uppercase;display:block}
.vp .vp-stop span{font-size:13px;color:#5c574c}
.vp .vp-ticker{overflow:hidden;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:40px;padding:10px 0}
.vp .vp-ticker div{display:flex;gap:34px;white-space:nowrap;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;animation:vpTick 22s linear infinite}
@keyframes vpTick{to{transform:translateX(-50%)}}
.vp .vp-client video{display:block;width:100%;aspect-ratio:9/16;max-height:300px;object-fit:cover;border-radius:10px;background:#111;margin-bottom:14px}
.vp .vp-client .vp-video{margin-bottom:14px;border-radius:10px}
.vp .vp-note{margin-top:22px}
@media(prefers-reduced-motion:reduce){.vp .vp-fill,.vp .vp-ticker div,.vp .vp-stage-live i{animation:none}.vp .vp-fill{width:100%}}
"""+video_cards.CSS+"""</style>"""

JS = """<script id="vp-js">
(function(){var loc=document.documentElement.getAttribute('data-locale')||'en-GB';
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function fmt(n){return Math.round(n).toLocaleString(loc,{useGrouping:'always'});}
document.querySelectorAll('[data-count]').forEach(function(el){var target=+el.dataset.count,start=null;
 if(reduce){el.textContent=fmt(target);return;}
 function step(ts){if(!start)start=ts;var p=Math.min((ts-start)/1400,1);el.textContent=fmt(target*p);if(p<1)requestAnimationFrame(step);}
 requestAnimationFrame(step);});
var vids=document.querySelectorAll('video[data-src]');
function load(v){if(!v.src){v.src=v.getAttribute('data-src');var p=v.play();if(p&&p.catch)p.catch(function(){});}}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){load(e.target);io.unobserve(e.target);}});},{rootMargin:'200px'});
 vids.forEach(function(v){io.observe(v);});}else{vids.forEach(load);}
})();
</script>"""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,900&family=IBM+Plex+Mono:wght@500;600&family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'

CLIENT_MEDIA = [
    '<div class="vp-video"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/3l9rlgDepsg" title="{t}" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>',
    '<video muted loop playsinline preload="none" data-src="/assets/genlayer-video.mp4" aria-label="{t}"></video>',
    '<video muted loop playsinline preload="none" data-src="/assets/gametv-video.mp4" aria-label="{t}"></video>',
    '<video muted loop playsinline preload="none" poster="/assets/ai-crypto-gtm/qubit-video-poster.webp" data-src="/assets/qubit-video.mp4" aria-label="{t}"></video>',
]


GUIDES = {
 "en": ("Learn the system", 'Everything I have written on AI <em>video</em>.', "The tools, the costs and the workflow behind the 48 hour promise. Free to read."),
 "es": ("Aprende el sistema", 'Todo lo que he escrito sobre vídeo con <em>IA</em>.', "Las herramientas, los costes y el flujo detrás de la promesa de 48 horas. Gratis."),
 "it": ("Impara il sistema", "Tutto ciò che ho scritto sul video con l'<em>IA</em>.", "Gli strumenti, i costi e il flusso dietro la promessa delle 48 ore. Gratis."),
}


def e(s):
    return html.escape(s, quote=True)


def body(lang):
    c = C[lang]
    book = lambda pos: f'<a class="vp-cta" href="{BOOK}" target="_blank" rel="noopener" data-cta="video-production-{pos}-book">{c["cta"]}</a>'
    chips = "".join(f'<span class="vp-chip"><b data-count="{n}">0</b> {t}</span>' for n, t in c["chips"]) + f'<span class="vp-chip">{c["chip_lang"]}</span>'
    stops = "".join(f'<div class="vp-stop"><b>{a}</b><span>{b}</span></div>' for a, b in c["tl"])
    tick = "".join(f"<span>{t}</span>" for t in c["ticker"] * 2)
    speed = "".join(f'<div class="vp-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in c["speed"])
    work = "".join(f"<p>{p}</p>" for p in c["work_p"])
    proof = "".join(f'<div class="vp-card"><p class="vp-big">{n}</p><p>{t}</p><p class="vp-src">{s}</p></div>' for n, t, s in c["proof"])
    bars = "".join(f'<div class="vp-bar-row"><span>{a}</span><div class="vp-bar"><i style="width:{w}%"></i></div><span>{b}</span></div>'
                   for (a, b), w in zip(c["bars"], (25, 100)))
    how = "".join(f'<div class="vp-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in c["how"])
    show = "".join(f'<div class="vp-card"><h3>{a}</h3><p>{b}</p><p><a href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f'>{l}</a></p></div>'
                   for a, b, u, l in c["show"])
    case_txt = {"en": "Read the case", "es": "Leer el caso (en inglés)", "it": "Leggi il caso (in inglese)"}[lang]
    clients = "".join(f'<div class="vp-card vp-client">{m.format(t=e(t))}<p class="vp-big">{n}</p><p>{d}</p>'
                      + (f'<p><a href="/case-studies/terra-solida.html">{case_txt}</a></p>' if i == 0 else "") + '</div>'
                      for i, ((n, d, t), m) in enumerate(zip(c["clients"], CLIENT_MEDIA)))
    two = "".join(f"<p>{p}</p>" for p in c["two"])
    faq = "".join(f"<li><strong>{q}</strong> {a}</li>" for q, a in c["faq"])
    flinks = " · ".join(f'<a href="{REPOS[lang] if u == "REPOS" else u}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f'>{t}</a>' for u, t in c["foot_links"])
    return f"""<main class="vp">
<header class="vp-hero"><div class="vp-wrap">
<div class="vp-hero-grid">
<div>
<p class="vp-eyebrow">{c['eyebrow']}</p>
<h1>{c['h1']}</h1>
<p>{c['lead']}</p>
<p class="vp-small">{c['small']}</p>
<div class="vp-chips">{chips}</div>
{book('hero')}
<a class="vp-quiet" href="#work">{c['quiet']}</a>
</div>
<div>
<div class="vp-stage">
<video autoplay muted loop playsinline preload="metadata" poster="/assets/video-portfolio/hero-montage-poster.jpg" src="/assets/video-portfolio/hero-montage.mp4" aria-label="{e(c['stage_alt'])}"></video>
<span class="vp-stage-tag">{c['stage_tag']}</span>
<span class="vp-stage-live"><i></i>{c['stage_live']}</span>
</div>
<div class="vp-timeline">
<p class="vp-eyebrow" style="margin:0">{c['tl_label']}</p>
<div class="vp-track"><div class="vp-fill"></div></div>
<div class="vp-stops">{stops}</div>
</div>
</div>
</div>
<div class="vp-ticker" aria-hidden="true"><div>{tick}</div></div>
<div class="vp-grid vp-cols3" style="margin-top:34px">{speed}</div>
</div></header>

<section class="vp-sec" id="work"><div class="vp-wrap">
<p class="vp-eyebrow">{c['work_eyebrow']}</p>
<h2>{c['work_h2']}</h2>
<div class="vp-grid vp-cols2">
<div class="vp-video vp-vertical"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/QtFsz9xwusQ" title="{e(c['work_iframe'])}" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<div>
{work}
<p><a href="{HIGGS[lang]}">{c['work_link']}</a></p>
<p class="vp-src">{c['work_src']}</p>
</div></div></div></section>

<section class="vp-sec" id="film"><div class="vp-wrap">
<p class="vp-eyebrow">{c['film_eyebrow']}</p>
<h2>{c['film_h2']}</h2>
<div class="vp-video"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/HuETAYYIsig" title="{e(c['film_iframe'])}" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<p style="margin-top:16px">{c['film_p']}</p>
<p><a href="/use-cases/ai-competitor-market-watch.html">{c['film_link']}</a></p>
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-eyebrow">{c['proof_eyebrow']}</p>
<h2>{c['proof_h2']}</h2>
<div class="vp-grid vp-cols3">{proof}</div>
<div class="vp-card" style="margin-top:20px">
<h3>{c['bars_h3']}</h3>
{bars}
<p class="vp-small">{c['bars_small']}</p>
<p class="vp-src">{c['bars_src']}</p>
</div>
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-eyebrow">{c['how_eyebrow']}</p>
<h2>{c['how_h2']}</h2>
<div class="vp-grid vp-cols2">{how}</div>
<p style="margin-top:16px"><a href="{REPOS[lang]}">{c['how_link']}</a></p>{('<p>' + c['how_link2'] + '</p>') if c.get('how_link2') else ''}
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-eyebrow">{c['show_eyebrow']}</p>
<h2>{c['show_h2']}</h2>
<div class="vp-grid vp-cols4">{show}</div>
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-eyebrow">{c['client_eyebrow']}</p>
<h2>{c['client_h2']}</h2>
<div class="vp-grid vp-cols4">{clients}</div>
<p class="vp-note">{c['case_line'].format(case=CASE[lang])}</p>
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<div class="vp-deep">
<p class="vp-eyebrow" style="color:var(--lime)">{c['two_eyebrow']}</p>
<h2>{c['two_h2']}</h2>
{two}
<p>{book('close')} <a class="vp-light" href="{COURSE}">{c['two_course']}</a></p>
</div>
</div></section>

<section class="vp-sec" id="guides"><div class="vp-wrap">
<p class="vp-eyebrow">{GUIDES[lang][0]}</p>
<h2>{GUIDES[lang][1]}</h2>
<p>{GUIDES[lang][2]}</p>
<div class="vc-grid">
{video_cards.cards_html(lang)}
</div>
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-eyebrow">{c['faq_eyebrow']}</p>
<h2>{c['faq_h2']}</h2>
<ul class="vp-faq">{faq}</ul>
{book('faq')}
</div></section>

<section class="vp-sec"><div class="vp-wrap">
<p class="vp-small">{c['foot_note']}</p>
<p class="vp-small">{flinks}</p>
</div></section>
</main>"""


def schema(lang):
    c = C[lang]
    url = f"{SITE}/{SLUG[lang]}"
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    g = [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": lang,
         "dateModified": MODIFIED, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": url + "#service"},
         "primaryImageOfPage": SITE + OG},
        {"@type": "Service", "@id": url + "#service", "name": c["svc_name"], "serviceType": c["svc_type"], "url": url,
         "description": c["desc"], "areaServed": ["Barcelona", "Worldwide"],
         "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": ["English", "Spanish", "Italian"]},
         "provider": {"@type": "Person", "name": "Alessandro Capezza", "url": SITE + "/about.html"}},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in c["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c["home"], "item": SITE + ("/" if lang == "en" else f"/index.{lang}.html")},
            {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": url}]},
    ]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"


def build(lang):
    c = C[lang]
    t = (ROOT / TEMPLATE[lang]).read_text()
    url = f"{SITE}/{SLUG[lang]}"
    head, rest = t.split("</head>", 1)
    # head: drop the template page's own meta, OG, schema and page styles; keep tracking, fonts, base + nav CSS
    head = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', "", head)
    head = re.sub(r"<title>.*?</title>", f"<title>{e(c['title'])}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(c["desc"])}">', head)
    head = re.sub(r'\n?<meta (property|name)="(og|twitter):[^"]*" content="[^"]*">', "", head)
    head = re.sub(r'\n?<link rel="canonical"[^>]*>', "", head)
    head = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
    head = re.sub(r'\n?<style id="(answer-css|impl-css)">.*?</style>', "", head, flags=re.S)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{SLUG[l]}">\n' for l in ("en", "es", "it")) + \
        f'<link rel="alternate" hreflang="x-default" href="{SITE}/{SLUG["en"]}">\n'
    head = head.replace("<title>", alts + "<title>", 1)
    meta = f"""<link rel="canonical" href="{url}">
<meta property="og:site_name" content="AI Coach Alex">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['og_desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(c['title'])}">
<meta name="twitter:description" content="{e(c['og_desc'])}">
<meta name="twitter:image" content="{SITE}{OG}">
{FONTS}
{schema(lang)}
{CSS}
"""
    head = head.rstrip() + "\n" + meta
    head = re.sub(r'<html lang="[a-z]+"', f'<html lang="{lang}" data-locale="{LOCALE[lang]}"', head, 1)
    # body: keep GTM noscript + site menu, replace the content, keep footer, modal and scripts
    nav_end = rest.index("\n<header")
    foot = rest.index('<footer class="footer">')
    top, tail = rest[:nav_end], rest[foot:]
    for l in ("en", "es", "it"):  # language switcher and any template self links point at this page
        top = top.replace("/" + TEMPLATE[l], "/" + SLUG[l])
        tail = tail.replace("/" + TEMPLATE[l], "/" + SLUG[l])
    tail = re.sub(r"<script>\n/\* Show an approximate USD amount.*?</script>\n", "", tail, flags=re.S)
    tail = tail.replace("</body>", JS + "\n</body>", 1)
    out = head + "\n</head>" + top + "\n\n" + body(lang) + "\n\n" + tail
    (ROOT / SLUG[lang]).write_text(out)
    print("built", SLUG[lang])


if __name__ == "__main__":
    for l in ("en", "es", "it"):
        build(l)
