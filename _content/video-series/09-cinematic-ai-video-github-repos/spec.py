NUM = "09"; DIR = "09-cinematic-ai-video-github-repos"; TAG = "AI Video"; IMG = "video-09-cinematic-code"
LOGOS = ["higgsfield"]; BADGES = ["GitHub", "Remotion"]
NOT_BEFORE = "2026-12-11"

GH = "https://github.com/"
R = {"shot": GH + "Vincentwei1021/video-shotcraft", "cine": GH + "sarpstar/cinecode", "mkt": GH + "sub-level/marketing-videos",
     "skill": GH + "mylxsw/cinematic-video-skill", "efic": GH + "kiselas/every-frame-is-code", "vmc": GH + "vibegameengine/video-motion-craft",
     "lab": GH + "berlinify/motion-lab", "esc": GH + "Leonxlnx/escapement"}
a = lambda k, name: f'<a href="{R[k]}" target="_blank" rel="noopener">{name}</a>'
LINKS = {
 "en": dict(higgs="/blog/how-to-use-higgsfield-make-money-ai-videos.html", create="/blog/how-to-create-video-using-ai.html"),
 "es": dict(higgs="/blog/como-usar-higgsfield-ganar-dinero-videos-ia.es.html", create="/blog/como-crear-video-con-ia.es.html"),
 "it": dict(higgs="/blog/come-usare-higgsfield-guadagnare-video-ia.it.html", create="/blog/come-creare-video-con-ia.it.html")}

