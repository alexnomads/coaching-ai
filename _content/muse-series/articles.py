# Content for the 3 Meta Muse articles. Facts checked 9 Dec 2026 against the sources listed in each article.
import __main__ as _B
S_META_EU, S_PLANS, S_TNW, S_SMB, S_SMT, S_MV, S_EDITS, S_OPUS, HIGGS, VENICE = (_B.S_META_EU, _B.S_PLANS, _B.S_TNW, _B.S_SMB, _B.S_SMT, _B.S_MV, _B.S_EDITS, _B.S_OPUS, _B.HIGGS, _B.VENICE)

ARTICLES = {}

# ---------------------------------------------------------------- 01 what is Muse
D1 = "01-what-is-meta-muse"
I1 = "muse-01-what-is-meta-muse"
ARTICLES[D1] = {
"en": dict(
 en_slug="what-is-meta-muse-ai-agent", stem="what-is-meta-muse-ai-agent", imgdir=I1, tag="AI Agents", read=7,
 title="What is Meta Muse? How to use Meta's AI agent",
 og_title="What is Meta Muse? How to use Meta's new AI agent (now in Europe)",
 desc="Meta Muse explained: what the AI agent does, what it costs (free, $20, $100), privacy controls, the EU launch and 5 first tasks to try this week.",
 excerpt="Meta's personal AI agent books, buys, chases refunds and keeps working after you close the app. What it does, what it costs, and five first tasks to hand it.",
 keywords="what is Meta Muse, Meta Muse AI agent, how to use Muse, Muse Meta price, Muse Spark, Muse EU launch, personal AI agent",
 alt="Meta Muse AI agent mascot working on a laptop, AI Coach Alex guide to Meta's personal AI agent",
 h1="What is Meta Muse?", h1em="How to use Meta's new AI agent",
 dek="Meta's personal AI agent is now live in the US, the UK and, since 7 December, the whole EU. Here is what it does, what it costs and how to start with it without handing over your whole life.",
 tldr="<strong>Muse is Meta's personal AI agent: you give it a task, it works through the steps on its own cloud computer and asks your approval before anything important.</strong> It runs on the Muse Spark model, works in the Muse app, on muse.ai and inside WhatsApp, and is free for most use, with paid plans at $20 and $100 a month. Since 7 December 2026 anyone 18 or over in the EU can use it.",
 early=("Want an agent set up around your real work?", "In a 50-minute call we pick the first three tasks worth handing to an AI agent, and set it up together, with the right permissions.", "Book a 49€ call →"),
 end=("Not sure which AI agent fits you?", "Muse, ChatGPT, Claude, Grok or a private setup: we test your own tasks and pick one, in a single call.", "Book a 49€ call →"), end2=("/personal-ai-agent.html", "Your own AI agent, set up with you"),
 body="""    <p>Every big AI lab now has an "agent": software that doesn't just answer, it does the job. Meta's is called Muse, and it is the one most people will meet first, because it lives inside WhatsApp. I've been testing it since the UK launch. Here is the plain-language version.</p>
    <h2>What does Muse actually do?</h2>
    <p>You describe a goal, Muse turns it into a plan and works through it across the apps and websites you connect. Meta's own examples: booking travel, sorting a shopping list, chasing a refund, lowering a bill, selling a car for more. It opens a browser, fills in forms, sends emails, and <strong>keeps working after you close the app</strong>, coming back when something changes or when it needs your yes.</p>
    <ul>
      <li><strong>Its own computer.</strong> Every Muse runs on a private virtual machine in Meta's cloud. Your logins live there, and Meta says Muse can't see your passwords or payment methods.</li>
      <li><strong>Approval gates.</strong> It asks before sending an email or making a purchase.</li>
      <li><strong>Custom tools.</strong> Ask for a tracker, an itinerary, a study guide or a dashboard and it builds one. It can also keep "spaces", like a weekly family planner, that you pin in the app.</li>
      <li><strong>Memory across apps.</strong> You pick its name, look and personality, and the same memory follows you between the Muse app and WhatsApp.</li>
    </ul>
{{EARLY}}
    <h2>Where can you use it, and how much does it cost?</h2>
    <p>Muse launched in the US on 8 September, in the UK on 24 November and across the EU on 7 December 2026. You need to be 18 or over. It works on iOS, Android, at muse.ai and in WhatsApp; Meta says its AI glasses come next.</p>
    <table class="risk-table">
      <thead><tr><th>Plan</th><th>Price</th><th>Weekly allowance</th><th>AI phone calls</th></tr></thead>
      <tbody>
        <tr><td>Free</td><td>$0</td><td>Enough for most people, says Meta</td><td>–</td></tr>
        <tr><td>Power</td><td>$20 / month</td><td>500M Muse tokens</td><td>10 a day</td></tr>
        <tr><td>Maximum</td><td>$100 / month</td><td>3B Muse tokens</td><td>20 a day</td></tr>
      </tbody>
    </table>
    <p>Meta's help page lists prices in dollars only and says benefits can vary by region, so check the in-app price before you subscribe in Europe. Start on the free plan: you'll know within a week whether you hit the limit.</p>
    <h2>Five first tasks to hand Muse this week</h2>
    <ol>
      <li><strong>The inbox triage.</strong> "Go through my email from the last 3 days. List what needs a reply from me, draft the three easiest replies, don't send anything."</li>
      <li><strong>The refund chase.</strong> "I returned [item] to [shop] on [date] and haven't been refunded. Find the order, contact them and keep following up until it's sorted. Ask me before you send each message."</li>
      <li><strong>The trip plan.</strong> "Plan a 3-day trip to [city] in [month] for two, budget [€]. Compare three hotels and two train/flight options. Book nothing."</li>
      <li><strong>The bill check.</strong> "Here's my phone/internet bill. Find a cheaper equivalent plan and tell me exactly how to switch."</li>
      <li><strong>The weekly space.</strong> "Build me a weekly planner space with my calendar, my gym days and a shopping list I can add to from WhatsApp."</li>
    </ol>
    <p>Notice the pattern: every prompt says what <em>not</em> to do yet. Agents are only as safe as the limits you write into the task.</p>
    <h2>Privacy: what Meta promises, and what I'd still do</h2>
    <p>Meta says your Muse conversations and the data on its virtual computer aren't shared with its advertising systems, that private messages like emails and Instagram DMs aren't used to train its models, and that you can switch off training on your Muse chats in Settings. You can also see what Muse has done and plans to do, and choose what it remembers.</p>
    <p>That's a solid design on paper. In practice I tell my students three things: connect one service at a time, set each connector to the lowest access level that still does the job, and never give an agent your main bank account. The European Commission is still discussing Muse with Meta, so expect the EU version to change over the coming months.</p>
    <h2>Is Muse better than ChatGPT, Claude or Grok?</h2>
    <p>Different jobs. Muse is strongest where Meta already is: WhatsApp, Instagram, shopping and everyday errands. ChatGPT and Claude are still stronger for long documents, analysis and writing; Grok is tied to X. Next week I'm publishing a full comparison hub, Claude vs ChatGPT vs Venice vs Grok vs Muse, with the tasks each one wins. Tomorrow: how small businesses can use Muse.</p>""",
 faq=[
  ("What is Meta Muse?", "Muse is Meta's personal AI agent. You give it a task or a goal and it works through the steps across your connected apps and websites, on its own cloud computer, asking your approval before important actions like sending an email or paying."),
  ("Is Meta Muse free?", "Yes, Muse is free for most uses. Meta also sells a Power plan at $20 a month (500M tokens a week, 10 AI phone calls a day) and a Maximum plan at $100 a month (3B tokens a week, 20 calls a day). Prices in euros are shown in the app."),
  ("Is Muse available in Europe?", "Yes. Meta made Muse available across the EU on 7 December 2026 for adults 18 and over, on iOS, Android, muse.ai and WhatsApp. It reached the UK on 24 November and the US on 8 September."),
  ("Can Muse see my passwords?", "Meta says no: each Muse runs on its own virtual computer where your logins are stored, and Muse has no visibility into your passwords or payment methods. It still asks for approval before purchases."),
  ("What model does Muse use?", "Muse runs on Muse Spark, the first model from Meta Superintelligence Labs, built for agentic work."),
 ],
 sources=f"{S_META_EU}; {S_PLANS}; {S_TNW}."),

"es": dict(
 en_slug="what-is-meta-muse-ai-agent", stem="muse-de-meta-agente-ia-espana-que-es-como-usarlo", imgdir=I1, tag="Agentes de IA", read=7,
 title="Muse de Meta llega a España: qué es y cómo usarlo",
 og_title="Muse de Meta ya está en España: qué es el agente de IA y cómo usarlo",
 desc="Muse, el agente de IA de Meta, ya funciona en España y en toda la UE. Qué hace, cuánto cuesta, privacidad y 5 primeras tareas para probarlo esta semana.",
 excerpt="Desde el 7 de diciembre el agente personal de Meta funciona en España y en toda la UE: reserva, compra, reclama reembolsos y sigue trabajando con la app cerrada.",
 keywords="Muse de Meta, Muse Meta España, agente de IA Meta, qué es Muse, cómo usar Muse, Muse precio, Muse Unión Europea, Muse WhatsApp",
 alt="La mascota de Muse, el agente de IA de Meta, con una bandera de España en una terraza: Muse ya disponible en España",
 h1="Muse de Meta ya está en España:", h1em="qué es y cómo usarlo",
 dek="Desde el 7 de diciembre de 2026 el agente personal de IA de Meta funciona en toda la Unión Europea, también en España. Qué hace, cuánto cuesta y cómo empezar sin entregarle toda tu vida.",
 tldr="<strong>Muse es el agente personal de IA de Meta: le das una tarea, la resuelve paso a paso en su propio ordenador en la nube y te pide permiso antes de cualquier acción importante.</strong> Desde el 7 de diciembre de 2026 lo puede usar cualquier mayor de 18 años en la UE, en la app de Muse, en muse.ai y dentro de WhatsApp. Es gratis para la mayoría de usos, con planes de pago de 20 $ y 100 $ al mes.",
 early=("¿Quieres un agente montado sobre tu trabajo real?", "En una llamada de 50 minutos elegimos las tres primeras tareas que merece la pena dar a un agente de IA y lo configuramos juntos, con los permisos correctos.", "Reservar llamada de 49 € →"),
 end=("¿No sabes qué agente de IA te conviene?", "Muse, ChatGPT, Claude, Grok o una opción privada: probamos tus propias tareas y elegimos uno en una sola llamada.", "Reservar llamada de 49 € →"), end2=("/ai-for-business-owners.es.html", "Evaluación de IA para dueños de negocio"),
 body="""    <p>Europa ha sido un mercado difícil para los agentes de IA: Google dejó su agente Gemini Spark fuera de la región en septiembre. Meta, en cambio, abrió Muse a toda la UE el 7 de diciembre, dos semanas después del Reino Unido. Y como vive dentro de WhatsApp, será el primer agente que mucha gente en España use de verdad. Lo pruebo desde el lanzamiento británico; aquí va la versión clara.</p>
    <h2>¿Qué hace exactamente Muse?</h2>
    <p>Le describes un objetivo, Muse lo convierte en un plan y lo ejecuta en las apps y webs que conectes. Los ejemplos de Meta: reservar un viaje, organizar la lista de la compra, reclamar un reembolso, bajar una factura, vender el coche por más. Abre un navegador, rellena formularios, envía correos y <strong>sigue trabajando aunque cierres la app</strong>, y vuelve cuando algo cambia o necesita tu sí.</p>
    <ul>
      <li><strong>Su propio ordenador.</strong> Cada Muse funciona en una máquina virtual privada en la nube de Meta. Tus accesos se guardan ahí, y Meta asegura que Muse no ve tus contraseñas ni tus métodos de pago.</li>
      <li><strong>Te pide permiso.</strong> Antes de enviar un correo o hacer una compra, pregunta.</li>
      <li><strong>Herramientas a medida.</strong> Pídele un control de gastos, un itinerario, una guía de estudio o un panel y lo construye. También crea "espacios", como un planificador familiar semanal, que fijas en la app.</li>
      <li><strong>Memoria entre apps.</strong> Eliges su nombre, aspecto y personalidad, y la misma memoria te sigue entre la app de Muse y WhatsApp.</li>
    </ul>
{{EARLY}}
    <h2>¿Dónde se usa y cuánto cuesta en España?</h2>
    <p>Muse llegó a EE. UU. el 8 de septiembre, al Reino Unido el 24 de noviembre y a toda la UE el 7 de diciembre de 2026. Hay que tener 18 años o más. Funciona en iOS, Android, en muse.ai y en WhatsApp; las gafas con IA de Meta llegarán más adelante.</p>
    <table class="risk-table">
      <thead><tr><th>Plan</th><th>Precio</th><th>Cupo semanal</th><th>Llamadas con IA</th></tr></thead>
      <tbody>
        <tr><td>Gratis</td><td>0 €</td><td>Suficiente para la mayoría, según Meta</td><td>–</td></tr>
        <tr><td>Power</td><td>20 $ / mes</td><td>500M tokens de Muse</td><td>10 al día</td></tr>
        <tr><td>Maximum</td><td>100 $ / mes</td><td>3.000M tokens de Muse</td><td>20 al día</td></tr>
      </tbody>
    </table>
    <p>La página de ayuda de Meta solo muestra precios en dólares y avisa de que las ventajas pueden variar según la región, así que mira el precio en euros dentro de la app antes de suscribirte. Empieza con el plan gratuito: en una semana sabrás si llegas al límite.</p>
    <h2>Cinco primeras tareas para darle a Muse esta semana</h2>
    <ol>
      <li><strong>Ordenar el correo.</strong> "Revisa mi correo de los últimos 3 días. Dime qué necesita respuesta mía, redacta las tres respuestas más fáciles y no envíes nada."</li>
      <li><strong>Reclamar un reembolso.</strong> "Devolví [producto] a [tienda] el [fecha] y no me han devuelto el dinero. Busca el pedido, contáctales y sigue insistiendo hasta resolverlo. Pregúntame antes de enviar cada mensaje."</li>
      <li><strong>Planear una escapada.</strong> "Organiza 3 días en [ciudad] en [mes] para dos, presupuesto [€]. Compara tres hoteles y dos opciones de tren o avión. No reserves nada."</li>
      <li><strong>Revisar una factura.</strong> "Aquí tienes mi factura de móvil/fibra. Busca una tarifa equivalente más barata y dime exactamente cómo cambiarme."</li>
      <li><strong>El espacio semanal.</strong> "Créame un espacio de planificación semanal con mi calendario, mis días de gimnasio y una lista de la compra que pueda ampliar desde WhatsApp."</li>
    </ol>
    <p>Fíjate en el patrón: cada instrucción dice qué <em>no</em> hacer todavía. Un agente es tan seguro como los límites que escribes en la tarea.</p>
    <h2>Privacidad en la UE: lo que promete Meta y lo que yo haría igualmente</h2>
    <p>Meta dice que tus conversaciones con Muse y los datos de su ordenador virtual no se comparten con sus sistemas de publicidad, que los mensajes privados como correos y DMs de Instagram no se usan para entrenar sus modelos, y que puedes desactivar en Ajustes que tus chats con Muse entrenen su IA. También ves lo que Muse ha hecho y lo que planea hacer, y decides qué recuerda.</p>
    <p>Sobre el papel, el diseño es sólido. En la práctica, a mis alumnos les digo tres cosas: conecta un servicio cada vez, da a cada conexión el nivel de acceso más bajo que funcione y nunca le des a un agente tu cuenta bancaria principal. La Comisión Europea sigue en conversaciones con Meta sobre Muse, así que la versión europea puede cambiar en los próximos meses.</p>
    <h2>¿Es Muse mejor que ChatGPT, Claude o Grok?</h2>
    <p>Sirven para cosas distintas. Muse brilla donde Meta ya está: WhatsApp, Instagram, compras y recados del día a día. ChatGPT y Claude siguen siendo mejores con documentos largos, análisis y redacción; Grok va ligado a X. La semana que viene publico una comparativa completa, Claude vs ChatGPT vs Venice vs Grok vs Muse, con las tareas que gana cada uno. Mañana: cómo pueden usar Muse las pymes.</p>""",
 faq=[
  ("¿Qué es Muse de Meta?", "Muse es el agente personal de IA de Meta. Le das una tarea o un objetivo y la resuelve paso a paso en las apps y webs que conectes, en su propio ordenador en la nube, pidiendo tu permiso antes de acciones importantes como enviar un correo o pagar."),
  ("¿Muse está disponible en España?", "Sí. Meta abrió Muse en toda la Unión Europea, también en España, el 7 de diciembre de 2026, para mayores de 18 años, en iOS, Android, muse.ai y WhatsApp."),
  ("¿Cuánto cuesta Muse?", "Es gratis para la mayoría de usos. Meta vende también el plan Power a 20 $ al mes (500M tokens a la semana, 10 llamadas con IA al día) y el Maximum a 100 $ al mes (3.000M tokens, 20 llamadas al día). El precio en euros aparece en la app."),
  ("¿Muse ve mis contraseñas?", "Según Meta, no: cada Muse funciona en su propio ordenador virtual, donde se guardan tus accesos, y no ve tus contraseñas ni tus métodos de pago. Aun así pide permiso antes de comprar."),
  ("¿Se puede usar Muse desde WhatsApp?", "Sí. Puedes hablar con el mismo agente en la app de Muse o directamente en WhatsApp, y la memoria se comparte entre los dos."),
 ],
 sources=f"{S_META_EU}; {S_PLANS}; {S_TNW}."),

"it": dict(
 en_slug="what-is-meta-muse-ai-agent", stem="muse-di-meta-agente-ia-italia-cos-e-come-usarlo", imgdir=I1, tag="Agenti IA", read=7,
 title="Muse di Meta arriva in Italia: cos'è e come usarlo",
 og_title="Muse di Meta è arrivato in Italia: cos'è l'agente IA e come usarlo",
 desc="Muse, l'agente IA di Meta, ora funziona in Italia e in tutta l'UE. Cosa fa, quanto costa, privacy e 5 primi compiti da provare questa settimana.",
 excerpt="Dal 7 dicembre l'agente personale di Meta funziona in Italia e in tutta l'UE: prenota, compra, insegue i rimborsi e continua a lavorare ad app chiusa.",
 keywords="Muse di Meta, Muse Meta Italia, agente IA Meta, cos'è Muse, come usare Muse, Muse prezzo, Muse Unione Europea, Muse WhatsApp",
 alt="La mascotte di Muse, l'agente IA di Meta, in Vespa con la bandiera italiana: Muse ora disponibile in Italia",
 h1="Muse di Meta è arrivato in Italia:", h1em="cos'è e come usarlo",
 dek="Dal 7 dicembre 2026 l'agente personale di IA di Meta funziona in tutta l'Unione Europea, Italia compresa. Cosa fa, quanto costa e come iniziare senza consegnargli tutta la tua vita.",
 tldr="<strong>Muse è l'agente personale di IA di Meta: gli dai un compito, lo porta avanti passo per passo sul suo computer nel cloud e ti chiede l'ok prima di ogni azione importante.</strong> Dal 7 dicembre 2026 può usarlo chiunque abbia almeno 18 anni nell'UE, nell'app Muse, su muse.ai e dentro WhatsApp. È gratis per la maggior parte degli usi, con piani a pagamento da 20 $ e 100 $ al mese.",
 early=("Vuoi un agente costruito sul tuo lavoro vero?", "In una call di 50 minuti scegliamo i primi tre compiti che vale la pena affidare a un agente IA e lo configuriamo insieme, con i permessi giusti.", "Prenota la call da 49 € →"),
 end=("Non sai quale agente IA fa per te?", "Muse, ChatGPT, Claude, Grok o una soluzione privata: proviamo i tuoi compiti reali e ne scegliamo uno in una sola call.", "Prenota la call da 49 € →"), end2=("/ai-for-business-owners.it.html", "Valutazione IA per imprenditori"),
 body="""    <p>L'Europa è stata un mercato difficile per gli agenti IA: Google ha lasciato fuori dalla regione il suo agente Gemini Spark a settembre. Meta invece ha aperto Muse a tutta l'UE il 7 dicembre, due settimane dopo il Regno Unito. E siccome vive dentro WhatsApp, sarà il primo agente che molti in Italia useranno davvero. Lo provo dal lancio britannico: ecco la versione chiara.</p>
    <h2>Cosa fa esattamente Muse?</h2>
    <p>Gli descrivi un obiettivo, Muse lo trasforma in un piano e lo porta avanti nelle app e nei siti che colleghi. Gli esempi di Meta: prenotare un viaggio, organizzare la lista della spesa, inseguire un rimborso, abbassare una bolletta, vendere l'auto a un prezzo migliore. Apre un browser, compila moduli, invia email e <strong>continua a lavorare anche se chiudi l'app</strong>, e torna quando qualcosa cambia o serve il tuo sì.</p>
    <ul>
      <li><strong>Un computer tutto suo.</strong> Ogni Muse gira su una macchina virtuale privata nel cloud di Meta. I tuoi accessi restano lì, e Meta dice che Muse non vede le tue password né i tuoi metodi di pagamento.</li>
      <li><strong>Chiede il permesso.</strong> Prima di inviare un'email o fare un acquisto, chiede.</li>
      <li><strong>Strumenti su misura.</strong> Chiedigli un tracker delle spese, un itinerario, una guida di studio o una dashboard e la costruisce. Crea anche degli "spazi", come un planner familiare settimanale, da fissare nell'app.</li>
      <li><strong>Memoria tra le app.</strong> Scegli nome, aspetto e personalità, e la stessa memoria ti segue tra l'app Muse e WhatsApp.</li>
    </ul>
{{EARLY}}
    <h2>Dove si usa e quanto costa in Italia?</h2>
    <p>Muse è arrivato negli Stati Uniti l'8 settembre, nel Regno Unito il 24 novembre e in tutta l'UE il 7 dicembre 2026. Serve avere almeno 18 anni. Funziona su iOS, Android, su muse.ai e in WhatsApp; gli occhiali con IA di Meta arriveranno più avanti.</p>
    <table class="risk-table">
      <thead><tr><th>Piano</th><th>Prezzo</th><th>Quota settimanale</th><th>Chiamate con IA</th></tr></thead>
      <tbody>
        <tr><td>Gratis</td><td>0 €</td><td>Basta per la maggior parte, secondo Meta</td><td>–</td></tr>
        <tr><td>Power</td><td>20 $ / mese</td><td>500M token Muse</td><td>10 al giorno</td></tr>
        <tr><td>Maximum</td><td>100 $ / mese</td><td>3 miliardi di token Muse</td><td>20 al giorno</td></tr>
      </tbody>
    </table>
    <p>La pagina di aiuto di Meta mostra solo prezzi in dollari e avvisa che i vantaggi possono variare per regione, quindi controlla il prezzo in euro nell'app prima di abbonarti. Parti dal piano gratuito: in una settimana capisci se arrivi al limite.</p>
    <h2>Cinque primi compiti da affidare a Muse questa settimana</h2>
    <ol>
      <li><strong>Mettere ordine nella posta.</strong> "Guarda le mie email degli ultimi 3 giorni. Dimmi quali richiedono una mia risposta, scrivi le tre risposte più semplici e non inviare nulla."</li>
      <li><strong>Inseguire un rimborso.</strong> "Ho restituito [prodotto] a [negozio] il [data] e non mi hanno rimborsato. Trova l'ordine, contattali e insisti finché non è risolto. Chiedimi prima di inviare ogni messaggio."</li>
      <li><strong>Pianificare un weekend.</strong> "Organizza 3 giorni a [città] a [mese] per due, budget [€]. Confronta tre hotel e due opzioni tra treno e aereo. Non prenotare nulla."</li>
      <li><strong>Controllare una bolletta.</strong> "Ecco la mia bolletta di telefono/fibra. Trova un'offerta equivalente più economica e dimmi esattamente come cambiare."</li>
      <li><strong>Lo spazio settimanale.</strong> "Creami uno spazio di pianificazione settimanale con il mio calendario, i giorni di palestra e una lista della spesa che posso aggiornare da WhatsApp."</li>
    </ol>
    <p>Nota lo schema: ogni istruzione dice cosa <em>non</em> fare ancora. Un agente è sicuro quanto i limiti che scrivi nel compito.</p>
    <h2>Privacy nell'UE: cosa promette Meta e cosa farei comunque</h2>
    <p>Meta dice che le tue conversazioni con Muse e i dati sul suo computer virtuale non vengono condivisi con i sistemi pubblicitari, che i messaggi privati come email e DM di Instagram non servono ad addestrare i modelli, e che nelle Impostazioni puoi disattivare l'uso delle tue chat con Muse per l'addestramento. Puoi anche vedere cosa Muse ha fatto e cosa intende fare, e decidere cosa ricorda.</p>
    <p>Sulla carta il progetto è solido. In pratica ai miei studenti dico tre cose: collega un servizio alla volta, dai a ogni collegamento il livello di accesso più basso che funzioni, e non dare mai a un agente il tuo conto principale. La Commissione Europea sta ancora discutendo Muse con Meta, quindi la versione europea potrebbe cambiare nei prossimi mesi.</p>
    <h2>Muse è meglio di ChatGPT, Claude o Grok?</h2>
    <p>Servono a cose diverse. Muse dà il meglio dove Meta c'è già: WhatsApp, Instagram, acquisti e commissioni quotidiane. ChatGPT e Claude restano più forti su documenti lunghi, analisi e scrittura; Grok è legato a X. La prossima settimana pubblico un confronto completo, Claude vs ChatGPT vs Venice vs Grok vs Muse, con i compiti che vince ciascuno. Domani: come usare Muse in una piccola impresa.</p>""",
 faq=[
  ("Cos'è Muse di Meta?", "Muse è l'agente personale di IA di Meta. Gli dai un compito o un obiettivo e lo porta avanti passo per passo nelle app e nei siti che colleghi, sul suo computer nel cloud, chiedendo il tuo ok prima di azioni importanti come inviare un'email o pagare."),
  ("Muse è disponibile in Italia?", "Sì. Meta ha aperto Muse in tutta l'Unione Europea, Italia compresa, il 7 dicembre 2026, per chi ha almeno 18 anni, su iOS, Android, muse.ai e WhatsApp."),
  ("Quanto costa Muse?", "È gratis per la maggior parte degli usi. Meta vende anche il piano Power a 20 $ al mese (500M token a settimana, 10 chiamate con IA al giorno) e il Maximum a 100 $ al mese (3 miliardi di token, 20 chiamate al giorno). Il prezzo in euro è indicato nell'app."),
  ("Muse vede le mie password?", "Secondo Meta no: ogni Muse gira sul suo computer virtuale, dove restano i tuoi accessi, e non vede password né metodi di pagamento. Chiede comunque il permesso prima di comprare."),
  ("Si può usare Muse da WhatsApp?", "Sì. Puoi parlare con lo stesso agente nell'app Muse o direttamente in WhatsApp, e la memoria è condivisa tra i due."),
 ],
 sources=f"{S_META_EU}; {S_PLANS}; {S_TNW}."),
}

