"""Brand illustrations for the Voice AI / AI receptionist series heroes (used as VISUAL_HTML, one per language).

phone(lang)   a phone screen: the AI assistant answering a late call and booking it
clinic(lang)  the same phone screen for a dental clinic: a patient books a check-up, no health details asked
law(lang)     the same phone screen for a law office: no legal advice, a consultation call-back booked
missed(lang)  a call log: missed calls that the AI answered instead
cost(lang)    a worked cost example for one month of calls
lead(lang)    a lead card: web form lead, AI call-back a minute later, qualifying answers, visit booked
ivr(lang)     an old "press 1" phone menu crossed out, replaced by one AI conversation
art(name)     one of Alessandro's illustrations in _content/voice-series/library/<name>.jpg, shown as a framed card
"""
import html

e = lambda s: html.escape(s, quote=False)
BG = '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 62% 48%,#1f3a10 0%,#0d0c0a 68%)"></div>'
RINGS = ('<div style="position:absolute;left:62%;top:48%;width:760px;height:760px;transform:translate(-50%,-50%);border-radius:50%;border:2px solid rgba(159,232,112,.14)"></div>'
         '<div style="position:absolute;left:62%;top:48%;width:560px;height:560px;transform:translate(-50%,-50%);border-radius:50%;border:2px solid rgba(159,232,112,.2)"></div>')

T = {
 "en": dict(time="21:47", incoming="Incoming call", ai="AI assistant",
            a1="Hi, you've reached the workshop. I'm the AI assistant. How can I help?",
            c1="The boiler stopped working. Can someone come tomorrow?",
            a2="Yes. I can book you in tomorrow at 9:00. What's the address?",
            ok="Appointment booked", okd="Tomorrow, 09:00 · summary sent to the owner",
            log="Calls today", missed="Missed", answered="Answered by AI",
            calls=[("07:12", "New customer · quote"), ("12:40", "Reschedule"), ("19:55", "Emergency · transferred"), ("21:47", "Booking · tomorrow 09:00")],
            ex="Example month", rows=[("Calls answered", "150"), ("Minutes (about 3 each)", "450"), ("Platform at $0.07/min", "$31.50"), ("Phone number", "≈ $2")],
            tot="Running cost", totv="≈ $34 / month", note="Setup and your time not included"),
 "es": dict(time="21:47", incoming="Llamada entrante", ai="Asistente de IA",
            a1="Hola, has llamado al taller. Soy el asistente de IA. ¿En qué te ayudo?",
            c1="Se ha estropeado la caldera. ¿Puede venir alguien mañana?",
            a2="Sí. Te reservo mañana a las 9:00. ¿Cuál es la dirección?",
            ok="Cita reservada", okd="Mañana, 09:00 · resumen enviado al dueño",
            log="Llamadas de hoy", missed="Perdida", answered="Atendida por la IA",
            calls=[("07:12", "Cliente nuevo · presupuesto"), ("12:40", "Cambio de cita"), ("19:55", "Urgencia · transferida"), ("21:47", "Reserva · mañana 09:00")],
            ex="Mes de ejemplo", rows=[("Llamadas atendidas", "150"), ("Minutos (unos 3 cada una)", "450"), ("Plataforma a 0,07 $/min", "31,50 $"), ("Número de teléfono", "≈ 2 $")],
            tot="Coste de uso", totv="≈ 34 $ / mes", note="Sin contar configuración ni tu tiempo"),
 "it": dict(time="21:47", incoming="Chiamata in arrivo", ai="Assistente AI",
            a1="Ciao, hai chiamato l'officina. Sono l'assistente AI. Come posso aiutarti?",
            c1="Si è rotta la caldaia. Può venire qualcuno domani?",
            a2="Sì. Ti prenoto domani alle 9:00. Qual è l'indirizzo?",
            ok="Appuntamento prenotato", okd="Domani, 09:00 · riepilogo inviato al titolare",
            log="Chiamate di oggi", missed="Persa", answered="Gestita dall'AI",
            calls=[("07:12", "Nuovo cliente · preventivo"), ("12:40", "Spostamento"), ("19:55", "Urgenza · trasferita"), ("21:47", "Prenotazione · domani 09:00")],
            ex="Mese di esempio", rows=[("Chiamate gestite", "150"), ("Minuti (circa 3 l'una)", "450"), ("Piattaforma a 0,07 $/min", "31,50 $"), ("Numero di telefono", "≈ 2 $")],
            tot="Costo di utilizzo", totv="≈ 34 $ / mese", note="Esclusi configurazione e tuo tempo"),
}


