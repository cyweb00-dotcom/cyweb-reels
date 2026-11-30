# Reference video breakdown (kinetic-type + UI-demo reel)

> OWNER DECISIONS (override everything below): NO pixel-block dissolve (use a clean white fade cut), NO blur on text or UI (all motion is sharp: fade, slide, scale, mask). Sections 2, 4.8 and 4.9 mention them only as observations of the reference video.

Study notes only. We learn the techniques and rebuild them with CYWEB content. We never copy the creator's words, handle, logos (Google, Instagram) or the panda sticker.

## 0. What it is
- 9:16, 720x1280, 30 fps, 18.8 s. The real design is 0.0 to 14.8 s. The dark Instagram logo card (14.8 to 18.5 s) and the small moving Instagram logo + handle in the corner are Instagram's own download watermark, not part of the design.
- Sells a sound-effects pack. Call to action: `Comment "Pack"`.
- Format: male voiceover + kinetic typography + tiny UI scenes. No music bed (the spectrogram goes silent between phrases). Only voice and short sound effects.
- One idea per beat, a visual change about every 0.3 to 0.5 s, a new scene every 1.0 to 1.8 s.

## 1. Storytelling trick (the most important lesson)
The voice says a full sentence, but the screen only shows the key word, or replaces the word with a picture or UI:
| Voice (my reading) | Screen |
|---|---|
| "Video editors still wasting time..." | text "Video Editors", "Still", "Wasting", then a CLOCK ICON replaces the word "time" |
| "...searching for perfect sound effects?" | a Google-style search bar is typed live: "Perfect Sound Effects?" and the search button is clicked |
| "Not anymore." | text "Not Anymore" |
| "I've created my all premium..." | sentence builds word by word, then a Drive folder list appears (Whoosh, Riser, Impact, Pop, Click, Gear) |
| (the product in use) | the "Whoosh" file is picked, dragged onto a video card |
| "premium, professional, cinematic" | three single words, one after another |
| "Want this sound effects pack?" | sentence shrinks to nothing |
| "Comment Pack" | big call to action |
Rule for us: show the keyword or a UI picture, never the whole sentence. The picture does the explaining.

