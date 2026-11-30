# CYWEB laptop reels (16:9) - kit

Start with `DAILY.md` (the recipe). Then `DESIGN-SYSTEM.md`, `UI-KIT.md`, `REELS.md`, `SOUND-MAP.md`. Target quality: `../examples/*.mp4`.

## Files
- `reel-starter.html` - clean skeleton to copy for a new reel
- `reel-whatsapp-mix.html`, `reel-glass.html`, `reel-how-we-build.html`, `reel-before-after.html`, `reel-whatsapp.html` - approved reels (copy the closest)
- `ui5.js` - UI kit (devices, apps, text effects, camera, glass UI, end card); `lib3.js` easing helpers; `base5.css` styles
- `assets/` logo and photos, `fonts/` bundled Inter, `audio/` the voices used, `sfx/` human-made sounds (CREDITS.md)
- `sfx7.py` (calm sound engine), `sfx_macros.py` (typing, riser, reveal, ding, click, wheel), `sfx_starter.py` (event list to copy), `sfx8.py`, `sfx_glass.py` (event list examples), `sfx6.py` (older example lists)
- `render.js` (page to frames), `dbg.js` (screenshots of chosen times), `mux.sh` (frames + voice + sound to mp4)
- `check-layout.js` (overlaps + every written word is spoken), `check-reel.sh` (file format and size)

## Make a reel (short)
```bash
node check-layout.js page.html                               # must PASS
OUT=/tmp/shots node dbg.js page.html 1 5 9 13                # look at the frames
PIANO=<meta-piano ogg folder> python3 sfx_new.py SECONDS sfx_new.wav
node render.js page.html /tmp/frames SECONDS
./mux.sh /tmp/frames voice.mp3 sfx_new.wav SECONDS reel.mp4  # "none" instead of a voice file works too
./check-reel.sh reel.mp4 SECONDS                              # must PASS
```
Each page has `L` (the spoken script with start/end seconds, from the voice pauses: `ffmpeg -i voice.mp3 -af silencedetect=noise=-38dB:d=0.16 -f null -`) and `KF` (camera keyframes).
