#!/usr/bin/env python3
"""Refreshes _content/video-of-the-day.json from the YouTube channel's feeds, then rebuilds the blog front page:
- latest_videos <- long-form uploads feed (playlist UULF..., Shorts excluded)
- videos (the vertical "Video of the day" rail) <- new Shorts from the Shorts feed (playlist UUSH...),
  added newest first on top of the existing list; hand-added entries are kept.

Runs every 6 hours in .github/workflows/youtube-videos.yml. Exit code 0 always; prints "changed"
when the JSON was updated. The pinned featured_video is never touched and is skipped in the list.
"""
import json, re, subprocess, sys, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "_content/video-of-the-day.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 aicoachalex.com blog"})
        return ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
    except Exception as e:  # keep the current list if YouTube is unreachable
        print("feed fetch failed, keeping current list:", url, e)
        return None


def entries(root):
    out = []
    for en in root.findall("a:entry", NS):
        vid = en.findtext("yt:videoId", namespaces=NS)
        if vid:
            out.append({"id": vid, "title": (en.findtext("a:title", namespaces=NS) or "").strip(),
                        "date": (en.findtext("a:published", namespaces=NS) or "")[:10]})
    return out


def refresh_shorts(d):
    """Put new Shorts on top of d["videos"]. Returns True if the list changed."""
    url = d.get("shorts_feed") or "https://www.youtube.com/feeds/videos.xml?playlist_id=UUSH3p4C2NQPezdoRUzOgpzbcA"
    root = fetch(url)
    if root is None:
        return False
    current = d.get("videos", [])
    known = {v.get("id") for v in current}
    new = [v for v in entries(root) if v["id"] not in known]
    if not new:
        return False
    new.sort(key=lambda v: v["date"], reverse=True)
    d["videos"] = (new + current)[:30]
    print("new shorts:", ", ".join(v["id"] for v in new))
    return True


def main():
    d = json.loads(CFG.read_text())
    shorts_changed = refresh_shorts(d)
    url = d.get("uploads_feed") or "https://www.youtube.com/feeds/videos.xml?playlist_id=UULF3p4C2NQPezdoRUzOgpzbcA"
    root = fetch(url)
    if root is None:
        root = ET.fromstring('<feed xmlns="http://www.w3.org/2005/Atom"/>')
    pinned = (d.get("featured_video") or {}).get("id")
    vids = []
    for en in root.findall("a:entry", NS):
        vid = en.findtext("yt:videoId", namespaces=NS)
        if not vid or vid == pinned:
            continue
        vids.append({"id": vid, "title": (en.findtext("a:title", namespaces=NS) or "").strip(),
                     "date": (en.findtext("a:published", namespaces=NS) or "")[:10]})
    vids.sort(key=lambda v: v["date"], reverse=True)
    vids = vids[:3]
    long_changed = bool(vids) and vids != d.get("latest_videos")
    if not (long_changed or shorts_changed):
        print("no change")
        return
    if long_changed:
        d["latest_videos"] = vids
    CFG.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    subprocess.call([sys.executable, str(ROOT / "_tools/build_blog_front.py")])
    print("changed")


if __name__ == "__main__":
    main()
