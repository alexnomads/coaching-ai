#!/usr/bin/env python3
"""Rebuild the "Arena ranking" section of ai-video-course-booking.html from _content/video-series/arena.json.

Static HTML (no client fetch, crawlable by Google and AI assistants). The section sits between
<!-- ARENA:START --> and <!-- ARENA:END -->. Run after editing arena.json:
    python3 _tools/update_arena_section.py [--check]
Also bumps the hub's <lastmod> in sitemap.xml to the data's "checked" date.
"""
import json, re, sys, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "_content/video-series/arena.json"
PAGE = ROOT / "ai-video-course-booking.html"
HIGGS = "https://higgsfield.ai?fpr=alessandro-8c0b05"
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

CSS = """<style>
  .arena-lead{display:grid;grid-template-columns:1.1fr 1fr;gap:16px;margin-bottom:22px}
  .arena-card{background:var(--bg-card);border:1px solid var(--line);border-radius:4px;padding:22px 24px}
  .arena-card.top{color:var(--cream);background:var(--green);border-color:rgba(159,232,112,.5)}
  .arena-card.top .arena-p{color:rgba(248,246,241,.82)}
  .arena-card.top .arena-k{color:var(--lime)}
  .arena-k{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin-bottom:10px}
  .arena-big{font-family:var(--font-display);font-weight:700;font-size:30px;line-height:1.15;margin-bottom:8px}
  .arena-p{font-size:13.5px;color:var(--text-dim);line-height:1.6;margin:0}
  .arena-table{width:100%;border-collapse:collapse;font-size:14px}
  .arena-table th{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--text-dim);text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);font-weight:400}
  .arena-table td{padding:14px 12px;border-bottom:1px solid var(--line);vertical-align:middle}
  .arena-table td.n,.arena-table th.n{text-align:right;font-variant-numeric:tabular-nums}
  .arena-rank{font-family:var(--font-display);font-style:italic;font-size:20px;color:var(--accent);width:44px}
  .arena-name{display:flex;align-items:center;gap:10px;font-family:var(--font-display);font-weight:600;font-size:17px}
  .arena-name small{display:block;font-family:var(--font-body);font-size:12px;color:var(--text-dim)}
  .arena-logo{width:22px;height:22px;object-fit:contain}
  .arena-lock{width:22px;height:22px;color:var(--text-dim)}
  .arena-tr:first-child td{background:var(--accent-dim)}
  .arena-crit{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:22px 0}
  .arena-crit div{background:var(--bg-card);border:1px solid var(--line);border-radius:4px;padding:14px 16px;font-size:13px;color:var(--text-dim)}
  .arena-crit b{display:block;color:var(--text);font-family:var(--font-display);font-size:16px;margin:4px 0 2px;font-weight:600}
  .arena-note{font-size:12.5px;color:var(--text-dim);line-height:1.6;max-width:80ch;margin:18px 0 0}
  .arena-note a{color:var(--accent)}
  @media(max-width:760px){.arena-lead,.arena-crit{grid-template-columns:1fr}.arena-table .hide-m{display:none}.arena-big{font-size:25px}}
</style>"""
LOCK = ('<svg class="arena-lock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">'
        '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>')


def fmt_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MON[d.month - 1]} {d.year}"


def esc(s):
    return html.escape(str(s), quote=True)


