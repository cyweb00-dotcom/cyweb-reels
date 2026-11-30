# UI kit reference (`lib3.js` + `ui5.js`, global `U`)

Load order in every page: `lib3.js`, `wa_path.js`, `ui5.js`, then `<link rel=stylesheet href=base5.css>`. Helpers use `$()` (getElementById) and the globals `E EIO EB P clamp` from lib3.

## Devices and screens (create inside `#cam`)
- `U.laptop(cam)` -> `{lap,scr}` MacBook frame with screen.
- `U.desktop(scr,{})` -> `R` macOS desktop with Safari window; `R.page` is the page area (set `R.page.innerHTML=U.siteHTML()`), `R.pg` the page viewport. `U.addr(R,t,{text,typeAt,cps,loadAt,loadDur})` types the address and shows the load bar.
- `U.siteHTML()` modern example site (hero, buttons, photos, services, contact). `U.oldSiteHTML()` the old bad site for before/after.
- `U.waHTML()` WhatsApp Web layout, `U.bubble(id,side,html,time,ticks)` chat bubble ('in' or 'out'), `U.wa(fill,size)` WhatsApp logo svg.
- `U.iphone(cam,x,y)`, `U.android(cam,x,y)`, `U.ipad(cam,x,y)` devices with their own status bar/browser. `U.mobileSite(prefix)` mobile page HTML. `U.mnotif(scr,o)` phone notification, `U.notifAnim(el,t,a,hold)`.
- `U.I` icon set (svg strings: check, clock, search, phone, chat...).

## Text and numbers
- `U.letters(el)` splits into letters; `U.lettersIn(ls,t,a,stagger,dur,dy)`, `U.lettersOut(ls,t,a,stagger,dur)`.
- `U.mark(el,t,a,d,color)` blue marker highlight behind a `.hasmk > .mk` word.
- `U.count(el,t,a,d,from,to,fmt)` number counter.
- `U.stagger2(w1,w2,t,a,exitAt)` two-word reveal: word 1 fades in, word 2 slides in from lower-right.
- `U.zoomSentence(host,words)` + `U.zoomAnim(host,ws,t,a,step,shrinkAt,shrinkD,endAt)` words arrive one by one, sentence zooms out to tiny.
- `U.wordFlow(host,'text')` + `U.wordFlowAnim(words,t,startAt,step,outAt,outStep)`: flash-blue word flow. Each word arrives blue and settles to navy while fading in; at outAt the words leave right to left. Sharp. Use for hooks and key sentences (max 6 words).
- `U.subs(host,t,L,END)` karaoke subtitles from list `L=[{s,e,text,hide}]`.

## Camera, depth, scene changes
- `U.camAt(t,KF)`, `U.camLive(c,t,kicks)`, `U.applyCam(cam,C)`, `U.orbit(t)` (returns transform string for the laptop).
- `U.depth(bg,seed)` creates parallax shapes, `U.depthAnim(shapes,t,C)` moves them with the camera.
- `U.punch(stage,t,d)` first-frame punch-in. `U.flashEl(host)` + `U.flash(el,t,times)`.
- `U.iris(el,t,a,d,cx,cy,out)` circle reveal (becomes the background).
- `U.pixels(host)` + `U.pixelsAnim(c,t,a,mid,b)` clean white cut (a plain white cover fades in and out). NO pixel blocks, the owners do not want them.
- `U.scan(page,band,t,a,d,H)` scan-reveal of a page or list.
- `U.arcDraw(path,dot,t,a,d)` thin line that draws with a dot at its head.

## Glass UI (from the glass reference reel, see ../reference/glass-ui-breakdown.md)
- `.glass` CSS class: frosted white card (gradient fill, white border, soft shadow). Sharp, never animated blur.
- `U.glassList(host,{x,y,w,title,items})` + `U.glassListAnim(g,t,slideInAt,[activeTimes],outAt)`: checklist panel; the blue highlight slides to the next item at each active time (use the voice pauses), finished items get a blue check.
- `U.glassPill(host,{x,y,w,text})` + `U.glassPillAnim(p,t,inAt,typeAt,cps,pressAt,outAt)`: prompt bar with plus, typed text and round blue send button that is pressed.
- `U.tiles(host,{x,y,cols,rows,size,gap,rise})` + `U.tilesAnim(tiles,t,startAt,step,outAt)`: blue icon tiles pop in on a diagonal wave (good for "everything in one place" or the closing beat).
- `.cap` + `<b>` caption with a blue keyword. Working example: `reel-glass.html`.

## Icons, cursor, end card
- `U.glassIcon(host,id,inner,c1,c2,c3,size)` glassy app icon, `U.iconPop(el,t,a)` pop with overshoot.
- `U.cursor(host)` arrow cursor, `U.moveCursor(cu,t,[[t,x,y]...],a,b,clickAt)`. `U.hand(host)` hand pointer, `U.handState(cu,fist,press)` open/fist/press.
- `U.endCard(host,headline)` and `U.endAnim(ec,t,a,ctaAt)`: branded end card (logo, headline, DM and Comment buttons, site).

## lib3.js
`clamp`, `P`, `E`, `EIO`, `EB`, `slide`, `life`, `bounce`, `wipe`, `draw`, `caption`, `laptop`, `drift` and the `$` shortcut. Read the file header for exact signatures.

## Pattern for a scene
```js
const k=E(P(t,3.35,3.95));           // 0..1 progress, eased
el.style.opacity=k*(1-E(P(t,5,5.4))); // in, then out
el.style.transform=`translateY(${(1-k)*20}px) scale(${.9+.1*k})`;
```
Every element gets an in and an out so nothing lingers. Times come from the voice pauses (`T[i]` = start of subtitle i).
