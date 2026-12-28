# CYWEB reels: the two approved styles (owners, 25 Dec 2026)
The owners want a MIX: about half the week's reels in style A, half in style B, never the same style three days in a row. The plan says which (field `style`).
| Style | Example (minimum quality) | Use it for |
|---|---|---|
| **A. launch** | `beat/example-websites.mp4` (newest, 26 Dec, this is the quality now), then `launch/example-callcentre.mp4` | things that happen on screens: messages, bookings, orders, calendars, websites |
| **B. studio 3D** | `studio/example-hands.mp4`, then `studio/example-honey.mp4` | things you can touch: a shop, a product, tools, an owner at work |
Watch the example of today's style first (`./sheet.sh <file>`). Every reel must look better than the one before: read weekly/videostyle and the plan's `better` line. `example-burger.mp4` is the older paper-table look; its rules below still help. Older kits (tall-9x16, laptop-16x9) were rejected.

## For every reel, both styles: it must bring customers
1. In the first 5 seconds the viewer sees what a business LOSES: money, customers or work hours, in a real situation. Not a pretty picture without a problem.
2. Then our service works on a real screen, step by step, and does something useful (checks the calendar, offers another time, books). Then the result: full calendar, full tables, free evening.
3. Only show what our services really do. Never a made-up amount, percentage or result.
4. THE ENDING SHOWS THE NEXT STEP, bright, inside the same world: a short line that answers the first line ("You cut. We answer.", "Get your evenings back."), then a DM being typed to CYWEB and our reply, or a "Send us a DM" button that is pressed. The owners rejected a dark empty screen with only a logo and "Send us a DM".
5. Real footage of hands at work (Mixkit) makes a story believable. No faces needed.

## Sound: speaking 70%, everything else 30%, no swish (owners, 28 Dec 2026)
This wins over every other line about sound, for every reel in both styles and both languages.
- The voice is 70% and all other sound together (the music and the effects) is 30%. Always finish snd.py with `x=mix7030(v,music_and_effects,D)` from soundkit.py; it must print VOICE 70 / SOUNDS 30. Do not set the levels by hand and do not change the share.
- NEVER a swish or whoosh, also not from another library. The swish files are deleted. Also nothing airy that sounds like a whisper or wind: the scroll, brush and rising-noise sounds are deleted too. A movement gets a pop, click, thump or typing sound, or no sound.

## Repeats: 1 of the 5 reels a week comes from our own best reel (owners, 25 Dec 2026)
A plan item with `kind` "repeat" is based on our own reel that got the most views that week (weekly/videowinners says why it worked).
- KEEP the idea: the kind of opening, the shape of the story, the turn, the rhythm, about the same length. That is what people watched.
- CHANGE the topic and everything you see: another trade, situation, object, pictures, colours, words. Somebody who saw the first one must feel this is a new video. So the rule "never an earlier reel with other words" stays true.
- Watch the original first and write in the log what exactly you keep.

## Languages: one day English, the next day Russian (owners, 25 Dec 2026)
Many business owners in Cyprus speak Russian. The plan says the language of the day (field `lang`: en or ru). They are always DIFFERENT reels, never the same reel twice in two languages.
A Russian reel is Russian in everything: headlines, voice, chat, calendar, buttons, names (Николай, Елена, Мария), time and seat words, the caption. Only WhatsApp, CYWEB and cywebdev.com stay as they are. Working example of code: `ru/scene-callcentre-ru.html`, `ru/snd-callcentre-ru.py`.
- Write it in Russian from the start, short and natural, the way an owner talks; do not translate the English line word for word. Polite "вы". No official or advertising language. "Напишите нам" = Send us a DM.
- Avoid words whose stress changes the meaning (вечера, стоит, места in a voice line): the voice may choose the wrong one.
- Voice: `from voice_ru import speak`, voice number 9 (deep man), speed 1.0: `speak('vo', T, 9, 1.0)`. It records each line again until a speech checker understands it. A line marked UNCLEAR must be written another way.
- Fonts: headlines Onest 740 (112 px, letter-spacing -5, word-spacing -4), italic word Playfair Display italic, screens Roboto; copy the @font-face lines with unicode-range from the example. The older fonts have no Russian letters. Russian words are longer: check the widest line.
- Caption in Russian, signed "Команда CYWEB". Hashtags mixed, for example #бизнесКипр #Лимассол #CywebDev.

