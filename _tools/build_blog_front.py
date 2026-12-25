#!/usr/bin/env python3
"""Builds the "Ask the Machine" news front page on top of blog/index{,.es,.it}.html.

How it works
  - The card list inside <section class="blog-grid"> stays the source of truth. build_blog_post.py
    and build_blog_translation.py keep inserting new cards there, exactly as before.
  - This script reads that list (newest first), looks up each post's hero image and date, and writes
    the news front page (masthead, lead story, three secondary stories, video-of-the-day rail,
    subscribe box, "Latest" list, one block per desk) between the ATM:FRONT markers above the list.
  - The list itself becomes the "All stories" archive, with desk filter chips.
  - Video of the day comes from _content/video-of-the-day.json (edit by hand: newest Shorts first).

Usage
    python3 _tools/build_blog_front.py            # all three languages
    python3 _tools/build_blog_front.py es         # one language

build_blog_post.py and build_blog_translation.py call it automatically after adding a card.
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIDEO_CFG = ROOT / "_content/video-of-the-day.json"
START, END = "<!-- ATM:FRONT:START -->", "<!-- ATM:FRONT:END -->"
CSS_START, CSS_END = "<!-- ATM:CSS:START -->", "<!-- ATM:CSS:END -->"

# Desks: the 13 article tags (in all three languages) grouped into 6 sections.
DESKS = [
    ("news", ["AI News", "Noticias IA", "Notizie IA", "AI Models", "Modelos de IA", "Modelli IA"]),
    ("voice", ["Voice AI", "Voz con IA", "Voce IA"]),
    ("video", ["AI Video", "AI Avatar", "Vídeo con IA", "Video IA"]),
    ("coaching", ["From the Coaching Room", "Desde las clases", "Dalle lezioni"]),
    ("guides", ["Compare", "Comparativa", "Confronto", "AI Workflows", "Flujos de trabajo con IA",
                "Flussi di lavoro IA", "AI Agents", "Agentes de IA", "Agenti IA", "GitHub", "AI Tools",
                "Herramientas de IA", "Herramientas IA", "Strumenti IA"]),
    ("careers", ["Career Strategy", "Estrategia de Carrera", "Strategia di Carriera", "AI & Jobs",
                 "IA y Trabajos", "IA e Lavoro", "One-Person Company", "Empresa de una persona",
                 "Azienda di una persona"]),
]
TAG2DESK = {t.lower(): d for d, tags in DESKS for t in tags}

T = {
    "en": {
        "file": "blog/index.html", "locale": "en-GB",
        "yt_head": "Videos", "yt_pinned": "Start here", "yt_latest": "Latest videos", "yt_lang": "",
        "yt_cta_title": "New videos every week", "yt_cta_text": "Subscribe on YouTube to follow along and never miss one.",
        "yt_btn": "Subscribe on YouTube",
        "title": "Ask the Machine: AI news and guides by AI Coach Alex",
        "desc": "Ask the Machine, a blog by AI Coach Alex: daily AI news, voice AI, AI video and field notes for small businesses and professionals, with what to do next.",
        "by": "a blog by AI Coach Alex",
        "deck": "AI news, tools and field notes for small business owners and professionals. Every story ends with <strong>what to do about it</strong>. New stories every day in English, Spanish and Italian.",
        "updated": "Updated daily", "week": "{n} new stories this week", "latest_on": "Latest story",
        "desks": {"news": "AI News", "voice": "Voice AI", "video": "AI Video & Avatars",
                  "coaching": "From the Coaching Room", "guides": "Guides & Comparisons", "careers": "Work & Careers"},
        "desk_intro": {
            "news": "What changed in AI this week, and what it means for your business.",
            "voice": "AI receptionists and voice agents that answer your phone 24/7.",
            "video": "Make videos and avatars with AI, tools compared, step by step.",
            "coaching": "Real problems from real lessons, and how we solved them.",
            "guides": "Which tool, which model, which setup: honest comparisons.",
            "careers": "Staying valuable at work while AI changes the job."},
        "more": "More", "all": "All stories", "all_chip": "All", "lead": "Top story", "read": "Read",
        "video_label": "Video of the day", "video_more": "More videos", "yt": "YouTube", "ig": "Instagram",
        "play": "Play video", "latest": "Latest",
        "today": "Today", "yesterday": "Yesterday", "days_ago": "{n} days ago",
        "sub_kicker": "Free · weekly", "sub_title": "Get <em>AI Superpowers</em> in your inbox",
        "sub_text": "The week's AI news that matters, plus what to do about it. One email a week, no spam.",
        "sub_ph": "you@email.com", "sub_btn": "Subscribe", "sub_ok": "You're in. First email lands next week.",
        "sub_bad": "That email doesn't look right.",
        "book": "Want help applying this? Book a diagnostic call",
        "blog_name": "Ask the Machine",
    },
    "es": {
        "file": "blog/index.es.html", "locale": "es-ES",
        "yt_head": "Vídeos", "yt_pinned": "Empieza aquí", "yt_latest": "Últimos vídeos", "yt_lang": "En inglés",
        "yt_cta_title": "Vídeos nuevos cada semana", "yt_cta_text": "Suscríbete en YouTube para seguirme y no perderte ninguno.",
        "yt_btn": "Suscríbete en YouTube",
        "title": "Ask the Machine: noticias y guías de IA de AI Coach Alex",
        "desc": "Ask the Machine, el blog de AI Coach Alex: noticias de IA cada día, voz con IA, vídeo con IA y casos reales para pymes y profesionales, con qué hacer después.",
        "by": "un blog de AI Coach Alex",
        "deck": "Noticias, herramientas y casos reales de IA para dueños de pequeños negocios y profesionales. Cada artículo termina con <strong>qué hacer al respecto</strong>. Nuevos artículos cada día en inglés, español e italiano.",
        "updated": "Actualizado cada día", "week": "{n} artículos nuevos esta semana", "latest_on": "Último artículo",
        "desks": {"news": "Noticias IA", "voice": "Voz con IA", "video": "Vídeo y avatares IA",
                  "coaching": "Desde las clases", "guides": "Guías y comparativas", "careers": "Trabajo y carrera"},
        "desk_intro": {
            "news": "Qué ha cambiado en la IA esta semana y qué significa para tu negocio.",
            "voice": "Recepcionistas con IA y agentes de voz que atienden tu teléfono 24/7.",
            "video": "Crea vídeos y avatares con IA: herramientas comparadas, paso a paso.",
            "coaching": "Problemas reales de clases reales, y cómo los resolvimos.",
            "guides": "Qué herramienta, qué modelo, qué configuración: comparativas honestas.",
            "careers": "Seguir siendo valioso en el trabajo mientras la IA lo cambia."},
        "more": "Más", "all": "Todos los artículos", "all_chip": "Todos", "lead": "Destacado", "read": "Leer",
        "video_label": "Vídeo del día", "video_more": "Más vídeos", "yt": "YouTube", "ig": "Instagram",
        "play": "Ver vídeo", "latest": "Lo último",
        "today": "Hoy", "yesterday": "Ayer", "days_ago": "Hace {n} días",
        "sub_kicker": "Gratis · semanal", "sub_title": "Recibe <em>AI Superpowers</em> en tu correo",
        "sub_text": "Las noticias de IA de la semana que importan, y qué hacer con ellas. Un correo a la semana, sin spam.",
        "sub_ph": "tu@email.com", "sub_btn": "Suscribirme", "sub_ok": "¡Listo! El primer correo llega la semana que viene.",
        "sub_bad": "Ese correo no parece correcto.",
        "book": "¿Quieres ayuda para aplicarlo? Reserva una llamada de diagnóstico",
        "blog_name": "Ask the Machine",
    },
    "it": {
        "file": "blog/index.it.html", "locale": "it-IT",
        "yt_head": "Video", "yt_pinned": "Inizia da qui", "yt_latest": "Ultimi video", "yt_lang": "In inglese",
        "yt_cta_title": "Nuovi video ogni settimana", "yt_cta_text": "Iscriviti su YouTube per seguirmi e non perderne nessuno.",
        "yt_btn": "Iscriviti su YouTube",
        "title": "Ask the Machine: notizie e guide IA di AI Coach Alex",
        "desc": "Ask the Machine, il blog di AI Coach Alex: notizie IA ogni giorno, voce IA, video IA e casi reali per piccole imprese e professionisti, con cosa fare dopo.",
        "by": "un blog di AI Coach Alex",
        "deck": "Notizie, strumenti e casi reali di IA per titolari di piccole imprese e professionisti. Ogni articolo finisce con <strong>cosa fare in pratica</strong>. Nuovi articoli ogni giorno in inglese, spagnolo e italiano.",
        "updated": "Aggiornato ogni giorno", "week": "{n} nuovi articoli questa settimana", "latest_on": "Ultimo articolo",
        "desks": {"news": "Notizie IA", "voice": "Voce IA", "video": "Video e avatar IA",
                  "coaching": "Dalle lezioni", "guides": "Guide e confronti", "careers": "Lavoro e carriera"},
        "desk_intro": {
            "news": "Cosa è cambiato nell'IA questa settimana e cosa significa per la tua attività.",
            "voice": "Receptionist IA e agenti vocali che rispondono al telefono 24/7.",
            "video": "Crea video e avatar con l'IA: strumenti a confronto, passo dopo passo.",
            "coaching": "Problemi veri da lezioni vere, e come li abbiamo risolti.",
            "guides": "Quale strumento, quale modello, quale setup: confronti onesti.",
            "careers": "Restare preziosi al lavoro mentre l'IA lo cambia."},
        "more": "Altro", "all": "Tutti gli articoli", "all_chip": "Tutti", "lead": "In primo piano", "read": "Leggi",
        "video_label": "Il video del giorno", "video_more": "Altri video", "yt": "YouTube", "ig": "Instagram",
        "play": "Guarda il video", "latest": "Ultime",
        "today": "Oggi", "yesterday": "Ieri", "days_ago": "{n} giorni fa",
        "sub_kicker": "Gratis · settimanale", "sub_title": "Ricevi <em>AI Superpowers</em> via email",
        "sub_text": "Le notizie IA della settimana che contano, e cosa farne. Una email a settimana, niente spam.",
        "sub_ph": "tu@email.com", "sub_btn": "Iscriviti", "sub_ok": "Fatto! La prima email arriva la settimana prossima.",
        "sub_bad": "Questa email non sembra corretta.",
        "book": "Vuoi aiuto per metterlo in pratica? Prenota un\'analisi iniziale",
        "blog_name": "Ask the Machine",
    },
}
MONTHS = {
    "en": "January February March April May June July August September October November December".split(),
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
}
DAYS = {
    "en": "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(),
    "es": "lunes martes miércoles jueves viernes sábado domingo".split(),
    "it": "lunedì martedì mercoledì giovedì venerdì sabato domenica".split(),
}

CARD_RE = re.compile(r'(?:<!-- NEW (\d{4}-\d\d-\d\d) -->\s*)?<a href="([^"]+)" class="blog-card">(.*?)</a>', re.S)


def esc(s):
    return html.escape(s, quote=True)


def text_of(block, cls):
    m = re.search(rf'class="{cls}">(.*?)</', block, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def post_info(href):
    """Hero image (first <img> in <article>, else og:image) and publish date of a post."""
    p = ROOT / href.lstrip("/")
    if not p.exists():
        return None, None
    s = p.read_text()
    img = None
    a = s.find("<article")
    if a != -1:
        m = re.search(r'<img[^>]+src="([^"]+)"', s[a:])
        if m:
            img = m.group(1)
    if not img:
        m = re.search(r'property="og:image" content="([^"]+)"', s)
        img = m.group(1) if m else None
    if img:
        img = img.replace("https://aicoachalex.com", "")
    m = re.search(r'"datePublished":\s*"(\d{4}-\d\d-\d\d)', s) or \
        re.search(r'article:published_time" content="(\d{4}-\d\d-\d\d)', s)
    return img, (m.group(1) if m else None)


def parse_cards(page):
    a = page.index('<section class="blog-grid">')
    b = page.index("</section>", a)
    posts = []
    for m in CARD_RE.finditer(page[a:b]):
        date, href, body = m.group(1), m.group(2), m.group(3)
        img, pdate = post_info(href)
        tag = text_of(body, "blog-card-tag")
        posts.append({
            "href": href, "date": date or pdate, "img": img, "tag": tag,
            "desk": TAG2DESK.get(tag.lower(), "news"),
            "title": text_of(body, "blog-card-title"),
            "excerpt": text_of(body, "blog-card-excerpt"),
        })
    return posts


def fmt_date(iso, lang):
    if not iso:
        return ""
    d = datetime.date.fromisoformat(iso)
    mon = MONTHS[lang][d.month - 1]
    return f"{d.day} {mon if lang != 'en' else mon[:3]} {d.year}"


def when(p, lang):
    """Static date label; JS swaps it for Today / Yesterday / N days ago at view time."""
    if not p["date"]:
        return ""
    return f'<time class="atm-when" datetime="{p["date"]}">{fmt_date(p["date"], lang)}</time>'


def img_tag(p, cls, eager=False, sizes="(min-width:1024px) 640px, 100vw"):
    if not p["img"]:
        return f'<div class="{cls} atm-noimg"></div>'
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{esc(p["img"])}" alt="{esc(p["title"])}" width="1600" height="900" '
            f'{load} decoding="async" sizes="{sizes}">')


def kicker(p, L):
    return (f'<span class="atm-kick"><a href="#desk-{p["desk"]}">{esc(L["desks"][p["desk"]])}</a></span>')


def subscribe_box(L, where):
    return f"""<form class="atm-sub-form atm-sub-box" data-loc="{where}" novalidate>
      <span class="atm-sub-kick">{L['sub_kicker']}</span>
      <h3 class="atm-sub-title">{L['sub_title']}</h3>
      <p class="atm-sub-text">{L['sub_text']}</p>
      <div class="atm-sub-row"><input type="email" name="email" required placeholder="{esc(L['sub_ph'])}" aria-label="Email"><button type="submit">{L['sub_btn']}</button></div>
      <p class="atm-sub-msg" data-ok="{esc(L['sub_ok'])}" data-bad="{esc(L['sub_bad'])}" aria-live="polite"></p>
    </form>"""


def video_rail(cfg, L):
    vids = [v for v in cfg.get("videos", []) if v.get("id") or v.get("url")]
    if not vids:
        return ""
    v = vids[0]
    data = esc(json.dumps(vids[:30], ensure_ascii=False))
    more = "".join(
        f'<a class="atm-vmore-item" href="https://www.youtube.com/shorts/{esc(x["id"])}" target="_blank" rel="noopener" data-vid="{esc(x["id"])}">'
        f'<img src="https://i.ytimg.com/vi/{esc(x["id"])}/hqdefault.jpg" alt="{esc(x["title"])}" loading="lazy" width="120" height="90"></a>'
        for x in vids[1:4] if x.get("id"))
    return f"""<section class="atm-video" aria-label="{esc(L['video_label'])}">
      <div class="atm-rail-head"><span class="atm-dot"></span>{L['video_label']}</div>
      <div class="atm-vframe" data-videos="{data}" data-pin="{'1' if cfg.get('pin') else '0'}">
        <button class="atm-vplay" type="button" data-vid="{esc(v['id'])}" aria-label="{esc(L['play'])}">
          <img src="https://i.ytimg.com/vi/{esc(v['id'])}/hqdefault.jpg" alt="{esc(v['title'])}" width="480" height="360">
          <span class="atm-vbtn" aria-hidden="true"></span>
        </button>
      </div>
      <p class="atm-vtitle">{esc(v['title'])}</p>
      <div class="atm-vmore">{more}</div>
      <div class="atm-vlinks"><a href="{esc(cfg.get('youtube', 'https://www.youtube.com/@alexislimitless/shorts'))}" target="_blank" rel="noopener">{L['video_more']}: {L['yt']} ↗</a><a href="{esc(cfg.get('instagram', 'https://www.instagram.com/alexislimitless/'))}" target="_blank" rel="noopener">{L['ig']} ↗</a></div>
    </section>"""


def yt_block(cfg, L, lang):
    feat = cfg.get("featured_video") or {}
    latest = [v for v in cfg.get("latest_videos", []) if v.get("id") and v["id"] != feat.get("id")][:3]
    if not feat.get("id") and not latest:
        return ""
    sub = esc(cfg.get("subscribe_url", "https://www.youtube.com/@alexislimitless?sub_confirmation=1"))
    lang_note = f'<span class="atm-yt-lang">{L["yt_lang"]}</span>' if L["yt_lang"] else ""
    def player(v, big):
        return (f'<div class="atm-player{" atm-player-big" if big else ""}"><button class="atm-play" type="button" '
                f'data-vid="{esc(v["id"])}" aria-label="{esc(L["play"])}: {esc(v["title"])}">'
                f'<img src="https://i.ytimg.com/vi/{esc(v["id"])}/hqdefault.jpg" alt="{esc(v["title"])}" '
                f'loading="lazy" width="480" height="360"><span class="atm-vbtn" aria-hidden="true"></span></button></div>')
    feat_html = ""
    if feat.get("id"):
        feat_html = f"""
      <article class="atm-yt-feat">
        {player(feat, True)}
        <span class="atm-flag">{L['yt_pinned']}</span>
        <h3><a href="https://www.youtube.com/watch?v={esc(feat['id'])}" target="_blank" rel="noopener">{esc(feat['title'])}</a></h3>
      </article>"""
    grid = "".join(f"""
        <article class="atm-yt-item">
          {player(v, False)}
          <h4><a href="https://www.youtube.com/watch?v={esc(v['id'])}" target="_blank" rel="noopener">{esc(v['title'])}</a></h4>
          {when(v, lang)}
        </article>""" for v in latest)
    return f"""
    <section class="atm-yt" id="videos" aria-label="{esc(L['yt_head'])}">
      <div class="atm-rail-head"><span class="atm-yt-logo" aria-hidden="true"></span>{L['yt_head']}{lang_note}<a class="atm-yt-sub atm-yt-sub-sm" href="{sub}" target="_blank" rel="noopener" data-loc="yt_head">{L['yt_btn']}</a></div>{feat_html}
      <div class="atm-yt-label">{L['yt_latest']}</div>
      <div class="atm-yt-grid">{grid}
      </div>
      <div class="atm-yt-cta">
        <div><b>{L['yt_cta_title']}</b><p>{L['yt_cta_text']}</p></div>
        <a class="atm-yt-sub" href="{sub}" target="_blank" rel="noopener" data-loc="yt_cta">{L['yt_btn']}</a>
      </div>
    </section>"""


def build(lang):
    L = T[lang]
    path = ROOT / L["file"]
    page = path.read_text()
    posts = parse_cards(page)
    if not posts:
        print("no cards in", path)
        return
    cfg = json.loads(VIDEO_CFG.read_text()) if VIDEO_CFG.exists() else {}

    lead, secondary = posts[0], posts[1:4]
    used = {p["href"] for p in posts[:4]}
    latest = posts[4:11]

    newest = max((p["date"] for p in posts if p["date"]), default=None)
    week = 0
    if newest:
        nd = datetime.date.fromisoformat(newest)
        week = sum(1 for p in posts if p["date"] and (nd - datetime.date.fromisoformat(p["date"])).days < 7)
        d = nd
        today_label = f"{DAYS[lang][d.weekday()].capitalize()} {d.day} {MONTHS[lang][d.month - 1]} {d.year}"
    else:
        today_label = ""

    chips = "".join(f'<a href="#desk-{k}">{esc(L["desks"][k])}</a>' for k, _ in DESKS
                    if any(p["desk"] == k for p in posts))

    sec_html = "".join(f"""
        <article class="atm-sec">
          <a href="{esc(p['href'])}" class="atm-imglink">{img_tag(p, 'atm-sec-img', sizes='(min-width:1024px) 220px, 100vw')}</a>
          {kicker(p, L)}
          <h3><a href="{esc(p['href'])}">{esc(p['title'])}</a></h3>
          {when(p, lang)}
        </article>""" for p in secondary)

    latest_html = "".join(f"""
          <li>{when(p, lang)}<a href="{esc(p['href'])}">{esc(p['title'])}</a></li>""" for p in latest)

    desks_html = ""
    for k, _ in DESKS:
        items = [p for p in posts if p["desk"] == k and p["href"] not in used] or [p for p in posts if p["desk"] == k]
        if not items:
            continue
        top, rest = items[0], items[1:4]
        rest_html = "".join(f"""
            <li><a href="{esc(p['href'])}">{esc(p['title'])}</a>{when(p, lang)}</li>""" for p in rest)
        desks_html += f"""
    <section class="atm-desk" id="desk-{k}">
      <div class="atm-desk-head">
        <h2>{esc(L['desks'][k])}</h2>
        <p>{esc(L['desk_intro'][k])}</p>
        <a class="atm-desk-more" href="#all" data-filter="{k}">{L['more']} {esc(L['desks'][k])} →</a>
      </div>
      <div class="atm-desk-body">
        <article class="atm-desk-top">
          <a href="{esc(top['href'])}" class="atm-imglink">{img_tag(top, 'atm-desk-img', sizes='(min-width:1024px) 480px, 100vw')}</a>
          <h3><a href="{esc(top['href'])}">{esc(top['title'])}</a></h3>
          <p>{esc(top['excerpt'])}</p>
          {when(top, lang)}
        </article>
        <ul class="atm-desk-list">{rest_html}
        </ul>
      </div>
    </section>"""

    filter_chips = f'<button type="button" class="on" data-filter="all">{L["all_chip"]}</button>' + "".join(
        f'<button type="button" data-filter="{k}">{esc(L["desks"][k])}</button>' for k, _ in DESKS
        if any(p["desk"] == k for p in posts))

    i18n = esc(json.dumps({"today": L["today"], "yesterday": L["yesterday"], "days_ago": L["days_ago"],
                           "tag2desk": TAG2DESK, "locale": L["locale"]}, ensure_ascii=False))

    front = f"""{START}
