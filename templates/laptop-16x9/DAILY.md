> OLD (wide reels). Since 25 Dec 2026 every reel uses `templates/motion-3d/GUIDE.md`. Do not use this folder.

# Daily reel recipe (for Max)

Make ONE reel a day from these templates. Same look and quality as the approved reels in `2026-11-29/` and the newest example `reel-whatsapp-mix.html`.
Read these first, in this order:
1. `DESIGN-SYSTEM.md` (frame, size, colours, coordinates, motion rules)
2. `UI-KIT.md` (every helper: devices, text, camera, iris, scan, hand, end card)
3. `REELS.md` (approved scripts, subtitle timings, camera keyframes) and watch `../examples/*.mp4` (the target quality)
4. `../reference/reference-breakdown.md` and `../reference/glass-ui-breakdown.md` (animation techniques + glass UI; `reel-glass.html` is the working glass example) and `README.md` (files, commands)
Start every new reel from `reel-starter.html` (clean skeleton) or copy the closest approved page.

## UPLOAD ROUTE (fixed and tested 23 Dec 2026; this replaces every older note that says uploads are blocked)
Do this FIRST in every run, before research and before building:
1. Call the tool `add_repo` of the Claude Code Remote connector (load it with a tool search if it is not listed) with owner `cyweb00-dotcom`, repo `cyweb-reels`, access `push`. Without this step the upload is refused.
2. Clone with git as below, then check: `git push --dry-run origin HEAD:main`. It must not print an error.
3. Save the reel with plain git: copy `reel-1.mp4`, `caption.txt` and `run-log.txt` into `YYYY-MM-DD/`, then `git add YYYY-MM-DD && git commit -m "Reel YYYY-MM-DD" && git pull --rebase origin main && git push origin HEAD:main`. If the pull says the clone is shallow, run `git fetch --unshallow` once and repeat. Do not send the video through Composio or as text.
4. Check that the raw link opens before scheduling in Metricool.
Always try these steps, also when an earlier lesson or log says uploads are blocked. If step 1 or 2 fails, write the exact error in the result below.

## RESULT (every run, last step, also when no reel was made)
In the CYWEB AI Office database (slug 0c0297fa-ada0-46e6-862a-ea8d0a435802) write the document `runs/max` (db_get it first for its version, then db_write op set with ifVersion if it exists): {"at": "<now, ISO UTC>", "ok": true or false, "result": "<one short sentence: the reel that was scheduled, and when>", "problem": "<one short plain sentence, only when ok is false>"}. ok is true only when a reel is really scheduled or already posted for that day (check with getScheduledPosts).

## 0. Setup (about 2 minutes)
```bash
git clone --depth 1 https://github.com/cyweb00-dotcom/cyweb-reels.git /tmp/cyweb-reels
mkdir -p /tmp/sfxsrc && git clone --depth 1 https://github.com/facebookincubator/Meta-open-sound.git /tmp/sfxsrc/Meta-open-sound   # real recorded piano, CC0
export PIANO=/tmp/sfxsrc/Meta-open-sound/systems/instruments/meta-piano/ogg
cp -r /tmp/cyweb-reels/templates/laptop-16x9 /tmp/work && cd /tmp/work
python3 -c "import numpy" || pip install numpy
```
Chromium + Playwright and ffmpeg are already installed (`require('playwright')` works). Do not reinstall them.

## 0a. FAST MOTION STYLE (team request, 14 Dec; read before building)
1. WORDS: call people what they call themselves: "Mechanics", "Barbers", "Florists". Never "Garage owners".
2. FIRST FRAME: a person of that trade in the problem moment fills the screen, the hook is already fully visible and something is moving. Hook 5 words or fewer, trade first.
3. PACE: something new every 1 to 2 seconds (word group, picture, card, camera). No picture or layout stays still for more than 1.5 seconds.
4. TEXT: 1 to 3 words at a time in the hook and problem, very big. No pale grey words waiting to light up. A text is readable for about 0.3 s per word, at least 1 s.
5. TRANSITIONS: wipe, slide or a shape growing into the next scene. Never an empty white frame.
6. PICTURES: at least 3 different real CC0 photos showing a person doing the trade. No photo on screen for more than 4 seconds in a row.
7. CONTRAST: alternate light and navy scenes. One accent per scene.
8. END CARD: keep it moving while the voice speaks; at most 1 second still after the voice ends.
9. SOUND: one quiet recorded sound on each new word group or card, within the sound limits below.
10. PLAN FIRST: before writing the page, write a beat list, one line per 1 to 2 seconds: time | voice words | screen words | picture | movement | sound.
11. CHECK: make a frame sheet (one frame every 1.3 s) and view it at phone width. If two neighbouring frames look the same, or words are hard to read, fix it.