# ---------------------------------------------------------------- 02 small business
D2 = "02-muse-for-small-business"
I2 = "muse-02-muse-for-small-business"
SMB_EN = """    <p>Meta built a business version of Muse after small business owners told it they were "short on hours, not ideas". It plugs the agent into the software you already run your business on, so it can read your sales, your ads and your inbox before it suggests anything. Here is how I'd use it in a small shop, studio or agency.</p>
    <h2>What Muse for Small Business connects to</h2>
    <p>On top of your Facebook and Instagram business accounts and your Meta ad accounts, Muse connects to the tools a small team already uses: Shopify, Stripe, QuickBooks, Canva, Figma, Notion, Slack, Asana, Dropbox, Box, Zoom, Klaviyo, HighLevel, Granola and Lovable, plus custom connectors. Meta's rule for all of it: nothing publishes, sends or spends without your approval.</p>
{{EARLY}}
    <h2>Five jobs to give it, with the prompts</h2>
    <p>These are Meta's own starting prompts, with the limits I add for students:</p>
    <ol>
      <li><strong>Growth plan.</strong> "Analyze this year's sales, campaigns and social and make me a growth plan to meet my business goals for next year." <em>Add: "Show me the numbers you used."</em></li>
      <li><strong>Workload triage.</strong> "I'm underwater. What do I need to pay attention to from my email, calendar and news? What can you take off my plate?"</li>
      <li><strong>Ads and content.</strong> "How do I improve my ads and content? Review what's working, draft next week's campaign and check current trends." <em>Add: "Draft only, don't launch."</em></li>
      <li><strong>Money check.</strong> "How was my business's financial performance this month? Find any expenses that look off."</li>
      <li><strong>Reply drafting.</strong> Let Muse flag the emails that need an answer and draft the first replies; you edit and send.</li>
    </ol>
    <p>Meta also says owners are using it to answer "What are my highest-performing ads and why?", to set up product catalogs and to install the Meta pixel. For most of my clients, the ads review alone is worth trying it.</p>
    <h2>A safe setup in 30 minutes</h2>
    <ol>
      <li><strong>Start with read-only.</strong> Connect your Instagram/Facebook business account and your ad account first. Set every connector to the lowest access level that works.</li>
      <li><strong>Add one money tool, later.</strong> Stripe or QuickBooks only once you trust the reports it writes. Never connect your main bank account.</li>
      <li><strong>Write your rules once.</strong> Save a note like: "Never send, publish, pay or delete without asking. Always show sources and numbers. Ask when a figure looks wrong."</li>
      <li><strong>Review its log weekly.</strong> Muse shows what it did and plans to do. Five minutes on Friday is enough.</li>
    </ol>
    <h2>Where it falls short</h2>
    <p>Muse knows your Meta accounts best; for anything outside them it's only as good as the connector. Usage is metered in tokens, and Meta's product lead has said businesses that lean on it heavily can hit the free limits. And it doesn't replace judgment: a growth plan built from one bad month of data is still a bad plan. That's where a human check pays for itself.</p>"""
