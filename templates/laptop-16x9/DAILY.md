# Daily reel recipe (for Max)

Make ONE reel a day from these templates. Same look and quality as the approved reels in `2026-11-29/` and the newest example `reel-whatsapp-mix.html`.
Read `README.md` (files, commands) and `../reference/reference-breakdown.md` (animation techniques) first.

## 0. Setup (about 2 minutes)
```bash
git clone --depth 1 --branch claude/adoring-cannon-q6f7t8 https://github.com/cyweb00-dotcom/cyweb-reels.git /tmp/cyweb-reels
mkdir -p /tmp/sfxsrc && git clone --depth 1 https://github.com/facebookincubator/Meta-open-sound.git /tmp/sfxsrc/Meta-open-sound   # real recorded piano, CC0
export PIANO=/tmp/sfxsrc/Meta-open-sound/systems/instruments/meta-piano/ogg
cp -r /tmp/cyweb-reels/templates/laptop-16x9 /tmp/work && cd /tmp/work
python3 -c "import numpy" || pip install numpy
```
Chromium + Playwright and ffmpeg are already installed (`require('playwright')` works). Do not reinstall them.

## 1. Pick the topic and the base page
- Rotate. Do not use the same base page twice in 3 days. Do not repeat a script from the last 7 days.
  - `reel-whatsapp-mix.html`: WhatsApp assistant (newest, most techniques)
  - `reel-how-we-build.html`: "How we build your website" in 4 steps
  - `reel-before-after.html`: before and after + what every site has
  - New ideas: a checklist ("what every business website needs"), "behind the scenes", a feature of a CYWEB site (WhatsApp button, map, photos, opening hours, phone friendly).
- Never: Google review cards, myths, AI wording, prices, real client names or numbers. The demo business is a placeholder (for example "Example Studio", "Example Cafe").
- Show a picture or UI instead of saying everything on screen (a search bar, a clock, a chat, a map). Big text only for key words.

## 2. Script and voice (ElevenLabs)
- Script: 45 to 70 words, 18 to 32 seconds. Professional, clear, explains what the customer gets. Hook in the first sentence (a customer problem or question).
- Last two sentences, always:
  - Websites: "Want a website like this for your business? Send us a DM or leave a comment, and we'll contact you."
  - WhatsApp assistant: "Want this for your business? Send us a DM or leave a comment, and we'll contact you."
- Never say AI. Say "WhatsApp assistant".
- `creative_generate_speech` with voice_id `9dOAtmZTvILoncEvsUKb` (Douglas), model_id `eleven_v4`, generations_count 1. NEVER generate twice. Poll `creative_get_flow_run_status` until completed, then download `content_url` with curl.
- If the download is blocked or ElevenLabs fails: make the reel without voice (subtitles + calm sounds), and say so in the report.
- Find the pauses to time every scene and subtitle:
  `ffmpeg -hide_banner -i voice.mp3 -af silencedetect=noise=-38dB:d=0.16 -f null - 2>&1 | grep silence_`
- Subtitle list `L` in the page: `{s: start, e: end, text}` for each phrase (voice starts 0.3 s into the video: `O=0.3`). Use `hide:true` on phrases that big on-screen text already shows.

## 3. Build the page
- Edit the copied page: text, `L`, the scene times (they follow the voice), the screen content (Safari / WhatsApp Web / iPhone / Android / iPad in `ui5.js`).
- Use at least 3 techniques from the reference notes (`U.stagger2`, `U.iris`, `U.glassIcon`, `U.arcDraw`, `U.scan`, `U.hand` + drag chip, `U.pixels`, `U.zoomSentence`, `U.letters`, `U.mark`, `U.count`).
- Always: motion from frame 1 (`U.punch`), a hook in the first 2 seconds, camera moves (`U.camAt` + `U.camLive`), slow 3D orbit (`U.orbit`), karaoke subtitles, CYWEB logo bottom-left, the branded end card (`U.endCard` + `U.endAnim`, headline matches the topic).
- Look: about 70% white, 20% navy, 10% blue. Brand blue #0058F3, navy #03173F. Each reel a different background style (grid, rings, stripes).
- 16:9, 1920x1080, 30 fps. (Vertical versions only if the owners ask.)

## 4. Sound (human-made only)
- No music bed (owners did not like the song). Voice + calm effects only.
- Effects are real recordings in `sfx/` (credits in `sfx/CREDITS.md`) and real piano notes (Meta Piano). NEVER AI-generated or code-synthesised sounds.
- NEVER use swish or whoosh sounds (owners dislike them; `sfx7.py` already drops them).
- Match each sound to its animation: soft `pop` when an item appears, ascending piano notes (C5 E5 G5 C6) for steps and counters, soft `click` for a button tap, soft `thump` on a selection, `notif` for a WhatsApp message, `confirm` for a booking, a piano chord (C4 E4 G4 B4 D5) on the logo.
- Write an event list like `sfx8.py` (copy it, change the times), run it: `PIANO=$PIANO python3 yourfile.py` makes `sfx_xxx.wav`. At most about 1.5 sounds per second, quiet.

## 5. Check before rendering (required)
```bash
OUT=/tmp/shots node dbg.js yourpage.html 0.2 0.9 2 3.5 5 7 9 11 13 15 17 19   # 12+ moments across the reel
```
Look at the images (`/tmp/shots/shot_<t>.jpg`). Fix and re-check until:
- first 2 seconds readable, motion from frame 1
- no text, card, toast, subtitle or chat message overlaps another
- nothing cut off at an edge, nothing too small (subtitles 52 px, UI text readable)
- every element appears at the time the voice says it
If it still fails after one fix round: do not schedule. Report it.

## 6. Render and mix
```bash
node render.js yourpage.html /tmp/frames SECONDS            # SECONDS = voice length + about 2.5 s
ffmpeg -y -framerate 30 -i /tmp/frames/%05d.jpg -i voice.mp3 -i sfx_xxx.wav -filter_complex \
 "[1:a]aresample=44100,aformat=channel_layouts=stereo,adelay=300|300,volume=1.3[v];[2:a]volume=0.9[s];[v][s]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -c:a aac -b:a 192k -t SECONDS -movflags +faststart reel-1.mp4
```
File size should be under about 15 MB (use `-crf 20` if bigger). Check with `ffprobe` that it is 1920x1080 and the right length.

## 7. Save and schedule
- Save `YYYY-MM-DD/reel-1.mp4` and `YYYY-MM-DD/caption.txt` (caption + the script) to the `main` branch of cyweb00-dotcom/cyweb-reels (Composio, alias cyweb00-dotcom). Fallback: Google Drive folder "CYWEB Reels".
- Schedule in Metricool (brand 7496937, Asia/Nicosia) with the public raw link `https://raw.githubusercontent.com/cyweb00-dotcom/cyweb-reels/main/YYYY-MM-DD/reel-1.mp4`: providers instagram (type REEL), facebook (type REEL), tiktok. autoPublish true (it posts by itself).
- Caption (English, no emojis, no prices, never AI):
  1. the hook line
  2. two short sentences saying what the customer gets
  3. "Want a website like this for your business? Send us a DM or leave a comment, and we'll contact you." (WhatsApp reels: "Want this for your business? ...")
  4. cywebdev.com
  5. `#CywebDev` plus 2 or 3 other hashtags that vary
  6. CYWEB team