def _bubble(text, ai):
    side = "flex-start" if ai else "flex-end"
    bg = "#f8f6f1" if ai else "#9fe870"
    return (f'<div style="align-self:{side};max-width:82%;background:{bg};color:#0d0c0a;border-radius:18px;'
            f'padding:10px 14px;font-size:16px;line-height:1.28">{e(text)}</div>')


CLINIC = {
 "en": dict(time="20:15", incoming="Incoming call", ai="AI assistant",
            a1="Hi, you've reached the dental clinic. I'm the AI assistant. How can I help?",
            c1="I need a check-up and a cleaning. Is next week possible?",
            a2="Yes. Tuesday at 10:30 is free. Can I have your name and a phone number?",
            ok="Appointment booked", okd="Tuesday, 10:30 · confirmation sent by SMS"),
 "es": dict(time="20:15", incoming="Llamada entrante", ai="Asistente de IA",
            a1="Hola, has llamado a la clínica dental. Soy el asistente de IA. ¿En qué te ayudo?",
            c1="Necesito una revisión y una limpieza. ¿Puede ser la semana que viene?",
            a2="Sí. El martes a las 10:30 está libre. ¿Me das tu nombre y un teléfono?",
            ok="Cita reservada", okd="Martes, 10:30 · confirmación enviada por SMS"),
 "it": dict(time="20:15", incoming="Chiamata in arrivo", ai="Assistente AI",
            a1="Ciao, hai chiamato lo studio dentistico. Sono l'assistente AI. Come posso aiutarti?",
            c1="Mi serve un controllo e una pulizia. Si può la settimana prossima?",
            a2="Sì. Martedì alle 10:30 è libero. Mi dai nome e un numero di telefono?",
            ok="Appuntamento prenotato", okd="Martedì, 10:30 · conferma inviata via SMS"),
}


def clinic(lang):
    return phone(lang, CLINIC[lang])


LAW = {
 "en": dict(time="19:20", incoming="Incoming call", ai="AI assistant",
            a1="Hi, you've reached the law office. I'm the AI assistant, not a lawyer. How can I help?",
            c1="My landlord won't return my deposit. Do I have a case?",
            a2="I can't give legal advice, but a lawyer can call you. Is Thursday at 11:00 good?",
            ok="Consultation booked", okd="Thursday, 11:00 · intake summary sent to the firm"),
 "es": dict(time="19:20", incoming="Llamada entrante", ai="Asistente de IA",
            a1="Hola, has llamado al despacho. Soy el asistente de IA, no un abogado. ¿En qué te ayudo?",
            c1="Mi casero no me devuelve la fianza. ¿Tengo un caso?",
            a2="No puedo darte asesoramiento legal, pero un abogado te llama. ¿Te va el jueves a las 11:00?",
            ok="Consulta reservada", okd="Jueves, 11:00 · resumen enviado al despacho"),
 "it": dict(time="19:20", incoming="Chiamata in arrivo", ai="Assistente AI",
            a1="Ciao, hai chiamato lo studio legale. Sono l'assistente AI, non un avvocato. Come posso aiutarti?",
            c1="Il proprietario non mi restituisce la cauzione. Ho ragione?",
            a2="Non posso dare pareri legali, ma un avvocato ti richiama. Va bene giovedì alle 11:00?",
            ok="Consulenza prenotata", okd="Giovedì, 11:00 · riepilogo inviato allo studio"),
}


def law(lang):
    return phone(lang, LAW[lang])