## Instagram comes first (owners, 28 Dec 2026)
We post on Instagram, TikTok and Facebook, but Instagram matters most. When something helps one network and hurts another, Instagram decides. The reel we repeat each week is the one with the most Instagram views.
What our numbers show so far (one strong reel, so a good guess and not proof): "Your hands are busy" got about 280 Instagram views, the four before it 34 to 81. Only 41% left in the first 3 seconds, on the others 69 to 80%, and people watched 7.8 s instead of 3.3 to 6.6 s.
- THE FIRST 3 SECONDS decide. Goal: 40% or less leave. Frame 1 already shows a real moment from an owner's day, with the first words readable and something moving. It works without sound. No logo, no greeting, no empty background.
- The first frame is also the picture on our profile: before rendering look at frame 0 and at 0.5 s, small, like in the Instagram grid. If you cannot tell in one second what the problem is, change it.
- Keep all words and faces between 220 px from the top and 420 px from the bottom, and 120 px from the right side: Instagram puts its buttons and the caption there. Only pictures may go under them.
- Give a reason to save or send it: one line or picture an owner would forward to another owner with the same problem.
- Caption: the first line is the problem and makes sense alone, because Instagram hides the rest. 3 or 4 hashtags, one of them the trade in Cyprus.
- In STEP 1 and in the report, look at Instagram first: views, skip rate, watch time, saves, shares.

## Style A on the beat: how every launch reel is made from 28 Dec 2026 (owners approved it on 26 Dec)
The owners sent seven reference videos and asked for this movement. Work from `beat/`, not from the older `launch/` scene. Setup: `bash beat/setup.sh` after the normal setup -> work in /tmp/bt (BEAT READY).
What makes it good, keep all of it:
1. EVERYTHING ON THE BEAT. 130 bpm, one beat = 60/130 s, in the code `b(12)` = beat 12. Write the film as a list of beats first. Something lands on every beat or half beat; the background light pulses softly with the kick.
2. THE DROP IS THE TURN. Quiet music while the owner loses something (about 12 beats, 5.5 s), then the drop exactly when our service starts.
3. WORDS come letter by letter in a wave (up, a little turned, blurred, then sharp), and the line moves aside to make room for the next word. One key word per line in colour with light running through it. A small live picture may sit inside the sentence (a running clock, a photo, a card). Add lines to the list `H`; `*word` = key word, `@name` = picture from `OB`. No zooming words, big and still while people read, 2 to 4 words at a time, all said by the voice.
4. THINGS TURN INTO THINGS: receipt -> photo in the chat -> all messages pulled into one dot -> dot becomes the address bar and types -> bar docks into the phone -> blocks land and become the real page. Plan this chain first. No cuts, no fades to empty screens.
5. DEPTH: cards circle around the phone, in front and behind; a page flies out of a wall of pages and turns over. New pictures arrive in CYWEB blue and then get their real colours.
6. REAL CLICKS: a cursor presses a real button of a real page and the page really changes.
7. MUSIC is a real track, never notes made by code: `python3 music.py 893 12 23.1`. The owners chose the ELECTRONIC sound with deep bass (893, Walking Dead). Take 893, 1153, 1280 or 429 in turn, so two reels in a row do not sound the same. It must print DROP OK. Never a famous song: business accounts may not use them and the video can be muted. The voice stays (bm_george in English, voice 9 in Russian); the levels are set by mix7030 (voice 70%, the rest 30%).
How to make one: list of beats -> rebuild `scene.html` and `film.js` with another story, trade, objects, colours and chain -> `snd.py` with the same beats (`s(name,beat,volume)`) -> `./sheet.sh` with 40 or more moments -> `./film.sh start 23.1`, `wait`, `join 23.1 reel-1.mp4` -> PASS (about 15 minutes). Russian: headline font Onest and the voice lines from `ru/`; check that no letter falls back to another font.
The websites film with other words is NOT acceptable: opening, chain and final picture must be new.

## Showing the websites we built (owners, 26 Dec 2026)
The owners want people to see our real work. About one reel a week has real CYWEB websites as the star; a story about websites shows a real one when it fits.
- Only Arax Bakery (araxbakery.com) and MS Reinigung (reinigungms.com): both are public on cywebdev.com. No other client or preview site without the owners' yes. Never say something about the client or his results that is not on his own page.
- Real pages only, sharp and complete: ready pictures in `beat/p` (am, mm, me = phone pages; ad, md, mde = desktop pages; c- = dishes; s- = services). New ones: firecrawl_scrape with formats ["screenshot"]. Never redraw or change a page.
- It still starts with what the owner loses. True promise from our website that works: we build first, you see it before you pay.
- A plan item with the field `ready` (a link) is a finished reel the owners have already seen: do not make it again, use that file.

