# CYWEB reel design system (16:9 laptop frame)

## Format
- Page 1920x1080 (`#s`), 30 fps, deterministic: everything is drawn by `window.frame(t)` (t in seconds). No CSS animations, no timers.
- Length: voice length + about 2.5 s (18 to 34 s). MP4 h264 yuv420p crf 17, aac 192k, under 15 MB.
- Voice starts 0.3 s into the video (`const O=0.3`). Every subtitle time is voice time + O.
- Fonts are bundled in `fonts/` (Inter, Inter Display). Never use system fonts.

## Colours (about 70% white, 20% navy, 10% blue)
- White #ffffff (background), navy #03173F (text, dark cards), brand blue #0058F3 (small details only), light line #e3e9f2, grey text #4a5b76 / #9aa8bd, green check #22c55e, WhatsApp green #25D366.
- Each reel uses a different quiet background style (grid, rings, stripes, soft blobs). Keep it light.

## Layers (z-order, back to front)
`#s` > `#bg` (background shapes, `U.depth` parallax) > `#cam` (everything that moves with the camera: laptop, phones, tablets) > `#ov` (overlay, not moved by camera: big text, subtitles, logo, end card).
Inside `#ov`: headline masks, `#fade` (white gradient at the bottom, top 820 px, behind subtitles), `#subs` (subtitle pill), `#wm` (logo bottom-left), end card on top.

## Coordinates (copy exactly)
- Laptop `#lap`: left 470, top 200, 980x660. Lid `#lid` 980x622, radius 26, padding 16. Screen `#scr` 948x590.
- macOS window `.win`: left 14, top 40, 920x496 (inside the screen). Menu bar and dock are drawn by `U.desktop`.
- Subtitles `#subs`: top 922, centred, pill 52 px / weight 700, karaoke (words light up as spoken).
- Logo watermark `#wm`: bottom-left, `assets/logo.png`.
- Camera centre of the laptop is (960,560). Default zoom 0.95. Close-ups 1.4 to 1.6, wide shots 0.78.
- Safe area: keep text 80 px from the edges, nothing under the subtitle pill (y 900 to 1000) except the white fade.

## Type
- Big headline: Inter Display 100 px, weight 800, letter-spacing -4 px, navy. Light second line (weight 300) with one blue marker word.
- Subtitles 52 px / 700. UI text inside screens 12 to 22 px as in the real apps.
- Max 7 words per big text. The voice says the sentence, the screen shows the key word or a picture.

## Motion rules
- Easing helpers in `lib3.js`: `E` (ease out), `EIO` (in-out), `EB` (back/overshoot), `P(t,a,b)` progress 0..1, `clamp`.
- Durations: UI element in 0.35 to 0.5 s, camera moves 0.6 to 0.9 s, scene change 0.4 to 0.6 s. A visual change about every 0.4 s, a new scene every 1.5 to 3 s.
- Nothing just appears: fade + 6 to 20 px slide or small scale. NO blur on text or UI (owners want crisp, sharp animation). Exits also animate.
- Frame 1 already moves: `U.punch($('s'),t)` (first-frame punch-in) and letters in from t=0.1.
- Camera: `U.camAt(t,KF)` interpolates keyframes `{t,x,y,s,cx,cy}`; `U.camLive` adds small kicks at scene starts; `U.applyCam(cam,C)`. `U.orbit(t)` is the slow 3D laptop rotation while it is idle.
- `U.flash(FL,t,[times])` is a very soft white flash at scene cuts (max 0.12 opacity).

## Scene order of a good reel
1. Hook (0 to 2.5 s): customer question or problem, big words, motion from frame 1.
2. Problem or context, shown as UI (clock, search bar, chat).
3. The solution in 3 to 4 beats, each with its own picture or screen.
4. Closing question ("Want ... for your business?") with the zoom sentence or big text.
5. End card (`U.endCard`): CYWEB logo, headline for the topic, "Send us a DM or leave a comment, and we'll contact you." buttons DM and Comment, "We'll contact you." (only spoken words on the card, no tagline, no URL).

## Always / never
- Always: CYWEB logo, karaoke subtitles, calm human-made sounds, same colours and fonts, placeholder business ("Example Studio").
- Never: Google review cards, emojis, prices, myths, the word AI (say "WhatsApp assistant"), real client names or invented numbers, swish/whoosh sounds, music bed, text overlapping text.

## Glass look (added 30 Nov, from the second reference video)
- Cards in glass: translucent white gradient, 2 px white border, soft long shadow, radius 38. Nested inner areas radius 28.
- Background for glass reels: soft white to light blue gradient with two faint blue glows. Still about 70% white.
- Blue is only the active state (highlight, check, send button, tiles). Navy for text.
- One glass checklist or prompt bar per reel is enough; do not stack many panels.

## Text rules (30 Nov)
- Everything written on screen (outside the device screens) must be said by the voice. Same words, so what people read is what they hear.
- Nothing overlaps: no text on text, no card on text. Floating cards sit in free space.
- `check-layout.js` checks both automatically.