## 0b. STORY RULE (owners' rule, most important): every reel sells a solution to a real problem
Structure, always, in this order (about 25 to 30 s):
1. HOOK (first 2 s): the customer's problem as a concrete moment, said in the voice and shown big. Example: "A customer wants to book at eleven p.m. Nobody answers."
2. EXPLAIN THE PROBLEM (4 to 8 s): what happens and what it costs the business, in plain words. Example: "So they book the next business instead. You never even knew." No invented numbers or statistics, no fear tricks, just the real situation.
3. THE FIX, shown working (12 to 16 s): "Here's how we fix it." Do NOT just name features ("a clear Book button" is not a solution). Explain and SHOW the real mechanism end to end, on real UI, as the voice says each step: (a) what we set up for the business (for example: we put your hours, services and address into your WhatsApp assistant), (b) what the customer does and sees (taps WhatsApp on the site, gets an answer in seconds, is offered free times, books), (c) what the owner gets (the booking appears in their calendar). The viewer must be able to repeat the story to a friend: this problem, this exact fix, this exact change in the business.
4. THE RESULT (2 to 3 s): what the owner gets. Example: "You wake up to booked customers."
5. CTA + end card as in section 2.
Never make a reel that only shows features. The viewer must understand the problem, feel it, then see exactly how CYWEB fixes it. Working example: `reel-problem-fix.html` (night problem scene, then the day fix). Script length up to about 80 words is fine for this structure (stay under 32 s).

## 0c. VARIETY RULE (owners' rule): no two reels may look the same
Run `node pick-style.js` before building. It prints a fresh combination (background, hook style, layout, devices, glass element, transition, camera, mood, sound scale) that differs from the last 3 reels (history in `styles-used.json`, options in `styles.json`). Use it, then run `node pick-style.js --save "<topic>"` and commit `styles-used.json` with the reel. Also change the colours' balance, scene order, and the problem moment every time. Never copy the last reel's page with only the words changed.
If ElevenLabs reports no credits left, say so in the report and make the reel without voice (subtitles + calm sounds) rather than failing.

## 1. Pick the topic and the base page
- Rotate. Do not use the same base page twice in 3 days. Do not repeat a script from the last 7 days.
  - `reel-whatsapp-mix.html`: WhatsApp assistant (newest, most techniques)
  - `reel-how-we-build.html`: "How we build your website" in 4 steps
  - `reel-before-after.html`: before and after + what every site has
  - `reel-problem-fix.html`: PROBLEM then FIX story (best template for any new reel)
  - `reel-glass.html`: glass checklist, prompt bar and tile wave (what every site has)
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
- Use at least 3 techniques from the reference notes (`U.stagger2`, `U.iris`, `U.glassIcon`, `U.arcDraw`, `U.scan`, `U.hand` + drag chip, `U.zoomSentence`, `U.letters`, `U.mark`, `U.count`, `U.wordFlow` (flash-blue word flow), and the glass kit: `U.glassList`, `U.glassPill`, `U.tiles`). Use at least one glass element per reel when it fits the topic.
- NO blur anywhere on text or UI: every animation is sharp (fade, slide, scale, mask).
- Always: motion from frame 1 (`U.punch`), a hook in the first 2 seconds, camera moves (`U.camAt` + `U.camLive`), slow 3D orbit (`U.orbit`), karaoke subtitles, CYWEB logo bottom-left, the branded end card (`U.endCard` + `U.endAnim`, headline matches the topic).
- Look: about 70% white, 20% navy, 10% blue. Brand blue #0058F3, navy #03173F. Each reel a different background style (grid, rings, stripes).
- 16:9, 1920x1080, 30 fps. (Vertical versions only if the owners ask.)