def phone(lang, t=None):
    t = t or T[lang]
    screen = (f'<div style="display:flex;justify-content:space-between;font-size:15px;color:#a9a59e"><span>{t["time"]}</span><span>●●●</span></div>'
              f'<div style="text-align:center;margin-top:6px"><div class="lbl" style="font-size:13px;color:#9fe870">{e(t["incoming"])}</div>'
              f'<div class="f" style="font-size:30px;font-weight:700;margin-top:4px">{e(t["ai"])}</div>'
              f'<div style="margin:10px auto 0;width:150px;height:26px;display:flex;gap:5px;align-items:center;justify-content:center">'
              + "".join(f'<span style="width:6px;height:{h}px;border-radius:3px;background:#9fe870"></span>' for h in (8, 18, 26, 14, 22, 10, 24, 16, 9, 20, 12))
              + '</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:8px;margin:12px 0 14px">{_bubble(t["a1"], True)}{_bubble(t["c1"], False)}{_bubble(t["a2"], True)}</div>'
              f'<div style="margin-top:auto;flex-shrink:0;border:2px solid #9fe870;border-radius:16px;padding:10px 14px;background:rgba(159,232,112,.1)">'
              f'<div style="font-size:18px;font-weight:600;color:#9fe870">✓ {e(t["ok"])}</div><div style="font-size:14px;color:#d8d4cc;margin-top:3px">{e(t["okd"])}</div></div>')
    return (BG + RINGS +
            '<style>.vphone{position:absolute;left:62%;top:50%;transform:translate(-50%,-50%);width:400px;min-height:600px;max-height:860px;border-radius:52px;'
            'background:#0d0c0a;border:3px solid #3a3a34;box-shadow:0 0 90px rgba(159,232,112,.28);padding:24px 22px 26px;display:flex;flex-direction:column;color:#f8f6f1;overflow:hidden}'
            '@media (orientation:portrait){.vphone{left:50%;top:44%;transform:translate(-50%,-50%) scale(.82)}}</style>'
            '<div class="vphone">'
            + screen + '</div>')


def missed(lang):
    t = T[lang]
    rows = "".join(
        f'<div style="display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid rgba(248,246,241,.12)">'
        f'<div class="f" style="font-size:26px;font-weight:700;width:86px">{tm}</div>'
        f'<div style="flex:1"><div style="font-size:17px;color:#f8f6f1">{e(what)}</div>'
        f'<div style="font-size:14px;margin-top:2px"><span style="color:#e0786b;text-decoration:line-through">{e(t["missed"])}</span>'
        f'<span style="color:#9fe870;margin-left:10px">✓ {e(t["answered"])}</span></div></div></div>' for tm, what in t["calls"])
    return (BG + RINGS +
            '<div style="position:absolute;left:62%;top:50%;transform:translate(-50%,-50%);width:520px;border-radius:24px;background:rgba(13,12,10,.9);'
            'border:2px solid rgba(159,232,112,.35);box-shadow:0 0 80px rgba(159,232,112,.22);padding:28px 32px;color:#f8f6f1">'
            f'<div class="lbl" style="font-size:15px;color:#9fe870">☎ {e(t["log"])}</div>{rows}</div>')


def cost(lang):
    t = T[lang]
    rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:20px;padding:11px 0;border-bottom:1px dashed rgba(13,12,10,.2);font-size:19px">'
                   f'<span>{e(a)}</span><span style="font-weight:600">{e(b)}</span></div>' for a, b in t["rows"])
    return (BG + RINGS +
            '<div style="position:absolute;left:62%;top:50%;transform:translate(-50%,-50%) rotate(-2deg);width:500px;border-radius:14px;background:#f8f6f1;'
            'box-shadow:0 0 90px rgba(159,232,112,.3);padding:30px 34px;color:#0d0c0a">'
            f'<div class="lbl" style="font-size:15px;color:#163300">{e(t["ex"])}</div>{rows}'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:16px"><span class="f" style="font-size:22px;font-weight:700">{e(t["tot"])}</span>'
            f'<span class="f" style="font-size:34px;font-weight:900;color:#163300">{e(t["totv"])}</span></div>'
            f'<div style="font-size:14px;color:#7a7670;margin-top:8px">{e(t["note"])}</div></div>')