ARTICLES[D2] = {
"en": dict(
 en_slug="meta-muse-for-small-business", stem="meta-muse-for-small-business", imgdir=I2, tag="AI Agents", read=7,
 title="Muse for Small Business: how to use Meta's AI agent",
 og_title="Muse for Small Business: how to use Meta's AI agent in your company",
 desc="How small businesses can use Meta Muse: connectors (Shopify, Stripe, QuickBooks, Canva), five jobs with prompts, a safe 30-minute setup and the limits.",
 excerpt="Meta's agent plugs into Shopify, Stripe, QuickBooks, Canva and your ad account. Five jobs to give it, the prompts, and a safe setup in 30 minutes.",
 keywords="Muse for Small Business, Meta Muse small business, AI agent for small business, Muse Shopify, Muse Meta ads, Muse QuickBooks, Meta AI agent business",
 alt="Meta Muse AI agent mascot at a laptop, AI Coach Alex guide to Muse for small business owners",
 h1="Muse for Small Business:", h1em="how to use Meta's agent in your company",
 dek="Meta's AI agent can read your sales, your ads and your inbox, and draft the work. Five jobs to give it, the prompts, and a setup that keeps you in control.",
 tldr="<strong>Muse for Small Business is Meta's AI agent connected to your business tools: Facebook and Instagram business accounts, Meta ads, Shopify, Stripe, QuickBooks, Canva, Slack and more.</strong> It can build a growth plan from your sales, review which ads work, draft next week's campaign and flag odd expenses. Nothing publishes, sends or spends without your approval. Start read-only with your Meta accounts, then add tools one at a time.",
 early=("Want Muse set up on your business?", "In a 50-minute call we connect the right accounts, write your agent rules and run the first growth-plan prompt on your real data.", "Book a 49€ call →"),
 end=("Rather have an AI partner than an AI app?", "I set up agents for small businesses: the tools, the permissions, the first workflows, and a check on what they produce.", "Book a 49€ call →"), end2=("/ai-implementation-partner-barcelona.html", "AI implementation partner"),
 body=SMB_EN + """
    <p>Muse reached the whole EU on 7 December; Meta's EU post doesn't list which business skills and connectors are live in each country, so check Settings → Connectors in your app. Yesterday's article covers <a href="/blog/what-is-meta-muse-ai-agent.html">what Muse is and what it costs</a>. Tomorrow: Muse and video content.</p>""",
 faq=[
  ("What is Muse for Small Business?", "It's Meta's Muse AI agent with business skills and connectors: it links to your Facebook and Instagram business accounts, Meta ad accounts and tools like Shopify, Stripe, QuickBooks and Canva, so it can plan, analyze and draft work across them."),
  ("What can Muse do for a small business?", "Meta's examples: build a growth plan from your sales and social data, triage your email and calendar, review your ads and draft next week's campaign, check monthly finances for odd expenses, and draft replies to customer emails."),
  ("Is Muse for Small Business free?", "Muse is free for most uses, with paid plans ($20 and $100 a month) for more usage. Meta has said businesses that rely on it heavily may hit the free limits."),
  ("Can Muse spend money or post without me?", "No. Meta says nothing publishes, sends or spends without your approval, and you control each connector's access level."),
  ("Which apps does Muse connect to?", "Asana, Box, Canva, Dropbox, Figma, Granola, HighLevel, QuickBooks, Klaviyo, Lovable, Notion, Shopify, Slack, Stripe and Zoom, plus Facebook, Instagram and Meta ads, and custom connectors."),
 ],
 sources=f"{S_SMB}; {S_SMT}; {S_META_EU}."),

"es": dict(
 en_slug="meta-muse-for-small-business", stem="muse-de-meta-para-pymes-como-usarlo", imgdir=I2, tag="Agentes de IA", read=7,
 title="Muse de Meta para pymes: cómo usarlo en tu negocio",
 og_title="Muse de Meta para pymes: cómo usar el agente de IA en tu negocio en España",
 desc="Cómo usar Muse de Meta en una pyme en España: conexiones (Shopify, Stripe, Canva, Meta Ads), cinco tareas con instrucciones y una configuración segura.",
 excerpt="Ahora que Muse ha llegado a España: conéctalo a Instagram, Meta Ads, Shopify o Stripe y dale cinco tareas concretas, con una configuración segura en 30 minutos.",
 keywords="Muse de Meta para pymes, Muse empresas España, agente de IA para pymes, Muse Meta Ads, Muse Shopify, agente IA negocio, Muse for Small Business",
 alt="La mascota de Muse, el agente de IA de Meta, en una terraza en España con tostada y tortilla: Muse para pymes",
 h1="Muse de Meta para pymes:", h1em="cómo usarlo en tu negocio",
 dek="Con Muse ya disponible en España, una pyme puede conectar el agente de Meta a Instagram, Meta Ads, Shopify o Stripe. Cinco tareas, las instrucciones y una configuración que te deja el control.",
 tldr="<strong>Muse para pymes es el agente de IA de Meta conectado a tus herramientas de negocio: cuentas de empresa de Facebook e Instagram, Meta Ads, Shopify, Stripe, QuickBooks, Canva, Slack y más.</strong> Puede hacer un plan de crecimiento con tus ventas, revisar qué anuncios funcionan, preparar la campaña de la semana que viene y señalar gastos raros. No publica, envía ni gasta nada sin tu permiso. Empieza con tus cuentas de Meta en modo lectura y añade herramientas de una en una.",
 early=("¿Quieres Muse configurado en tu negocio?", "En una llamada de 50 minutos conectamos las cuentas correctas, escribimos las reglas del agente y lanzamos el primer plan de crecimiento con tus datos reales.", "Reservar llamada de 49 € →"),
 end=("¿Prefieres un socio de IA a una app de IA?", "Configuro agentes para pymes: herramientas, permisos, primeros flujos y una revisión de lo que producen.", "Reservar llamada de 49 € →"), end2=("/automatizacion-procesos-ia-barcelona.es.html", "Automatización de procesos con IA"),
 body="""    <p>Meta creó la versión para empresas de Muse después de que los dueños de pequeños negocios le dijeran que les faltan horas, no ideas. Ahora que Muse funciona en España desde el 7 de diciembre, la pregunta que me hacen los clientes es: ¿me sirve para mi negocio? Así lo usaría yo en una tienda, un estudio o una agencia.</p>
    <h2>Con qué se conecta Muse para empresas</h2>
    <p>Además de tus cuentas de empresa de Facebook e Instagram y tus cuentas publicitarias de Meta, Muse se conecta a las herramientas que ya usa un equipo pequeño: Shopify, Stripe, QuickBooks, Canva, Figma, Notion, Slack, Asana, Dropbox, Box, Zoom, Klaviyo, HighLevel, Granola y Lovable, y conectores a medida. La regla de Meta para todo: no publica, no envía y no gasta nada sin tu aprobación.</p>
    <p>Un aviso para España e Italia: el anuncio europeo de Meta no detalla qué habilidades de empresa y qué conectores están activos en cada país. Revisa Ajustes → Conectores en tu app antes de planificar nada.</p>
{{EARLY}}
    <h2>Cinco tareas para darle, con las instrucciones</h2>
    <p>Son las instrucciones de ejemplo de Meta, con los límites que añado con mis alumnos:</p>
    <ol>
      <li><strong>Plan de crecimiento.</strong> "Analiza las ventas, campañas y redes de este año y hazme un plan de crecimiento para alcanzar mis objetivos del año que viene." <em>Añade: "Enséñame los números que has usado."</em></li>
      <li><strong>Priorizar el día.</strong> "Voy desbordado. ¿A qué tengo que prestar atención en mi correo, calendario y noticias? ¿Qué puedes quitarme de encima?"</li>
      <li><strong>Anuncios y contenido.</strong> "¿Cómo mejoro mis anuncios y mi contenido? Revisa qué funciona, prepara la campaña de la semana que viene y mira las tendencias actuales." <em>Añade: "Solo borrador, no la lances."</em></li>
      <li><strong>Revisar las cuentas.</strong> "¿Cómo han ido las finanzas del negocio este mes? Busca gastos que parezcan raros."</li>
      <li><strong>Borradores de respuesta.</strong> Deja que Muse marque los correos que necesitan respuesta y redacte las primeras; tú las editas y las envías.</li>
    </ol>
    <p>Meta cuenta también que los dueños le preguntan "¿Cuáles son mis anuncios con mejor rendimiento y por qué?", y lo usan para montar catálogos de producto e instalar el píxel de Meta. Para la mayoría de mis clientes, solo la revisión de anuncios ya justifica probarlo.</p>
    <h2>Una configuración segura en 30 minutos</h2>
    <ol>
      <li><strong>Empieza en modo lectura.</strong> Conecta primero tu cuenta de empresa de Instagram/Facebook y tu cuenta publicitaria. Pon cada conector en el nivel de acceso más bajo que funcione.</li>
      <li><strong>Una herramienta de dinero, más tarde.</strong> Stripe o tu programa de contabilidad solo cuando te fíes de los informes que hace. Nunca conectes tu cuenta bancaria principal.</li>
      <li><strong>Escribe tus reglas una vez.</strong> Guarda una nota como: "Nunca envíes, publiques, pagues ni borres sin preguntar. Enséñame siempre fuentes y números. Pregunta si una cifra parece rara."</li>
      <li><strong>Revisa su registro cada semana.</strong> Muse muestra lo que ha hecho y lo que planea hacer. Cinco minutos el viernes bastan.</li>
    </ol>
    <h2>Dónde se queda corto</h2>
    <p>Muse conoce mejor que nada tus cuentas de Meta; fuera de ellas, depende de la calidad del conector. El uso se mide en tokens, y Meta ha reconocido que las empresas que lo usan mucho pueden llegar al límite gratuito. Y no sustituye el criterio: un plan de crecimiento hecho con un mes malo de datos sigue siendo un mal plan. Ahí una revisión humana se paga sola.</p>
    <p>Ayer expliqué <a href="/blog/muse-de-meta-agente-ia-espana-que-es-como-usarlo.es.html">qué es Muse y cuánto cuesta en España</a>. Mañana: Muse y la creación de vídeo.</p>""",
 faq=[
  ("¿Qué es Muse para pymes?", "Es el agente de IA Muse de Meta con habilidades y conectores de empresa: se enlaza a tus cuentas de empresa de Facebook e Instagram, Meta Ads y herramientas como Shopify, Stripe, QuickBooks y Canva para planificar, analizar y preparar trabajo con ellas."),
  ("¿Se puede usar Muse para empresas en España?", "Muse funciona en toda la UE, España incluida, desde el 7 de diciembre de 2026. El anuncio europeo de Meta no detalla qué conectores de empresa están activos por país, así que conviene comprobarlo en Ajustes de la app."),
  ("¿Qué puede hacer Muse por una pyme?", "Según Meta: un plan de crecimiento con tus datos de ventas y redes, priorizar correo y calendario, revisar tus anuncios y preparar la campaña siguiente, revisar las finanzas del mes y redactar respuestas a clientes."),
  ("¿Muse puede gastar o publicar sin mí?", "No. Meta dice que no publica, envía ni gasta nada sin tu aprobación, y tú decides el nivel de acceso de cada conector."),
  ("¿Cuánto cuesta Muse para empresas?", "Muse es gratis para la mayoría de usos, con planes de pago de 20 $ y 100 $ al mes para más uso. Las empresas que lo usan mucho pueden llegar al límite gratuito."),
 ],
 sources=f"{S_SMB}; {S_SMT}; {S_META_EU}."),

"it": dict(
 en_slug="meta-muse-for-small-business", stem="muse-di-meta-per-piccole-imprese-come-usarlo", imgdir=I2, tag="Agenti IA", read=7,
 title="Muse di Meta per piccole imprese: come usarlo",
 og_title="Muse di Meta per piccole imprese: come usare l'agente IA nella tua attività in Italia",
 desc="Come usare Muse di Meta in una piccola impresa in Italia: collegamenti (Shopify, Stripe, Canva, Meta Ads), cinque compiti con prompt e un setup sicuro.",
 excerpt="Ora che Muse è arrivato in Italia: collegalo a Instagram, Meta Ads, Shopify o Stripe e dagli cinque compiti concreti, con una configurazione sicura in 30 minuti.",
 keywords="Muse di Meta per piccole imprese, Muse aziende Italia, agente IA per PMI, Muse Meta Ads, Muse Shopify, agente IA attività, Muse for Small Business",
 alt="La mascotte di Muse, l'agente IA di Meta, in Vespa con la bandiera italiana: Muse per le piccole imprese in Italia",
 h1="Muse di Meta per piccole imprese:", h1em="come usarlo nella tua attività",
 dek="Con Muse ora disponibile in Italia, una piccola impresa può collegare l'agente di Meta a Instagram, Meta Ads, Shopify o Stripe. Cinque compiti, i prompt e una configurazione che ti lascia il controllo.",
 tldr="<strong>Muse per le piccole imprese è l'agente IA di Meta collegato ai tuoi strumenti di lavoro: account business di Facebook e Instagram, Meta Ads, Shopify, Stripe, QuickBooks, Canva, Slack e altri.</strong> Può costruire un piano di crescita dalle vendite, capire quali inserzioni funzionano, preparare la campagna della settimana prossima e segnalare spese strane. Non pubblica, non invia e non spende nulla senza il tuo ok. Parti dagli account Meta in sola lettura e aggiungi gli strumenti uno alla volta.",
 early=("Vuoi Muse configurato sulla tua attività?", "In una call di 50 minuti colleghiamo gli account giusti, scriviamo le regole dell'agente e lanciamo il primo piano di crescita sui tuoi dati reali.", "Prenota la call da 49 € →"),
 end=("Meglio un partner IA che un'app IA?", "Configuro agenti per piccole imprese: strumenti, permessi, primi flussi e un controllo su quello che producono.", "Prenota la call da 49 € →"), end2=("/partner-implementazione-ai.it.html", "Partner per l'implementazione dell'IA"),
 body="""    <p>Meta ha creato la versione business di Muse dopo che i titolari di piccole imprese le hanno detto che gli mancano le ore, non le idee. Ora che Muse funziona in Italia dal 7 dicembre, la domanda dei clienti è: mi serve per la mia attività? Ecco come lo userei in un negozio, uno studio o un'agenzia.</p>
    <h2>A cosa si collega Muse per le aziende</h2>
    <p>Oltre agli account business di Facebook e Instagram e agli account pubblicitari Meta, Muse si collega agli strumenti che un piccolo team usa già: Shopify, Stripe, QuickBooks, Canva, Figma, Notion, Slack, Asana, Dropbox, Box, Zoom, Klaviyo, HighLevel, Granola e Lovable, più connettori personalizzati. La regola di Meta per tutto: non pubblica, non invia e non spende nulla senza la tua approvazione.</p>
    <p>Un avviso per Italia e Spagna: l'annuncio europeo di Meta non dice quali funzioni business e quali connettori sono attivi in ogni paese. Controlla Impostazioni → Connettori nell'app prima di pianificare.</p>
{{EARLY}}
    <h2>Cinque compiti da affidargli, con i prompt</h2>
    <p>Sono i prompt di esempio di Meta, con i limiti che aggiungo con i miei studenti:</p>
    <ol>
      <li><strong>Piano di crescita.</strong> "Analizza vendite, campagne e social di quest'anno e fammi un piano di crescita per raggiungere gli obiettivi dell'anno prossimo." <em>Aggiungi: "Mostrami i numeri che hai usato."</em></li>
      <li><strong>Priorità della giornata.</strong> "Sono sommerso. A cosa devo fare attenzione tra email, calendario e notizie? Cosa puoi toglierti tu?"</li>
      <li><strong>Inserzioni e contenuti.</strong> "Come miglioro inserzioni e contenuti? Guarda cosa funziona, prepara la campagna della settimana prossima e controlla le tendenze." <em>Aggiungi: "Solo bozza, non lanciarla."</em></li>
      <li><strong>Controllo dei conti.</strong> "Com'è andato il mese dal punto di vista finanziario? Trova le spese che sembrano strane."</li>
      <li><strong>Bozze di risposta.</strong> Lascia che Muse segnali le email che richiedono risposta e scriva le prime bozze; tu le correggi e le invii.</li>
    </ol>
    <p>Meta racconta anche che i titolari gli chiedono "Quali sono le mie inserzioni migliori e perché?", e lo usano per impostare i cataloghi prodotto e installare il pixel di Meta. Per gran parte dei miei clienti, già la revisione delle inserzioni vale la prova.</p>
    <h2>Una configurazione sicura in 30 minuti</h2>
    <ol>
      <li><strong>Parti in sola lettura.</strong> Collega prima l'account business di Instagram/Facebook e l'account pubblicitario. Imposta ogni connettore al livello di accesso più basso che funzioni.</li>
      <li><strong>Uno strumento di pagamento, più tardi.</strong> Stripe o il gestionale contabile solo quando ti fidi dei report che produce. Non collegare mai il conto principale.</li>
      <li><strong>Scrivi le regole una volta.</strong> Salva una nota tipo: "Non inviare, pubblicare, pagare o cancellare mai senza chiedere. Mostrami sempre fonti e numeri. Chiedi se un dato sembra strano."</li>
      <li><strong>Controlla il registro ogni settimana.</strong> Muse mostra cosa ha fatto e cosa intende fare. Bastano cinque minuti il venerdì.</li>
    </ol>
    <h2>Dove non arriva</h2>
    <p>Muse conosce benissimo i tuoi account Meta; fuori da lì dipende dalla qualità del connettore. L'uso si misura in token, e Meta ha ammesso che le aziende che lo usano molto possono superare il limite gratuito. E non sostituisce il giudizio: un piano di crescita costruito su un mese di dati sbagliati resta un piano sbagliato. Lì un controllo umano si ripaga da solo.</p>
    <p>Ieri ho spiegato <a href="/blog/muse-di-meta-agente-ia-italia-cos-e-come-usarlo.it.html">cos'è Muse e quanto costa in Italia</a>. Domani: Muse e la creazione di video.</p>""",
 faq=[
  ("Cos'è Muse per le piccole imprese?", "È l'agente IA Muse di Meta con funzioni e connettori business: si collega agli account business di Facebook e Instagram, a Meta Ads e a strumenti come Shopify, Stripe, QuickBooks e Canva per pianificare, analizzare e preparare il lavoro."),
  ("Si può usare Muse per le aziende in Italia?", "Muse funziona in tutta l'UE, Italia compresa, dal 7 dicembre 2026. L'annuncio europeo di Meta non specifica quali connettori business siano attivi per paese, quindi conviene verificarlo nelle Impostazioni dell'app."),
  ("Cosa può fare Muse per una piccola impresa?", "Secondo Meta: un piano di crescita dai dati di vendite e social, priorità tra email e calendario, revisione delle inserzioni e bozza della campagna successiva, controllo dei conti del mese e bozze di risposta ai clienti."),
  ("Muse può spendere o pubblicare senza di me?", "No. Meta dice che non pubblica, non invia e non spende nulla senza la tua approvazione, e decidi tu il livello di accesso di ogni connettore."),
  ("Quanto costa Muse per le aziende?", "Muse è gratis per la maggior parte degli usi, con piani a pagamento da 20 $ e 100 $ al mese per un uso maggiore. Le aziende che lo usano molto possono superare il limite gratuito."),
 ],
 sources=f"{S_SMB}; {S_SMT}; {S_META_EU}."),
}

