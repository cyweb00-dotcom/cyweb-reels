# Animation to sound map (learned from the glass reference reel)

The reference video is a sound-pack demo: its list ("text typing, riser, light reveal, ding, click, wheel") highlights each sound while the matching animation plays. So it shows exactly which sound belongs to which animation, when it starts, and how it behaves. Measured from the video (time, level, brightness):

| List item | Time | Animation on screen | What the sound does |
|---|---|---|---|
| text typing | 0.2 to 2.4 s | words appear one by one ("You may ask", "How to use AI?") | short bright keystroke bursts of 2 to 3 keys, about 0.1 s apart, in time with the words. Loudest sounds of the intro. |
| riser | 2.4 to 3.4 s | white/blue gradient is about to change | quiet build-up that climbs in level (-43 to -16 dB) and in brightness over about 0.9 s, ending in one soft hit on the cut |
| light reveal | 3.4 to 4.1 s | gradient becomes the sky photo, prompt pill appears | the airy tail after the hit: soft, low brightness, fades out over about 1 s |
| typing (again) | 4.4 to 5.0 s | text typed in the prompt pill | the same keystroke burst (3 keys) |
| ding | 5.5 to 6.4 s | send button is pressed, message sent | one bell: bright peak that drops in pitch and rings out about 1.4 s |
| click | 7.3 to 7.7 s | first blue tile lands | one firm click with a low body |
| wheel | 7.7 to 10.6 s | tiles cascade across the card | continuous ticking that speeds up then slows while the tiles pop in, a last tick at the end |

Rules the reference follows:
- One sound per animation, never two things talking at once. Silence between (the gaps 0.5 to 1 s).
- The sound starts exactly when the visual starts (typing keys with the words, ding on the press, click on the tile landing).
- Sounds that build (riser) end ON the visual change, not after it.
- Ticks and keys are short and dry; reveals and dings ring out and fade.
- No music under it.

## Our human-made versions (`sfx_macros.py`)
We may only use human-made recordings (our `sfx/` samples + real piano), no synthesised sounds and no swish. The macros reproduce each role:
| Reference sound | Our macro | Made from |
|---|---|---|
| text typing | `typing(t,n)` | recorded keystrokes (`sfx/type_*.wav`), 3 to 4 per burst |
| riser | `riser(t0,t1)` | piano notes climbing and speeding up, soft thump on the cut (no swish) |
| light reveal | `reveal(t)` | one high piano note that rings out + quiet pop |
| ding | `ding(t)` | bright high piano note with long ring (C7 + E6) |
| click | `click(t)` | recorded click + soft thump |
| wheel | `wheel(t0,t1)` | soft pops that speed up then slow down |

## Which sound for which of OUR animations
| Our animation | Macro | When |
|---|---|---|
| flash-blue word flow, letters in (`U.wordFlow`, `U.letters`) | `typing` | at the words, one burst per phrase (not per letter) |
| iris / gradient to new scene, scene change | `riser` ending on the cut, then `reveal` | riser 0.9 s before the cut |
| glass list item becomes active, step done | one piano note (rising C5 E5 G5 C6) | on the highlight |
| send button pressed, booking confirmed, message sent | `ding` | on the press |
| button tap, selecting something | `click` | on the tap |
| tile wave / many items popping | `wheel` | over the wave, plus nothing else |
| WhatsApp notification | `notif` sample | on arrival |
| logo / end card | piano chord C4 E4 G4 B4 D5 | on the logo |

Mix: voice louder than all effects. At most about 1.5 sounds per second.