L = {
"en": dict(
 slug="cinematic-ai-video-github-repos-code",
 title="Cinematic AI video without burning credits: 8 GitHub repos",
 resource_title="Cinematic AI video without burning credits: 8 GitHub repos that build films in code",
 h1="Cinematic AI video without burning credits: 8 GitHub repos that build films in", h1_em="code",
 img_title="Cinematic AI video, built in",
 dek="Eight open GitHub repositories let an AI coding agent write a film as code and render it on your own machine. What each one does, the stack I adopted, and what it means for your business.",
 description="Eight open GitHub repos let an AI agent build cinematic videos in code, with no video credits burned per attempt. The stack I adopted and what it means for you.",
 excerpt="Eight open GitHub repos let an AI coding agent build cinematic films in code, rendered on your own machine. What each does, and the stack I adopted.",
 keywords="cinematic AI video, AI video without credits, AI video GitHub, Remotion AI video, video-shotcraft, code-based video, AI coding agent video, launch film, AI video workflow",
 read_min=9,
 hero_alt="Cinematic AI video without burning credits: 8 GitHub repos that build films in code",
 list_alt="The stack I adopted: video-shotcraft engine, marketing-videos method, Higgsfield stills first, zero-overlap quality gate",
 tldr=f"<strong>You no longer need to burn video credits for every attempt at a cinematic AI video.</strong> Eight open GitHub repositories now let an AI coding agent write a film as code: camera moves, typography, sound design and editing included, rendered on your own machine. I checked all eight, grouped them by the job each one does, and adopted a stack built on {a('shot','video-shotcraft')} as the engine and the {a('mkt','marketing-videos')} method as the process. The result is a launch film you can repeat and edit, instead of a generation you pay for again every time something looks wrong.",
 chips=[["8 repos", "checked"], ["0 credits", "per render"], ["16:9 + 9:16", "from one build"], ["4 pieces", "in my stack"]],
 list_title="The stack", list_em="I adopted.",
 items=[["Engine: video-shotcraft", "Named shots on Remotion, timed to the beat"], ["Process: marketing-videos", "Lock story and look, approve stills, then animate"], ["Footage: Higgsfield, stills first", "Reject a still for cents, not a clip for credits"], ["Quality gate", "Zero overlapping text, then human eyes"]],
 body=[
  ("p", "Here is the problem every creator knows. You write a prompt, spend credits, and the model gives you a shot with a drifting character, flat motion or text in the wrong place. You prompt again. More credits. A client asks for one word changed and the whole scene has to be generated again. The meter runs on every attempt, including the failures, and the finished video is a file you cannot open and adjust."),
  ("p", "Code changes that bargain. When a film is code, a word is a line you edit. A camera move is a set of numbers you tune. A colour is a token you swap once and it updates everywhere. Rendering costs your own computer time, and the same film can come out in 16:9 for YouTube and 9:16 for Instagram from one build. This week a post on X collected eight repositories built on that idea. I read every one of them. Here is what each is for, and the stack I now use."),
  ("h2", "What are these 8 GitHub video repos, grouped by job?"),
  ("p", "The eight split into four jobs: engines that render the film, methods that run the production, craft rules that stop the cheap AI look, and study material that shows what is possible."),
  ("table", ["Repo", "Job", "What it gives you"], [
    [a("shot", "video-shotcraft"), "Engine", "124 shot recipe cards and 150 motion previews on Remotion, with beat sync, sound design method, frame checks and a browser workbench to keep editing after delivery. 26,421 stars at my check."],
    [a("cine", "CineCode"), "Engine", "A complete film system: script rules, a named camera vocabulary, designed sound from the first version, approval gates and an independent cold viewer pass. 3,439 stars."],
    [a("mkt", "marketing-videos"), "Method", "The production process behind real launch films: lock the story and look first, approve cheap stills, then animate. Editions in 16:9 and 9:16 come from one scene tree. 90 stars, small repo, real films."],
    [a("skill", "cinematic-video-skill"), "Method and quality gate", "A workflow from brief to render, plus a layout probe that must report zero overlapping or clipped text before a film renders. 48 stars."],
    [a("efic", "every-frame-is-code"), "Craft rules", "A knowledge kit built on one idea, a frame is a pure function of time. Kinetic typography, audio sync, transitions as data and contact sheet review. 118 stars."],
    [a("vmc", "video-motion-craft"), "Craft rules", "A failure catalogue from real productions: dark gaps at scene seams, frozen counters, unreadable headlines, and the working rule render, extract frames, look, fix, re render. 52 stars."],
    [a("lab", "motion-lab"), "Utilities", "A lab with three pipelines. The useful parts: logo tracing into animatable paths, and footage skills for analysing, transcribing and cutting your own filmed material. 39 stars."],
    [a("esc", "ESCAPEMENT"), "Study material", "A finished 36 second 3D short film built with Blender driven from Python. Worth studying for match cuts and beat locked editing. Rendering took hours on one laptop, so treat it as inspiration. 257 stars."]]),
  ("cta",),
  ("h2", "The stack I adopted, and why"),
  ("p", "I run my own videos through a hard test: brand fonts in the right place, captions a viewer can read on a phone, a logo that never collides with text, a voice with energy, and camera language that feels directed rather than generated. My earlier builds failed that test, so I rebuilt the pipeline on these repos. Four pieces:"),
  ("figure",),
  ("ol", [
    "<strong>Engine: video-shotcraft on Remotion.</strong> Instead of inventing motion, I pick named shots from its cards: a dolly in, a spotlight reveal, a fracture transition. Each card carries tuned timing and easing, so the film cuts to the beat and the typography moves like it was directed. Real pages from my own site become source material, which keeps product shots honest.",
    "<strong>Process: the marketing-videos method.</strong> Story and look are locked before anything is generated. A reference film gets measured frame by frame instead of copied by impression. Voiceover is written as timed cues and rendered as kinetic captions, so the film reads with the sound off.",
    "<strong>Footage: Higgsfield, stills first.</strong> For scenes that need a real world, a boardroom or a desk, I generate stills with a character reference, approve the cheap stills, and only then animate them. That order is where the money is saved: you reject a still for cents, not a finished clip for credits. My <a href=\"{higgs}\">Higgsfield money guide</a> covers the earning side of the same tool.",
    "<strong>Quality gate: zero overlaps, then human eyes.</strong> A layout probe must report zero clipped or overlapping text before render. Then frames get extracted and checked at phone size, loudness sits near minus 14 LUFS, and nothing delivers unverified. That single gate would have caught every fault in my earlier build."]),
  ("p", "On top of the stack sit my standing rules: a five beat story structure on every video, my brand colours and fonts as tokens, centred captions with clear space around them, and my logo sting closing every film. If you are new to AI video entirely, start with <a href=\"{create}\">how to create a video using AI</a> for the three kinds of AI video and the free tools, then come back here for the cinematic layer."),
  ("deal", "higgsfield"),
  ("h2", "What this means for a small business owner"),
  ("p", "Picture your launch film. Today most owners buy it as a one time purchase: a freelancer or an agency delivers a file, and every change after that is a new invoice and a new wait. With a code based pipeline, the film is a system you own. Next month you swap the headline, update the price, change the call to action, and render again. The Spanish edition is the same build with translated copy, not a second production. The vertical cut for Instagram comes from the same scenes."),
  ("p", "That changes what video can do for your business. A product demo can be refreshed when the product changes. A seasonal offer becomes an afternoon of edits. Your brand stays consistent because colours and fonts live in one place. And because the expensive part, the footage, is approved as stills before animation, a small team can afford cinematic quality without paying for ten failed generations per shot."),
  ("p", "Career changers get the same leverage from the other side. A portfolio film built this way proves direction, not just prompting: story, camera choices, sound, captions and a quality check you can explain. That is the skill clients and employers pay for, and it is exactly what my <a href=\"/ai-video-course-booking.html\">AI VideoGen course</a> teaches session by session."),
  ("h2", "The honest limits"),
  ("ul", [
    "<strong>Code drawn films suit product, data and explainer stories.</strong> Interfaces, charts, typography, devices and abstract worlds look superb in code. A human face selling trust still wins with real footage or a well made avatar.",
    "<strong>Somebody still has to direct.</strong> The repos remove the credit meter, not the taste. Shot choice, pacing and the discipline to throw away weak frames remain your job, or your coach's job.",
    "<strong>Rendering is local, so your machine does the work.</strong> A 60 second film can take minutes to render. That is a fair trade against credit costs, but plan for it.",
    "<strong>Check licences before commercial use.</strong> The repos I use are open licensed, and Remotion has its own licence terms for larger companies. Music and footage keep their own rights, as always."]),
 ],
 faq=[
  ["Can I really make cinematic AI videos without video credits?", "Yes, for the code drawn parts: motion graphics, product films, explainers and typography led stories render on your own machine. Generated footage still uses credits, which is why the stills first order matters: approve the image cheaply, animate once."],
  ["Which repo should a beginner start with?", "Start with video-shotcraft if you want finished films, because the shot cards carry the craft for you. Read every-frame-is-code alongside it to understand why the motion works."],
  ["Do I need to code?", "No. You direct in plain language and the AI coding agent writes the code. What you need is a clear brief: the story, the shots, the words on screen and the result you want."],
  ["Can this replace Higgsfield or other AI video tools?", "It complements them. Code handles structure, typography, editing and brand consistency. Higgsfield and similar tools supply the cinematic footage inside that structure. Together they cost far less than either alone."],
  ["How long does a first film take?", "Expect a few hours for your first 30 to 60 second film, most of it on story and shot choices. With the system set up, later films are mostly edits and a render."]],
 end_h="Make your first cinematic AI video with a coach.",
 end_p="Book a 49€ first lesson and we will map your first film: the story, the stack, the shots and the budget, before you spend a single credit.",
 sources="the eight repositories linked above, checked on GitHub on 11 December 2026, star counts as shown that day. The stack, the quality gate and the business reading are from my own video production work for AI Coach Alex. Repo licences: video-shotcraft Apache 2.0; the rest MIT at my check. Remotion licensing is separate and worth reading before commercial use at scale."),

"es": dict(
 local_slug="video-cinematografico-ia-repos-github-codigo",
 title="Vídeo cinematográfico con IA sin quemar créditos: 8 repos",
 h1="Vídeo cinematográfico con IA sin quemar créditos: 8 repos de GitHub que crean películas con", h1_em="código",
 img_title="Vídeo cinematográfico con IA, hecho con",
 dek="Ocho repositorios abiertos de GitHub permiten que un agente de IA escriba una película como código y la renderice en tu propio ordenador. Qué hace cada uno, la pila que adopté y qué significa para tu negocio.",
 description="Ocho repos abiertos de GitHub permiten que un agente de IA cree vídeos cinematográficos con código, sin quemar créditos. La pila que adopté y qué significa.",
 excerpt="Ocho repos abiertos de GitHub permiten que un agente de IA cree películas cinematográficas con código, renderizadas en tu ordenador. Qué hace cada uno y mi pila.",
 keywords="vídeo cinematográfico con IA, vídeo con IA sin créditos, vídeo IA GitHub, Remotion, video-shotcraft, vídeo con código, agente de IA vídeo, película de lanzamiento",
 read_min=9,
 hero_alt="Vídeo cinematográfico con IA sin quemar créditos: 8 repos de GitHub que crean películas con código",
 list_alt="La pila que adopté: motor video-shotcraft, método marketing-videos, Higgsfield con imágenes fijas primero, control de calidad sin solapamientos",
 tldr=f"<strong>Ya no necesitas quemar créditos de vídeo en cada intento de crear un vídeo cinematográfico con IA.</strong> Ocho repositorios abiertos de GitHub permiten que un agente de IA escriba una película como código: movimientos de cámara, tipografía, diseño de sonido y edición incluidos, renderizados en tu propio ordenador. Revisé los ocho, los agrupé por el trabajo que hace cada uno y adopté una pila con {a('shot','video-shotcraft')} como motor y el método de {a('mkt','marketing-videos')} como proceso. El resultado es una película de lanzamiento que puedes repetir y editar, en lugar de una generación por la que pagas otra vez cada vez que algo sale mal.",
 chips=[["8 repos", "revisados"], ["0 créditos", "por render"], ["16:9 + 9:16", "de una construcción"], ["4 piezas", "en mi pila"]],
 list_title="La pila", list_em="que adopté.",
 items=[["Motor: video-shotcraft", "Planos con nombre sobre Remotion, al ritmo"], ["Proceso: marketing-videos", "Historia y aspecto fijados, imágenes fijas, luego animar"], ["Metraje: Higgsfield, fijas primero", "Rechaza una imagen por céntimos, no un clip por créditos"], ["Control de calidad", "Cero textos solapados, después ojos humanos"]],
 body=[
  ("p", "Este es el problema que conoce todo creador. Escribes un prompt, gastas créditos y el modelo te devuelve una toma con un personaje que se desvía, un movimiento plano o un texto en el sitio equivocado. Vuelves a intentarlo. Más créditos. Un cliente pide cambiar una palabra y toda la escena hay que generarla de nuevo. El contador corre en cada intento, también en los fallos, y el vídeo terminado es un archivo que no puedes abrir y ajustar."),
  ("p", "El código cambia ese trato. Cuando una película es código, una palabra es una línea que editas. Un movimiento de cámara es un conjunto de números que ajustas. Un color es un token que cambias una vez y se actualiza en todas partes. Renderizar cuesta el tiempo de tu propio ordenador, y la misma película puede salir en 16:9 para YouTube y en 9:16 para Instagram desde una sola construcción. Esta semana, una publicación en X reunió ocho repositorios construidos sobre esa idea. Los leí todos. Esto es para qué sirve cada uno, y la pila que uso ahora."),
  ("h2", "¿Qué son estos 8 repos de vídeo de GitHub, agrupados por trabajo?"),
  ("p", "Los ocho se dividen en cuatro trabajos: motores que renderizan la película, métodos que dirigen la producción, reglas de oficio que evitan el aspecto barato de la IA y material de estudio que muestra lo que es posible."),
  ("table", ["Repo", "Trabajo", "Qué te da"], [
    [a("shot", "video-shotcraft"), "Motor", "124 tarjetas de planos y 150 vistas previas de movimiento sobre Remotion, con sincronía al ritmo, método de diseño de sonido, controles de fotograma y un banco de trabajo en el navegador para seguir editando tras la entrega. 26.421 estrellas en mi revisión."],
    [a("cine", "CineCode"), "Motor", "Un sistema completo de cine: reglas de guion, un vocabulario de cámara con nombres, sonido diseñado desde la primera versión, puertas de aprobación y una revisión independiente con ojos frescos. 3.439 estrellas."],
    [a("mkt", "marketing-videos"), "Método", "El proceso de producción detrás de películas de lanzamiento reales: primero se bloquean la historia y el aspecto, se aprueban imágenes fijas baratas y después se anima. Las ediciones en 16:9 y 9:16 salen de un mismo árbol de escenas. 90 estrellas, repo pequeño, películas reales."],
    [a("skill", "cinematic-video-skill"), "Método y control de calidad", "Un flujo desde el brief hasta el render, más una sonda de diseño que debe informar de cero textos solapados o recortados antes de renderizar una película. 48 estrellas."],
    [a("efic", "every-frame-is-code"), "Reglas de oficio", "Un kit de conocimiento construido sobre una idea: un fotograma es una función pura del tiempo. Tipografía cinética, sincronía de audio, transiciones como datos y revisión por hojas de contacto. 118 estrellas."],
    [a("vmc", "video-motion-craft"), "Reglas de oficio", "Un catálogo de fallos de producciones reales: huecos oscuros en las uniones de escena, contadores congelados, titulares ilegibles, y la regla práctica renderizar, extraer fotogramas, mirar, corregir y volver a renderizar. 52 estrellas."],
    [a("lab", "motion-lab"), "Utilidades", "Un laboratorio con tres pipelines. Las partes útiles: trazado de logos a rutas animables y habilidades de metraje para analizar, transcribir y cortar tu propio material filmado. 39 estrellas."],
    [a("esc", "ESCAPEMENT"), "Material de estudio", "Un cortometraje 3D terminado de 36 segundos, construido con Blender dirigido desde Python. Vale la pena estudiarlo por sus cortes por coincidencia y su edición bloqueada al ritmo. Renderizar llevó horas en un portátil, así que trátalo como inspiración. 257 estrellas."]]),
  ("cta",),
  ("h2", "La pila que adopté, y por qué"),
  ("p", "Someto mis propios vídeos a una prueba dura: fuentes de marca en el sitio correcto, subtítulos legibles en un móvil, un logo que nunca choca con el texto, una voz con energía y un lenguaje de cámara que se siente dirigido, no generado. Mis construcciones anteriores no pasaron esa prueba, así que reconstruí el pipeline sobre estos repos. Cuatro piezas:"),
  ("figure",),
  ("ol", [
    "<strong>Motor: video-shotcraft sobre Remotion.</strong> En lugar de inventar el movimiento, elijo planos con nombre de sus tarjetas: un acercamiento, una revelación con foco, una transición de fractura. Cada tarjeta lleva tiempos y suavizados ajustados, así la película corta al ritmo y la tipografía se mueve como si estuviera dirigida. Las páginas reales de mi propia web se convierten en material de origen, lo que mantiene honestas las tomas de producto.",
    "<strong>Proceso: el método de marketing-videos.</strong> La historia y el aspecto se bloquean antes de generar nada. Una película de referencia se mide fotograma a fotograma en lugar de copiarse por impresión. La voz en off se escribe como señales con tiempo y se renderiza como subtítulos cinéticos, así la película se lee con el sonido apagado.",
    "<strong>Metraje: Higgsfield, primero las imágenes fijas.</strong> Para escenas que necesitan un mundo real, una sala de juntas o un escritorio, genero imágenes fijas con una referencia de personaje, apruebo las imágenes baratas y solo después las animo. Ese orden es donde se ahorra el dinero: rechazas una imagen fija por céntimos, no un clip terminado por créditos. Mi <a href=\"{higgs}\">guía de Higgsfield para ganar dinero</a> cubre el lado de ingresos de la misma herramienta.",
    "<strong>Control de calidad: cero solapamientos, después ojos humanos.</strong> Una sonda de diseño debe informar de cero textos recortados o solapados antes del render. Después se extraen fotogramas y se revisan a tamaño de móvil, el volumen se sitúa cerca de menos 14 LUFS y nada se entrega sin verificar. Esa única puerta habría detectado cada fallo de mi construcción anterior."]),
  ("p", "Sobre la pila se sientan mis reglas permanentes: una estructura de historia en cinco actos en cada vídeo, mis colores y fuentes de marca como tokens, subtítulos centrados con espacio libre alrededor y mi cierre con el logo terminando cada película. Si eres nuevo en el vídeo con IA, empieza con <a href=\"{create}\">cómo crear un vídeo con IA</a> para conocer los tres tipos de vídeo con IA y las herramientas gratuitas, y vuelve aquí para la capa cinematográfica."),
  ("deal", "higgsfield"),
  ("h2", "Qué significa esto para el dueño de un pequeño negocio"),
  ("p", "Imagina tu película de lanzamiento. Hoy la mayoría de los dueños la compra como una compra única: un freelance o una agencia entrega un archivo, y cada cambio posterior es una factura nueva y una espera nueva. Con un pipeline basado en código, la película es un sistema que posees. El mes que viene cambias el titular, actualizas el precio, cambias la llamada a la acción y renderizas de nuevo. La edición en español es la misma construcción con el texto traducido, no una segunda producción. El corte vertical para Instagram sale de las mismas escenas."),
  ("p", "Eso cambia lo que el vídeo puede hacer por tu negocio. Una demo de producto puede refrescarse cuando el producto cambia. Una oferta de temporada se convierte en una tarde de ediciones. Tu marca se mantiene consistente porque los colores y las fuentes viven en un solo sitio. Y como la parte cara, el metraje, se aprueba como imágenes fijas antes de animar, un equipo pequeño puede permitirse calidad cinematográfica sin pagar diez generaciones fallidas por plano."),
  ("p", "Quien cambia de carrera obtiene la misma palanca desde el otro lado. Una película de portafolio construida así demuestra dirección, no solo prompts: historia, decisiones de cámara, sonido, subtítulos y un control de calidad que sabes explicar. Esa es la habilidad por la que pagan clientes y empleadores, y es exactamente lo que enseña mi <a href=\"/ai-video-course-booking.html\">curso AI VideoGen</a> sesión a sesión."),
  ("h2", "Los límites honestos"),
  ("ul", [
    "<strong>Las películas dibujadas con código encajan con historias de producto, datos y explicación.</strong> Interfaces, gráficos, tipografía, dispositivos y mundos abstractos se ven soberbios en código. Un rostro humano que vende confianza sigue ganando con metraje real o un avatar bien hecho.",
    "<strong>Alguien sigue teniendo que dirigir.</strong> Los repos eliminan el contador de créditos, no el gusto. La elección de planos, el ritmo y la disciplina de tirar los fotogramas débiles siguen siendo tu trabajo, o el trabajo de tu coach.",
    "<strong>Renderizar es local, así que tu máquina hace el trabajo.</strong> Una película de 60 segundos puede tardar minutos en renderizarse. Es un trato justo frente al coste en créditos, pero planifícalo.",
    "<strong>Revisa las licencias antes del uso comercial.</strong> Los repos que uso tienen licencias abiertas, y Remotion tiene sus propios términos de licencia para empresas grandes. La música y el metraje conservan sus propios derechos, como siempre."]),
 ],
 faq=[
  ["¿De verdad puedo hacer vídeos cinematográficos con IA sin créditos de vídeo?", "Sí, en las partes dibujadas con código: gráficos en movimiento, películas de producto, explicaciones e historias guiadas por tipografía se renderizan en tu propio ordenador. El metraje generado sigue usando créditos, y por eso importa el orden de imágenes fijas primero: apruebas la imagen barato y animas una vez."],
  ["¿Con qué repo debería empezar un principiante?", "Empieza con video-shotcraft si quieres películas terminadas, porque las tarjetas de planos llevan el oficio por ti. Lee every-frame-is-code a su lado para entender por qué funciona el movimiento."],
  ["¿Necesito saber programar?", "No. Diriges en lenguaje sencillo y el agente de IA escribe el código. Lo que necesitas es un brief claro: la historia, los planos, las palabras en pantalla y el resultado que quieres."],
  ["¿Esto puede sustituir a Higgsfield u otras herramientas de vídeo con IA?", "Las complementa. El código maneja la estructura, la tipografía, la edición y la consistencia de marca. Higgsfield y herramientas similares aportan el metraje cinematográfico dentro de esa estructura. Juntos cuestan mucho menos que cualquiera por separado."],
  ["¿Cuánto tarda una primera película?", "Cuenta unas horas para tu primera película de 30 a 60 segundos, la mayor parte en la historia y en las decisiones de planos. Con el sistema montado, las películas siguientes son sobre todo ediciones y un render."]],
 end_h="Haz tu primer vídeo cinematográfico con IA con un coach.",
 end_p="Reserva una primera clase de 49 € y mapearemos tu primera película: la historia, la pila, los planos y el presupuesto, antes de que gastes un solo crédito.",
 sources="los ocho repositorios enlazados arriba, revisados en GitHub el 11 de diciembre de 2026, con las estrellas mostradas ese día. La pila, el control de calidad y la lectura de negocio vienen de mi propio trabajo de producción de vídeo para AI Coach Alex. Licencias de los repos: video-shotcraft Apache 2.0; el resto MIT en mi revisión. La licencia de Remotion es aparte y vale la pena leerla antes del uso comercial a escala."),

"it": dict(
 local_slug="video-cinematografici-ia-repo-github-codice",
 title="Video cinematografici IA senza bruciare crediti: 8 repo",
 h1="Video cinematografici con l'IA senza bruciare crediti: 8 repo GitHub che creano film in", h1_em="codice",
 img_title="Video cinematografici con l'IA, fatti in",
 dek="Otto repository aperti su GitHub permettono a un agente di IA di scrivere un film come codice e di renderizzarlo sul tuo computer. Cosa fa ciascuno, lo stack che ho adottato e cosa significa per la tua attività.",
 description="Otto repo aperti su GitHub fanno creare a un agente di IA video cinematografici in codice, senza bruciare crediti. Lo stack che ho adottato e cosa significa.",
 excerpt="Otto repo aperti su GitHub permettono a un agente di IA di creare film cinematografici in codice, renderizzati sul tuo computer. Cosa fa ciascuno, e il mio stack.",
 keywords="video cinematografici IA, video IA senza crediti, video IA GitHub, Remotion, video-shotcraft, video in codice, agente IA video, film di lancio",
 read_min=9,
 hero_alt="Video cinematografici con l'IA senza bruciare crediti: 8 repo GitHub che creano film in codice",
 list_alt="Lo stack che ho adottato: motore video-shotcraft, metodo marketing-videos, Higgsfield con immagini fisse prima, controllo qualità senza sovrapposizioni",
 tldr=f"<strong>Non devi più bruciare crediti video a ogni tentativo di creare un video cinematografico con l'IA.</strong> Otto repository aperti su GitHub permettono a un agente di IA di scrivere un film come codice: movimenti di camera, tipografia, sound design e montaggio inclusi, renderizzati sul tuo computer. Li ho controllati tutti e otto, li ho raggruppati per il lavoro che fa ciascuno e ho adottato uno stack con {a('shot','video-shotcraft')} come motore e il metodo di {a('mkt','marketing-videos')} come processo. Il risultato è un film di lancio che puoi ripetere e modificare, invece di una generazione che paghi di nuovo ogni volta che qualcosa non va.",
 chips=[["8 repo", "controllati"], ["0 crediti", "per render"], ["16:9 + 9:16", "da un'unica build"], ["4 pezzi", "nel mio stack"]],
 list_title="Lo stack", list_em="che ho adottato.",
 items=[["Motore: video-shotcraft", "Inquadrature con nome su Remotion, a ritmo"], ["Processo: marketing-videos", "Storia e look fissati, immagini fisse, poi animare"], ["Riprese: Higgsfield, prima le fisse", "Scarti un'immagine per centesimi, non un clip per crediti"], ["Controllo qualità", "Zero testi sovrapposti, poi occhi umani"]],
 body=[
  ("p", "Ecco il problema che ogni creator conosce. Scrivi un prompt, spendi crediti e il modello ti restituisce un'inquadratura con un personaggio che cambia, un movimento piatto o un testo nel posto sbagliato. Riprovi. Altri crediti. Un cliente chiede di cambiare una parola e l'intera scena va generata di nuovo. Il contatore gira a ogni tentativo, anche sui fallimenti, e il video finito è un file che non puoi aprire e sistemare."),
  ("p", "Il codice cambia questo patto. Quando un film è codice, una parola è una riga che modifichi. Un movimento di camera è un insieme di numeri che regoli. Un colore è un token che cambi una volta e si aggiorna ovunque. Il render costa il tempo del tuo computer, e lo stesso film può uscire in 16:9 per YouTube e in 9:16 per Instagram da un'unica build. Questa settimana un post su X ha raccolto otto repository costruiti su questa idea. Li ho letti tutti. Ecco a cosa serve ciascuno, e lo stack che uso adesso."),
  ("h2", "Cosa sono questi 8 repo video di GitHub, raggruppati per lavoro?"),
  ("p", "Gli otto si dividono in quattro lavori: motori che renderizzano il film, metodi che guidano la produzione, regole di mestiere che evitano l'effetto IA economico e materiale di studio che mostra cosa è possibile."),
  ("table", ["Repo", "Lavoro", "Cosa ti dà"], [
    [a("shot", "video-shotcraft"), "Motore", "124 schede di inquadrature e 150 anteprime di movimento su Remotion, con sincronizzazione sul ritmo, metodo di sound design, controlli sui fotogrammi e un banco di lavoro nel browser per continuare a modificare dopo la consegna. 26.421 stelle al mio controllo."],
    [a("cine", "CineCode"), "Motore", "Un sistema completo per il cinema: regole di sceneggiatura, un vocabolario di camera con nomi, sound design fin dalla prima versione, passaggi di approvazione e una revisione indipendente a occhi freschi. 3.439 stelle."],
    [a("mkt", "marketing-videos"), "Metodo", "Il processo di produzione dietro film di lancio reali: prima si fissano storia e look, si approvano immagini fisse economiche e poi si anima. Le versioni 16:9 e 9:16 escono da un unico albero di scene. 90 stelle, repo piccolo, film veri."],
    [a("skill", "cinematic-video-skill"), "Metodo e controllo qualità", "Un flusso dal brief al render, più una sonda di layout che deve segnalare zero testi sovrapposti o tagliati prima che un film venga renderizzato. 48 stelle."],
    [a("efic", "every-frame-is-code"), "Regole di mestiere", "Un kit di conoscenza costruito su un'idea: un fotogramma è una funzione pura del tempo. Tipografia cinetica, sincronizzazione audio, transizioni come dati e revisione per provini. 118 stelle."],
    [a("vmc", "video-motion-craft"), "Regole di mestiere", "Un catalogo di errori da produzioni reali: vuoti scuri tra le scene, contatori bloccati, titoli illeggibili, e la regola pratica renderizza, estrai fotogrammi, guarda, correggi e renderizza di nuovo. 52 stelle."],
    [a("lab", "motion-lab"), "Utilità", "Un laboratorio con tre pipeline. Le parti utili: tracciamento di loghi in percorsi animabili e skill per analizzare, trascrivere e tagliare il tuo materiale girato. 39 stelle."],
    [a("esc", "ESCAPEMENT"), "Materiale di studio", "Un cortometraggio 3D finito di 36 secondi, costruito con Blender pilotato da Python. Vale la pena studiarlo per i match cut e il montaggio a ritmo. Il render ha richiesto ore su un portatile, quindi prendilo come ispirazione. 257 stelle."]]),
  ("cta",),
  ("h2", "Lo stack che ho adottato, e perché"),
  ("p", "Sottopongo i miei video a un test duro: font del brand al posto giusto, sottotitoli leggibili su un telefono, un logo che non si scontra mai con il testo, una voce con energia e un linguaggio di camera che sembri diretto, non generato. Le mie build precedenti non hanno passato quel test, così ho ricostruito la pipeline su questi repo. Quattro pezzi:"),
  ("figure",),
  ("ol", [
    "<strong>Motore: video-shotcraft su Remotion.</strong> Invece di inventare il movimento, scelgo inquadrature con un nome dalle sue schede: una carrellata in avanti, una rivelazione con faro, una transizione a frattura. Ogni scheda ha tempi e accelerazioni già calibrati, così il film taglia a ritmo e la tipografia si muove come se fosse diretta. Le pagine reali del mio sito diventano materiale di partenza, il che mantiene oneste le inquadrature di prodotto.",
    "<strong>Processo: il metodo di marketing-videos.</strong> Storia e look si fissano prima di generare qualsiasi cosa. Un film di riferimento si misura fotogramma per fotogramma invece di copiarlo a impressione. La voce fuori campo si scrive come battute con tempi e si renderizza come sottotitoli cinetici, così il film si legge anche senza audio.",
    "<strong>Riprese: Higgsfield, prima le immagini fisse.</strong> Per le scene che hanno bisogno di un mondo reale, una sala riunioni o una scrivania, genero immagini fisse con un riferimento del personaggio, approvo le immagini economiche e solo dopo le animo. È in questo ordine che si risparmia: scarti un'immagine fissa per pochi centesimi, non un clip finito per crediti. La mia <a href=\"{higgs}\">guida a Higgsfield per guadagnare</a> copre il lato dei guadagni dello stesso strumento.",
    "<strong>Controllo qualità: zero sovrapposizioni, poi occhi umani.</strong> Una sonda di layout deve segnalare zero testi tagliati o sovrapposti prima del render. Poi si estraggono i fotogrammi e si controllano a dimensione telefono, il volume si attesta vicino a meno 14 LUFS e niente viene consegnato senza verifica. Questo solo controllo avrebbe intercettato ogni errore della mia build precedente."]),
  ("p", "Sopra lo stack ci sono le mie regole fisse: una struttura narrativa in cinque battute in ogni video, i colori e i font del brand come token, sottotitoli centrati con spazio libero intorno e la mia chiusura con il logo alla fine di ogni film. Se sei nuovo ai video con l'IA, parti da <a href=\"{create}\">come creare un video con l'IA</a> per i tre tipi di video IA e gli strumenti gratuiti, poi torna qui per il livello cinematografico."),
  ("deal", "higgsfield"),
  ("h2", "Cosa significa per chi ha una piccola impresa"),
  ("p", "Pensa al tuo film di lancio. Oggi la maggior parte degli imprenditori lo compra come un acquisto unico: un freelance o un'agenzia consegna un file, e ogni modifica successiva è una nuova fattura e una nuova attesa. Con una pipeline basata sul codice, il film è un sistema di tua proprietà. Il mese prossimo cambi il titolo, aggiorni il prezzo, modifichi la call to action e renderizzi di nuovo. La versione in italiano è la stessa build con il testo tradotto, non una seconda produzione. Il taglio verticale per Instagram esce dalle stesse scene."),
  ("p", "Questo cambia cosa può fare il video per la tua attività. Una demo di prodotto si può aggiornare quando il prodotto cambia. Un'offerta stagionale diventa un pomeriggio di modifiche. Il tuo brand resta coerente perché colori e font vivono in un unico posto. E poiché la parte costosa, le riprese, viene approvata come immagini fisse prima dell'animazione, un piccolo team può permettersi una qualità cinematografica senza pagare dieci generazioni fallite per inquadratura."),
  ("p", "Chi cambia carriera ottiene la stessa leva dall'altro lato. Un film da portfolio costruito così dimostra regia, non solo prompt: storia, scelte di camera, suono, sottotitoli e un controllo qualità che sai spiegare. È la competenza per cui pagano clienti e datori di lavoro, ed è esattamente ciò che insegna il mio <a href=\"/ai-video-course-booking.html\">corso AI VideoGen</a> sessione dopo sessione."),
  ("h2", "I limiti onesti"),
  ("ul", [
    "<strong>I film disegnati in codice sono adatti a storie di prodotto, dati e spiegazioni.</strong> Interfacce, grafici, tipografia, dispositivi e mondi astratti in codice sono splendidi. Un volto umano che vende fiducia vince ancora con riprese reali o un avatar ben fatto.",
    "<strong>Qualcuno deve comunque fare la regia.</strong> I repo eliminano il contatore dei crediti, non il gusto. La scelta delle inquadrature, il ritmo e la disciplina di scartare i fotogrammi deboli restano il tuo lavoro, o quello del tuo coach.",
    "<strong>Il render è locale, quindi lavora il tuo computer.</strong> Un film di 60 secondi può richiedere minuti di render. È uno scambio equo rispetto al costo dei crediti, ma mettilo in conto.",
    "<strong>Controlla le licenze prima dell'uso commerciale.</strong> I repo che uso hanno licenze aperte, e Remotion ha condizioni di licenza proprie per le aziende più grandi. Musica e riprese mantengono i propri diritti, come sempre."]),
 ],
 faq=[
  ["Posso davvero fare video cinematografici con l'IA senza crediti video?", "Sì, per le parti disegnate in codice: motion graphics, film di prodotto, video esplicativi e storie guidate dalla tipografia si renderizzano sul tuo computer. Le riprese generate usano ancora crediti, ed è per questo che conta l'ordine immagini fisse prima: approvi l'immagine a basso costo e animi una volta sola."],
  ["Da quale repo dovrebbe partire un principiante?", "Parti da video-shotcraft se vuoi film finiti, perché le schede delle inquadrature portano il mestiere al posto tuo. Leggi every-frame-is-code accanto per capire perché il movimento funziona."],
  ["Devo saper programmare?", "No. Dirigi in linguaggio semplice e l'agente di IA scrive il codice. Ti serve un brief chiaro: la storia, le inquadrature, le parole a schermo e il risultato che vuoi."],
  ["Può sostituire Higgsfield o altri strumenti video IA?", "Li completa. Il codice gestisce struttura, tipografia, montaggio e coerenza del brand. Higgsfield e strumenti simili forniscono le riprese cinematografiche dentro quella struttura. Insieme costano molto meno di ciascuno da solo."],
  ["Quanto ci vuole per un primo film?", "Conta qualche ora per il tuo primo film da 30 a 60 secondi, quasi tutta su storia e scelta delle inquadrature. Con il sistema impostato, i film successivi sono soprattutto modifiche e un render."]],
 end_h="Crea il tuo primo video cinematografico con l'IA insieme a un coach.",
 end_p="Prenota una prima lezione da 49 € e mappiamo il tuo primo film: la storia, lo stack, le inquadrature e il budget, prima che tu spenda un solo credito.",
 sources="gli otto repository linkati sopra, controllati su GitHub l'11 dicembre 2026, con le stelle mostrate quel giorno. Lo stack, il controllo qualità e la lettura di business vengono dal mio lavoro di produzione video per AI Coach Alex. Licenze dei repo: video-shotcraft Apache 2.0; gli altri MIT al mio controllo. La licenza di Remotion è separata e vale la pena leggerla prima dell'uso commerciale su larga scala."),
}

