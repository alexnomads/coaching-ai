#!/usr/bin/env python3
"""Artwork for the "GitHub for Business" hub and article series.

alex(px)          the pixel-art Alex from the Business Roadmap page, front view, as inline SVG
marketers(lang)   VISUAL_HTML for the GitHub for marketers hero: Alex next to a quote-calculator prototype
render_hub()      hub hero (1600x900 + vertical 1080x1350), share JPG (1200x630) per language and the courses card

Motif: GitHub's contribution squares build a city skyline; every tool is a repo card on a branch that grows
out of the main line Alex stands on. No GitHub logo is drawn.
Usage: python3 _tools/github_visuals.py    (needs @fontsource fonts in /tmp/fontpkg/node_modules)
"""
import html, io, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = lambda s: html.escape(s, quote=False)

PAL = dict(H="#2b1d14", h="#4a3426", S="#d9a27c", s="#b98060", e="#1a1a1a", m="#7a2e22", w="#ffffff", T="#f8f6f1", t="#9fe870", J="#2f4a6b", j="#253a55", B="#f8f6f1")
ROWS = ['..hHhHHhH...', '.hHHHHHHHHh.', 'hHHhHHHHhHHh', 'HHSSSSSSSSHH', 'HSShSSSShSSH', 'sSSeSSSSeSSs', '.SSSSssSSSS.', '.SSmwwwwmSS.', '..SSSSSSSS..',
        '.TTTTTTTTTT.', 'TTTTTTTTTTTT', 'TTTtTTTTtTTT', 'TTTTTTTTTTTT', 'STTTTTTTTTTS', 'STTTTTTTTTTS', 'S.TTTTTTTT.S', '..JJJJJJJJ..', '..JJJJjJJJ..',
        '..JJJ..JJJ..', '..JJJ..JJJ..', '..JJJ..JJJ..', '..BBB..BBB..']
# his usual black T-shirt gets a lime outline so it reads on the dark background
SHIRT = {"T": "#141414", "t": "#2e2e2e"}


def alex(px):
    pal = {**PAL, **SHIRT}
    cells = [(x, y, c) for y, r in enumerate(ROWS) for x, c in enumerate(r) if c != "."]
    full = {(x, y) for x, y, _ in cells}
    glow = "".join(f'<rect x="{x-.35}" y="{y-.35}" width="1.7" height="1.7"/>' for x, y in full)
    body = "".join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02" fill="{pal[c]}"/>' for x, y, c in cells)
    return (f'<svg width="{13*px}" height="{23*px}" viewBox="-.5 -.5 13 23" shape-rendering="crispEdges" style="display:block">'
            f'<g fill="#9fe870">{glow}</g>{body}</svg>')


GREENS = ["#14240b", "#1f3a10", "#2f5a18", "#4b8a28"]


def skyline(w, base, cell=40, gap=8, lo=3, hi=10, seed=7, mute=1.0):
    """Contribution squares stacked into buildings that stand on y=base."""
    rnd, out, x, col = random.Random(seed), [], -cell // 2, 0
    height, left = 0, 0
    while x < w:
        if left == 0:
            height, left = rnd.randint(lo, hi), rnd.randint(2, 4)
            out_gap = rnd.random() < .5
        for r in range(height):
            g = rnd.choices(GREENS, [5, 4, 2, 1])[0]
            out.append(f'<rect x="{x}" y="{base-(r+1)*(cell+gap)}" width="{cell}" height="{cell}" rx="7" fill="{g}"/>')
        x += cell + gap
        left -= 1
        if left == 0 and out_gap:
            x += cell // 2
    return f'<svg width="{w}" height="{base}" viewBox="0 0 {w} {base}" style="position:absolute;left:0;top:0;opacity:{mute}">{"".join(out)}</svg>'