<header class="atm-mast" data-i18n="{i18n}">
  <div class="atm-topline"><span id="atmToday">{esc(today_label)}</span><span class="atm-live"><span class="atm-dot"></span>{L['updated']}</span><span>EN · ES · IT</span></div>
  <h1 class="atm-title">Ask the <em>Machine</em></h1>
  <p class="atm-by">{L['by']}</p>
  <p class="atm-deck">{L['deck']}</p>
  <p class="atm-stats">{L['week'].format(n=week)} · {L['latest_on']}: {when(lead, lang)}</p>
  <div class="atm-chips" role="navigation" aria-label="Desks">{chips}</div>
</header>

<div class="atm-front">
  <div class="atm-main">
    <article class="atm-lead">
      <a href="{esc(lead['href'])}" class="atm-imglink atm-lead-media">{img_tag(lead, 'atm-lead-img', eager=True, sizes='(min-width:1024px) 800px, 100vw')}</a>
      <div class="atm-lead-card">
        <span class="atm-kick-row"><span class="atm-flag">{L['lead']}</span>{kicker(lead, L)}</span>
        <h2><a href="{esc(lead['href'])}">{esc(lead['title'])}</a></h2>
        <p>{esc(lead['excerpt'])}</p>
        {when(lead, lang)}
      </div>
    </article>
    <div class="atm-secs">{sec_html}
    </div>
    <section class="atm-latest">
      <div class="atm-rail-head"><span class="atm-dot"></span>{L['latest']}</div>
      <ul>{latest_html}
      </ul>
    </section>{yt_block(cfg, L, lang)}
  </div>
  <aside class="atm-rail">
    {video_rail(cfg, L)}
    {subscribe_box(L, 'blog_rail')}
  </aside>
