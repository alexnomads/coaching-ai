"""Shareable images for the 'AI agents are your next customers' post: horizontal (desktop) + vertical 4:5 (mobile/Instagram)."""
import sys as _sys, pathlib as _pl; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from readable_type import make_readable  # readable text in every image (rule, 9 Dec 2026)
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
SITE = pathlib.Path("/home/claude/coaching-ai")
FP = HERE / "fontpkg/node_modules"
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
FONTS = f"""
@font-face{{font-family:'Fraunces';font-style:normal;font-weight:100 900;src:url(data:font/woff2;base64,{b64(FP/'@fontsource-variable/fraunces/files/fraunces-latin-wght-normal.woff2')})}}
@font-face{{font-family:'Fraunces';font-style:italic;font-weight:100 900;src:url(data:font/woff2;base64,{b64(FP/'@fontsource-variable/fraunces/files/fraunces-latin-wght-italic.woff2')})}}
@font-face{{font-family:'IS';font-weight:400;src:url(data:font/woff2;base64,{b64(FP/'@fontsource/instrument-sans/files/instrument-sans-latin-400-normal.woff2')})}}
@font-face{{font-family:'IS';font-weight:500;src:url(data:font/woff2;base64,{b64(FP/'@fontsource/instrument-sans/files/instrument-sans-latin-500-normal.woff2')})}}
"""
MARK = b64(SITE / "assets/aicoachalex-mark.png")
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:'IS',sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
.f{font-family:'Fraunces',serif}.c{display:flex;flex-direction:column;position:relative;overflow:hidden}
.dark{background:#0d0c0a;color:#f8f6f1}.light{background:#f8f6f1;color:#0d0c0a}.lime{background:#9fe870;color:#0d0c0a}
.dark em{color:#9fe870}.light em,.lime em{color:#163300}em{font-weight:700}
.lbl{letter-spacing:.16em;text-transform:uppercase;font-weight:500}
.brand{display:flex;align-items:center;gap:.6em;letter-spacing:.14em;text-transform:uppercase;font-weight:500}
.brand img{border-radius:6px}.mut{color:#7a7670}
"""

def brand(px, theme):
    col = "#163300" if theme == "lime" else "#7a7670"
    return f'<div class="brand" style="font-size:{px}px;color:{col}"><img src="data:image/png;base64,{MARK}" style="width:{px*2.2}px;height:{px*2.2}px">AI Coach Alex · aicoachalex.com</div>'



# Readability rule (22 Dec 2026): on a phone a 1080px card shows at ~1/3 scale, so NO text below
# 40px on vertical cards and 32px on horizontal cards (labels/brand >= 28px). Few words, big type.
RUNGS = [("1","Diagnose","Find the one bottleneck."),
         ("2","Fix one thing first","Small, visible, two days."),
         ("3","Scope a fixed 30 days","One page. One price."),
         ("4","Hand over or run it","Decide who owns it.")]

def hero(w, h):
    v = h > w
    s = w / 1600 if not v else w / 1080
    cell = lambda n,a: f'<div style="border:{2*s}px solid rgba(248,246,241,.28);border-radius:{14*s}px;padding:{(16 if not v else 24)*s}px {(18 if not v else 26)*s}px;display:flex;gap:{14*s}px;align-items:center"><span class="f" style="font-size:{(52 if not v else 72)*s}px;font-weight:900;color:#9fe870;line-height:1">{n}</span><span style="font-size:{(38 if not v else 42)*s}px;line-height:1.15">{a}</span></div>'
    chips = "".join(cell(n,a) for n,a,_ in RUNGS)
    grid = f'display:grid;grid-template-columns:repeat(2,1fr);gap:{14*s}px'
    return f"""<div class="c dark" style="width:{w}px;height:{h}px;padding:{(64 if not v else 80)*s}px {(80 if not v else 70)*s}px;justify-content:space-between">
<div style="position:absolute;right:-{140*s}px;top:-{140*s}px;width:{560*s}px;height:{560*s}px;border-radius:50%;border:{2*s}px solid rgba(159,232,112,.22)"></div>
<div><span class="lbl" style="font-size:{(28 if not v else 34)*s}px;background:#9fe870;color:#0d0c0a;padding:{8*s}px {18*s}px">From the coaching room</span></div>
<div><div class="f" style="font-size:{(104 if not v else 132)*s}px;font-weight:900;line-height:1;letter-spacing:-.03em">How to structure an AI consulting <em style="font-style:italic">engagement.</em></div>
<div style="font-size:{(38 if not v else 46)*s}px;line-height:1.3;color:rgba(248,246,241,.82);margin-top:{(24 if not v else 36)*s}px">Four rungs, from first diagnosis to hand-over.</div></div>
<div><div style="{grid}">{chips}</div><div style="margin-top:{(24 if not v else 36)*s}px">{brand((26 if not v else 30)*s,'dark')}</div></div></div>"""

def ladder(w, h):
    v = h > w
    s = w / 1600 if not v else w / 1080
    rows = ""
    for n,name,sub in RUNGS:
        hi = n == "2"
        bg = "#0d0c0a" if hi else "#ffffff"; fg = "#f8f6f1" if hi else "#0d0c0a"
        sc = "rgba(248,246,241,.85)" if hi else "#3a3732"; nc = "#9fe870" if hi else "#163300"
        rows += f'<div style="display:flex;gap:{(28 if not v else 32)*s}px;align-items:center;background:{bg};color:{fg};border:{2*s}px solid #0d0c0a;border-radius:{(14 if not v else 20)*s}px;padding:{(14 if not v else 26)*s}px {(30 if not v else 36)*s}px;flex:1"><div class="f" style="font-size:{(90 if not v else 120)*s}px;font-weight:900;color:{nc};line-height:1;flex:0 0 auto">{n}</div><div><div class="f" style="font-size:{(54 if not v else 66)*s}px;font-weight:700;line-height:1.05">{name}</div><div style="font-size:{(34 if not v else 42)*s}px;color:{sc};margin-top:{6*s}px;line-height:1.2">{sub}</div></div></div>'
    return f"""<div class="c light" style="width:{w}px;height:{h}px;padding:{(40 if not v else 70)*s}px {(76 if not v else 60)*s}px;gap:{(12 if not v else 20)*s}px">
<div class="lbl" style="font-size:{(28 if not v else 34)*s}px;color:#163300">The framework</div>
<div class="f" style="font-size:{(66 if not v else 92)*s}px;font-weight:900;letter-spacing:-.02em;line-height:1.02">Four rungs. <em style="font-style:italic">Fix before you pitch.</em></div>
{rows}
<div style="display:flex;justify-content:space-between;align-items:center;gap:20px">{brand((26 if not v else 30)*s,'light')}</div>
<div style="font-size:{(28 if not v else 34)*s}px;color:#3a3732">Rungs 1-3 adapted from Greg Isenberg's Startup Ideas Podcast</div></div>"""

STATS = [("1","session to fix the out-of-sync sheets"),("5,000","contacts waited for a clean CRM")]
def proof(w, h):
    v = h > w
    s = w / 1600 if not v else w / 1080
    cards = "".join(f'<div style="background:{"#9fe870" if i==0 else "#1a1917"};color:{"#0d0c0a" if i==0 else "#f8f6f1"};border-radius:{18*s}px;padding:{(34 if not v else 44)*s}px;display:flex;flex-direction:column;gap:{14*s}px;justify-content:center"><div class="f" style="font-size:{(170 if not v else 150)*s}px;font-weight:900;letter-spacing:-.03em;line-height:1;color:{"#163300" if i==0 else "#9fe870"}">{n}</div><div style="font-size:{(38 if not v else 50)*s}px;line-height:1.2">{t}</div></div>' for i,(n,t) in enumerate(STATS))
    return f"""<div class="c dark" style="width:{w}px;height:{h}px;padding:{(56 if not v else 80)*s}px {(80 if not v else 70)*s}px;gap:{(26 if not v else 36)*s}px">
<div class="lbl" style="font-size:{(28 if not v else 34)*s}px;color:#9fe870">Real engagement · real estate, Dubai</div>
<div class="f" style="font-size:{(84 if not v else 92)*s}px;font-weight:900;letter-spacing:-.02em;line-height:1">Fix first. <em style="font-style:italic">Campaign second.</em></div>
<div style="display:grid;grid-template-columns:repeat({2 if not v else 1},1fr);gap:{18*s}px;flex:1">{cards}</div>
<div style="font-size:{(30 if not v else 36)*s}px;line-height:1.3;color:#c4c0b8">Small team, leads in spreadsheets. Client anonymised.</div>
{brand((26 if not v else 30)*s,'dark')}</div>"""

CHECK = [("List 50 people you know","Mark the 10 with a clear bottleneck."),
         ("Diagnose one of them","20 minutes. Write the bottleneck."),
         ("Fix one thing in two days","In writing, with data they share."),
         ("Write a one-page scope","Outcome, inputs, done, price."),
         ("Choose: run it or teach it","One sentence, inside the scope.")]
def check(w, h):
    v = h > w
    s = w / 1600 if not v else w / 1080
    rows = "".join(f'<div style="display:flex;gap:{(24 if not v else 28)*s}px;align-items:center;padding:{(14 if not v else 18)*s}px 0;border-top:{2*s}px solid rgba(13,12,10,.18);flex:1"><div style="flex:0 0 auto;width:{(62 if not v else 80)*s}px;height:{(62 if not v else 80)*s}px;border-radius:{12*s}px;background:#0d0c0a;color:#9fe870;display:flex;align-items:center;justify-content:center" class="f"><span style="font-size:{(38 if not v else 50)*s}px;font-weight:900">{i+1}</span></div><div><div class="f" style="font-size:{(46 if not v else 56)*s}px;font-weight:700;line-height:1.08">{a}</div><div style="font-size:{(32 if not v else 40)*s}px;color:#24300f;margin-top:{4*s}px;line-height:1.2">{b}</div></div></div>' for i,(a,b) in enumerate(CHECK))
    head = f'<div class="lbl" style="font-size:{(28 if not v else 34)*s}px;color:#163300">This week</div><div class="f" style="font-size:{(78 if not v else 96)*s}px;font-weight:900;letter-spacing:-.02em;line-height:1.02;margin:{10*s}px 0 {(14 if not v else 18)*s}px">5 moves to land your <em style="font-style:italic">first AI client</em></div>'
    if not v:
        inner = f'<div style="display:grid;grid-template-columns:.78fr 1.22fr;gap:{50*s}px;flex:1"><div style="display:flex;flex-direction:column">{head}<div style="font-size:{34*s}px;line-height:1.3;color:#24300f">Show one finished fix before you ask for 30 days.</div><div style="margin-top:auto">{brand(26*s,"lime")}</div></div><div style="display:flex;flex-direction:column">{rows}</div></div>'
    else:
        inner = f'{head}<div style="display:flex;flex-direction:column;flex:1">{rows}</div><div style="margin-top:{20*s}px">{brand(30*s,"lime")}</div>'
    return f'<div class="c lime" style="width:{w}px;height:{h}px;padding:{(50 if not v else 64)*s}px {(76 if not v else 60)*s}px">{inner}</div>'

def runteach(w, h):
    s = w / 1080
    cols = [("Run it for them","Managed AI, monthly fee",["Work repeats monthly","Owner wants the result"],"#1a1917","#f8f6f1","#9fe870"),
            ("Teach them to run it","Coaching, independence",["It is their craft","The rules live in their head"],"#9fe870","#0d0c0a","#163300")]
    cards = ""
    for a,b,items,bg,fg,ac in cols:
        li = "".join(f'<div style="font-size:{44*s}px;line-height:1.2;padding:{14*s}px 0;border-top:{2*s}px solid rgba(128,128,128,.4)">{x}</div>' for x in items)
        cards += f'<div style="background:{bg};color:{fg};border-radius:{20*s}px;padding:{34*s}px {40*s}px {20*s}px;flex:1"><div class="f" style="font-size:{70*s}px;font-weight:900;color:{ac};line-height:1.02">{a}</div><div style="font-size:{40*s}px;margin:{8*s}px 0 {16*s}px">{b}</div>{li}</div>'
    return f"""<div class="c dark" style="width:{w}px;height:{h}px;padding:{70*s}px {60*s}px;gap:{22*s}px">
<div class="lbl" style="font-size:{34*s}px;color:#9fe870">Rung 4: decide before you sell</div>
<div class="f" style="font-size:{104*s}px;font-weight:900;letter-spacing:-.02em;line-height:1">Run it, or <em style="font-style:italic">teach it?</em></div>
{cards}
<div style="font-size:{38*s}px;line-height:1.25;color:rgba(248,246,241,.85)">Either way: write down who owns the rules, logins and data.</div>
<div>{brand(30*s,'dark')}</div></div>"""

def cta(w, h):
    s = w / 1080
    return f"""<div class="c dark" style="width:{w}px;height:{h}px;padding:{80*s}px {64*s}px;justify-content:center;gap:{40*s}px">
<div class="lbl" style="font-size:{34*s}px;color:#9fe870">Full guide + 2 prompts</div>
<div class="f" style="font-size:{140*s}px;font-weight:900;letter-spacing:-.03em;line-height:.98">Find your first <em style="font-style:italic">fix.</em></div>
<div style="font-size:{46*s}px;line-height:1.3;color:rgba(248,246,241,.88)">Read the guide on aicoachalex.com/blog, or book a 49€ diagnostic.</div>
<div style="align-self:flex-start;background:#9fe870;color:#0d0c0a;font-size:{52*s}px;font-weight:500;padding:{26*s}px {48*s}px;border-radius:999px">Link in bio →</div>
<div style="position:absolute;bottom:{60*s}px;left:{64*s}px">{brand(30*s,'dark')}</div></div>"""

P = "how-to-structure-ai-consulting-engagement"
JOBS = {
    "": (hero, [(1600, 900), (1080, 1350)]),
    "-fix-first-proof": (proof, [(1600, 900), (1080, 1350)]),
    "-four-rung-ladder": (ladder, [(1600, 900), (1080, 1350)]),
    "-first-client-checklist": (check, [(1600, 900), (1080, 1350)]),
    "-run-or-teach": (runteach, [(1080, 1350)]),
    "-book-diagnostic": (cta, [(1080, 1350)]),
    "-guide": (hero, [(1200, 675)]),
}

def main(out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    chrome = next(pathlib.Path("/opt/pw-browsers").glob("chromium-*/chrome-linux64/chrome"))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(chrome))
        for name, (fn, sizes) in JOBS.items():
            for w, h in sizes:
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.set_content(f"<html><head><style>{FONTS}{CSS}</style></head><body>{fn(w, h)}</body></html>")
                pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
                for c in make_readable(pg, w): print(name, "readable:", c)
                ov = pg.evaluate("[...document.querySelectorAll('.c *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1||r.bottom>innerHeight+1}).length")
                suffix = "" if name == "-guide" else ("-vertical" if h > w else "")
                f = out / f"{P}{name}{suffix}.png"
                pg.screenshot(path=str(f)); pg.close()
                print(f.name, w, h, "overflow" if ov else "ok")
        b.close()

if __name__ == "__main__":
    main(sys.argv[1])