LEAD = {
 "en": dict(src="New web form lead", time="14:02", who="Kitchen renovation · Valencia", call="AI called back", callt="14:03 · 1 minute later",
            qs=[("Need", "Full kitchen, new layout"), ("Area", "Inside the service area"), ("Timing", "Wants to start in spring"), ("Budget", "Range fits the job")],
            ok="Qualified", okd="Site visit booked · summary sent to the owner"),
 "es": dict(src="Nuevo lead del formulario", time="14:02", who="Reforma de cocina · Valencia", call="La IA le ha llamado", callt="14:03 · 1 minuto después",
            qs=[("Necesidad", "Cocina completa, nueva distribución"), ("Zona", "Dentro de la zona de trabajo"), ("Plazo", "Quiere empezar en primavera"), ("Presupuesto", "El rango encaja")],
            ok="Cualificado", okd="Visita reservada · resumen enviado al dueño"),
 "it": dict(src="Nuovo contatto dal modulo", time="14:02", who="Ristrutturazione cucina · Valencia", call="L'AI l'ha richiamato", callt="14:03 · 1 minuto dopo",
            qs=[("Esigenza", "Cucina completa, nuova disposizione"), ("Zona", "Dentro l'area servita"), ("Tempi", "Vuole iniziare in primavera"), ("Budget", "La fascia è adeguata")],
            ok="Qualificato", okd="Sopralluogo prenotato · riepilogo inviato al titolare"),
}


def lead(lang):
    """A lead card: a web form lead, the AI calls back a minute later, asks the qualifying questions, books a visit."""
    t = LEAD[lang]
    qs = "".join(f'<div style="display:flex;gap:12px;align-items:baseline;padding:9px 0;border-bottom:1px solid rgba(248,246,241,.12)">'
                 f'<span style="color:#9fe870;font-size:17px">✓</span><span style="width:120px;flex-shrink:0;font-size:15px;color:#a9a59e">{e(a)}</span>'
                 f'<span style="font-size:17px;color:#f8f6f1">{e(b)}</span></div>' for a, b in t["qs"])
    return (BG + RINGS +
            '<style>.vlead{position:absolute;left:62%;top:50%;transform:translate(-50%,-50%);width:540px;border-radius:24px;background:rgba(13,12,10,.92);'
            'border:2px solid rgba(159,232,112,.35);box-shadow:0 0 80px rgba(159,232,112,.22);padding:26px 30px;color:#f8f6f1}'
            '@media (orientation:portrait){.vlead{left:50%;top:46%;transform:translate(-50%,-50%) scale(.9)}}</style>'
            '<div class="vlead">'
            f'<div style="display:flex;justify-content:space-between;font-size:15px"><span class="lbl" style="color:#9fe870">✉ {e(t["src"])}</span><span style="color:#a9a59e">{t["time"]}</span></div>'
            f'<div class="f" style="font-size:26px;font-weight:700;margin-top:6px">{e(t["who"])}</div>'
            f'<div style="display:flex;align-items:center;gap:10px;margin:14px 0 6px;padding:10px 14px;border-radius:14px;background:rgba(248,246,241,.07)">'
            f'<span style="font-size:20px">☎</span><span style="font-size:17px;font-weight:600">{e(t["call"])}</span>'
            f'<span style="font-size:15px;color:#a9a59e;margin-left:auto">{e(t["callt"])}</span></div>'
            f'{qs}'
            f'<div style="margin-top:16px;border:2px solid #9fe870;border-radius:16px;padding:10px 14px;background:rgba(159,232,112,.1)">'
            f'<div style="font-size:19px;font-weight:600;color:#9fe870">✓ {e(t["ok"])}</div><div style="font-size:14px;color:#d8d4cc;margin-top:3px">{e(t["okd"])}</div></div>'
            '</div>')


