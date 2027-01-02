---
name: cyweb-editing-style
description: CYWEB's own saved editing style for reels, learned from our best performing reels, plus the tools to use it (HyperFrames for animation, FFmpeg for editing, Whisper for words). Use when P or E say "create a 20 second video about ... in my style", "use our editing style", "study these reels", or send a reel whose style should be learned.
---

# CYWEB editing style

One sentence from P or E is enough: "Create a 20-second video about [topic] in our style". Then do script, voice, animation, sound and editing without asking back. Show them the finished video. Post it only when they ask.

The newest "What our numbers taught us" in the cyweb-motion-reels skill and the sound rules in `templates/motion-3d/GUIDE.md` also apply. If they disagree with this page, the newer date wins.

## The style (from our reels, Instagram numbers of 2 Jan 2027)

| Reel we learned from | Views | Left in first 3 s | Watched on average |
|---|---|---|---|
| Your hands are busy (salon) | 292 | 42.5% | 7.6 s |
| The night florist (cartoon) | 172 | 46% | 11.1 s |
| The worst job interview (cartoon) | 155 | 62.3% | 10.9 s |
| This order never arrived (bakery) | 135 | 54.3% | 5.3 s |
| Most other reels | 19 to 168 | 65 to 94% | 2 to 6 s |

These are small numbers, so they are good guesses and not proof. Update the table when new reels do better.

**Hook.** Sentence one is the owner's own situation in 2 to 5 words ("Your hands are busy."). It can be read on frame 0, something already moves, and the voice starts at once. No logo, greeting or title. Never begin with "Cyprus owners," or a question about websites: those lost 73 to 93%.

**Story.** One small scene, one person, one thing that gets worse. Around 40% problem, then the turn, then our service does one real thing on a real screen, then the result.
Hands reel: busy, she wants to book, nobody answers, she gives up | same message, we answer, we book | full Saturday, free evening.

**Pacing.** Voice lines of 2 to 5 words, a new line every 1.5 to 2 seconds, about 2 words per second. Something new on screen every 1 to 2 seconds. Cartoon stories cut every 2 to 4 seconds; graphic reels have almost no cuts, things change into other things.

**Words on screen.** Exactly the words of the voice. Two lines at the top: first line heavy sans (GSF 760, 124 px), second line italic serif in a second colour (Instrument Serif, 138 px). Cartoons: small white subtitle low in the picture.

**Look.** One strong colour world for each reel, chosen from the trade (orange salon, night blue plumber), plus one bright second colour. One object people remember (the clock, the cactus, the goat, the duck). Real looking chat with names and times.

**Transitions.** The problem picture is pushed away by the turn on the music drop. Springs for things that land, soft starts and ends for things that move. No fades to empty screens.

**Ending.** The last line mirrors the first idea: "You cut. We answer." / "You sleep. We answer." / "You fix leaks. We catch them." Then the logo, one button "Send us a message" and WhatsApp 99 925492, at least 2 seconds.

**Sound.** Voice bm_george, real music with the drop on the turn, one soft sound for each thing that lands. Voice 70%, the rest 30%. Never a swish or anything airy.

**Never.** Emojis, prices, invented numbers or results, the word AI, Google review cards, another creator's pictures, words or characters.

## Make a reel (about 20 seconds)

1. `bash setup.sh` ends with STYLE READY.
2. Finish this sentence first: "People will send this to ___ because ___." No good answer means another idea.
3. Write the voice lines with their seconds, then the one thing that gets worse and the object people remember.
4. `cp -r starter /tmp/film` and rebuild `index.html` (picture) and `sound.py` (voice, music, sounds) with the SAME times. The starter is the plumber film "The leak". The leak with other words is not acceptable: new trade, objects, colours, opening and ending line.
   HyperFrames rules: one paused GSAP timeline in `window.__timelines["main"]`, no random or clock functions, no files from the internet, the length is in `data-duration`.
5. Look before rendering: `cd /tmp/film && hyperframes snapshot --at 0,0.5,1,2,...` Check: frame 0 is clear when small, nothing covers a message people must read, words stay between 220 px from the top and 420 px from the bottom.
6. `bash make.sh /tmp/film /tmp/film/reel.mp4`. It must print DROP OK, VOICE 70 / SOUNDS 30, no TOO LONG, Check passed.
7. Proof: `/tmp/cyweb-venv/bin/python scripts/study.py /tmp/proof /tmp/film/reel.mp4`. Whisper must hear the same words that are written; look at both picture sheets.

Russian reels: fonts and voice as in `templates/motion-3d/GUIDE.md`, part Languages.

## Funny 3D cartoon (20 to 30 seconds)

Ready film to copy: `starter-cartoon/` ("My nephew does it!", finished film in `reels/my-nephew-does-it.mp4`). Same free tools, the people are built and moved in code.

