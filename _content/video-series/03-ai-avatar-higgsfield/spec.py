NUM = "03"; DIR = "03-ai-avatar-higgsfield"; TAG = "AI Avatar"; IMG = "video-03-avatar-higgsfield"
LOGOS = ["higgsfield"]; BADGES = []
_S = ('Higgsfield Help Center, <a href="https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character" target="_blank" rel="noopener">"How do I create and use a Soul ID character?"</a> and <a href="https://higgsfield.ai/creator-hub/help-center/tools-and-workflows/how-do-i-use-ai-influencer" target="_blank" rel="noopener">"How do I use AI Influencer?"</a>; Higgsfield, <a href="https://higgsfield.ai/blog/keep-ai-character-consistent" target="_blank" rel="noopener">"Soul ID Explained"</a> (October 2026): {facts}. {mine}')
SRC = {"en": _S.format(facts="steps, photo requirements, training time, cost, plan requirements and limits", mine="The workflow order, the prompt and the mistakes are from my own coaching work."),
       "es": _S.format(facts="pasos, requisitos de las fotos, tiempo de entrenamiento, coste, planes y límites", mine="El orden del flujo de trabajo, el prompt y los errores salen de mi trabajo como coach.").replace(" and <a", " y <a"),
       "it": _S.format(facts="passi, requisiti delle foto, tempo di addestramento, costo, piani e limiti", mine="L'ordine del flusso di lavoro, il prompt e gli errori vengono dal mio lavoro di coaching.").replace(" and <a", " e <a")}

import base64 as _b, io as _io, pathlib as _pl
from PIL import Image as _I
_R = _pl.Path(__file__).resolve().parents[3]
_wall = _I.open(_R / "_content/video-series/02-how-to-create-ai-avatar/photo.jpg").convert("RGB")
_W, _H = _wall.size
_tiles = []
_boxes = [(0.135,0.05),(0.255,0.05),(0.375,0.05),(0.49,0.05),(0.70,0.05),(0.135,0.42),(0.255,0.42),(0.49,0.42),(0.61,0.42),(0.255,0.77),(0.61,0.77),(0.80,0.42)]
for _x, _y in _boxes:
    _c = _wall.crop((int(_x*_W), int(_y*_H), int(_x*_W)+int(0.105*_W), int(_y*_H)+int(0.16*_H))).resize((150,150))
    _buf = _io.BytesIO(); _c.save(_buf, "JPEG", quality=88)
    _tiles.append("data:image/jpeg;base64," + _b.b64encode(_buf.getvalue()).decode())
_logo = _io.BytesIO(); _I.open(_R / "assets/blog/logos/higgsfield.webp").convert("RGBA").save(_logo, "PNG")
_logo = "data:image/png;base64," + _b.b64encode(_logo.getvalue()).decode()
_grid = "".join(f'<div style="width:96px;height:96px;border-radius:10px;background:url({t}) center/cover;border:2px solid rgba(248,246,241,.25);transform:rotate({(i%3-1)*3}deg)"></div>' for i, t in enumerate(_tiles))
VISUAL_HTML = f"""<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 60% 50%,#1f3a10 0%,#0d0c0a 70%)"></div>
<div style="position:absolute;left:20%;top:50%;transform:translateY(-50%);display:grid;grid-template-columns:repeat(4,96px);gap:14px">{_grid}</div>
<div style="position:absolute;left:70%;top:50%;transform:translate(0,-50%);display:flex;flex-direction:column;align-items:center;gap:16px">
<div style="font-size:64px;color:#9fe870;line-height:1">→</div>
<div style="width:160px;height:160px;border-radius:24px;background:#0d0c0a;border:3px solid #9fe870;box-shadow:0 0 60px rgba(159,232,112,.45);display:flex;align-items:center;justify-content:center"><img src="{_logo}" style="width:92px;height:92px;border-radius:18px"></div>
<div class="lbl" style="font-size:22px;color:#9fe870">Soul ID</div></div>"""

