# -*- coding: utf-8 -*-
"""Student reviews from https://preply.com/en/tutor/7763657 (used by build_reviews.py).

orig = language the review was written in; other languages are translations and say so.
Only obvious typos were fixed, and em dashes removed from Francesco's review.
"""
PREPLY = "https://preply.com/en/tutor/7763657"
COUNT = 9

REVIEWS = {
 "grace": dict(name="Grace", photo=True, orig="en", date=(12, 2026),
  en="Alessandro comes prepared with lesson plans and objectives for each session. Super detailed and thorough.",
  es="Alessandro llega preparado, con un plan de clase y objetivos para cada sesión. Súper detallado y minucioso.",
  it="Alessandro arriva preparato, con un piano di lezione e obiettivi per ogni sessione. Super dettagliato e scrupoloso."),
 "matthew": dict(name="Matthew", photo=True, orig="en", date=(10, 2026),
  en="Alessandro is an absolute gentleman! He’s extremely polite, knowledgeable, and professional in everything he does. He takes the time to explain things clearly and makes every lesson enjoyable and informative. I really appreciate his patience and dedication. I would highly recommend Alessandro to anyone looking for a great tutor!",
  es="¡Alessandro es todo un caballero! Es muy educado, sabe mucho y es profesional en todo lo que hace. Se toma el tiempo de explicar las cosas con claridad y hace que cada clase sea amena e instructiva. Valoro mucho su paciencia y su dedicación. ¡Recomiendo mucho a Alessandro a cualquiera que busque un gran tutor!",
  it="Alessandro è un vero gentiluomo! È estremamente educato, competente e professionale in tutto quello che fa. Si prende il tempo di spiegare le cose con chiarezza e rende ogni lezione piacevole e istruttiva. Apprezzo molto la sua pazienza e la sua dedizione. Consiglio vivamente Alessandro a chiunque cerchi un ottimo tutor!"),
 "harold": dict(name="Harold", photo=True, orig="es", date=(9, 2026),
  en="Great experience! The classes have been very practical and help me ground AI ideas directly into my projects and real needs.",
  es="¡Buena experiencia! Las clases han sido muy prácticas y me ayudan a aterrizar ideas de AI directamente a mis proyectos y necesidades reales.",
  it="Bella esperienza! Le lezioni sono state molto pratiche e mi aiutano a portare le idee sull’AI direttamente nei miei progetti e nelle mie esigenze reali."),
 "yousif": dict(name="yousif", photo=True, orig="en", date=(9, 2026),
  en="Alessandro was very helpful planning out my AI learning road-map which was very hard to do on my own.",
  es="Alessandro me ayudó mucho a planificar mi hoja de ruta para aprender IA, algo que me resultaba muy difícil hacer solo.",
  it="Alessandro mi ha aiutato molto a pianificare il mio percorso di apprendimento dell’AI, che da solo era molto difficile da fare."),
 "sam": dict(name="Sam", photo=True, orig="en", date=(9, 2026),
  en="Great work and great lesson.",
  es="Gran trabajo y gran clase.",
  it="Ottimo lavoro e ottima lezione."),
 "bertoncello": dict(name="Bertoncello", photo=False, orig="it", date=(8, 2026),
  en="I started this course without having a precise plan, but I felt that AI was the right direction and that it could help me develop new skills. Alessandro is truly amazing: talking to him is a breath of fresh air! In addition to explaining the topics clearly and concretely, he is a true guide in the world of AI. He really tries to understand where you are starting from and where you want to go, building a tailored path. For me, this approach is essential. I highly recommend him to anyone who wants to approach AI with method, curiosity, and a clear direction. Thank you, Alessandro!",
  es="Empecé este curso sin un plan preciso, pero sentía que la IA era la dirección correcta y que podía ayudarme a desarrollar nuevas competencias. Alessandro es realmente genial: ¡hablar con él es un soplo de aire fresco! Además de explicar los temas de forma clara y concreta, es un verdadero guía en el mundo de la IA. Intenta entender de verdad de dónde partes y adónde quieres llegar, y construye un recorrido a medida. Para mí este enfoque es esencial. Lo recomiendo mucho a quien quiera acercarse a la IA con método, curiosidad y una dirección clara. ¡Gracias, Alessandro!",
  it="Ho iniziato questo corso senza avere un piano preciso, ma sentivo che l’AI fosse la direzione giusta e che potesse aiutarmi a sviluppare nuove competenze. Alessandro è davvero super: parlare con lui è un toccasana! Oltre a spiegare gli argomenti in modo chiaro e concreto, è una vera guida nel mondo dell’AI. Cerca di capire davvero da dove parti e dove vuoi arrivare, costruendo un percorso su misura. Per me questo approccio è essenziale. Lo consiglio vivamente a chiunque voglia avvicinarsi all’AI con metodo, curiosità e una direzione chiara. Grazie Alessandroooo!"),
 "enrico": dict(name="Enrico", photo=False, orig="it", date=(8, 2026),
  en="Alessandro is a very sociable and well-prepared person, capable of listening to expressed needs and guiding you throughout the journey.",
  es="Alessandro es una persona tan sociable como preparada, capaz de escuchar las necesidades que le planteas y de guiarte durante el recorrido.",
  it="Alessandro è una persona molto socievole quanto preparata, capace di ascoltare le esigenze espresse e guidarti durante il percorso."),
 "leonardo": dict(name="Leonardo", photo=True, orig="it", date=(8, 2026),
  en="Alessandro is very attentive to listening to the needs of his students, he is available and very knowledgeable. I absolutely recommend!",
  es="Alessandro está muy atento a escuchar las necesidades de sus alumnos, es accesible y está muy preparado. ¡Totalmente recomendable!",
  it="Alessandro è molto attento ad ascoltare i bisogni dei suoi allievi, è disponibile e molto preparato. Consiglio assolutamente!"),
 "francesco": dict(name="Francesco", photo=False, orig="en", date=(7, 2026),
  en="I’m taking a few minutes to write a review, something I rarely do, but I’m more than happy to do it for Alessandro. In my line of work, marketing, I’m contacted daily by professionals offering various services; often, upon evaluation, these turn out to be superficial: lots of talk but few tangible tools to take away. I met Alessandro through the Preply platform because I needed to learn how to use AI tools to create high-quality videos. I started from scratch. I took weekly lessons with Alessandro. He was incredibly skilled; after a series of sessions, he had me working independently. Alessandro is all about results rather than empty talk; while we established a great rapport right away, the lessons were focused and efficient, zero philosophizing and plenty of practical, hands-on application. He assessed both my starting level (which was virtually nil) and my specific needs, then designed a program that enabled me to achieve the goals I’d set. He taught me how to save money on AI by avoiding unnecessary subscriptions, and we worked through every detail, no matter how small. He was patient with me and structured a program that culminated in a professional video; I presented it at a major international conference in Milan, and it was a huge success. I’m now continuing my journey of mastering AI with him, tackling new goals.",
  es="Dedico unos minutos a escribir una reseña, algo que rara vez hago, pero con Alessandro lo hago encantado. En mi trabajo, el marketing, me contactan a diario profesionales que ofrecen todo tipo de servicios; a menudo, al evaluarlos, resultan superficiales: mucha palabrería y pocas herramientas concretas. Conocí a Alessandro en Preply porque necesitaba aprender a usar herramientas de IA para crear vídeos de alta calidad. Empecé desde cero. Hice clases semanales con Alessandro. Fue increíblemente competente; tras una serie de sesiones, ya trabajaba de forma autónoma. Alessandro va a los resultados, no a la palabrería; conectamos enseguida, y las clases fueron concretas y eficientes, cero filosofía y mucha aplicación práctica. Evaluó tanto mi nivel inicial (prácticamente nulo) como mis necesidades específicas, y diseñó un programa que me permitió alcanzar los objetivos que me había marcado. Me enseñó a ahorrar en IA evitando suscripciones innecesarias, y trabajamos cada detalle, por pequeño que fuera. Fue paciente conmigo y estructuró un programa que culminó en un vídeo profesional; lo presenté en un importante congreso internacional en Milán y fue un gran éxito. Ahora sigo con él mi camino para dominar la IA, con nuevos objetivos.",
  it="Mi prendo qualche minuto per scrivere una recensione, cosa che faccio di rado, ma per Alessandro lo faccio più che volentieri. Nel mio lavoro, il marketing, vengo contattato ogni giorno da professionisti che offrono servizi di vario tipo; spesso, a una valutazione attenta, si rivelano superficiali: tante parole e pochi strumenti concreti. Ho conosciuto Alessandro su Preply perché avevo bisogno di imparare a usare gli strumenti di AI per creare video di alta qualità. Sono partito da zero. Ho fatto lezioni settimanali con Alessandro. È stato incredibilmente competente; dopo una serie di sessioni, ero in grado di lavorare in autonomia. Alessandro punta ai risultati, non alle chiacchiere; abbiamo creato subito un ottimo rapporto, e le lezioni sono state mirate ed efficienti, zero filosofia e tanta applicazione pratica. Ha valutato sia il mio livello di partenza (praticamente nullo) sia le mie esigenze specifiche, poi ha costruito un programma che mi ha permesso di raggiungere gli obiettivi che mi ero dato. Mi ha insegnato a risparmiare sull’AI evitando abbonamenti inutili, e abbiamo lavorato su ogni dettaglio, anche il più piccolo. È stato paziente con me e ha strutturato un programma culminato in un video professionale; l’ho presentato a un’importante conferenza internazionale a Milano ed è stato un enorme successo. Ora continuo con lui il mio percorso per padroneggiare l’AI, con nuovi obiettivi."),
}
LANGNAME = {
 "en": {"en": "English", "es": "Spanish", "it": "Italian"},
 "es": {"en": "inglés", "es": "español", "it": "italiano"},
 "it": {"en": "inglese", "es": "spagnolo", "it": "italiano"},
}
L = {
 "en": dict(label="Student review", tr="translated from {}", stars="5 out of 5 stars", bubble=("I'm teaching", "AI"),
   more="Read full review", close="Close", prev="Previous review", next="Next review", carousel="Student reviews",
   eyebrow=f"Reviews · 5.0 on Preply from {COUNT} students", h2="What my students <em>say.</em>",
   lead="Every review from my Preply profile, in full.", all="See them on Preply",
   hc_h2="Happy <em>clients.</em>"),
 "es": dict(label="Reseña de estudiante", tr="traducida del {}", stars="5 de 5 estrellas", bubble=("Doy clases de", "IA"),
   more="Leer la reseña completa", close="Cerrar", prev="Reseña anterior", next="Reseña siguiente", carousel="Reseñas de estudiantes",
   eyebrow=f"Reseñas · 5,0 en Preply de {COUNT} estudiantes", h2="Qué dicen mis <em>estudiantes.</em>",
   lead="Todas las reseñas de mi perfil de Preply, completas.", all="Verlas en Preply",
   hc_h2="Clientes <em>satisfechos.</em>"),
 "it": dict(label="Recensione studente", tr="tradotta dall’{}", stars="5 stelle su 5", bubble=("Do lezioni di", "AI"),
   more="Leggi la recensione completa", close="Chiudi", prev="Recensione precedente", next="Recensione successiva", carousel="Recensioni degli studenti",
   eyebrow=f"Recensioni · 5,0 su Preply da {COUNT} studenti", h2="Cosa dicono i miei <em>studenti.</em>",
   lead="Tutte le recensioni del mio profilo Preply, complete.", all="Vedile su Preply",
   hc_h2="Clienti <em>soddisfatti.</em>"),
}
def label(key, lang):
    r = REVIEWS[key]; u = L[lang]
    if r["orig"] == lang:
        return u["label"]
    t = u["tr"].format(LANGNAME[lang][r["orig"]])
    if lang == "it" and r["orig"] == "es":
        t = "tradotta dallo spagnolo"
    return f'{u["label"]} · {t}'