## Style A, the older launch film. How it works
Learned from the owners' reference videos (app launch films). Setup: `bash launch/setup.sh` after the normal setup -> work in /tmp/mo.
- NOTHING CUTS. Every picture turns into the next: photo -> message card -> sucked into the app icon -> the icon opens into a phone -> the last message lifts off and becomes a table plan -> it shrinks -> a ring of people -> the logo -> the logo's blue fills the screen. Plan this chain first; it is the idea of the film.
- Bright background, almost white, with soft moving light in CYWEB blue and a little peach. Calm and pale in the problem, more blue in the solution, full blue at the end.
- Headline 128 px, navy, two lines, words arrive one by one: blurred and light blue, then sharp and dark. 2 to 4 words at a time, said by the voice. It never touches a card.
- Movement is springs (`S`), eased moves (`io`), small floating (sin). A group never moves together: 0.05 to 0.1 s between items. Real motion blur (`film.sh`).
- Real app icon, real chat, real phone frame. Cards white, round, soft blue shadow.
- No zooming while people read. Music: a real track, see above; a soft sound on every pop.
How to make one: write the chain and the seconds; rebuild `scene.html` (functions `box`, `at`, `say`, `S`, `io`) with OTHER objects, another trade, another chain; `snd.py` with the same times; stills with `./sheet.sh`; `./film.sh start 23.6`, `wait`, `join 23.6 reel-1.mp4` -> PASS. The call-centre film with other words is not acceptable. Ideas for other chains: a phone order that becomes a kitchen ticket; an appointment card that becomes a full week; a photo that becomes a menu, then an order; a pile of notes that becomes one clean list.

## What makes this style good
1. ONE PICTURE CARRIES THE WHOLE STORY. In the example it is one burger: it sits in a chat, lifts out, gets new backgrounds, becomes the posts, the menu and the website. The viewer always follows one thing. Choose that one thing first.
2. THE PROBLEM IS SHOWN IN THE FIRST SECOND, on something everybody knows (a WhatsApp message with a photo). No explaining.
3. A REAL TABLE, SEEN FROM ABOVE. Everything lies on coloured paper in 3D with one lamp and real shadows: phone, prints, cards. New scene = a new sheet of paper slides in. No fades, no cuts to empty screens.
4. BOLD COLOURS AND POSTER DESIGN: warm cream, tomato red, butter yellow, deep green (choose another set of 4 to 5 colours for another trade). Heavy sans (GSF 760 to 900, tight) with one word in Instrument Serif italic in a second colour.
5. REAL THINGS: real photo, real fonts of Android, WhatsApp, Instagram and Chrome screens as they look now. All designs shown are really made from that one photo: honest and convincing.
6. MOVEMENT HAS WEIGHT: fast start, soft landing, a small wobble, shadow grows with height. Something new every 0.5 to 1 s. The camera only sways a little. Never zoom while people read.
7. A SOUND ON EVERY MOVEMENT (paper, thump, tap, pop), soft guitar and bass, no whoosh. 1 to 4 words at a time on screen, all said by the voice.
8. ONE CLEAR ENDING linked to the first line ("We only have one photo" -> "Send us your photo"), CYWEB logo.
Never: a customer going to another shop, lists of missing hours or phone numbers, "Want a website like this?", prices, emojis, the word AI, statistics, client names other than Arax Bakery and MS Reinigung, Google review cards.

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

## Method 2, the studio: real light (example-honey.mp4). Use it for style B when the thing can be modelled: jar, bottle, cup, candle, soap, box, bag, bowl, watch, scissors, razor
Why it is better than the burger: real glass, honey, lamps and shadows (Blender Cycles, runs here), and one strict idea: THE PRODUCT NEVER MOVES, not one pixel, for the whole film. Only the light, the set, the photos and the page change around it. The before / after line works because both pictures fit exactly.
Learned from: a viral video where the same juice gets a better glass each time (idea), and motion designers whose films loop (the last flash leads back into the first picture).
1. `bash studio/setup.sh` after the normal setup -> work in /tmp/hon.
2. `jar.py`: the product, its label (lab.html -> t/label.png), camera (never change it between sets) and helpers `mat, box, area, shot(file, samples, percent)`. `setA.py`: the bad snapshot (kitchen, phone flash, things lying around). `setB.py`: the designed set, `pose(t)` moves its blocks. `runL.py`: one lamp in the dark. `runM.py`: three close-up photos. `runK.py mask` and `anim`: product mask and moving set.
3. TEST SMALL FIRST: `python3 runB.py 24 40` takes about 25 s. Look, fix colours and light, only then the big ones. Colours: view transform Khronos PBR Neutral; strong orange or red turns pink when a lamp is too strong, so lower the lamp. Sets in 3 colours plus one dark one.
4. Big renders: `nohup bash all.sh > all.log 2>&1 &` (about 35 minutes, do the sound and stills meanwhile; `scene.html?low=1` shows the film with test pictures in low/). Wait for PICTURES READY.
5. `scene.html` puts the pictures together with words, camera app, prints, phone and before / after line. Its times are in `T`. `snd.py` the same as before. Then make.sh (this film renders in 3 minutes). Keep the file under 30 MB: add `-maxrate 14M -bufsize 20M` in make.sh if needed.
For the next reel choose another product, another set (not honeycomb blocks), other words and another order. Ideas for change: water drops, steam, a turning table, coloured glass, a shadow of leaves, fabric, sand, tiles.

Second studio film (example-hands.mp4): a salon wall and counter from Blender, real haircut footage that slides in front of it, a sign that turns from OPEN to CLOSED, a clock that runs. The footage and the 3D set tell one story: hands busy, phone waiting.
