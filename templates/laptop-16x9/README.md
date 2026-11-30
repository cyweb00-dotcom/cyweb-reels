# CYWEB laptop reels (16:9) — templates

The three reels from 29 Nov 2026 are built from these files. Copy one page, change the text, timings and screen content, then render.

## Files
- `reel-how-we-build.html` – 4-step explainer (Discover, Design, Every device, One-tap contact)
- `reel-whatsapp.html` – lock-screen hook, WhatsApp Web chat, booking card
- `reel-before-after.html` – old site vs new site, slider, checklist
- `ui5.js` – UI kit: MacBook, macOS + Safari, WhatsApp Web, iPhone (Safari), Android (Chrome), iPad, demo site, camera, karaoke subtitles, branded end card
- `base5.css` – styles and brand colours
- `lib3.js` – easing and animation helpers
- `assets/` – CYWEB logo (from cywebdev.com) and demo photos
- `audio/` – the voiceovers used
- `render.js` – renders a page to JPG frames
- `dbg.js` – screenshots chosen times for checking (`node dbg.js page.html 1.0 5.0`)
- `audio5.py` – placeholder sound effects and music bed

## Make a reel
```bash
node dbg.js reel-whatsapp.html 2 8 12        # check frames first (no overlaps)
node render.js reel-whatsapp.html frames 19.6  # page, output folder, seconds
python3 audio5.py                              # builds sfx_a/b/c.wav
ffmpeg -framerate 30 -i frames/%05d.jpg -i audio/voice-whatsapp.wav -i sfx_b.wav \
  -filter_complex "[1:a]adelay=300|300,volume=1.3[v];[v][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 16 -c:a aac out.mp4
```
Each page has `L` (subtitle lines with start/end seconds from the voice) and `KF` (camera keyframes). Times come from the voice file's pauses: `ffmpeg -i voice.mp3 -af silencedetect=noise=-38dB:d=0.16 -f null -`.

## Start here (new reel)
Read `DESIGN-SYSTEM.md`, `UI-KIT.md`, `REELS.md`, then copy `reel-starter.html`. Tools: `render.js`, `mux.sh`, `check-reel.sh`, `sfx_starter.py`. Target quality: `../examples/*.mp4`. Daily recipe: `DAILY.md`.

Checks: `check-layout.js` (overlaps + spoken text), `check-reel.sh` (file format).