def build(d):
    ms = d["models"]
    top = ms[0]
    usable = next((m for m in ms if not m["anonymous"]), ms[0])
    checked = fmt_date(d["checked"])
    if top["anonymous"]:
        lead = (f'<div class="arena-card top"><div class="arena-k">#1 right now</div>'
                f'<div class="arena-big">{esc(top["name"])}</div>'
                f'<p class="arena-p">An anonymous model: voters rate it highest, but its maker has not been named, so you cannot use it yet. '
                f'Score {top["score"]}, wins {top["win_rate"]}% of blind head-to-head votes.</p></div>'
                f'<div class="arena-card"><div class="arena-k">Best one you can use today</div>'
                f'<div class="arena-big">{esc(usable["name"])}</div>'
                f'<p class="arena-p">By {esc(usable["maker"])}, released {esc(usable["released"])}. Score {usable["score"]}, '
                f'{usable["win_rate"]}% win rate in blind votes.</p></div>')
    else:
        lead = (f'<div class="arena-card top"><div class="arena-k">#1 right now</div>'
                f'<div class="arena-big">{esc(top["name"])}</div>'
                f'<p class="arena-p">By {esc(top["maker"])}, released {esc(top["released"])}. Score {top["score"]}, '
                f'{top["win_rate"]}% of blind head-to-head votes won.</p></div>'
                f'<div class="arena-card"><div class="arena-k">Runner-up</div><div class="arena-big">{esc(ms[1]["name"])}</div>'
                f'<p class="arena-p">By {esc(ms[1]["maker"])}. Score {ms[1]["score"]}.</p></div>')
    rows = []
    for m in ms:
        if m["anonymous"]:
            icon, sub = LOCK, "Anonymous, not released"
        else:
            icon = f'<img class="arena-logo" src="assets/blog/logos/{esc(m["logo"])}" alt="" loading="lazy">' if m.get("logo") else '<span class="arena-logo"></span>'
            sub = f'{esc(m["maker"])} · {esc(m["released"])}'
        cr = f'{m["credits"]:g}' if m.get("credits") else "n/a"
        rows.append(f'<tr class="arena-tr"><td class="arena-rank">{m["rank"]}</td>'
                    f'<td><div class="arena-name">{icon}<span>{esc(m["name"])}<small>{sub}</small></span></div></td>'
                    f'<td class="n">{m["score"]} <small style="color:var(--text-dim)">±{m["ci"]}</small></td>'
                    f'<td class="n">{m["win_rate"]}%</td><td class="n hide-m">{m["votes"]:,}</td><td class="n hide-m">{cr}</td></tr>')
    crit = []
    for name, vals in d["criteria"].items():
        names = {m["name"] for m in ms if not m["anonymous"]}
        best = max(((k, v) for k, v in vals.items() if k in names), key=lambda kv: kv[1])
        crit.append(f'<div>Best released model for<b>{esc(name.lower())}</b>{esc(best[0])}, {best[1]:g}% win rate</div>')
    return f"""<!-- ARENA:START (generated by _tools/update_arena_section.py from _content/video-series/arena.json) -->
{CSS}
<section id="arena">
  <div class="wrap">
    <div class="sec-label">Live ranking · Higgsfield Arena</div>
    <h2>Which AI video model is winning <em>right now?</em></h2>
    <div class="sec-sub">Not marketing claims: real people compare two anonymous clips and pick the better one. These are the top 5 video models as of {checked}, and I refresh this table every month.</div>
    <div class="arena-lead">{lead}</div>
    <div style="overflow-x:auto"><table class="arena-table">
      <thead><tr><th>#</th><th>Model</th><th class="n">Score</th><th class="n">Win rate</th><th class="n hide-m">Votes</th><th class="n hide-m">Credits / video</th></tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table></div>
    <div class="arena-crit">{"".join(crit)}</div>
    <div class="cta-row" style="margin-top:8px">
      <a href="{HIGGS}" target="_blank" rel="sponsored noopener" class="btn btn-primary">Try these models on Higgsfield →</a>
      <a href="https://higgsfield.ai/arena" target="_blank" rel="noopener" class="btn btn-secondary">Vote in the Arena yourself ↗</a>
    </div>
    <p class="arena-note"><strong>What this does and doesn't tell you.</strong> A high score means people prefer the clip in a blind test; it does not tell you whether a model keeps your product, logo and characters consistent across a whole campaign, or whether the output is safe to put your brand on. That part is what the 50-minute session is for. Score: 100 points ahead is about 64% expected wins; ± is the 95% confidence range. Credits are Higgsfield credits per video and change often.</p>
    <p class="arena-note">Source: <a href="https://higgsfield.ai/arena" target="_blank" rel="noopener">Higgsfield Arena</a>, video leaderboard, {d["total_votes"]:,} blind votes, checked {checked}. Disclosure: the Arena is run by Higgsfield, which also sells access to these models, and I am a Higgsfield affiliate (the first button is an affiliate link). The ranking is theirs, not mine.</p>
  </div>
</section>
<!-- ARENA:END -->"""


def main(argv):
    d = json.loads(DATA.read_text())
    block = build(d)
    s = PAGE.read_text()
    if "<!-- ARENA:START" in s:
        new = re.sub(r"<!-- ARENA:START.*?<!-- ARENA:END -->", lambda _: block, s, count=1, flags=re.S)
    else:  # first run: insert right after the proof gallery section
        i = s.index('<section class="gallery-section" id="gallery">')
        j = s.index("</section>", i) + len("</section>")
        new = s[:j] + "\n\n" + block + s[j:]
    if "--check" in argv:
        print("up to date" if new == s else "OUT OF DATE")
        return 0 if new == s else 1
    PAGE.write_text(new)
    sm = ROOT / "sitemap.xml"
    t = sm.read_text()
    t2 = re.sub(r"(<loc>https://aicoachalex\.com/ai-video-course-booking\.html</loc>\s*<lastmod>)[^<]*", rf"\g<1>{d['checked']}", t)
    if t2 != t:
        sm.write_text(t2)
    print("Arena section written;", "top:", d["models"][0]["name"], "checked", d["checked"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