# per-language internal links
for _l, _L in L.items():
    _L["body"] = [tuple(x.format(**LINKS[_l]) if isinstance(x, str) and "{" in x else
                        ([y.format(**LINKS[_l]) if "{higgs}" in y or "{create}" in y else y for y in x] if isinstance(x, list) and x and isinstance(x[0], str) else x)
                        for x in b) for b in _L["body"]]

# Short + Instagram carousel (added 11 Dec 2026)
_V = {'en': ('    <p>Prefer to watch first? Here is the short version:</p>\n\n    <div style="position:relative;width:100%;max-width:340px;aspect-ratio:9/16;margin:0 auto 1.5rem;border-radius:8px;overflow:hidden;background:#0d0c0a">\n      <iframe src="https://www.youtube-nocookie.com/embed/Oym0bY9r3sw" title="Stop burning credits on AI video: 8 GitHub repos (AI Coach Alex)" style="position:absolute;inset:0;width:100%;height:100%;border:0" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n    </div>', '    <p>Prefer to swipe? <a href="https://www.instagram.com/p/DgzdIG0DjK2/" target="_blank" rel="noopener">See the carousel on Instagram →</a></p>'), 'es': ('    <p>¿Prefieres verlo primero? Aquí tienes la versión corta:</p>\n\n    <div style="position:relative;width:100%;max-width:340px;aspect-ratio:9/16;margin:0 auto 1.5rem;border-radius:8px;overflow:hidden;background:#0d0c0a">\n      <iframe src="https://www.youtube-nocookie.com/embed/Oym0bY9r3sw" title="Deja de quemar créditos en vídeo con IA: 8 repos de GitHub (AI Coach Alex)" style="position:absolute;inset:0;width:100%;height:100%;border:0" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n    </div>', '    <p>¿Prefieres deslizar? <a href="https://www.instagram.com/p/DgzdIG0DjK2/" target="_blank" rel="noopener">Mira el carrusel en Instagram →</a></p>'), 'it': ('    <p>Preferisci guardarlo prima? Ecco la versione breve:</p>\n\n    <div style="position:relative;width:100%;max-width:340px;aspect-ratio:9/16;margin:0 auto 1.5rem;border-radius:8px;overflow:hidden;background:#0d0c0a">\n      <iframe src="https://www.youtube-nocookie.com/embed/Oym0bY9r3sw" title="Smetti di bruciare crediti nei video IA: 8 repo GitHub (AI Coach Alex)" style="position:absolute;inset:0;width:100%;height:100%;border:0" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n    </div>', '    <p>Preferisci scorrere? <a href="https://www.instagram.com/p/DgzdIG0DjK2/" target="_blank" rel="noopener">Guarda il carosello su Instagram →</a></p>')}
for _l, _L in L.items():
    _b = _L["body"]; _i = next(n for n, b in enumerate(_b) if b[0] == "h2")
    _b.insert(_i, ("html", _V[_l][0]))
    _t = next(n for n, b in enumerate(_b) if b[0] == "table")
    _b.insert(_t + 1, ("html", _V[_l][1]))
