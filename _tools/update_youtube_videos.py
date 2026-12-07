#!/usr/bin/env python3
"""Refreshes latest_videos in _content/video-of-the-day.json from the YouTube channel's
long-form uploads feed (playlist UULF..., which excludes Shorts), then rebuilds the blog front page.

Runs every 6 hours in .github/workflows/youtube-videos.yml. Exit code 0 always; prints "changed"
when the JSON was updated. The pinned featured_video is never touched and is skipped in the list.
"""
import json, re, subprocess, sys, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "_content/video-of-the-day.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def main():
    d = json.loads(CFG.read_text())
    url = d.get("uploads_feed") or "https://www.youtube.com/feeds/videos.xml?playlist_id=UULF3p4C2NQPezdoRUzOgpzbcA"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 aicoachalex.com blog"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
    except Exception as e:  # keep the current list if YouTube is unreachable
        print("feed fetch failed, keeping current list:", e)
        return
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
    if not vids or vids == d.get("latest_videos"):
        print("no change")
        return
    d["latest_videos"] = vids
    CFG.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    subprocess.call([sys.executable, str(ROOT / "_tools/build_blog_front.py")])
    print("changed")


if __name__ == "__main__":
    main()
