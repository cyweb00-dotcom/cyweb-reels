# CYWEB reels: the approved style (owners said yes on 25 Dec 2026)
Two approved reels. `studio/example-honey.mp4` (25 Dec, the newest and best) is the minimum quality now; `example-burger.mp4` is the first one. Watch both (`./sheet.sh <file>`). The owners want every reel to look better than the one before, so read weekly/videostyle and the plan's `better` line each time and really use them.
Older kits (tall-9x16, laptop-16x9) were rejected or replaced: do not use their look.

## What makes this style good
1. ONE PICTURE CARRIES THE WHOLE STORY. In the example it is one burger: it sits in a chat, lifts out, gets new backgrounds, becomes the posts, the menu and the website. The viewer always follows one thing. Choose that one thing first.
2. THE PROBLEM IS SHOWN IN THE FIRST SECOND, on something everybody knows (a WhatsApp message with a photo). No explaining.
3. A REAL TABLE, SEEN FROM ABOVE. Everything lies on coloured paper in 3D with one lamp and real shadows: phone, prints, cards. New scene = a new sheet of paper slides in. No fades, no cuts to empty screens.
4. BOLD COLOURS AND POSTER DESIGN: warm cream, tomato red, butter yellow, deep green (choose another set of 4 to 5 colours for another trade). Heavy sans (GSF 760 to 900, tight) with one word in Instrument Serif italic in a second colour.
5. REAL THINGS: real photo, real fonts of Android, WhatsApp, Instagram and Chrome screens as they look now. All designs shown are really made from that one photo: honest and convincing.
6. MOVEMENT HAS WEIGHT: fast start, soft landing, a small wobble, shadow grows with height. Something new every 0.5 to 1 s. The camera only sways a little. Never zoom while people read.
7. A SOUND ON EVERY MOVEMENT (paper, thump, tap, pop), soft guitar and bass, no whoosh. 1 to 4 words at a time on screen, all said by the voice.
8. ONE CLEAR ENDING linked to the first line ("We only have one photo" -> "Send us your photo"), CYWEB logo.
Never: a customer going to another shop, lists of missing hours or phone numbers, "Want a website like this?", prices, emojis, the word AI, statistics, real client names, Google review cards.

## Files
| File | What it is |
|---|---|
| `screens.html` + `shots.js` | all flat designs (WhatsApp, Instagram, Chrome bar, website, 9 posts, menu, poster, print). `node shots.js` saves each `.x` block as sc/<id>.png |
| `scene.html` | the 3D film. `window.frame(t)` draws second t. Parts: `sheet()` paper, `mkPhone()` phone with a canvas screen, `mkB()` the cut-out with real depth, `card()` prints, `land()` / `S()` / `io()` movement, `LK` the lamp per scene, `word(id,t,in,out)` headlines, `put()` final table, end card |
| `cut.py` | cuts the main thing out of a photo and gives its position |
| `snd.py` | voice (`T=[(words, second, max length)]`), chords (`B=`), one `s(name,second,volume)` per movement -> mix.wav |
| `sheet.sh`, `make.sh` | look at stills; render and join |

## Make a reel
1. `bash setup.sh`, then work in /tmp/work. `export NODE_PATH=$(npm root -g)`.
2. Photo: `firecrawl_scrape` of https://unsplash.com/s/photos/<words> with formats ["images"], ids from images.unsplash.com only (free ones). Look at small previews (`?w=300`). Pick one where the main thing is complete, sharp and not cut off. `python3 cut.py photo.jpg`. Film clips: Mixkit, assets.mixkit.co/videos/<id>/<id>-720.mp4.
3. Copy scene.html and screens.html and rebuild them for this idea: another brand name (invented), other colours, other layouts, other order. A reel that is the burger film with another photo is NOT acceptable: at least the opening, two transformations and the final picture must be new. If the idea needs other objects (cup, bag, door sign, car, mirror), build them from simple 3D shapes with real textures.
4. Check stills: `./sheet.sh 0 .4 .9 ...` at least 24 moments, and in the middle of every movement. Fix: anything cut off, text touching objects, objects going through each other, empty moments, frame 0 not readable. Keep important things between y 160 and 1560.
5. Sound: `python3 snd.py` must show no TOO LONG. Every time in snd.py must match scene.html.
6. `./make.sh start 22.6`, `./make.sh wait 22.6` (repeat), `./make.sh join 22.6 reel-1.mp4` -> PASS. Then `./sheet.sh reel-1.mp4` and look again.
7. BETTER THAN LAST TIME? Put the sheet of the new reel next to example-burger.mp4 and next to the competitor video of the plan. Answer honestly: is the first second stronger, is the design cleaner, does more happen, is it easier to understand? If one answer is no, fix that before posting.

## Method 2, the studio: real light (example-honey.mp4). Prefer this one when the thing can be modelled: jar, bottle, cup, candle, soap, box, bag, bowl, watch, scissors, razor
Why it is better than the burger: real glass, honey, lamps and shadows (Blender Cycles, runs here), and one strict idea: THE PRODUCT NEVER MOVES, not one pixel, for the whole film. Only the light, the set, the photos and the page change around it. The before / after line works because both pictures fit exactly.
Learned from: a viral video where the same juice gets a better glass each time (idea), and motion designers whose films loop (the last flash leads back into the first picture).
1. `bash studio/setup.sh` after the normal setup -> work in /tmp/hon.
2. `jar.py`: the product, its label (lab.html -> t/label.png), camera (never change it between sets) and helpers `mat, box, area, shot(file, samples, percent)`. `setA.py`: the bad snapshot (kitchen, phone flash, things lying around). `setB.py`: the designed set, `pose(t)` moves its blocks. `runL.py`: one lamp in the dark. `runM.py`: three close-up photos. `runK.py mask` and `anim`: product mask and moving set.
3. TEST SMALL FIRST: `python3 runB.py 24 40` takes about 25 s. Look, fix colours and light, only then the big ones. Colours: view transform Khronos PBR Neutral; strong orange or red turns pink when a lamp is too strong, so lower the lamp. Sets in 3 colours plus one dark one.
4. Big renders: `nohup bash all.sh > all.log 2>&1 &` (about 35 minutes, do the sound and stills meanwhile; `scene.html?low=1` shows the film with test pictures in low/). Wait for PICTURES READY.
5. `scene.html` puts the pictures together with words, camera app, prints, phone and before / after line. Its times are in `T`. `snd.py` the same as before. Then make.sh (this film renders in 3 minutes). Keep the file under 30 MB: add `-maxrate 14M -bufsize 20M` in make.sh if needed.
For the next reel choose another product, another set (not honeycomb blocks), other words and another order. Ideas for change: water drops, steam, a turning table, coloured glass, a shadow of leaves, fabric, sand, tiles.