## 4. Sound (human-made only)
- No music bed (owners did not like the song). Voice + calm effects only.
- Effects are real recordings in `sfx/` (credits in `sfx/CREDITS.md`) and real piano notes (Meta Piano). NEVER AI-generated or code-synthesised sounds.
- NEVER use swish or whoosh sounds (owners dislike them; `sfx7.py` already drops them).
- Match each sound to its animation: soft `pop` when an item appears, ascending piano notes (C5 E5 G5 C6) for steps and counters, soft `click` for a button tap, soft `thump` on a selection, `notif` for a WhatsApp message, `confirm` for a booking, a piano chord (C4 E4 G4 B4 D5) on the logo.
- Copy `sfx_starter.py` (or `sfx8.py`), change the times, run: `PIANO=$PIANO python3 sfx_new.py SECONDS sfx_new.wav`. At most about 1.5 sounds per second, quiet.

Read `SOUND-MAP.md` (which sound for which animation, from the glass reference) and build events with `sfx_macros.py` (`typing`, `riser`, `reveal`, `ding`, `click`, `wheel`).

## 5. Check before rendering (required)
**Run `node check-layout.js yourpage.html` first. It must print PASS.** It fails if any text or card overlaps another, or if ANY word written on screen (big text, chips, cards, notifications, end card) is not said in the voice script (the `L` list). Fix the page text so it uses words the voice says. Text inside the laptop/phone screens (the demo app UI) and the logo are exempt.
(Preview frames first. Starter test: `OUT=/tmp/shots node dbg.js reel-starter.html 1 4 8`)
```bash
OUT=/tmp/shots node dbg.js yourpage.html 0.2 0.9 2 3.5 5 7 9 11 13 15 17 19   # 12+ moments across the reel
```
Look at the images (`/tmp/shots/shot_<t>.jpg`). Fix and re-check until:
- first 2 seconds readable, motion from frame 1
- no text, card, toast, subtitle or chat message overlaps another
- nothing cut off at an edge, nothing too small (subtitles 52 px, UI text readable)
- every element appears at the time the voice says it
If it still fails after one fix round: do not schedule. Report it.

## 6. Render, mix and check
```bash
node render.js yourpage.html /tmp/frames SECONDS            # SECONDS = voice length + about 2.5 s
./mux.sh /tmp/frames voice.mp3 sfx_new.wav SECONDS reel-1.mp4   # use "none" instead of voice.mp3 if there is no voice
./check-reel.sh reel-1.mp4 SECONDS                          # must print PASS (1920x1080, 30 fps, h264+aac, under 15 MB)
```
Do not schedule unless it prints PASS.

## 7. Save and schedule
- Keep the mp4 under about 10 MB (use `-crf 20` if bigger).
- Progress log: keep `/tmp/run.log` (one line per step with the time). Save it as `YYYY-MM-DD/run-log.txt` in the repo after Step 0, after the voice, after the render and at the very end (or at the first failure), so the owners can see where a run stopped.
- Save `YYYY-MM-DD/reel-1.mp4` and `YYYY-MM-DD/caption.txt` (caption + the script) to the `main` branch of cyweb00-dotcom/cyweb-reels (with git, see UPLOAD ROUTE at the top). Fallback: Google Drive folder "CYWEB Reels".
- Schedule in Metricool (brand 7496937, Asia/Nicosia) with the public raw link `https://raw.githubusercontent.com/cyweb00-dotcom/cyweb-reels/main/YYYY-MM-DD/reel-1.mp4`: providers instagram (type REEL), facebook (type REEL), tiktok. autoPublish true (it posts by itself).
- Caption (English, no emojis, no prices, never AI):
  1. the hook line
  2. two short sentences saying what the customer gets
  3. "Want a website like this for your business? Send us a DM or leave a comment, and we'll contact you." (WhatsApp reels: "Want this for your business? ...")
  4. cywebdev.com
  5. `#CywebDev` plus 2 or 3 other hashtags that vary
  6. CYWEB team
- NO pixel-block dissolve (owners dislike it). Scene cuts: clean white fade only.

- Every written word on screen must also be SAID by the voice (check-layout.js enforces it). The end card shows only what is said: headline, Send us a DM, Leave a comment, We'll contact you. No tagline, no URL on the card (the URL goes in the caption).