ICON = {
 "calc": '<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M8 7.5h8M8 12h.01M12 12h.01M16 12h.01M8 16.5h.01M12 16.5h.01M16 16.5h.01"/>',
 "dash": '<path d="M4 4v16h16"/><path d="M8.5 16v-4M13 16V8M17.5 16v-6"/>',
 "agent": '<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 8V4.5M9 13h.01M15 13h.01M9.5 16h5M2 12.5v3M22 12.5v3"/>',
 "video": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9.2 5 2.8-5 2.8z"/>'}
T = {
 "en": dict(h="Use GitHub for your", em="business", lab=dict(calc="Calculator", dash="Dashboard", agent="AI agent", video="Video"),
            win="yourclient.com / quote", q="Renovation estimate", rows=[("Size", "85 m²"), ("Finish", "Mid-range"), ("Start", "March")], out="€38,000 – €46,000", smp="Sample prices", btn="Ask for a quote"),
 "es": dict(h="Usa GitHub para tu", em="empresa", lab=dict(calc="Calculadora", dash="Panel", agent="Agente IA", video="Vídeo"),
            win="tucliente.es / presupuesto", q="Presupuesto de reforma", rows=[("Superficie", "85 m²"), ("Acabados", "Gama media"), ("Inicio", "Marzo")], out="38.000 – 46.000 €", smp="Precios de ejemplo", btn="Pedir presupuesto"),
 "it": dict(h="Usa GitHub per la tua", em="azienda", lab=dict(calc="Calcolatore", dash="Dashboard", agent="Agente AI", video="Video"),
            win="tuocliente.it / preventivo", q="Preventivo ristrutturazione", rows=[("Superficie", "85 m²"), ("Finiture", "Fascia media"), ("Inizio", "Marzo")], out="38.000 – 46.000 €", smp="Prezzi di esempio", btn="Chiedi un preventivo"),
}


def card(kind, label, x, y, w, h, fs):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;background:#f8f6f1;color:#0d0c0a;border:5px solid #9fe870;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{int(fs*.3)}px">'
            f'<svg width="{int(h*.46)}" height="{int(h*.46)}" viewBox="0 0 24 24" fill="none" stroke="#163300" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICON[kind]}</svg>'
            f'<div style="font-size:{fs}px;font-weight:700;line-height:1;white-space:nowrap;text-shadow:none">{e(label)}</div></div>')


def branch(w, h, base, joints):
    """Main line plus one curved branch per joint (x on main, x of card, y of card bottom)."""
    p = f'<path d="M-20 {base}H{w+20}" stroke="#9fe870" stroke-width="12"/>'
    for mx, cx, cy in joints:
        mid = (base + cy) / 2
        p += f'<path d="M{mx} {base}C{mx} {mid} {cx} {mid} {cx} {cy}" stroke="#9fe870" stroke-width="9"/>'
        p += f'<circle cx="{mx}" cy="{base}" r="19" fill="#0d0c0a" stroke="#9fe870" stroke-width="9"/>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" style="position:absolute;left:0;top:0">{p}</svg>'


def brand(x, y, fs):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;gap:14px;align-items:center;font-size:{fs}px;font-weight:700;color:#f8f6f1">'
            f'<span style="width:{int(fs*.8)}px;height:{int(fs*.8)}px;border-radius:6px;background:#9fe870"></span>AI Coach Alex</div>')