def art(name):
    """A library illustration (cream background, brand colours) as a framed card on the dark hero.
    Sized by viewport orientation (the renderer sets the viewport to each image's size)."""
    return (BG + RINGS +
            '<style>.vart{position:absolute;z-index:2;transform:translate(-50%,-50%);border-radius:22px;'
            'border:3px solid rgba(159,232,112,.55);box-shadow:0 0 90px rgba(159,232,112,.32);'
            'left:62%;top:50%;max-width:66%;max-height:76%}'
            '@media (orientation:portrait){.vart{left:50%;top:53%;max-width:86%;max-height:80%}}</style>'
            f'<img class="vart" src="{{{{IMG:_content/voice-series/library/{name}.jpg}}}}">')


IVR = {
 "en": dict(old="Old phone menu", opts=["Press 1 for sales", "Press 2 for bookings", "Press 3 for invoices", "Press 0 to wait for an operator"],
            new="Conversational AI", a1="Hi, I'm the AI assistant. Tell me in your own words what you need.",
            c1="I need to move my appointment and ask about my last invoice.",
            ok="Both handled in one call", okd="Appointment moved · invoice question sent to the office"),
 "es": dict(old="Menú telefónico de siempre", opts=["Pulse 1 para ventas", "Pulse 2 para citas", "Pulse 3 para facturas", "Pulse 0 para esperar a un operador"],
            new="IA conversacional", a1="Hola, soy el asistente de IA. Cuéntame con tus palabras qué necesitas.",
            c1="Quiero cambiar mi cita y preguntar por mi última factura.",
            ok="Las dos cosas en una llamada", okd="Cita cambiada · consulta de la factura enviada a la oficina"),
 "it": dict(old="Il vecchio menu telefonico", opts=["Premi 1 per le vendite", "Premi 2 per gli appuntamenti", "Premi 3 per le fatture", "Premi 0 per attendere un operatore"],
            new="AI conversazionale", a1="Ciao, sono l'assistente AI. Dimmi con parole tue di cosa hai bisogno.",
            c1="Devo spostare l'appuntamento e chiedere dell'ultima fattura.",
            ok="Tutte e due in una chiamata", okd="Appuntamento spostato · domanda sulla fattura inviata all'ufficio"),
}


def ivr(lang):
    """An old 'press 1, press 2' menu crossed out, replaced by one conversational AI exchange that handles two requests."""
    t = IVR[lang]
    opts = "".join(f'<div style="font-size:16px;color:#a9a59e;text-decoration:line-through;padding:5px 0">{e(o)}</div>' for o in t["opts"])
    return (BG + RINGS +
            '<style>.vivr{position:absolute;left:62%;top:50%;transform:translate(-50%,-50%);width:540px;border-radius:24px;background:rgba(13,12,10,.92);'
            'border:2px solid rgba(159,232,112,.35);box-shadow:0 0 80px rgba(159,232,112,.22);padding:24px 30px;color:#f8f6f1}'
            '@media (orientation:portrait){.vivr{left:50%;top:46%;transform:translate(-50%,-50%) scale(.9)}}</style>'
            '<div class="vivr">'
            f'<div style="border-radius:14px;background:rgba(248,246,241,.06);padding:12px 16px">'
            f'<div class="lbl" style="font-size:14px;color:#e0786b">✕ {e(t["old"])}</div>{opts}</div>'
            f'<div class="lbl" style="font-size:15px;color:#9fe870;margin:16px 0 10px">☎ {e(t["new"])}</div>'
            f'<div style="display:flex;flex-direction:column;gap:8px">{_bubble(t["a1"], True)}{_bubble(t["c1"], False)}</div>'
            f'<div style="margin-top:16px;border:2px solid #9fe870;border-radius:16px;padding:10px 14px;background:rgba(159,232,112,.1)">'
            f'<div style="font-size:19px;font-weight:600;color:#9fe870">✓ {e(t["ok"])}</div><div style="font-size:14px;color:#d8d4cc;margin-top:3px">{e(t["okd"])}</div></div>'
            '</div>')
