# Reference 2 breakdown: glass UI + sound-list reel (study notes, techniques only)

Source: 9:16, 720x1280, 30 fps, 10.8 s. Dark navy gradient, frosted-glass cards, white text, ONE blue accent. We never copy its words, brand or sky photo. We rebuild the techniques in CYWEB style: mostly WHITE and light blue (not dark), glass on top.

## 1. The glass material (the main lesson)
- Panel = rounded square ("squircle", radius about 9 to 12 % of width). Fill: translucent white (about 8 to 14 % on dark, 55 to 70 % on our white look). Border: 2 px, light, brighter on the top-left edge (a gradient border), a thin inner highlight line, soft long shadow below.
- Cards nest: an outer glass frame holds a title ("The edit") and an inner rounded picture/content area with its own radius. Padding about 8 to 10 px between frame and content.
- Active items are blue (#0058F3 on white, periwinkle on dark), inactive items neutral. Only blue is the accent.
- Glass must stay SHARP in motion. No animated blur (owner rule). Use gradient + border + shadow only for the glass look.

## 2. Timeline
| Time | What happens |
|---|---|
| 0.0 | Top glass card lists 6 names (text typing, riser, light reveal, ding, click, wheel). First is blue (active). Bottom glass card (title "The edit") shows a white to blue sky gradient with text typed word by word ("You may ask", "How to use AI?"). Caption "Comment SFX" under it (keyword blue). |
| 0.0 to 5.0 | Active item in the list moves down in step with the scene (typing, then riser, then light reveal). The list is a progress indicator. |
| 3.5 | Gradient wipes to a sky photo (scene change inside the card). A glass prompt pill with "+" and "Create an image" appears. |
| 5.2 to 6.5 | The pill text types, a round glass send button (blue arrow up) is pressed by a cursor. |
| 6.5 to 8.5 | Blue square tiles with white icons build a diagonal staircase wave across the card (star, heart, house, cloud, umbrella...). Each tile pops in one after another. |
| 8.5 to 10.8 | Tiles settle. List shows last item active ("wheel"). |

## 3. Reusable recipes
1. Glass panel (`.glass`) with nested inner area.
2. Glass list with an active-item highlight that advances with the voice (`U.glassList` + `U.glassListAnim`).
3. Typed text inside a card, colour by age (new words pale blue, old words dark).
4. Prompt pill: plus icon, typed text, round send button, cursor press (`U.glassPill`).
5. Blue tile staircase wave with white icons (`U.tiles`, `U.tilesAnim`).
6. Caption line with a blue keyword.
7. Scene change inside a card: gradient to photo to UI without leaving the frame.

## 4. How we use it (CYWEB)
- White background (#fff to #eaf3ff gradient), glass cards in white, blue accent #0058F3, navy text #03173F.
- Use the glass list as the "what every website has" checklist: items turn blue as the voice says them.
- Use the prompt pill for "book in one tap" / WhatsApp message typing.
- Use the tile wave for the closing "everything in one place" moment (replaces the banned pixel dissolve).
- Sound: soft pop per tile, soft click on the send button, rising piano notes per list item (human-made only).

## 5. Text animations (detailed, frame by frame at 12 fps)
Reference text lives inside the glass card on a white-to-blue gradient. White bold neo-grotesk (about 6 % of the frame width), tight tracking, sentence case.
1. **Flash-blue word flow (the main text animation).** Words arrive one at a time, left to right, about 0.25 s apart (the pace of the voice). A new word enters in SATURATED BLUE and fades in over about 0.3 s while its colour settles to the final colour (white here; navy on our white look). So the newest word is always the blue one. No slide, no scale, no blur, only opacity + colour.
2. **Hold** about 0.9 s with all words in the final colour.
3. **Exit right to left.** The last word leaves first: each word fades toward a pale tone, one every about 0.09 s, so the sentence "unwinds" from the right. The next sentence starts right away ("You may ask" then "How to use AI?") at the same position.
4. Cadence: sentence 1 starts 0.1 s, full 0.5 s, exit 1.3 to 1.6 s; sentence 2 starts 1.7 s, last word 2.3 s, hold to 3.3 s. Scene change after.
5. The line is centred, so earlier words drift a few pixels left as words are added (we keep words in place; either is fine).
6. **List highlight.** The active list word turns periwinkle blue; the others stay white. It advances in step with the scene (text typing, riser, light reveal, ding, click, wheel). No movement, just colour.
7. **Caption** "Comment SFX": the keyword is blue, the rest white, static, bottom of the frame. Card title "The SFX" and card label "The edit" are blue.
8. **Prompt pill text** (small, inside the glass pill): placeholder "Create an image" is shown first, then replaced by typing; a round send button with a blue up arrow is pressed by the cursor (scale 0.85, ripple).
9. **Tiles** each pop in with a staircase offset; icons are simple white glyphs.

Our helper: `U.wordFlow(host,"text")` + `U.wordFlowAnim(words,t,startAt,step,outAt,outStep,finalRGB,flashRGB,paleRGB)`. Use it for the hook line and for any key sentence (one sentence at a time, max 6 words). Sharp, never blurred.