def hub_h(lang, w=1600, h=900, title=True):
    t = T[lang]; L = t["lab"]; base = h - (128 if title else 190)
    head = (f'<h1 class="f" style="position:absolute;left:0;right:0;top:66px;text-align:center;font-size:100px;line-height:1.02;font-weight:800">{e(t["h"])} '
            f'<em style="color:#9fe870">{e(t["em"])}</em></h1>') if title else ""
    cw, ch, cy = 280, 226, base - 420
    xs = [70, 382, 938, 1250]
    joints = [(xs[0] + 200, xs[0] + 140, cy + ch), (xs[1] + 190, xs[1] + 140, cy + ch), (xs[2] + 90, xs[2] + 140, cy + ch), (xs[3] + 80, xs[3] + 140, cy + ch)]
    cards = "".join(card(k, L[k], x, cy, cw, ch, 42) for k, x in zip(("calc", "dash", "agent", "video"), xs))
    px = 19
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:radial-gradient(ellipse at 50% 62%,#1c3310 0%,#0d0c0a 70%);color:#f8f6f1;overflow:hidden">'
            f'{skyline(w, base, seed=11, lo=4, hi=11)}{branch(w, h, base, joints)}{cards}'
            f'<div style="position:absolute;left:{w//2-int(6.5*px)}px;top:{base-23*px+12}px">{alex(px)}</div>{head}{brand(70, h-82, 38) if title else ""}'
            + (f'<div style="position:absolute;right:70px;top:{h-82}px;font-size:38px;font-weight:500;color:#f8f6f1">aicoachalex.com</div>' if title else "") + '</div>')


def hub_v(lang, w=1080, h=1350):
    t = T[lang]; L = t["lab"]; base = h - 150
    cw, ch = 330, 230
    pos = [("calc", 60, 470), ("dash", 690, 470), ("agent", 60, 745), ("video", 690, 745)]
    joints = [(150, 225, 975), (930, 855, 975)]
    cards = "".join(card(k, L[k], x, y, cw, ch, 48) for k, x, y in pos)
    px = 24
    links = f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0"><path d="M225 700V745M855 700V745" stroke="#9fe870" stroke-width="9"/></svg>'
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:radial-gradient(ellipse at 50% 66%,#1c3310 0%,#0d0c0a 70%);color:#f8f6f1;overflow:hidden">'
            f'{skyline(w, base, seed=5, lo=6, hi=15)}{branch(w, h, base, joints)}{links}{cards}'
            f'<div style="position:absolute;left:{w//2-int(6.5*px)}px;top:{base-23*px+15}px">{alex(px)}</div>'
            f'<h1 class="f" style="position:absolute;left:60px;right:60px;top:48px;text-align:center;font-size:118px;line-height:1.02;font-weight:800">{e(t["h"])} <em style="color:#9fe870">{e(t["em"])}</em></h1>'
            f'{brand(60, h-100, 44)}<div style="position:absolute;right:60px;top:{h-100}px;font-size:44px">aicoachalex.com</div></div>')