</div>
{desks_html}

<div class="atm-archive-head" id="all">
  <h2>{L['all']}</h2>
  <div class="atm-filter" role="group">{filter_chips}</div>
</div>
{END}
"""
    if START in page:
        page = page[:page.index(START)] + front.rstrip("\n") + page[page.index(END) + len(END):]
    else:
        a = page.index('<section class="blog-header">')
        b = page.index("</section>", a) + len("</section>")
        page = page[:a] + front.rstrip("\n") + page[b:]

    # styles (once, refreshed on every run)
    css = CSS_START + "\n<style id=\"atm-css\">" + FRONT_CSS + "</style>\n" + CSS_END
    if CSS_START in page:
        page = page[:page.index(CSS_START)] + css + page[page.index(CSS_END) + len(CSS_END):]
    else:
        page = page.replace("</head>", css + "\n</head>", 1) if "</head>" in page else \
            page.replace("<body>", css + "\n<body>", 1)

    # script (once, refreshed on every run)
    js = '<script id="atm-js">' + FRONT_JS + "</script>"
    page = re.sub(r'<script id="atm-js">.*?</script>', lambda _: js, page, flags=re.S) if 'id="atm-js"' in page \
        else page.replace("</body>", js + "\n</body>", 1)

    # title / description / Blog schema name
    page = re.sub(r"<title>.*?</title>", f"<title>{esc(L['title'])}</title>", page, count=1, flags=re.S)
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        page = re.sub(rf'(<meta {attr} content=")[^"]*', lambda m: m.group(1) + esc(L["desc"]), page, count=1)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        page = re.sub(rf'(<meta {attr} content=")[^"]*', lambda m: m.group(1) + esc(L["title"]), page, count=1)
    page = re.sub(r'("@type": "Blog", "name": ")[^"]*(", "description": ")[^"]*',
                  lambda m: m.group(1) + L["title"].replace('"', "") + m.group(2) + L["desc"].replace('"', ""),
                  page, count=1)
    path.write_text(page)
    print(f"front page built: {path.relative_to(ROOT)} ({len(posts)} stories, lead: {lead['href']})")


FRONT_CSS = r"""
.blog-header{display:none}
.atm-mast,.atm-front,.atm-desk,.atm-archive-head{max-width:1240px;margin-left:auto;margin-right:auto;padding-left:1.25rem;padding-right:1.25rem}
@media(min-width:768px){.atm-mast,.atm-front,.atm-desk,.atm-archive-head{padding-left:2.5rem;padding-right:2.5rem}}
.atm-mast{padding-top:5.5rem;padding-bottom:1.25rem;border-bottom:3px solid var(--black);text-align:center}
@media(min-width:768px){.atm-mast{padding-top:7rem}}
.atm-topline{display:flex;flex-wrap:wrap;justify-content:center;gap:.4rem 1.4rem;font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:1rem}
.atm-live{display:inline-flex;align-items:center;gap:.45rem;color:var(--green-deep);font-weight:500}
.atm-dot{width:8px;height:8px;border-radius:50%;background:#3fbf3f;box-shadow:0 0 0 0 rgba(63,191,63,.6);animation:atmPulse 2s infinite;display:inline-block;flex:none}
@keyframes atmPulse{0%{box-shadow:0 0 0 0 rgba(63,191,63,.55)}70%{box-shadow:0 0 0 8px rgba(63,191,63,0)}100%{box-shadow:0 0 0 0 rgba(63,191,63,0)}}
@media(prefers-reduced-motion:reduce){.atm-dot{animation:none}}
.atm-title{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(2.8rem,8vw,5.6rem);line-height:.95;letter-spacing:-.045em}
.atm-title em{font-style:italic;color:var(--green-deep);position:relative}
.atm-title em::after{content:"";position:absolute;left:.05em;right:.05em;bottom:.06em;height:.16em;background:var(--green);z-index:-1}
.atm-by{font-family:'Fraunces',serif;font-style:italic;font-size:1.05rem;margin-top:.5rem}
.atm-deck{max-width:640px;margin:1rem auto 0;color:#3d3a35;font-size:1rem;line-height:1.6}
.atm-deck strong{color:var(--black);font-weight:500;background:linear-gradient(transparent 62%,rgba(159,232,112,.6) 0)}
.atm-stats .atm-when{display:inline;margin:0}
.atm-stats{margin-top:.9rem;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.atm-chips{display:flex;gap:.5rem;justify-content:center;flex-wrap:wrap;margin-top:1.25rem}
.atm-chips a{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;color:var(--black);border:1px solid var(--black);padding:.45rem .8rem;border-radius:999px;transition:background .15s}
.atm-chips a:hover{background:var(--green)}
.atm-front{display:grid;grid-template-columns:minmax(0,1fr);gap:2rem;padding-top:2rem;padding-bottom:2.5rem}
@media(min-width:1024px){.atm-front{grid-template-columns:minmax(0,1fr) 320px;gap:2.5rem}}
.atm-imglink{display:block;overflow:hidden;background:#e9e5dc}
.atm-imglink img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;transition:transform .4s}
.atm-imglink:hover img{transform:scale(1.03)}
.atm-noimg{aspect-ratio:16/9;background:linear-gradient(135deg,var(--green-deep),var(--black))}
.atm-kick a,.atm-flag{font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;font-weight:500;text-decoration:none}
.atm-kick a{color:var(--green-deep)}
.atm-kick a:hover{text-decoration:underline}
.atm-flag{background:var(--black);color:var(--green);padding:.2rem .5rem}
.atm-kick-row{display:flex;gap:.75rem;align-items:center}
.atm-when{display:block;font-size:.68rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:.5rem}
.atm-lead{position:relative}
.atm-lead-card{position:relative;background:var(--white);border-left:6px solid var(--green);padding:1.25rem 1.25rem 1.1rem;margin:-3.5rem 1rem 0;box-shadow:0 14px 34px -18px rgba(13,12,10,.45)}
@media(min-width:768px){.atm-lead-card{margin:-6rem 3rem 0 2rem;padding:1.6rem 2rem 1.4rem}}
.atm-lead-card h2{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(1.55rem,3.4vw,2.5rem);line-height:1.06;letter-spacing:-.03em;margin:.7rem 0 .6rem}
.atm-lead-card h2 a,.atm-sec h3 a,.atm-desk h3 a,.atm-desk-list a,.atm-latest a{color:inherit;text-decoration:none}
.atm-lead-card h2 a:hover,.atm-sec h3 a:hover,.atm-desk h3 a:hover,.atm-desk-list a:hover,.atm-latest a:hover{color:var(--green-deep)}
.atm-lead-card p{color:#4a463f;line-height:1.55;font-size:1rem}
.atm-secs{display:grid;grid-template-columns:1fr;gap:1.5rem;margin-top:2rem;padding-top:1.5rem;border-top:1px solid var(--border)}
@media(min-width:640px){.atm-secs{grid-template-columns:repeat(3,minmax(0,1fr));gap:2.5rem}}
.atm-sec{display:flex;flex-direction:column;gap:.55rem}
.atm-sec{position:relative}
@media(min-width:640px){.atm-sec+.atm-sec::before{content:"";position:absolute;left:-1.25rem;top:0;bottom:0;border-left:1px solid var(--border)}}
.atm-sec h3{font-family:'Fraunces',serif;font-weight:700;font-size:1.12rem;line-height:1.22;letter-spacing:-.01em}
.atm-rail{display:flex;flex-direction:column;gap:1.5rem}
@media(min-width:1024px){.atm-rail{border-left:1px solid var(--border);padding-left:2rem}.atm-rail .atm-sub-box{position:sticky;top:5.5rem}}
.atm-rail-head{display:flex;align-items:center;gap:.5rem;font-family:'Fraunces',serif;font-weight:900;font-size:1.3rem;letter-spacing:-.02em;padding-bottom:.6rem;margin-bottom:.9rem;border-bottom:3px solid var(--green)}
.atm-video{background:var(--black);color:var(--white);padding:1rem;border-radius:4px}
.atm-video .atm-rail-head{color:var(--white)}
.atm-vframe{position:relative;width:100%;max-width:300px;margin:0 auto;aspect-ratio:9/16;background:#000;border-radius:10px;overflow:hidden}
.atm-vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.atm-vplay{all:unset;cursor:pointer;position:absolute;inset:0;display:block}
.atm-vplay img{width:100%;height:100%;object-fit:cover;display:block}
.atm-vbtn{position:absolute;left:50%;top:50%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:var(--green);box-shadow:0 6px 24px rgba(0,0,0,.4)}
.atm-vbtn::after{content:"";position:absolute;left:26px;top:20px;border-left:18px solid var(--black);border-top:12px solid transparent;border-bottom:12px solid transparent}
.atm-vplay:focus-visible{outline:3px solid var(--green);outline-offset:-3px}
.atm-vtitle{font-size:.9rem;line-height:1.4;margin-top:.75rem;color:rgba(248,246,241,.9)}
.atm-vmore{display:grid;grid-template-columns:repeat(3,1fr);gap:.4rem;margin-top:.75rem}
.atm-vmore-item{display:block;aspect-ratio:9/12;overflow:hidden;border-radius:4px;opacity:.85}
.atm-vmore-item:hover{opacity:1}
.atm-vmore-item img,.atm-vplay img{width:100%;height:100%;object-fit:cover;display:block;color:transparent;font-size:0}
.atm-vlinks{display:flex;justify-content:space-between;gap:.5rem;margin-top:.75rem;font-size:.7rem;letter-spacing:.08em;text-transform:uppercase}
.atm-vlinks a{color:var(--green);text-decoration:none}
.atm-yt{margin-top:2.5rem}
.atm-yt .atm-rail-head{flex-wrap:wrap}
.atm-yt-logo{width:26px;height:18px;border-radius:5px;background:#ff0033;position:relative;flex:none}
.atm-yt-logo::after{content:"";position:absolute;left:10px;top:5px;border-left:8px solid #fff;border-top:4px solid transparent;border-bottom:4px solid transparent}
.atm-yt-lang{font-family:'Instrument Sans',sans-serif;font-weight:400;font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.atm-yt-sub{display:inline-flex;align-items:center;gap:.45rem;background:#ff0033;color:#fff;text-decoration:none;font-family:'Instrument Sans',sans-serif;font-weight:500;font-size:.85rem;padding:.65rem 1.1rem;border-radius:999px;white-space:nowrap;letter-spacing:.01em}
.atm-yt-sub::before{content:"";border-left:7px solid #fff;border-top:4.5px solid transparent;border-bottom:4.5px solid transparent}
.atm-yt-sub:hover{background:#cc0029}
.atm-yt-sub-sm{margin-left:auto;font-size:.72rem;padding:.45rem .8rem}
.atm-player{position:relative;aspect-ratio:16/9;background:#000;overflow:hidden;border-radius:4px}
.atm-player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.atm-play{all:unset;cursor:pointer;position:absolute;inset:0;display:block}
.atm-play img{width:100%;height:100%;object-fit:cover;display:block;color:transparent;font-size:0;transition:transform .4s}
.atm-play:hover img{transform:scale(1.03)}
.atm-play:focus-visible{outline:3px solid var(--green);outline-offset:-3px}
.atm-player:not(.atm-player-big) .atm-vbtn{width:44px;height:44px;margin:-22px 0 0 -22px}
.atm-player:not(.atm-player-big) .atm-vbtn::after{left:17px;top:13px;border-left-width:13px;border-top-width:9px;border-bottom-width:9px}
.atm-player-big .atm-vbtn{width:84px;height:84px;margin:-42px 0 0 -42px}
.atm-player-big .atm-vbtn::after{left:33px;top:26px;border-left-width:24px;border-top-width:16px;border-bottom-width:16px}
.atm-yt-feat{margin-bottom:1.75rem}
.atm-yt-feat .atm-flag{display:inline-block;margin-top:.9rem}
.atm-yt-feat h3{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(1.3rem,2.6vw,1.8rem);line-height:1.1;letter-spacing:-.02em;margin-top:.5rem}
.atm-yt h3 a,.atm-yt h4 a{color:inherit;text-decoration:none}
.atm-yt h3 a:hover,.atm-yt h4 a:hover{color:var(--green-deep)}
.atm-yt-label{font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:1.25rem;border-top:1px solid var(--border);margin-bottom:.9rem}
.atm-yt-grid{display:grid;grid-template-columns:1fr;gap:1.25rem}
@media(min-width:640px){.atm-yt-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
.atm-yt-item h4{font-family:'Fraunces',serif;font-weight:700;font-size:1rem;line-height:1.25;margin-top:.6rem}
.atm-yt-cta{display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;margin-top:1.5rem;padding:1.1rem 1.25rem;background:var(--black);color:var(--white);border-radius:4px}
.atm-yt-cta b{font-family:'Fraunces',serif;font-weight:900;font-size:1.2rem;letter-spacing:-.02em}
.atm-yt-cta p{font-size:.88rem;color:rgba(248,246,241,.75);margin-top:.2rem}
.atm-sub-box{background:var(--green);color:var(--black);padding:1.25rem;border-radius:4px}
.atm-sub-kick{font-size:.62rem;letter-spacing:.16em;text-transform:uppercase;font-weight:500}
.atm-sub-title{font-family:'Fraunces',serif;font-weight:900;font-size:1.35rem;line-height:1.12;letter-spacing:-.02em;margin:.35rem 0 .45rem}
.atm-sub-title em{font-style:italic}
.atm-sub-text{font-size:.88rem;line-height:1.5;margin-bottom:.8rem}
.atm-sub-row{display:flex;gap:.4rem}
.atm-sub-row input{flex:1;min-width:0;border:1.5px solid var(--black);background:var(--white);padding:.65rem .7rem;font:inherit;font-size:.9rem;border-radius:3px}
.atm-sub-row button{border:0;background:var(--black);color:var(--white);padding:.65rem .9rem;font:inherit;font-size:.8rem;font-weight:500;letter-spacing:.04em;cursor:pointer;border-radius:3px;white-space:nowrap}
.atm-sub-row button:hover{background:var(--green-deep)}
.atm-sub-msg{font-size:.82rem;margin-top:.5rem;min-height:1em}
.atm-sub-done .atm-sub-row{display:none}
.atm-latest{margin-top:2.25rem}
.atm-latest ul{list-style:none}
@media(min-width:768px){.atm-latest ul{columns:2;column-gap:2.5rem}.atm-latest li{break-inside:avoid}}
.atm-latest li{padding:.7rem 0;border-bottom:1px solid var(--border);font-family:'Fraunces',serif;font-weight:700;font-size:.98rem;line-height:1.28}
.atm-latest li .atm-when{margin:0 0 .25rem;font-family:'Instrument Sans',sans-serif;font-weight:500;color:var(--green-deep)}
.atm-desk{padding-top:2rem;padding-bottom:2rem;border-top:3px solid var(--black)}
.atm-desk-head{display:flex;flex-wrap:wrap;align-items:baseline;gap:.4rem 1.25rem;margin-bottom:1.4rem}
.atm-desk-head h2{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(1.5rem,3vw,2rem);letter-spacing:-.03em}
.atm-desk-head p{color:var(--muted);font-size:.92rem;flex:1;min-width:220px}
.atm-desk-more{font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--green-deep);text-decoration:none;font-weight:500}
.atm-desk-body{display:grid;grid-template-columns:1fr;gap:1.5rem}
@media(min-width:900px){.atm-desk-body{grid-template-columns:1.25fr 1fr;gap:2.5rem}}
.atm-desk-top h3{font-family:'Fraunces',serif;font-weight:900;font-size:1.45rem;line-height:1.12;letter-spacing:-.02em;margin:.9rem 0 .5rem}
.atm-desk-top p{color:#4a463f;line-height:1.55}
.atm-desk-list{list-style:none}
.atm-desk-list li{padding:1rem 0;border-bottom:1px solid var(--border);font-family:'Fraunces',serif;font-weight:700;font-size:1.08rem;line-height:1.25}
.atm-desk-list li:first-child{padding-top:0}
.atm-archive-head{padding-top:2.5rem;border-top:3px solid var(--black);display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between}
.atm-archive-head h2{font-family:'Fraunces',serif;font-weight:900;font-size:clamp(1.5rem,3vw,2rem);letter-spacing:-.03em}
.atm-filter{display:flex;flex-wrap:wrap;gap:.4rem}
.atm-filter button{font:inherit;font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;background:none;border:1px solid var(--border);padding:.4rem .75rem;border-radius:999px;cursor:pointer;color:var(--black)}
.atm-filter button.on{background:var(--black);color:var(--white);border-color:var(--black)}
.blog-grid{max-width:1240px!important;display:grid!important;grid-template-columns:1fr;column-gap:3rem;padding-top:1rem!important}
@media(min-width:768px){.blog-grid{grid-template-columns:1fr 1fr;padding-left:2.5rem!important;padding-right:2.5rem!important}}
.blog-grid .blog-card{padding:1.6rem 0!important;gap:.6rem}
.blog-grid .blog-card:hover{padding-left:0!important;padding-right:0!important;background:none}
.blog-grid .blog-card-title{font-size:1.2rem}
.blog-grid .blog-card-excerpt{font-size:.92rem}
.blog-grid .blog-card[hidden]{display:none!important}
"""

FRONT_JS = r"""
(function(){
var m=document.querySelector('.atm-mast');if(!m)return;
var I={};try{I=JSON.parse(m.getAttribute('data-i18n'))}catch(e){}
// relative dates: Today / Yesterday / N days ago
var now=new Date();now.setHours(0,0,0,0);
document.querySelectorAll('time.atm-when').forEach(function(t){
  var d=new Date(t.getAttribute('datetime')+'T00:00:00');var n=Math.round((now-d)/864e5);
  if(n===0)t.textContent=I.today;else if(n===1)t.textContent=I.yesterday;else if(n>1&&n<7)t.textContent=I.days_ago.replace('{n}',n);
});
var td=document.getElementById('atmToday');
try{td.textContent=new Date().toLocaleDateString(I.locale,{weekday:'long',day:'numeric',month:'long',year:'numeric'})}catch(e){}
// archive filter by desk
var cards=document.querySelectorAll('.blog-grid .blog-card');
cards.forEach(function(c){var t=c.querySelector('.blog-card-tag');c.setAttribute('data-desk',(I.tag2desk||{})[(t?t.textContent:'').trim().toLowerCase()]||'news');});
var btns=document.querySelectorAll('.atm-filter button');
function filt(k){btns.forEach(function(b){b.classList.toggle('on',b.getAttribute('data-filter')===k)});
  cards.forEach(function(c){c.hidden=!(k==='all'||c.getAttribute('data-desk')===k)});}
btns.forEach(function(b){b.addEventListener('click',function(){filt(b.getAttribute('data-filter'))})});
document.querySelectorAll('.atm-desk-more').forEach(function(a){a.addEventListener('click',function(){filt(a.getAttribute('data-filter'))})});
// video of the day: newest Short for its first 3 days, then rotates daily through the list (unless pinned); click loads the player
var f=document.querySelector('.atm-vframe');
if(f){var vids=[];try{vids=JSON.parse(f.getAttribute('data-videos'))}catch(e){}
  var p=f.querySelector('.atm-vplay');
  if(vids.length>1&&f.getAttribute('data-pin')!=='1'){
    var day=Math.floor(Date.now()/864e5);var n0=vids[0]&&vids[0].date?Date.parse(vids[0].date):0;
    var v=(n0&&Date.now()-n0<3*864e5)?vids[0]:vids[day%vids.length];
    if(v&&v.id){p.setAttribute('data-vid',v.id);p.querySelector('img').src='https://i.ytimg.com/vi/'+v.id+'/hqdefault.jpg';p.querySelector('img').alt=v.title;
      var tt=document.querySelector('.atm-vtitle');if(tt)tt.textContent=v.title;}}
  function play(id){f.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&playsinline=1" title="Video" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
    window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'blog_video_play',video_id:id});}
  p.addEventListener('click',function(){play(p.getAttribute('data-vid'))});
  document.querySelectorAll('.atm-vmore-item').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();play(a.getAttribute('data-vid'));f.scrollIntoView({behavior:'smooth',block:'center'});})});
}
// YouTube section: click a thumbnail to play inline; track subscribe clicks
document.querySelectorAll('.atm-play').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-vid');
  b.parentNode.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" title="Video" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'blog_video_play',video_id:id});});});
document.querySelectorAll('.atm-yt-sub').forEach(function(a){a.addEventListener('click',function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'youtube_subscribe_click',click_location:a.getAttribute('data-loc')});});});
})();
"""

if __name__ == "__main__":
    langs = sys.argv[1:] or ["en", "es", "it"]
    for lg in langs:
        build(lg)
