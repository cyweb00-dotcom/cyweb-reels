> REPLACED on 25 Dec 2026 by `templates/motion-3d/GUIDE.md`. Do not use this look.

# CYWEB tall reels: the style the owners chose (25 Dec 2026)
The owners sent three motion-graphics videos and said: learn every frame and every animation, and make our reels like that. This folder is that style. `example-cafe.mp4` and `example-barber.mp4` are the approved quality: watch frame sheets of both (`./sheet.sh example-barber.mp4`) before you build. It replaces templates/laptop-16x9 (old wide reels: do not use).

## The method (what makes those videos good)
1. ONE THING CHANGES INTO THE NEXT. No cuts to an empty screen. A photo card shrinks into a search bar, a card collapses to a dot and the dot becomes a phone, a pill becomes a circle that opens to a full photo. The viewer's eye never has to search.
2. EVERY MOVE IS A SPRING. Fast arrival, about 5% overshoot, settled within half a second (`S(t,start,speed)`), then still. Nothing slides at constant speed.
3. BEAT GRID. 120 BPM: scenes, words and pop-ups start on 0.5 s steps. Something new every 0.5 to 1 s; never more than 1.5 s without a change.
4. LETTERS DROP IN one by one with a small turn, then stay still. 1 to 5 words at a time, very big (138 to 220 px). No zooming, ever.
5. LIGHT TELLS THE STORY. Near-white background with big soft moving glows: red = problem, then blue / green / amber = one colour per answer, dark blue only for the closing scene.
6. REAL THINGS. Real photos, real iPhone, Google, WhatsApp, Safari. The owners' rule: a booking, calendar, list or message must look exactly like the iPhone's own. Use the ready parts below, never an invented design.
7. DETAILS MOVE TOO: numbers count up, rings fill, badges tick, a tap presses the button, a route draws itself, the glow drifts, cards sway a little.
8. SOUND ON EACH MOVEMENT, exactly when it starts, over a soft piano and bass beat; a short piano climb into the solution; the beat stops in the closing scene.

## Story (every reel, 20 to 24 s)
0 to 1.4 s: the owner's world, already full and readable on frame 1 (photo of the trade, or a phone with a message). 1.4 to about 9 s: the problem, shown happening, red. About 9.5 s: the turn, one big transformation. 9.5 to 16 s: the website answers each part of the problem, one per second, each with its own colour. Then the relief, linked to the opening. Closing scene: "Want a website like this?" / Comment WEBSITE / or send us a DM / logo and "We'll contact you."
Every big word on screen is said by the voice. Text inside phones and cards may be extra. Never: prices, emojis, AI, invented statistics, real client names, Google review cards, blur on resting text, swish sounds, pixel or dot dissolves.

## Parts (all in tall.js; both example pages show them in use)
| Part | What it does |
|---|---|
| `letters(el,t,in,out)` | letters drop in, line leaves upward. `.h` = headline, add `.big`-style size for 2-word lines |
| `words(el,t,[times],out)` | words arrive in blue and turn to ink (or white) one by one |
| `typed`, `count` | typing, number counting |
| `paint(bg,[...glow(t,RED,span(t,a,b)*.75),...cloud(t,BLUE,..)])` | moving glows / cloud at the bottom |
| `morph(el,t,[[time,x,y,w,h,radius],...])` | the one card that keeps changing shape |
| `phone(host,id,780,1690)` | iPhone body; fill `.scr` |
| `bars('#fff')`, `safari('your-shop.com.cy')`, `lock('Friday 8 January','21:47')` | iPhone status bar, Safari bar, lock screen |
| `iosList`, `iosCal`, `iosWheel` + `wheelAt` | iPhone list, calendar, spinning time wheel (booking: see reel-barber.html, with tap, Book button and green-tick sheet) |
| `note(host,text,{from})`, `.badge` | WhatsApp notification lifting out of the phone, red counter |
| `ring(els,t,cx,cy,rx,ry,speed,k)` | cards circling around the words; k to 0 = collapse |
| `iris(el,t,a,d,x,y)` | circle opens from a button to full screen |
| `tapAt`, `press` | finger tap, button press |
| `.chip`, `.obj` | coloured label above the phone; tilted icon tile beside big words |
| `endScene(host)` -> `end(t,question,comment,dm,contact)` | the closing scene, always the same |
In reel-cafe.html: photo card with counter, Google search with results, "no hours / no menu / no photos" rows, next-door card, dots bursting, menu card, map with route.

## Make a reel
1. `bash setup.sh` then work in /tmp/work. `export NODE_PATH=$(npm root -g)`.
2. Pick the trade and the problem. Write 12 to 18 short spoken lines with a time on the 0.5 s grid (see `T=[...]` in sound-barber.py). 45 to 60 words.
3. Copy the closest example page and its sound file to new names. Change photos, words, scene order and at least two transformations, so no two reels look the same. Do not only swap the text.
4. Photos (at least 2, a person of that trade): `firecrawl_scrape` of `https://unsplash.com/s/photos/<words>` with formats ["images"], take ids like `photo-...` from images.unsplash.com only (not plus.unsplash.com), look at small previews (`?w=300`), then `curl -o b1.jpg "https://images.unsplash.com/<id>?w=1300&fm=jpg&q=84"`. No visible brand names, no children.
5. Voice: free, no ElevenLabs. `speak()` in voice.py, voice `bm_george` (the owners' choice). It says "TOO LONG" when a line does not fit: shorten it. Write "dee em" for DM.
6. `python3 sound-new.py` must print no WARNING. Sounds: see the header of soundkit.py. Typing sounds with typing, `notif` with a message, `thump` with a hit, `click` with a tap, `confirm` with success.
7. LOOK: `./sheet.sh reel-new.html 0 .3 .8 ...` (at least 24 moments, all transformations). Open sheet.jpg. Fix: frame 0 not readable, words covered, anything cut off, empty moments, text over text. Keep big words between y 200 and 1500.
8. `./make.sh reel-new.html mix-new.wav SECONDS reel-1.mp4` must print PASS (1080x1920, 60 fps; about 4 minutes, run it with a 10-minute limit). Then `./sheet.sh reel-1.mp4` and look once more.