# ---------------------------------------------------------------- 03 video
D3 = "03-muse-video-content"
I3 = "muse-03-muse-video-content"
ARTICLES[D3] = {
"en": dict(
 en_slug="meta-muse-video-content-reels", stem="meta-muse-video-content-reels", imgdir=I3, tag="AI Video", read=7,
 title="Meta Muse for video: what it can do for your Reels",
 og_title="Meta Muse for video content: what the AI agent can (and can't) do for your Reels",
 desc="Can Meta Muse make videos? What the agent does for Reels today (planning, Edits rough cuts, briefs), what Muse Video is, and where to generate the footage.",
 excerpt="Muse doesn't film or render your Reels. It plans them, briefs them, drives Edits on a Mac for a rough cut and waits for your approval. Here's the workflow.",
 keywords="Meta Muse video, Muse Reels, Muse Video model, Muse Edits MCP, AI agent for Instagram Reels, Meta AI video content, Muse content creation",
 alt="Meta Muse AI agent mascot editing at a laptop, AI Coach Alex guide to video content and Reels with Meta Muse",
 h1="Meta Muse for video:", h1em="what it can and can't do for your Reels",
 dek="Muse is an agent, not a video model. That's good news: it can run the boring half of content production while you, or a video model, make the footage.",
 tldr="<strong>Muse doesn't generate videos itself today.</strong> Meta's Muse Video model was shown in preview in July (No. 3 on Arena for text-to-video) and is \"coming soon\". What the Muse agent can do now: plan Reels from what you've already posted, write briefs and captions, drive the Edits app on a Mac to build a rough cut through its MCP interface, and queue posts for your approval. For the footage itself, use a video model like Higgsfield or Venice.",
 early=("Want a Reels workflow that runs itself?", "In one session we build your brief, connect Muse or another agent to your editing tool, and generate your first AI clips.", "Book a 49€ call →"),
 end=("Make the footage, not just the plan.", "My AI VideoGen course turns unpredictable prompts into consistent, brand-safe video, in one-to-one sessions.", "Book a 49€ call →"), end2=("/ai-video-course-booking.html", "AI VideoGen course"),
 body=f"""    <p>The question I've had most since Muse reached Europe: "Can it make my Reels?" Short version: it can run your Reels production, but it doesn't render the video. Here's what that means in practice.</p>
    <h2>What Muse does for video today</h2>
    <ul>
      <li><strong>Plans from what you already have.</strong> Connect your Instagram professional account and ask Muse which past videos to reuse, cut down or remake, based on your own analytics.</li>
      <li><strong>Drives Edits on a Mac.</strong> Since 5 November, Instagram's Edits app runs on macOS (Apple silicon) and exposes all its tools through MCP. You can ask Muse to use it on a video in your Downloads folder: it makes the tool calls, builds a rough cut, and the project opens in Edits for you to finish.</li>
      <li><strong>Runs other tools in its browser.</strong> Muse works in its own cloud browser, so creators have it run clipping tools like OpusClip there: "Clip this video into 4 vertical clips with captions, show me before doing anything else."</li>
      <li><strong>Writes the words.</strong> Hooks, captions, scripts and a posting calendar, and it won't publish without your approval.</li>
    </ul>
{{{{EARLY}}}}
    <h2>What about Muse Video?</h2>
    <p>Muse Video is Meta's own text-to-video model. In July Meta showed it as an early preview, ranked No. 3 on Arena for text-to-video, with native audio but audio-video sync still being worked on, and "coming soon" to creators and Meta AI. Its sister model, Muse Image, already ranks No. 2 for text-to-image and editing and works inside the Meta AI app. Until Muse Video ships, the agent can't generate footage for you.</p>
    <h2>A Reels workflow you can copy</h2>
    <ol>
      <li><strong>Brief once.</strong> Save a note in Muse: audience, tone, 3–5 Reels per long video, 20–60 seconds, captions on, your brand colours.</li>
      <li><strong>Generate the shots elsewhere.</strong> Make the B-roll or avatar clips in a video model: I use <a href="{HIGGS}" target="_blank" rel="noopener">Higgsfield</a> for consistent characters and <a href="{VENICE}" target="_blank" rel="noopener">Venice</a> when the material is private.</li>
      <li><strong>Let Muse assemble.</strong> "Open Edits, put these clips on the timeline in this order, add auto-captions, export vertical. Don't publish."</li>
      <li><strong>Approve and post.</strong> You check the cut, fix what feels off, and approve. Muse can then schedule it.</li>
    </ol>
    <p>One check before you reuse old content: Muse can't tell whether you still hold the rights to the music, the people or the brands in a two-year-old clip. That's on you.</p>
    <h2>Should you build your video workflow around Muse?</h2>
    <p>If you live on Instagram, yes, for planning and assembly: it's free to start and it knows your account. For the footage, a dedicated model still wins today. That gap is exactly what next week's comparison hub covers: Claude vs ChatGPT vs Venice vs Grok vs Muse. Missed the start of the series? Read <a href="/blog/what-is-meta-muse-ai-agent.html">what Meta Muse is</a> and <a href="/blog/meta-muse-for-small-business.html">Muse for small business</a>, or my <a href="/blog/how-to-make-ai-videos-beginners.html">beginner's guide to AI video</a>.</p>""",
 faq=[
  ("Can Meta Muse make videos?", "Not on its own yet. The Muse agent plans, briefs and assembles video content and can drive editing tools, but Meta's Muse Video generation model was only shown in preview in July 2026 and is listed as coming soon."),
  ("What is Muse Video?", "Muse Video is Meta Superintelligence Labs' text-to-video model, shown as an early preview in July 2026. It ranked No. 3 on Arena for text-to-video and has native audio, with audio-video sync still being improved."),
  ("How does Muse work with the Edits app?", "Edits for Mac (Apple silicon) exposes its tools through MCP. You can ask Muse to use it on a video: it builds a rough cut that opens in Edits, where you finish the edit and publish to Instagram."),
  ("Can Muse post Reels without my approval?", "No. Muse asks for approval before publishing, and you can set each connector's access level."),
  ("What should I use to generate AI video footage?", "A dedicated video model, for example Higgsfield for consistent characters and avatars, or Venice for private generation. Muse can then plan, assemble and schedule the content."),
 ],
 sources=f"{S_MV}; {S_EDITS}; {S_OPUS}; {S_META_EU}."),

"es": dict(
 en_slug="meta-muse-video-content-reels", stem="muse-de-meta-crear-videos-reels-ia", imgdir=I3, tag="Vídeo con IA", read=7,
 title="Muse de Meta para vídeo: qué puede hacer por tus Reels",
 og_title="Muse de Meta para crear vídeos: qué puede (y qué no) hacer por tus Reels",
 desc="¿Puede Muse de Meta crear vídeos? Qué hace hoy por tus Reels en España (planificar, montar con Edits, guiones), qué es Muse Video y con qué generar imágenes.",
 excerpt="Muse no graba ni genera tus Reels: los planifica, escribe el guion, monta un primer corte en Edits desde el Mac y espera tu visto bueno. Así es el flujo.",
 keywords="Muse de Meta vídeo, crear vídeos con Muse, Muse Reels, Muse Video, Muse Edits, agente de IA para Reels, crear vídeos con IA España",
 alt="La mascota de Muse, el agente de IA de Meta, con una bandera de España: crear vídeos y Reels con Muse",
 h1="Muse de Meta para vídeo:", h1em="qué puede y qué no puede hacer por tus Reels",
 dek="Muse es un agente, no un modelo de vídeo. Y eso es bueno: puede llevar la parte pesada de la producción mientras tú, o un modelo de vídeo, creáis las imágenes.",
 tldr="<strong>Hoy Muse no genera vídeos por sí mismo.</strong> Meta enseñó su modelo Muse Video en julio como vista previa (n.º 3 en Arena en texto a vídeo) y lo anuncia como \"próximamente\". Lo que el agente Muse sí hace ya, también en España: planificar Reels con lo que ya has publicado, escribir guiones y textos, manejar la app Edits en un Mac para montar un primer corte y preparar publicaciones a la espera de tu aprobación. Para las imágenes, usa un modelo de vídeo como Higgsfield o Venice.",
 early=("¿Quieres un flujo de Reels que vaya solo?", "En una sesión preparamos tu guion base, conectamos Muse u otro agente a tu editor y generamos tus primeros clips con IA.", "Reservar llamada de 49 € →"),
 end=("Crea las imágenes, no solo el plan.", "Mi curso AI VideoGen convierte instrucciones impredecibles en vídeo coherente y seguro para tu marca, en sesiones individuales.", "Reservar llamada de 49 € →"), end2=("/ai-video-course-booking.html", "Curso AI VideoGen"),
 body=f"""    <p>Desde que Muse llegó a España el 7 de diciembre, la pregunta que más me hacen es: "¿Me hace los Reels?" Versión corta: puede llevar tu producción de Reels, pero no genera el vídeo. Esto es lo que significa en la práctica.</p>
    <h2>Lo que Muse hace hoy con el vídeo</h2>
    <ul>
      <li><strong>Planifica con lo que ya tienes.</strong> Conecta tu cuenta profesional de Instagram y pregúntale qué vídeos antiguos reutilizar, recortar o rehacer, según tus propias estadísticas.</li>
      <li><strong>Maneja Edits en un Mac.</strong> Desde el 5 de noviembre, la app Edits de Instagram funciona en macOS (Apple silicon) y abre todas sus herramientas por MCP. Puedes pedirle a Muse que la use con un vídeo de tu carpeta Descargas: hace las llamadas, monta un primer corte y el proyecto se abre en Edits para que lo termines.</li>
      <li><strong>Usa otras herramientas en su navegador.</strong> Muse trabaja en su propio navegador en la nube, así que hay creadores que le hacen usar herramientas de recorte como OpusClip: "Corta este vídeo en 4 clips verticales con subtítulos y enséñamelos antes de hacer nada más."</li>
      <li><strong>Escribe los textos.</strong> Ganchos, textos, guiones y un calendario de publicación, y no publica sin tu aprobación.</li>
    </ul>
{{{{EARLY}}}}
    <h2>¿Y Muse Video?</h2>
    <p>Muse Video es el modelo de texto a vídeo de Meta. En julio Meta lo mostró como vista previa, n.º 3 en Arena en texto a vídeo, con audio nativo pero con la sincronización entre audio y vídeo aún por pulir, y "próximamente" para creadores y Meta AI. Su modelo hermano, Muse Image, ya es n.º 2 en texto a imagen y edición y funciona dentro de la app Meta AI. Hasta que salga Muse Video, el agente no puede generar imágenes de vídeo por ti.</p>
    <h2>Un flujo de Reels que puedes copiar</h2>
    <ol>
      <li><strong>Un guion base, una sola vez.</strong> Guarda una nota en Muse: público, tono, 3 a 5 Reels por vídeo largo, de 20 a 60 segundos, subtítulos activados, los colores de tu marca.</li>
      <li><strong>Genera las tomas fuera.</strong> Crea los recursos o los clips con avatar en un modelo de vídeo: yo uso <a href="{HIGGS}" target="_blank" rel="noopener">Higgsfield</a> para personajes coherentes y <a href="{VENICE}" target="_blank" rel="noopener">Venice</a> cuando el material es privado.</li>
      <li><strong>Deja que Muse monte.</strong> "Abre Edits, pon estos clips en la línea de tiempo en este orden, añade subtítulos automáticos y exporta en vertical. No publiques."</li>
      <li><strong>Aprueba y publica.</strong> Revisas el montaje, corriges lo que no te convence y apruebas. Después Muse puede programarlo.</li>
    </ol>
    <p>Un aviso antes de reutilizar contenido antiguo: Muse no sabe si todavía tienes los derechos de la música, de las personas o de las marcas de un clip de hace dos años. Eso te toca a ti.</p>
    <h2>¿Merece la pena montar tu producción de vídeo con Muse?</h2>
    <p>Si vives en Instagram, sí, para planificar y montar: empezar es gratis y conoce tu cuenta. Para las imágenes, hoy gana un modelo de vídeo dedicado. Justo esa diferencia es lo que cubre la comparativa de la semana que viene: Claude vs ChatGPT vs Venice vs Grok vs Muse. ¿Te perdiste el principio de la serie? Lee <a href="/blog/muse-de-meta-agente-ia-espana-que-es-como-usarlo.es.html">qué es Muse de Meta</a> y <a href="/blog/muse-de-meta-para-pymes-como-usarlo.es.html">Muse para pymes</a>, o mi <a href="/blog/how-to-make-ai-videos-beginners.es.html">guía para hacer vídeos con IA</a>.</p>""",
 faq=[
  ("¿Puede Muse de Meta crear vídeos?", "Todavía no por sí solo. El agente Muse planifica, escribe y monta contenido de vídeo y puede manejar herramientas de edición, pero el modelo Muse Video de Meta solo se mostró como vista previa en julio de 2026 y está anunciado como próximamente."),
  ("¿Qué es Muse Video?", "Es el modelo de texto a vídeo de Meta Superintelligence Labs, mostrado como vista previa en julio de 2026. Quedó n.º 3 en Arena en texto a vídeo y tiene audio nativo, con la sincronización de audio y vídeo aún en mejora."),
  ("¿Cómo funciona Muse con la app Edits?", "Edits para Mac (Apple silicon) abre sus herramientas por MCP. Puedes pedirle a Muse que la use con un vídeo: monta un primer corte que se abre en Edits, donde terminas la edición y publicas en Instagram."),
  ("¿Puede Muse publicar Reels sin mi permiso?", "No. Muse pide aprobación antes de publicar y tú decides el nivel de acceso de cada conector."),
  ("¿Con qué genero las imágenes de vídeo con IA?", "Con un modelo de vídeo dedicado, por ejemplo Higgsfield para personajes y avatares coherentes, o Venice para generar en privado. Después Muse puede planificar, montar y programar el contenido."),
 ],
 sources=f"{S_MV}; {S_EDITS}; {S_OPUS}; {S_META_EU}."),

"it": dict(
 en_slug="meta-muse-video-content-reels", stem="muse-di-meta-creare-video-reels-ia", imgdir=I3, tag="Video IA", read=7,
 title="Muse di Meta per i video: cosa può fare per i tuoi Reel",
 og_title="Muse di Meta per creare video: cosa può (e non può) fare per i tuoi Reel",
 desc="Muse di Meta crea video? Cosa fa oggi per i tuoi Reel in Italia (pianificazione, montaggi con Edits, copioni), cos'è Muse Video e con cosa generare le immagini.",
 excerpt="Muse non gira e non genera i tuoi Reel: li pianifica, scrive il copione, monta un primo taglio in Edits dal Mac e aspetta il tuo ok. Ecco il flusso.",
 keywords="Muse di Meta video, creare video con Muse, Muse Reel, Muse Video, Muse Edits, agente IA per Reel, creare video con IA Italia",
 alt="La mascotte di Muse, l'agente IA di Meta, in Vespa con la bandiera italiana: creare video e Reel con Muse",
 h1="Muse di Meta per i video:", h1em="cosa può e non può fare per i tuoi Reel",
 dek="Muse è un agente, non un modello video. Ed è una buona notizia: può gestire la parte noiosa della produzione mentre tu, o un modello video, create le immagini.",
 tldr="<strong>Oggi Muse non genera video da solo.</strong> Meta ha mostrato il modello Muse Video a luglio in anteprima (n. 3 su Arena per il testo-video) e lo annuncia \"in arrivo\". Cosa fa già l'agente Muse, anche in Italia: pianificare Reel da ciò che hai già pubblicato, scrivere copioni e testi, usare l'app Edits su Mac per montare un primo taglio e preparare i post in attesa della tua approvazione. Per le immagini, usa un modello video come Higgsfield o Venice.",
 early=("Vuoi un flusso di Reel che va da solo?", "In una sessione prepariamo il brief, colleghiamo Muse o un altro agente al tuo editor e generiamo i primi clip con l'IA.", "Prenota la call da 49 € →"),
 end=("Crea le immagini, non solo il piano.", "Il mio corso AI VideoGen trasforma prompt imprevedibili in video coerenti e sicuri per il tuo brand, in sessioni individuali.", "Prenota la call da 49 € →"), end2=("/ai-video-course-booking.html", "Corso AI VideoGen"),
 body=f"""    <p>Da quando Muse è arrivato in Italia il 7 dicembre, la domanda che mi fanno di più è: "Mi fa i Reel?" Versione breve: può gestire la tua produzione di Reel, ma non genera il video. Ecco cosa significa in pratica.</p>
    <h2>Cosa fa oggi Muse con i video</h2>
    <ul>
      <li><strong>Pianifica da ciò che hai già.</strong> Collega l'account professionale di Instagram e chiedigli quali video vecchi riusare, accorciare o rifare, in base alle tue statistiche.</li>
      <li><strong>Usa Edits su Mac.</strong> Dal 5 novembre l'app Edits di Instagram gira su macOS (Apple silicon) e apre tutti i suoi strumenti via MCP. Puoi chiedere a Muse di usarla su un video nella cartella Download: fa le chiamate, monta un primo taglio e il progetto si apre in Edits perché tu lo finisca.</li>
      <li><strong>Usa altri strumenti nel suo browser.</strong> Muse lavora nel suo browser nel cloud, quindi c'è chi gli fa usare strumenti di taglio come OpusClip: "Taglia questo video in 4 clip verticali con sottotitoli e mostrameli prima di fare altro."</li>
      <li><strong>Scrive i testi.</strong> Hook, didascalie, copioni e un calendario editoriale, e non pubblica senza il tuo ok.</li>
    </ul>
{{{{EARLY}}}}
    <h2>E Muse Video?</h2>
    <p>Muse Video è il modello testo-video di Meta. A luglio Meta l'ha mostrato in anteprima, n. 3 su Arena per il testo-video, con audio nativo ma con la sincronia tra audio e video ancora da sistemare, "in arrivo" per creator e Meta AI. Il modello gemello, Muse Image, è già n. 2 per testo-immagine e modifica e funziona nell'app Meta AI. Finché Muse Video non esce, l'agente non può generare riprese per te.</p>
    <h2>Un flusso per i Reel da copiare</h2>
    <ol>
      <li><strong>Un brief, una volta sola.</strong> Salva una nota in Muse: pubblico, tono, da 3 a 5 Reel per video lungo, da 20 a 60 secondi, sottotitoli attivi, i colori del tuo brand.</li>
      <li><strong>Genera le riprese altrove.</strong> Crea B-roll o clip con avatar in un modello video: io uso <a href="{HIGGS}" target="_blank" rel="noopener">Higgsfield</a> per personaggi coerenti e <a href="{VENICE}" target="_blank" rel="noopener">Venice</a> quando il materiale è riservato.</li>
      <li><strong>Lascia montare Muse.</strong> "Apri Edits, metti questi clip sulla timeline in quest'ordine, aggiungi i sottotitoli automatici ed esporta in verticale. Non pubblicare."</li>
      <li><strong>Approva e pubblica.</strong> Controlli il montaggio, sistemi ciò che non ti convince e approvi. Poi Muse può programmarlo.</li>
    </ol>
    <p>Un controllo prima di riusare contenuti vecchi: Muse non sa se hai ancora i diritti su musica, persone o marchi di un clip di due anni fa. Quello tocca a te.</p>
    <h2>Conviene costruire la produzione video attorno a Muse?</h2>
    <p>Se vivi su Instagram, sì, per pianificare e montare: si parte gratis e conosce il tuo account. Per le riprese, oggi vince ancora un modello video dedicato. Proprio questa differenza è il tema del confronto della prossima settimana: Claude vs ChatGPT vs Venice vs Grok vs Muse. Ti sei perso l'inizio della serie? Leggi <a href="/blog/muse-di-meta-agente-ia-italia-cos-e-come-usarlo.it.html">cos'è Muse di Meta</a> e <a href="/blog/muse-di-meta-per-piccole-imprese-come-usarlo.it.html">Muse per le piccole imprese</a>, oppure la mia <a href="/blog/how-to-make-ai-videos-beginners.it.html">guida per fare video con l'IA</a>.</p>""",
 faq=[
  ("Muse di Meta può creare video?", "Non ancora da solo. L'agente Muse pianifica, scrive e monta contenuti video e può usare strumenti di montaggio, ma il modello Muse Video di Meta è stato mostrato solo in anteprima a luglio 2026 ed è annunciato come in arrivo."),
  ("Cos'è Muse Video?", "È il modello testo-video di Meta Superintelligence Labs, mostrato in anteprima a luglio 2026. È arrivato n. 3 su Arena per il testo-video e ha audio nativo, con la sincronia audio-video ancora in miglioramento."),
  ("Come funziona Muse con l'app Edits?", "Edits per Mac (Apple silicon) apre i suoi strumenti via MCP. Puoi chiedere a Muse di usarla su un video: monta un primo taglio che si apre in Edits, dove finisci il montaggio e pubblichi su Instagram."),
  ("Muse può pubblicare Reel senza il mio ok?", "No. Muse chiede l'approvazione prima di pubblicare e decidi tu il livello di accesso di ogni connettore."),
  ("Con cosa genero le riprese video con l'IA?", "Con un modello video dedicato, per esempio Higgsfield per personaggi e avatar coerenti, o Venice per generare in privato. Poi Muse può pianificare, montare e programmare i contenuti."),
 ],
 sources=f"{S_MV}; {S_EDITS}; {S_OPUS}; {S_META_EU}."),
}
