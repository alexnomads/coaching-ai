"""Helpers for the "Best AI video model" series (VISUAL_HTML in spec.py, plus article embeds).

    from model_visuals import logo_tile, logo_row, youtube_embed

- logo_tile("kling", "Kling 3.0", glow=True)  -> one dark tile with the logo and the model name
- logo_row(["kling", "seedance", "veo"], highlight="kling") -> row of tiles (hero / share image)
- youtube_embed("1qmbgwVOJZQ", "Title of the video") -> privacy-friendly lazy embed for an {"html"} block

Logo lookup: assets/blog/logos/<key>.webp|png|svg. Official files Alessandro supplied: higgsfield, venice, runway,
heygen, kling (webp); googlegemini, instagram, tiktok, whatsapp (svg). From simple-icons: bytedance (Seedance's
maker), minimax (Hailuo), alibabacloud (Wan). A model with no file (Veo, Sora, Luma, Pika, Midjourney, OpenArt,
Artlist, CapCut ...) gets a clean wordmark tile in brand colours, so a run never stops for a missing logo.
Drop a new file into assets/blog/logos/ and it is used automatically.
"""
import base64, io, pathlib, re, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGOS = ROOT / "assets/blog/logos"
LIME, INK, PAPER, DEEP = "#9fe870", "#0d0c0a", "#f8f6f1", "#163300"
# models whose logo is a different company's mark: show the model name next to a neutral wordmark instead
NO_MARK = {"veo", "sora", "luma", "pika", "midjourney", "openart", "artlist", "capcut", "seedance"}


def _uri(path):
    if path.suffix == ".svg":
        s = path.read_text()
        s = re.sub(r"<svg\b", f'<svg fill="{PAPER}"', s, count=1) if "fill=" not in s.split(">", 1)[0] else s
        return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    from PIL import Image
    b = io.BytesIO()
    Image.open(path).convert("RGBA").save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def logo_file(key):
    for ext in ("webp", "png", "svg"):
        p = LOGOS / f"{key}.{ext}"
        if p.exists():
            return p
    return None


def logo_tile(key, label, glow=False, w=170, h=150):
    p = logo_file(key) if key not in NO_MARK else None
    border = LIME if glow else "rgba(248,246,241,.25)"
    shadow = "0 0 60px rgba(159,232,112,.35)" if glow else "none"
    if p:
        mark = f'<img src="{_uri(p)}" style="width:64px;height:64px;object-fit:contain;border-radius:14px" alt="">'
    else:  # wordmark chip: first letter in a lime disc
        mark = (f'<div class="f" style="width:64px;height:64px;border-radius:50%;background:{LIME};color:{DEEP};'
                f'display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700">{html.escape(label[:1].upper())}</div>')
    return (f'<div style="width:{w}px;height:{h}px;border-radius:16px;background:linear-gradient(160deg,#1b1a17,{INK});'
            f'border:2px solid {border};box-shadow:{shadow};display:flex;flex-direction:column;align-items:center;'
            f'justify-content:center;gap:14px">{mark}<div class="f" style="font-size:22px;font-weight:700;color:{PAPER};'
            f'text-align:center;line-height:1.1">{html.escape(label)}</div></div>')


def logo_row(items, highlight=None, gap=12, **kw):
    """items: list of (key, label) or key. Returns a flex row of tiles."""
    tiles = []
    for it in items:
        key, label = (it, it.title()) if isinstance(it, str) else it
        tiles.append(logo_tile(key, label, glow=(key == highlight), **kw))
    return f'<div style="display:flex;align-items:center;gap:{gap}px">{"".join(tiles)}</div>'


def youtube_embed(video_id, title, caption=None):
    """Lazy, cookie-free embed (youtube-nocookie). Use inside an {"html": ...} block; keep the title honest."""
    t = html.escape(title, quote=True)
    cap = f'<figcaption style="font-size:.85rem;opacity:.7;margin-top:.5rem">{html.escape(caption or title)}</figcaption>'
    return (f'<figure style="margin:1.6rem 0"><div style="position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden">'
            f'<iframe src="https://www.youtube-nocookie.com/embed/{video_id}" title="{t}" loading="lazy" '
            f'style="position:absolute;inset:0;width:100%;height:100%;border:0" '
            f'allow="accelerometer; clipboard-write; encrypted-media; picture-in-picture" allowfullscreen '
            f'referrerpolicy="strict-origin-when-cross-origin"></iframe></div>{cap}</figure>')
