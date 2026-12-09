"""Readable-text pass for every generated image (blog heroes, series images, social/share images).

Rule set by Alessandro on 9 Dec 2026: text in generated images must be easy to read, from now on.
Call `make_readable(page, width)` after set_content() and before screenshot(). It:
  - adds READABLE_CSS (Fraunces with its soft/"wonky" shapes turned off, no extra-tight
    letter-spacing, light text-shadow so text over photos stays legible)
  - raises any text smaller than the minimum size for the image width
    (1.5% of width: 18px on a 1200px card, 24px on a 1600px card, 16px floor)
  - lightens low-contrast text sitting on a solid background until it reaches WCAG 4.5:1
It returns a list of what it changed, so renderers can print it.
"""

READABLE_CSS = """
.f,[class~=f],h1,h2,h3{font-variation-settings:"SOFT" 0,"WONK" 0,"opsz" 72}
h1,h2,h3,.f{letter-spacing:-0.015em!important;font-kerning:normal}
body{text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
h1,h2,h3,.f,p,span,div{text-shadow:0 1px 2px rgba(0,0,0,.18)}
"""

_JS = r"""
(minPx) => {
  const changes = [];
  const lum = c => { const v = c / 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x)); return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const L = c => 0.2126 * lum(c.r) + 0.7152 * lum(c.g) + 0.0722 * lum(c.b);
  const ratio = (a, b) => { const x = L(a), y = L(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const solidBg = el => { for (let e = el; e; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;   // photo/gradient: can't judge
      const c = parse(cs.backgroundColor); if (c && c.a >= 0.95) return c; }
    return {r: 255, g: 255, b: 255, a: 1}; };
  for (const el of document.querySelectorAll('body *')) {
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el);
    const fs = parseFloat(cs.fontSize);
    if (fs < minPx) { el.style.fontSize = minPx + 'px'; changes.push(`size ${fs}px -> ${minPx}px: "${el.textContent.trim().slice(0, 30)}"`); }
    if (parseFloat(cs.opacity) < 1) { el.style.opacity = '1'; changes.push(`opacity -> 1: "${el.textContent.trim().slice(0, 30)}"`); }
    const fg = parse(cs.color), bg = solidBg(el);
    if (fg && bg && ratio(fg, bg) < 4.5) {
      const dark = L(bg) < 0.5; let c = {...fg};
      for (let i = 0; i < 40 && ratio(c, bg) < 4.5; i++)
        for (const k of ['r', 'g', 'b']) c[k] = dark ? Math.min(255, c[k] + 8) : Math.max(0, c[k] - 8);
      el.style.color = `rgb(${c.r},${c.g},${c.b})`;
      changes.push(`contrast fixed: "${el.textContent.trim().slice(0, 30)}"`);
    }
  }
  return changes;
}
"""


def min_px(width):
    return max(16, round(width * 0.015))


def make_readable(page, width):
    page.add_style_tag(content=READABLE_CSS)
    try:
        page.evaluate("document.fonts.ready")
    except Exception:
        pass
    return page.evaluate(_JS, min_px(width))