L = {
"en": dict(
 slug="how-to-create-ai-avatar-higgsfield",
 title="How to create an AI avatar in Higgsfield (Soul ID guide)",
 resource_title="How to create an AI avatar in Higgsfield",
 h1="How to create an AI avatar", h1_em="in Higgsfield",
 dek="Two routes: train a Soul ID on your own face, or invent a character in AI Influencer Studio. Step by step, with costs, and how to turn the avatar into video.",
 description="Create an AI avatar in Higgsfield step by step: train a Soul ID on your photos or build a character in AI Influencer Studio, then turn it into video.",
 excerpt="Train a Soul ID on your own face or invent a character in AI Influencer Studio, then turn your Higgsfield avatar into images and video. Steps, costs and mistakes.",
 keywords="how to create AI avatar in Higgsfield, Higgsfield Soul ID, Higgsfield AI Influencer, Higgsfield avatar, consistent AI character, AI digital twin, Higgsfield talking avatar",
 read_min=7,
 hero_alt="How to create an AI avatar in Higgsfield: Soul ID or AI Influencer Studio",
 list_alt="Higgsfield avatar workflow: create or upload, train Soul ID, generate images, animate into video",
 tldr="<strong>In Higgsfield you have two ways to make an avatar: train a Soul ID on 20+ photos of yourself, or design an invented character in AI Influencer Studio and then train a Soul ID on its portraits.</strong> Training takes about 3 to 5 minutes and costs around 25 credits, and it needs a paid plan. Once trained, the same face works in Higgsfield's image models and as the first frame of your videos.",
 chips=[["2 routes", "your face or invented"], ["20+ photos", "recommended"], ["3–5 min", "training time"], ["~25 credits", "to create a Soul ID"]],
 list_title="The Higgsfield", list_em="avatar workflow.",
 items=[["Create or upload", "20+ photos of you, or a character from AI Influencer Studio"], ["Train a Soul ID", "Soul → Train new character, 3 to 5 minutes"], ["Generate images", "Same face in any outfit, place and style"], ["Animate", "Use the image as the first frame, prompt only the motion"]],
 body=[
  ("p", "Most people open Higgsfield, type \"a woman in a red coat\" and get a different woman every time. That's not a bug: without a trained identity, every generation invents a new face. An avatar in Higgsfield means teaching it one face first."),
  ("h2", "Route 1: an avatar of yourself with Soul ID"),
  ("p", "Soul ID is Higgsfield's character-consistency layer. It learns one person from your photos and keeps that face across head turns, expressions and lighting."),
  ("ol", [
    "<strong>Prepare your photos.</strong> Higgsfield recommends 20 or more, up to 80, at least 960 pixels wide. Mix angles, expressions, light and outfits. No sunglasses, no group shots, no heavy filters.",
    "<strong>Open Soul → Train new character</strong> on higgsfield.ai and upload them.",
    "<strong>Wait 3 to 5 minutes.</strong> Training costs around 25 credits (about $1.25, per Higgsfield's October 2026 guide). Both training and generating need a paid plan.",
    "<strong>Generate.</strong> Pick your Soul ID in the Soul image models and write only the scene: outfit, place, light, camera. Don't describe the face; the model already knows it."]),
  ("p", "Only train on your own face, or on someone who has given you written permission. Higgsfield allows other people's photos only when you hold usage rights."),
  ("cta",),
  ("h2", "Route 2: an invented character with AI Influencer Studio"),
  ("p", "If you don't want to show your face, design a character instead. AI Influencer Studio is a visual builder: open <em>higgsfield.ai/ai-influencer-studio</em>, choose <strong>Create new</strong>, then set face, body and style in the Advanced tabs. It handles non-human characters too, and saves them to your library."),
  ("p", "To lock that character in, Higgsfield's own advice is to generate a batch of portraits of it, train a Soul ID on them, and use that Soul ID for all ongoing content."),
  ("deal", "higgsfield", "Soul ID and AI Influencer Studio both need a paid plan for training and generation. Start on the free plan to explore, then upgrade when you're ready to train."),
  ("h2", "How to turn your Higgsfield avatar into video"),
  ("figure",),
  ("ul", [
    "<strong>Image to video:</strong> generate a still of your avatar, then use it as the first frame in a video model like Seedance or Kling inside Higgsfield. Prompt only the action and the camera movement.",
    "<strong>Talking avatar:</strong> Higgsfield's lip-sync and talking-avatar tools make the character speak your script. Keep clips short: 10 to 30 seconds works best on social.",
    "<strong>More than one person in a scene:</strong> a Soul ID holds one person. For scenes with two or more consistent characters, Higgsfield uses Elements."]),
  ("p", "A prompt that works for a first test: <em>\"Medium shot, [your Soul ID] in a cream linen shirt at a café window in Lisbon, morning side light, 35mm, shallow depth of field, natural skin texture.\"</em>"),
  ("h2", "Mistakes I see in lessons"),
  ("ul", [
    "Training on 8 selfies from the same afternoon: the avatar only works in that light.",
    "Describing the face in every prompt: it fights the Soul ID instead of helping it.",
    "Expecting to export the model: the trained identity stays inside Higgsfield; it isn't a downloadable file.",
    "Skipping the label: if it looks real, say it's AI."]),
  ("p", "Consistency is the skill clients pay for. I teach it with character sheets in my <a href=\"/ai-video-course-booking.html\">AI VideoGen course</a>, the same method a marketing lead used to get his sponsor video approved by his CEO. New to the topic? Start with <a href=\"/blog/how-to-create-ai-avatar.html\">how to create an AI avatar</a>."),
 ],
 faq=[
  ["How do I create a Soul ID in Higgsfield?", "Open higgsfield.ai, go to Soul and choose Train new character. Upload 20 or more varied photos of the same person, wait 3 to 5 minutes, then select the Soul ID when generating images."],
  ["How much does a Higgsfield avatar cost?", "Training a Soul ID costs around 25 credits, about $1.25, according to Higgsfield's October 2026 guide. You need a paid plan to train and to generate with it; plans and prices vary by country."],
  ["Can I create an AI avatar in Higgsfield without showing my face?", "Yes. Design an invented character in AI Influencer Studio, generate a set of portraits, and train a Soul ID on those portraits to keep it consistent."],
  ["Can my Higgsfield avatar talk?", "Yes. Higgsfield's lip-sync and talking-avatar tools make a character speak a script. For the most stable face, start from an image generated with your Soul ID."],
  ["Can I download my Soul ID?", "No. The trained identity lives inside Higgsfield and its connected tools; it isn't exportable as a standalone file. You can download the images and videos you create with it."]],
 end_h="Build your Higgsfield avatar with a coach.",
 end_p="One-to-one lessons: we prepare your photo set, train the Soul ID, and turn it into your first week of images and videos.",
 sources=SRC["en"]),

"es": dict(
 local_slug="como-crear-avatar-ia-higgsfield",
 title="Cómo crear un avatar con IA en Higgsfield (guía de Soul ID)",
 h1="Cómo crear un avatar con IA", h1_em="en Higgsfield",
 dek="Dos caminos: entrenar un Soul ID con tu propia cara o inventar un personaje en AI Influencer Studio. Paso a paso, con costes, y cómo convertir el avatar en vídeo.",
 description="Crea un avatar con IA en Higgsfield paso a paso: entrena un Soul ID con tus fotos o diseña un personaje en AI Influencer Studio y conviértelo en vídeo.",
 excerpt="Entrena un Soul ID con tu cara o inventa un personaje en AI Influencer Studio, y convierte tu avatar de Higgsfield en imágenes y vídeo. Pasos, costes y errores.",
 keywords="cómo crear avatar IA en Higgsfield, Higgsfield Soul ID, Higgsfield AI Influencer, avatar Higgsfield, personaje IA coherente, gemelo digital IA, avatar que habla Higgsfield",
 read_min=7,
 hero_alt="Cómo crear un avatar con IA en Higgsfield: Soul ID o AI Influencer Studio",
 list_alt="Flujo para un avatar en Higgsfield: crear o subir, entrenar Soul ID, generar imágenes, animar en vídeo",
 tldr="<strong>En Higgsfield hay dos formas de crear un avatar: entrenar un Soul ID con más de 20 fotos tuyas, o diseñar un personaje inventado en AI Influencer Studio y luego entrenar un Soul ID con sus retratos.</strong> El entrenamiento tarda unos 3 a 5 minutos, cuesta unos 25 créditos y requiere un plan de pago. Una vez entrenado, la misma cara funciona en los modelos de imagen de Higgsfield y como primer fotograma de tus vídeos.",
 chips=[["2 caminos", "tu cara o inventada"], ["20+ fotos", "recomendadas"], ["3–5 min", "de entrenamiento"], ["~25 créditos", "para crear un Soul ID"]],
 list_title="El flujo de avatar", list_em="en Higgsfield.",
 items=[["Crea o sube", "Más de 20 fotos tuyas o un personaje de AI Influencer Studio"], ["Entrena un Soul ID", "Soul → Train new character, de 3 a 5 minutos"], ["Genera imágenes", "La misma cara con cualquier ropa, lugar y estilo"], ["Anima", "Usa la imagen como primer fotograma y describe solo el movimiento"]],
 body=[
  ("p", "Casi todo el mundo abre Higgsfield, escribe \"una mujer con abrigo rojo\" y obtiene una mujer distinta cada vez. No es un fallo: sin una identidad entrenada, cada generación inventa una cara nueva. Crear un avatar en Higgsfield significa enseñarle primero una cara."),
  ("h2", "Camino 1: un avatar de ti con Soul ID"),
  ("p", "Soul ID es la capa de coherencia de personajes de Higgsfield. Aprende una persona a partir de tus fotos y mantiene esa cara con giros de cabeza, expresiones y luces distintas."),
  ("ol", [
    "<strong>Prepara tus fotos.</strong> Higgsfield recomienda 20 o más, hasta 80, de al menos 960 píxeles de ancho. Mezcla ángulos, expresiones, luz y ropa. Sin gafas de sol, sin fotos de grupo, sin filtros fuertes.",
    "<strong>Abre Soul → Train new character</strong> en higgsfield.ai y súbelas.",
    "<strong>Espera de 3 a 5 minutos.</strong> El entrenamiento cuesta unos 25 créditos (alrededor de 1,25 $, según la guía de Higgsfield de octubre de 2026). Tanto entrenar como generar requieren un plan de pago.",
    "<strong>Genera.</strong> Elige tu Soul ID en los modelos de imagen Soul y escribe solo la escena: ropa, lugar, luz, cámara. No describas la cara; el modelo ya la conoce."]),
  ("p", "Entrena solo con tu propia cara o con la de alguien que te haya dado permiso por escrito. Higgsfield permite fotos de otras personas solo si tienes los derechos de uso."),
  ("cta",),
  ("h2", "Camino 2: un personaje inventado con AI Influencer Studio"),
  ("p", "Si no quieres mostrar tu cara, diseña un personaje. AI Influencer Studio es un constructor visual: abre <em>higgsfield.ai/ai-influencer-studio</em>, elige <strong>Create new</strong> y ajusta cara, cuerpo y estilo en las pestañas avanzadas. También admite personajes no humanos y los guarda en tu biblioteca."),
  ("p", "Para fijar ese personaje, el consejo de la propia Higgsfield es generar una tanda de retratos, entrenar un Soul ID con ellos y usar ese Soul ID para todo el contenido posterior."),
  ("deal", "higgsfield", "Soul ID y AI Influencer Studio requieren un plan de pago para entrenar y generar. Empieza con el plan gratuito para explorar y pasa a uno de pago cuando quieras entrenar."),
  ("h2", "Cómo convertir tu avatar de Higgsfield en vídeo"),
  ("figure",),
  ("ul", [
    "<strong>De imagen a vídeo:</strong> genera una imagen fija de tu avatar y úsala como primer fotograma en un modelo de vídeo como Seedance o Kling dentro de Higgsfield. Describe solo la acción y el movimiento de cámara.",
    "<strong>Avatar que habla:</strong> las herramientas de sincronía labial y avatar parlante de Higgsfield hacen que el personaje diga tu guion. Mantén los clips cortos: de 10 a 30 segundos funciona mejor en redes.",
    "<strong>Más de una persona en escena:</strong> un Soul ID contiene una persona. Para escenas con dos o más personajes coherentes, Higgsfield usa Elements."]),
  ("p", "Un prompt que funciona para una primera prueba: <em>\"Plano medio, [tu Soul ID] con camisa de lino crema en la ventana de un café de Lisboa, luz lateral de mañana, 35 mm, poca profundidad de campo, textura de piel natural.\"</em>"),
  ("h2", "Errores que veo en clase"),
  ("ul", [
    "Entrenar con 8 selfies de la misma tarde: el avatar solo funciona con esa luz.",
    "Describir la cara en cada prompt: compite con el Soul ID en vez de ayudarlo.",
    "Esperar poder exportar el modelo: la identidad entrenada se queda dentro de Higgsfield; no es un archivo descargable.",
    "No etiquetar: si parece real, di que es IA."]),
  ("p", "La coherencia es la habilidad por la que pagan los clientes. La enseño con fichas de personaje en mi <a href=\"/ai-video-course-booking.html\">curso AI VideoGen</a>, el mismo método con el que un responsable de marketing consiguió que su CEO aprobara su vídeo de patrocinio. ¿Empiezas de cero? Lee <a href=\"/blog/como-crear-avatar-ia.es.html\">cómo crear un avatar con IA</a>."),
 ],
 faq=[
  ["¿Cómo crear un Soul ID en Higgsfield?", "Abre higgsfield.ai, entra en Soul y elige Train new character. Sube 20 o más fotos variadas de la misma persona, espera de 3 a 5 minutos y selecciona el Soul ID al generar imágenes."],
  ["¿Cuánto cuesta un avatar en Higgsfield?", "Entrenar un Soul ID cuesta unos 25 créditos, alrededor de 1,25 $, según la guía de Higgsfield de octubre de 2026. Necesitas un plan de pago para entrenarlo y generar con él; los planes y precios varían según el país."],
  ["¿Puedo crear un avatar en Higgsfield sin mostrar mi cara?", "Sí. Diseña un personaje inventado en AI Influencer Studio, genera una serie de retratos y entrena un Soul ID con ellos para mantenerlo coherente."],
  ["¿Mi avatar de Higgsfield puede hablar?", "Sí. Las herramientas de sincronía labial y avatar parlante de Higgsfield hacen que un personaje diga un guion. Para la cara más estable, parte de una imagen generada con tu Soul ID."],
  ["¿Puedo descargar mi Soul ID?", "No. La identidad entrenada vive dentro de Higgsfield y sus herramientas conectadas; no se puede exportar como archivo. Sí puedes descargar las imágenes y vídeos que crees con ella."]],
 end_h="Crea tu avatar en Higgsfield con un coach.",
 end_p="Clases individuales: preparamos tus fotos, entrenamos el Soul ID y lo convertimos en tu primera semana de imágenes y vídeos.",
 sources=SRC["es"]),

"it": dict(
 local_slug="come-creare-avatar-ia-higgsfield",
 title="Come creare un avatar IA su Higgsfield (guida Soul ID)",
 h1="Come creare un avatar IA", h1_em="su Higgsfield",
 dek="Due strade: addestrare un Soul ID sul tuo volto o inventare un personaggio in AI Influencer Studio. Passo per passo, con i costi, e come trasformare l'avatar in video.",
 description="Crea un avatar IA su Higgsfield passo per passo: addestra un Soul ID sulle tue foto o crea un personaggio in AI Influencer Studio, poi trasformalo in video.",
 excerpt="Addestra un Soul ID sul tuo volto o inventa un personaggio in AI Influencer Studio, poi trasforma il tuo avatar Higgsfield in immagini e video. Passi, costi ed errori.",
 keywords="come creare avatar IA su Higgsfield, Higgsfield Soul ID, Higgsfield AI Influencer, avatar Higgsfield, personaggio IA coerente, gemello digitale IA, avatar parlante Higgsfield",
 read_min=7,
 hero_alt="Come creare un avatar IA su Higgsfield: Soul ID o AI Influencer Studio",
 list_alt="Flusso per un avatar su Higgsfield: crea o carica, addestra il Soul ID, genera immagini, anima in video",
 tldr="<strong>Su Higgsfield hai due modi per creare un avatar: addestrare un Soul ID su almeno 20 tue foto, oppure progettare un personaggio inventato in AI Influencer Studio e poi addestrare un Soul ID sui suoi ritratti.</strong> L'addestramento richiede circa 3-5 minuti, costa circa 25 crediti e serve un piano a pagamento. Una volta addestrato, lo stesso volto funziona nei modelli di immagine di Higgsfield e come primo fotogramma dei tuoi video.",
 chips=[["2 strade", "il tuo volto o inventato"], ["20+ foto", "consigliate"], ["3–5 min", "di addestramento"], ["~25 crediti", "per creare un Soul ID"]],
 list_title="Il flusso avatar", list_em="su Higgsfield.",
 items=[["Crea o carica", "Almeno 20 tue foto o un personaggio da AI Influencer Studio"], ["Addestra un Soul ID", "Soul → Train new character, 3-5 minuti"], ["Genera immagini", "Lo stesso volto con qualsiasi abito, luogo e stile"], ["Anima", "Usa l'immagine come primo fotogramma, descrivi solo il movimento"]],
 body=[
  ("p", "Quasi tutti aprono Higgsfield, scrivono \"una donna con un cappotto rosso\" e ottengono una donna diversa ogni volta. Non è un bug: senza un'identità addestrata, ogni generazione inventa un volto nuovo. Creare un avatar su Higgsfield significa prima insegnargli un volto."),
  ("h2", "Strada 1: un avatar di te con Soul ID"),
  ("p", "Soul ID è il livello di coerenza dei personaggi di Higgsfield. Impara una persona dalle tue foto e mantiene quel volto tra rotazioni della testa, espressioni e luci diverse."),
  ("ol", [
    "<strong>Prepara le foto.</strong> Higgsfield ne consiglia almeno 20, fino a 80, larghe almeno 960 pixel. Varia angoli, espressioni, luce e abiti. Niente occhiali da sole, foto di gruppo o filtri pesanti.",
    "<strong>Apri Soul → Train new character</strong> su higgsfield.ai e caricale.",
    "<strong>Aspetta 3-5 minuti.</strong> L'addestramento costa circa 25 crediti (circa 1,25 $, secondo la guida di Higgsfield di ottobre 2026). Sia l'addestramento sia la generazione richiedono un piano a pagamento.",
    "<strong>Genera.</strong> Scegli il tuo Soul ID nei modelli di immagine Soul e scrivi solo la scena: abito, luogo, luce, inquadratura. Non descrivere il volto; il modello lo conosce già."]),
  ("p", "Addestra solo sul tuo volto o su quello di chi ti ha dato un permesso scritto. Higgsfield consente foto di altre persone solo se ne detieni i diritti d'uso."),
  ("cta",),
  ("h2", "Strada 2: un personaggio inventato con AI Influencer Studio"),
  ("p", "Se non vuoi mostrare il tuo volto, progetta un personaggio. AI Influencer Studio è un editor visuale: apri <em>higgsfield.ai/ai-influencer-studio</em>, scegli <strong>Create new</strong> e imposta volto, corpo e stile nelle schede avanzate. Gestisce anche personaggi non umani e li salva nella tua libreria."),
  ("p", "Per fissare quel personaggio, il consiglio della stessa Higgsfield è generare una serie di suoi ritratti, addestrarci sopra un Soul ID e usare quel Soul ID per tutti i contenuti successivi."),
  ("deal", "higgsfield", "Soul ID e AI Influencer Studio richiedono un piano a pagamento per addestramento e generazione. Parti dal piano gratuito per esplorare, poi passa a un piano a pagamento quando vuoi addestrare."),
  ("h2", "Come trasformare il tuo avatar Higgsfield in video"),
  ("figure",),
  ("ul", [
    "<strong>Da immagine a video:</strong> genera un'immagine fissa del tuo avatar e usala come primo fotogramma in un modello video come Seedance o Kling dentro Higgsfield. Descrivi solo l'azione e il movimento di camera.",
    "<strong>Avatar che parla:</strong> gli strumenti di lip-sync e talking avatar di Higgsfield fanno recitare al personaggio il tuo testo. Tieni le clip brevi: da 10 a 30 secondi funziona meglio sui social.",
    "<strong>Più persone in scena:</strong> un Soul ID contiene una persona. Per scene con due o più personaggi coerenti, Higgsfield usa gli Elements."]),
  ("p", "Un prompt che funziona per un primo test: <em>\"Piano medio, [il tuo Soul ID] con camicia di lino color crema alla vetrina di un caffè a Lisbona, luce laterale del mattino, 35 mm, profondità di campo ridotta, texture della pelle naturale.\"</em>"),
  ("h2", "Errori che vedo a lezione"),
  ("ul", [
    "Addestrare su 8 selfie dello stesso pomeriggio: l'avatar funziona solo con quella luce.",
    "Descrivere il volto in ogni prompt: compete con il Soul ID invece di aiutarlo.",
    "Aspettarsi di esportare il modello: l'identità addestrata resta dentro Higgsfield; non è un file scaricabile.",
    "Non etichettare: se sembra reale, di' che è IA."]),
  ("p", "La coerenza è l'abilità per cui pagano i clienti. La insegno con le schede personaggio nel mio <a href=\"/ai-video-course-booking.html\">corso AI VideoGen</a>, lo stesso metodo con cui un responsabile marketing ha fatto approvare il suo video di sponsorizzazione dall'amministratore delegato. Parti da zero? Leggi <a href=\"/blog/come-creare-avatar-ia.it.html\">come creare un avatar con l'IA</a>."),
 ],
 faq=[
  ["Come si crea un Soul ID su Higgsfield?", "Apri higgsfield.ai, vai su Soul e scegli Train new character. Carica almeno 20 foto varie della stessa persona, aspetta 3-5 minuti e seleziona il Soul ID quando generi le immagini."],
  ["Quanto costa un avatar su Higgsfield?", "Addestrare un Soul ID costa circa 25 crediti, circa 1,25 $, secondo la guida di Higgsfield di ottobre 2026. Serve un piano a pagamento per addestrarlo e generare; piani e prezzi variano da paese a paese."],
  ["Posso creare un avatar su Higgsfield senza mostrare il mio volto?", "Sì. Progetta un personaggio inventato in AI Influencer Studio, genera una serie di ritratti e addestra un Soul ID su quei ritratti per mantenerlo coerente."],
  ["Il mio avatar Higgsfield può parlare?", "Sì. Gli strumenti di lip-sync e talking avatar di Higgsfield fanno recitare un testo al personaggio. Per il volto più stabile, parti da un'immagine generata con il tuo Soul ID."],
  ["Posso scaricare il mio Soul ID?", "No. L'identità addestrata vive dentro Higgsfield e i suoi strumenti collegati; non è esportabile come file. Puoi scaricare le immagini e i video che crei con lei."]],
 end_h="Crea il tuo avatar Higgsfield con un coach.",
 end_p="Lezioni individuali: prepariamo le tue foto, addestriamo il Soul ID e lo trasformiamo nella tua prima settimana di immagini e video.",
 sources=SRC["it"]),
}