## 2. Timeline (seconds)
| Time | What happens |
|---|---|
| 0.0 to 1.0 | White. "Video" appears (pale blue, blurred), "Editors" appears lower-right and rises into line. Both turn near-black and sharp by 0.4. |
| 1.0 to 1.4 | Phrase blurs and drifts up-left. "Still" slides in from the left edge. "Wasting" arrives as a pale ghost. |
| 1.4 to 2.0 | "Wasting" turns black and slides left (cropped). A thin cyan arc draws along the bottom with a dot at its head. |
| 2.0 | CIRCLE REVEAL: a sky-blue circle expands and becomes the whole background (#cbe6fe). The word's tail ("sting") stays big. A glassy white clock app icon pops in. |
| 2.2 to 2.5 | "sting" fades to pale blue-gray; clock hands turn. Background fades blue to lavender (#f4f1f9). |
| 2.4 to 4.2 | Google-style search scene (see section 4.3). |
| 4.2 to 5.2 | "Not" (pale then navy) + "Anymore" (starts lower-right, rises into line). Settles, then blurs left. |
| 5.2 to 6.4 | "I've Created My All Premium": words arrive one by one at the right in pale blue, older words darken, the whole line scrolls left, then grows bigger as it passes. |
| 6.4 to 7.0 | A rounded card rises from the text baseline: blue top. Drive card scan-reveals its rows (section 4.4). |
| 7.0 to 7.6 | Hand cursor moves to "Whoosh". Row highlights solid blue (thud at 7.43). |
| 7.6 to 8.0 | The highlighted row detaches as a chip. The Drive card slides left, blurs and fades. A second card slides in from the right (a video preview). |
| 8.0 to 9.4 | Chip is dragged over the video card (tilted about -3 degrees, grab-hand cursor). The card cross-fades into a mini phone card (home page). |
| 9.4 to 9.8 | PIXEL DISSOLVE: card turns into 12 to 16 px blocks with a blue radial blob, then fades to white. |
| 9.8 to 12.4 | Three single words on white: Premium, Professional, Cinematic (section 4.6). |
| 12.4 to 14.0 | "Want This Sound Effects Pack": words arrive one at a time, then the whole sentence zooms out to tiny. |
| 14.0 to 14.8 | `Comment "Pack"` pops large and holds. Cut. |

## 3. Design tokens
**Colours**
- White #ffffff (text scenes). Lavender-white #f4f1f9 (UI scenes, 64 to 73 % of those frames). Sky blue #cbe6fe (one emphasis scene). Light blue card #cfebfa.
- Text: near-black #0f0f14 / #010106. Ghost (newest word): pale periwinkle about #8fa4d8 to #a0aacb. Mid-age words: navy blue-gray.
- Accents: cyan arc about #16b3f0, row highlight blue, gradient bands #91bafe to #9cc0fc, folder icons blue gradient. Almost no other colour. Blue is the single accent.
**Type**
- Neo-grotesk like SF Pro / Inter, medium weight, tight tracking (about -2 %). Big: a line of 2 words fills 55 to 70 % of the width. Sentence case. Search text and file names are semibold.
**Shapes**
- Cards are "squircles" with corner radius about 8 to 10 % of card width. Soft long shadow (about 40 px blur, 8 % black). Cards occupy 72 to 90 % of the frame width, 45 to 56 % of the height, centred slightly above the middle.
- The search bar is a white pill, tilted about -1.5 degrees, running off the screen edge.
**Cursor**
- A black-outlined white HAND pointer (3 finger lines). Open hand to hover, closed fist to grab and drag. Click = cursor scales down about 15 % and the target pulses.

## 4. Animation recipes (reusable)
### 4.1 Two-word stagger reveal (used 3 times: Video Editors, Not Anymore, Premium)
- Word 1 at its place: opacity 0 to 1 over 0.25 s, colour pale blue to near-black, blur 8 px to 0.
- Word 2 starts about 0.1 s later, offset about +14 px down and +40 px right, then slides into its baseline over 0.35 s (ease-out). So the pair always "settles" instead of appearing flat.
- Exit: both blur to 6 px, fade to gray, and drift up-left 20 px. The next phrase overlaps the exit by about 0.15 s.
### 4.2 Word-by-word colour-by-age sentence (the "I've created my all premium" line)
- New word: pale blue, 0.2 s fade + 6 px blur. Previous word turns navy, the one before black.
- The whole line scrolls left continuously (marquee), old words crop off the left edge.
- Near the end the line scales up about 1.4x (a camera push) and the last word turns bold black.
### 4.3 Live search typing scene
- Big logo-style title over a white pill. Camera follows the caret: the whole composition pans left and zooms in about 1.5 to 2x while text is typed (text moves left under the cursor).
- Each new letter fades in from pale gray-blue to black over about 0.1 s.
- Hand cursor appears near the bar, moves right to the magnifier icon, presses it (scale down), then hard cut.
### 4.4 Scan-reveal list (the Drive card)
- A soft vertical gradient band (blue, about #91bafe) travels top to bottom over about 0.6 s. Rows above the band are sharp, rows in the band are blurred and blue-tinted, rows below are hidden. Reads like a "loading scan".
### 4.5 Select, detach and drag
- Hover row, click: a solid blue highlight sweeps in from the left (0.15 s) with a small thud sound.
- Row lifts into a white chip with soft shadow, rotated about -3 degrees. The old card slides left, blurs and fades while a new card slides in from the right.
- Chip follows the cursor with a slight lag and tilt (spring). Tilt reverses with direction.
### 4.6 Single-word cadence with dashed wipe
- Word enters large (about 140 %), pale gray and blurred, sharpens to near-black, then shrinks to about 45 %.
- A thin dashed blue vertical line (about 14 px dashes) sweeps left to right as the mask edge and pushes the next word in.
### 4.7 Zoom-out sentence
- Words appear one by one with wide gaps and blur. While more words arrive, the whole sentence scales down to tiny and the gaps tighten, like pulling the camera back. The call to action then pops in large (scale 1.3 to 1.0, blur to sharp, about 0.3 s).
### 4.8 Scene changes used
Circle (iris) reveal that becomes the background; background colour cross-fade; slide-out with blur (cards); pixel dissolve (mosaic); crop-off-screen text (text enters and exits through the screen edges, never fades in place). A hard cut only into the final call to action.
### 4.9 Small details that make it feel premium
- A glassy 3D app icon (white squircle, blue gradient clock face, warm orange rim glow) that "pops" with a tiny overshoot.
- A thin cyan arc line that draws and leads the eye into the next scene.
- Cropped, oversized text at the screen edge (text is bigger than the screen, so the frame feels like a camera).
- Everything has blur on entry and exit (motion blur feel), nothing just "appears".
- One cursor language for the whole video.

## 5. Sound
- Voice: deep male, about 110 Hz fundamental, close and dry, fast pace. Words are timed exactly to the words appearing.
- No music bed. Pauses are silent.
- Short sub-bass thumps (40 to 120 Hz) at: 3.05 (camera pan), 5.46, 6.10, 7.43 (row select), 7.77 (chip pick-up), 15.17 (outro).
- Sharper high-frequency bursts: 9.11 (pixel dissolve), 10.87 (dashed wipe).
- A rising noise sweep (riser) from about 13.0 to 14.4 under the shrinking sentence, ending right on the call to action.
- A silent gap of about 0.3 s before the end.

## 6. What to add to our CYWEB kit
New helpers: stagger2(word pair), colourByAge sentence with marquee, caret-follow typing pan, scan-reveal list, hand cursor (open, fist) + click, chip detach/drag with spring tilt, iris reveal, white cut, dashed-line wipe, zoom-out sentence, cropped-edge text slides, glassy icon pop, cyan arc draw.
New storytelling rule: replace words with UI pictures (a search bar for "searching", a clock for "time", a WhatsApp chat for "message").
Sound rule: voice-first, no music unless the owners ask; short thumps on UI selects, a riser into the call to action.