# ---- Google reviews (https://maps.app.goo.gl/XujNNN2Rtkp3RoAt9), read 22 Dec 2026. Typos fixed. ----
# Update GOOGLE_COUNT, COUNT and LESSONS when the numbers move: they feed the proof line under the homepage button.
GOOGLE = "https://maps.app.goo.gl/XujNNN2Rtkp3RoAt9"
GOOGLE_COUNT = 6
LESSONS = 130
GOOGLE_REVIEWS = [
 dict(name="Jelena L.",
  en="Alex is very knowledgeable in AI matters and made my life easier :) He taught me easy to use AI tools that help me with my daily tasks. I am a solopreneur (coach & therapist) and not having a team was a bummer for me, because I was overloaded with the things I needed to do. With Alex’s help I could outsource some tasks to AI and spend more of my energy and focus on my clients.",
  es="Alex sabe muchísimo de IA y me ha hecho la vida más fácil :) Me enseñó herramientas de IA fáciles de usar que me ayudan con mis tareas diarias. Soy emprendedora individual (coach y terapeuta) y no tener equipo me pesaba, porque estaba sobrecargada de cosas por hacer. Con la ayuda de Alex pude delegar algunas tareas en la IA y dedicar más energía y atención a mis clientes.",
  it="Alex è molto preparato in tema di AI e mi ha reso la vita più facile :) Mi ha insegnato strumenti di AI facili da usare che mi aiutano nelle attività quotidiane. Sono una solopreneur (coach e terapeuta) e non avere un team mi pesava, perché ero sovraccarica di cose da fare. Con l’aiuto di Alex ho potuto delegare alcune attività all’AI e dedicare più energia e attenzione ai miei clienti."),
 dict(name="Andrea C.",
  en="I wanted to understand how to use AI in a more practical way, especially in my professional life. I really appreciated how curious he was about my project and how much time he took to understand what we do and what we need. His marketing background also added a lot of value, as he helped me see our product from a different perspective and think about ways we could improve it. He explains things clearly, really listens, and adapts everything to your specific needs. Definitely recommended! Thank you so much Alex!",
  es="Quería entender cómo usar la IA de una forma más práctica, sobre todo en mi vida profesional. Valoré mucho su curiosidad por mi proyecto y el tiempo que dedicó a entender qué hacemos y qué necesitamos. Su experiencia en marketing también aportó mucho valor: me ayudó a ver nuestro producto desde otra perspectiva y a pensar en cómo mejorarlo. Explica las cosas con claridad, escucha de verdad y lo adapta todo a tus necesidades. ¡Totalmente recomendable! ¡Muchas gracias, Alex!",
  it="Volevo capire come usare l’AI in modo più pratico, soprattutto nella mia vita professionale. Ho apprezzato molto la sua curiosità per il mio progetto e il tempo che ha dedicato a capire cosa facciamo e di cosa abbiamo bisogno. Anche la sua esperienza nel marketing ha dato molto valore: mi ha aiutato a vedere il nostro prodotto da una prospettiva diversa e a pensare a come migliorarlo. Spiega le cose con chiarezza, ascolta davvero e adatta tutto alle tue esigenze. Consigliatissimo! Grazie mille Alex!"),
 dict(name="Ettore S.",
  en="Alex is an incredible AI instructor. His knowledge, professionalism, and ability to explain complex topics in a clear and practical way are truly outstanding. I work in a corporate environment, managing significant business revenues, and understanding how to leverage AI effectively has become increasingly important in my role. Alex provided me with valuable insights into the different AI tools available, explaining their features, practical applications, and how they can be used to improve efficiency and business performance. His guidance has been extremely helpful, and I have gained a much better understanding of the AI landscape and the opportunities these tools can offer in a corporate environment. I highly recommend Alex to anyone looking to deepen their knowledge of AI and understand how to put it into practice. An excellent teacher and a truly valuable learning experience!",
  es="Alex es un formador de IA increíble. Sus conocimientos, su profesionalidad y su capacidad para explicar temas complejos de forma clara y práctica son realmente excepcionales. Trabajo en un entorno corporativo, gestionando ingresos importantes, y entender cómo aprovechar bien la IA es cada vez más relevante en mi puesto. Alex me dio una visión muy valiosa de las distintas herramientas de IA disponibles, explicándome sus funciones, sus aplicaciones prácticas y cómo usarlas para mejorar la eficiencia y los resultados del negocio. Su orientación me ha sido de gran ayuda, y ahora entiendo mucho mejor el panorama de la IA y las oportunidades que estas herramientas ofrecen en un entorno corporativo. Recomiendo mucho a Alex a quien quiera profundizar en la IA y entender cómo ponerla en práctica. ¡Un profesor excelente y una experiencia de aprendizaje muy valiosa!",
  it="Alex è un formatore di AI incredibile. Le sue conoscenze, la professionalità e la capacità di spiegare argomenti complessi in modo chiaro e pratico sono davvero eccezionali. Lavoro in un contesto corporate, gestendo ricavi importanti, e capire come sfruttare bene l’AI è diventato sempre più importante nel mio ruolo. Alex mi ha dato una visione preziosa dei diversi strumenti di AI disponibili, spiegandomi le funzionalità, le applicazioni pratiche e come usarli per migliorare l’efficienza e i risultati aziendali. La sua guida è stata estremamente utile, e ora capisco molto meglio il panorama dell’AI e le opportunità che questi strumenti offrono in un contesto corporate. Consiglio vivamente Alex a chiunque voglia approfondire l’AI e capire come metterla in pratica. Un ottimo insegnante e un’esperienza di apprendimento davvero preziosa!"),
]
HOME_TXT = {
 "en": dict(vid="Open the video", hp="Preply reviews", hg="Google reviews", eye=f"5.0 on Preply · {COUNT} reviews — 5.0 on Google · {GOOGLE_COUNT} reviews", h2="What clients <em>say.</em>", g="Google review", all="See them on Google",
   p=f"5.0 on Preply ({COUNT} reviews)", q=f"5.0 on Google ({GOOGLE_COUNT} reviews)", n=f"{LESSONS}+ lessons taught"),
 "es": dict(vid="Abrir el vídeo", hp="Reseñas en Preply", hg="Reseñas en Google", eye=f"5,0 en Preply · {COUNT} reseñas — 5,0 en Google · {GOOGLE_COUNT} reseñas", h2="Qué dicen los <em>clientes.</em>", g="Reseña de Google", all="Verlas en Google",
   p=f"5,0 en Preply ({COUNT} reseñas)", q=f"5,0 en Google ({GOOGLE_COUNT} reseñas)", n=f"Más de {LESSONS} clases impartidas"),
 "it": dict(vid="Apri il video", hp="Recensioni su Preply", hg="Recensioni su Google", eye=f"5,0 su Preply · {COUNT} recensioni — 5,0 su Google · {GOOGLE_COUNT} recensioni", h2="Cosa dicono i <em>clienti.</em>", g="Recensione Google", all="Vedile su Google",
   p=f"5,0 su Preply ({COUNT} recensioni)", q=f"5,0 su Google ({GOOGLE_COUNT} recensioni)", n=f"Oltre {LESSONS} lezioni"),
}
FAQ_H = {"en": "Before you <em>book.</em>", "es": "Antes de <em>reservar.</em>", "it": "Prima di <em>prenotare.</em>"}
FAQ = {
 "en": [("Do I need to be technical?", "No. Most clients aren't. We work in plain language on your own files, and no code is needed."),
  ("Is my business data safe?", "Everything is built in your own accounts, so your files stay in tools you control. Before connecting anything we agree what the AI may read, check the tool's privacy settings, and keep out whatever you don't want shared."),
  ("Which tools do you use?", "We start from what you already pay for: Google Workspace or Microsoft 365, ChatGPT, Claude, your accounting or job management software, and spreadsheets. I add a tool only when it earns its place."),
  ("What happens after the diagnostic call?", "You get a written recap with the first process to fix and a clear next step. If you continue with a sprint or a partnership within 7 days, the 49€ is credited in full. If you don't, the recap is still yours."),
  ("What if AI isn't the answer?", "I'll tell you. Sometimes the fix is a simpler process, an agency or an in-house hire, and the call is where we find out.")],
 "es": [("¿Necesito conocimientos técnicos?", "No. La mayoría de mis clientes no los tienen. Trabajamos en lenguaje sencillo sobre tus propios archivos y sin código."),
  ("¿Están seguros los datos de mi negocio?", "Todo se construye en tus propias cuentas, así que tus archivos se quedan en herramientas que controlas tú. Antes de conectar nada acordamos qué puede leer la IA, revisamos la configuración de privacidad de la herramienta y dejamos fuera lo que no quieras compartir."),
  ("¿Qué herramientas usas?", "Partimos de lo que ya pagas: Google Workspace o Microsoft 365, ChatGPT, Claude, tu programa de contabilidad o de gestión de trabajos y las hojas de cálculo. Solo añado una herramienta cuando compensa."),
  ("¿Qué pasa después de la llamada de diagnóstico?", "Recibes un resumen por escrito con el primer proceso que conviene arreglar y un siguiente paso claro. Si continúas con un sprint o una colaboración mensual en 7 días, los 49€ se descuentan por completo. Si no, el resumen es tuyo igualmente."),
  ("¿Y si la IA no es la solución?", "Te lo diré. A veces la solución es un proceso más simple, una agencia o contratar a alguien, y la llamada sirve para averiguarlo.")],
 "it": [("Servono competenze tecniche?", "No. La maggior parte dei miei clienti non ne ha. Lavoriamo in parole semplici sui tuoi file, senza codice."),
  ("I dati della mia azienda sono al sicuro?", "Tutto viene costruito nei tuoi account, quindi i tuoi file restano in strumenti che controlli tu. Prima di collegare qualsiasi cosa concordiamo cosa può leggere l'IA, controlliamo le impostazioni di privacy dello strumento e lasciamo fuori ciò che non vuoi condividere."),
  ("Quali strumenti usi?", "Partiamo da quello che paghi già: Google Workspace o Microsoft 365, ChatGPT, Claude, il tuo software di contabilità o di gestione lavori e i fogli di calcolo. Aggiungo uno strumento solo quando serve davvero."),
  ("Cosa succede dopo la call diagnostica?", "Ricevi un riepilogo scritto con il primo processo da sistemare e un prossimo passo chiaro. Se prosegui con uno sprint o una partnership entro 7 giorni, i 49€ vengono scalati per intero. Se no, il riepilogo resta tuo."),
  ("E se l'IA non fosse la risposta?", "Te lo dirò. A volte la soluzione è un processo più semplice, un'agenzia o un'assunzione, e la call serve proprio a capirlo.")],
}