**Story recipe** (timing learned from two agency cartoons and viral 3D comedy, 2 Jan 2027): the owner says the excuse we always hear > does it the wrong way > it gets absurd (2 years, a beard, 40 tourists at Grandma's house) > our short fix on a real screen > the last line repeats the excuse. One annoyance every owner knows, pushed much too far. The title is a sentence people say to each other, so they know whom to send it to. About 2 words per second, a new shot every 1.2 to 2.5 seconds, silence right at the joke.

**Human look.** Every person is ONE smooth human body with bones, real hands, face muscles, teeth and thousands of hair strands (the owners asked for this: never people joined from balls and tubes). Head a little big, skin with red cheeks, knitted clothes, warm evening light, blurred background. Not: ball eyes, tube arms, flat light, blue light on faces (looks grey).

**The people.** Unpack first: `tar xJf assets/people.tar.xz -C assets`. That gives owner, neph, yia, cy (main people) and m1, f1, m2 (light people for crowds and tables). To change one or add a new one: edit `human/people.py` (age, weight, height, nose, hair, apron, scarf...), then `bash human/all.sh NAME` (about 20 seconds; needs numpy, scipy and fast-simplification in `/tmp/cyweb-venv`). It needs the free body data: `git clone --depth 1 https://github.com/makehumancommunity/makehuman` outside this repository and `MH=.../makehuman/makehuman/data` (the data is CC0, free for ads; do not copy its program code). Look at people alone with `node human/look.js out.jpg 'cy|face|{open:.8}' 'cy|body|{ry:1}'`.

**Faces and joints.** 17 blend shapes move the face; mouths follow the real words: after new voices run `human/words.py` (writes `assets/words.js`). Extra looks in `.pose`: `smirk`, `browL` (one eyebrow up). Joints have human limits; `python3 human/stat.py && node human/joints.js` measures every frame: no elbow, twist, yaw, nod or roll lines means all good (jumps exactly at a cut are normal).

**Clothes, legs, village.** Shirts, trousers and aprons are dropped on the body by Blender's cloth (`human/drape.py`; `uv venv -p 3.13 /tmp/bpyenv`, then `uv pip install -p /tmp/bpyenv/bin/python bpy numpy`; about 45 seconds a person, kept for next time). Legs have bones and feet stay on the floor; `.pose` takes `cr` (bend the knees), `sway`, `step`. `village.js` builds different houses from a few rules: `village(group,[[x,z,turn,width,depth],...])`.

**Skin folds.** `human/skin.py` paints two pictures per person (relief and colour): knuckles, palm lines, nails, wrists, elbows, neck rings, face lines, freckles, stubble. Set `old` (0 to 1), `freckles`, `stubble`, `spots` in `people.py`. Needs pillow. Keep smile lines soft: under a lamp a full smile already makes its own shadow.

**Normal people, normal faces (owners' choice, wins over older lines).** Real proportions: `head` about .95, eye scale .25 to .45, natural skin, hair and eye colours, a normal moustache. Every person gets their own face: a different `race` mix (MakeHuman face shapes) plus 6 to 10 small `detail` changes. No big noses, big eyes or wild eyebrows. Faces are smaller on screen, so move the camera closer (last number in `shot`).

**Drawn in Blender (the best look, use it for the final film).** `blend/dump.js` writes every frame of the 3D picture as data (one run for all frames, never mix two runs), `blend/film.py` draws them with Blender Cycles: real skin, hair strands, soft light. `blend/run.sh` draws the whole film and can be started again if it stops. About 10 to 12 seconds a frame at 720x1280, so about 2 to 3 hours for 29 seconds; start it in the background. Then the frames replace the `#gl` canvas as a video under the words.

**Files.** `lines.py` who says what and when (one source for voice, mouths and words on screen). `human.js` the people: `person(scene,{who,skin,hair,shirt,...})`, `.pose({...},t)` (L and R are hand places, Lc and Rc close the fingers) and `tourist(group,i,sit)`. `cast.js` shapes and cloth. `film.js` sets and shots. `index.html` words, screens, end card. `sound.py` voices, music, sounds.

1. `cp -r starter-cartoon /tmp/film`, change lines, people, places and jokes. Never the nephew story again with other words.
2. `node peek.js out.jpg 0 1.2 2.4 ...` gives pictures in seconds: look often, also at frame 0.
3. `make.sh` and `study.py` as above. The render takes 30 to 60 minutes: run it in the background with a 2 hour limit, and look at `hyperframes snapshot` sheets first so it is needed only once.

## Learn from new reels

`/tmp/cyweb-venv/bin/python scripts/study.py OUTDIR a.mp4 b.mp4` gives words with times, speed, cuts and picture sheets. Read hook, pacing, transitions and look, then change the style above. From other people's reels take only structure and timing. From our own reels compare with the Metricool numbers (brand 7496937: views, skip rate, watch time, shares) and keep what the best ones share.

## Where this runs

Needs huggingface.co, github.com downloads and assets.mixkit.co. If one is blocked, ask for it with the environment tool. Keep HyperFrames telemetry off (`HYPERFRAMES_NO_TELEMETRY=1`, already in the scripts). Nothing here costs credits.