def marketers(lang):
    t = T[lang]
    rows = "".join(f'<div style="display:flex;justify-content:space-between;font-size:27px;padding:13px 0;border-bottom:2px solid rgba(13,12,10,.1)"><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in t["rows"])
    win = ('<div style="position:absolute;left:56%;top:44%;transform:translate(-50%,-50%);width:462px;border-radius:22px;overflow:hidden;background:#f8f6f1;color:#0d0c0a;border:4px solid #9fe870;box-shadow:0 0 90px rgba(159,232,112,.25)">'
           '<div style="background:#163300;color:#f8f6f1;padding:14px 22px;font-size:24px;display:flex;gap:9px;align-items:center">'
           '<i style="width:14px;height:14px;border-radius:50%;background:#9fe870"></i><i style="width:14px;height:14px;border-radius:50%;background:#e8b04b"></i>'
           f'<span style="margin-left:10px;white-space:nowrap">{e(t["win"])}</span></div><div style="padding:20px 28px 26px">'
           f'<div class="f" style="font-size:33px;font-weight:800;line-height:1.1;margin-bottom:6px;text-shadow:none">{e(t["q"])}</div>{rows}'
           f'<div class="f" style="font-size:38px;font-weight:800;color:#163300;margin-top:16px;white-space:nowrap;text-shadow:none">{e(t["out"])}</div>'
           f'<div style="font-size:24px;color:#5a564f">{e(t["smp"])}</div>'
           f'<div style="display:inline-block;margin-top:14px;background:#9fe870;color:#0d0c0a;font-weight:700;font-size:27px;border-radius:12px;padding:12px 22px">{e(t["btn"])}</div></div></div>')
    grid = '<div style="position:absolute;left:0;bottom:0;width:1100px;height:900px;overflow:hidden">' + skyline(1100, 900, seed=3, lo=6, hi=15, mute=.75) + '</div>'
    man = f'<div style="position:absolute;right:.5%;top:40%">{alex(13)}</div>'
    return '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 62% 48%,#1f3a10 0%,#0d0c0a 72%)"></div>' + grid + win + man


RT = {"en": ("AI readiness test", ["The task", "Your data", "Your tools", "Your people", "Safety"], "Start with one task"),
      "es": ("Test de preparación IA", ["La tarea", "Tus datos", "Herramientas", "Tu equipo", "Seguridad"], "Empieza por una tarea"),
      "it": ("Sei pronto per l'IA?", ["Il lavoro", "I tuoi dati", "Strumenti", "Le persone", "Sicurezza"], "Parti da un solo lavoro")}


def small_business(lang):
    """Hero of GitHub for small business: Alex next to the AI readiness test result."""
    h, areas, cta = RT[lang]
    rows = "".join(f'<div style="display:grid;grid-template-columns:170px 1fr;gap:14px;align-items:center;font-size:25px;padding:9px 0"><span style="white-space:nowrap">{e(a)}</span><i style="display:block;height:16px;border-radius:8px;background:#dcd6ca"><b style="display:block;height:16px;border-radius:8px;width:{v}%;background:#4b8a28"></b></i></div>' for a, v in zip(areas, (75, 50, 75, 25, 50)))
    win = ('<div style="position:absolute;left:56%;top:44%;transform:translate(-50%,-50%);width:462px;border-radius:22px;background:#f8f6f1;color:#0d0c0a;border:4px solid #9fe870;box-shadow:0 0 90px rgba(159,232,112,.25);padding:26px 28px">'
           f'<div class="f" style="font-size:33px;font-weight:800;line-height:1.1;text-shadow:none">{e(h)}</div><div class="f" style="font-size:78px;font-weight:800;color:#163300;line-height:1.15;text-shadow:none">55<span style="font-size:32px">/100</span></div>{rows}'
           f'<div style="display:inline-block;margin-top:16px;background:#9fe870;color:#0d0c0a;font-weight:700;font-size:26px;border-radius:12px;padding:12px 20px">{e(cta)}</div></div>')
    grid = '<div style="position:absolute;left:0;bottom:0;width:1100px;height:900px;overflow:hidden">' + skyline(1100, 900, seed=21, lo=6, hi=15, mute=.75) + '</div>'
    return ('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 62% 48%,#1f3a10 0%,#0d0c0a 72%)"></div>' + grid + win
            + f'<div style="position:absolute;right:.5%;top:40%">{alex(13)}</div>')


def render_hub():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    from render_video_series_images import fonts_css, BASE
    from readable_type import make_readable
    from build_github_hub import PAGE
    out = ROOT / "assets/github"; out.mkdir(parents=True, exist_ok=True)
    css = fonts_css("/tmp/fontpkg/node_modules") + BASE
    with sync_playwright() as p:
        b = p.chromium.launch()
        def shot(markup, w, h):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(f"<html><head><style>{css}</style></head><body>{markup}</body></html>"); pg.wait_for_timeout(300)
            make_readable(pg, w)
            im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); pg.close(); return im
        for l in T:
            slug = PAGE[l].split(".")[0]
            im = shot(hub_h(l), 1600, 900); im.save(out / f"{slug}.webp", quality=88)
            shot(hub_h(l, 1600, 840), 1600, 840).resize((1200, 630), Image.LANCZOS).save(out / f"{slug}.jpg", quality=90)
            shot(hub_v(l), 1080, 1350).save(out / f"{slug}-vertical.webp", quality=88)
        c = shot(hub_h("en", 1600, 900, title=False), 1600, 900).resize((832, 468), Image.LANCZOS)
        c.save(ROOT / "assets/course-headers/github-for-business.webp", quality=88)
        b.close()


if __name__ == "__main__":
    render_hub()
