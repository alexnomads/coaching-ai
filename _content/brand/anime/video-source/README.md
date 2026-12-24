# Video renderer (Python, Pillow, FFmpeg)

The code behind the "GitHub for Marketers" anime reel (40.8 s, 9:16). Use it as the starting point for new videos in the
house style (`../STYLE.md`). Every shot is written in `anime/render_anime.py`, so a new topic means new shots and a new script.

1. `./setup.sh <folder>` copies the code and artwork. Add the article cover and any repository cards it asks for.
2. Fonts, in `<folder>/fonts/`: `fraunces/Fraunces_700Bold.ttf`, `fraunces/Fraunces_700Bold_Italic.ttf`,
   `ibm-plex-sans/IBMPlexSans_400Regular.ttf`, `ibm-plex-sans/IBMPlexSans_700Bold.ttf`, `dejavu/DejaVuSansMono.ttf`
   (npm: @expo-google-fonts/fraunces, @expo-google-fonts/ibm-plex-sans; DejaVu ships with most Linux systems).
3. Voice first: edit the lines in `voice.py` (Kokoro, am_puck, speed 1.10) or record it, then write the measured cue times
   to `timings.json`. Cut the silences.
4. `PREVIEW_ONLY=1 python3 anime/render_anime.py` writes `anime/qa.png`. Check it, then render without PREVIEW_ONLY.
5. `mix.py` adds paper, steps and clicks. Its cue times belong to the original reel: rewrite them. Whoosh sounds are off, by rule.
6. Encode 1080x1920, H.264 + AAC, 24 fps, about -14 LUFS, peak -1 dBTP or lower. Music needs a licence (the reel used
   "Cat Walk" by Arulo, Mixkit licence).

Alessandro keeps the full kit (original voice track, fonts, playbook PDF).
