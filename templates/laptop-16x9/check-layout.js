// usage: node check-layout.js page.html [step=0.25]
// 1) OVERLAP: two different on-screen text groups / cards must not overlap (in the overlay layer #ov and the subtitle pill).
// 2) SPOKEN: every word written in the overlay (big text, chips, cards, end card) must be said in the voice script (the page's L list).
//    Text inside the device screens (laptop / phones: the demo app UI) is exempt, and so is the logo image.
// Prints FAIL lines and exits 1 if anything is wrong.
const { chromium } = require('playwright'); const path = require('path');
const [,, file, stepArg] = process.argv; const step = +(stepArg || .25);
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(file)); await p.evaluate(() => document.fonts.ready);
  const spokenText = await p.evaluate(() => (typeof L !== 'undefined' ? L.map(l => l.text).join(' ') : ''));
  const end = await p.evaluate(() => (typeof END !== 'undefined' ? END : 20));
  const norm = s => s.toLowerCase().replace(/[’']/g, "'").replace(/(\d)([a-z])/g,'$1 $2').replace(/[^a-z0-9' ]+/g, ' ').split(/\s+/).filter(Boolean).map(w => w.length > 3 ? w.replace(/s$/, '') : w);
  const spoken = new Set(norm(spokenText)); const spokenList = [...spoken]; // words being typed (prefixes of spoken words) are allowed
  const unspoken = new Map(), overlaps = new Map(); let prevKeys = new Set();
  for (let t = 0; t < end; t += step) {
    const res = await p.evaluate(t => {
      window.frame(t);
      const ov = document.getElementById('ov'); const out = { groups: [], words: [] };
      const eff = el => { let o = 1; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= parseFloat(cs.opacity); } return o; };
      const groups = new Map(); const ecEl = document.getElementById('ec'); const ecOn = ecEl && eff(ecEl) > .9;
      const tw = document.createTreeWalker(ov, NodeFilter.SHOW_TEXT);
      for (let n; (n = tw.nextNode());) {
        const s = n.nodeValue.trim(); if (!s) continue;
        const el = n.parentElement; if (el.closest('#subs')) { /* subtitles handled below */ }
        const o = eff(el); if (o < .3) continue; if (ecOn && !el.closest('#ec') && !el.closest('#subs')) continue;
        const r = document.createRange(); r.selectNodeContents(n); const q = r.getBoundingClientRect();
        if (q.width < 2 || q.height < 2 || q.right < 0 || q.left > 1920 || q.bottom < 0 || q.top > 1080) continue;
        const key = el.closest('.glass,.chip,.gchat,.cap,.mask,#stag,#q,.head,.call,.act,.endcard,#subs,.pill,[id]') || el;
        const id = key.id || key.className || key.tagName; const g = groups.get(key) || { id: String(id), l: 1e9, t: 1e9, r: -1, b: -1, txt: '', full: '' };
        g.l = Math.min(g.l, q.left); g.t = Math.min(g.t, q.top); g.r = Math.max(g.r, q.right); g.b = Math.max(g.b, q.bottom); g.txt += ' ' + s; g.el = key; g.o = Math.max(g.o||0, o); groups.set(key, g);
        
      }
      out.groups = [...groups.values()]; out.groups.forEach(g => { const h = g.b - g.t; g.t += h * .18; g.b -= h * .18; }); out.groups.forEach(g => { g.full = g.el.closest('#subs') ? '' : (g.el.innerText || g.txt); delete g.el; out.words.push(g.full); }); return out;
    }, t);
    res.words.join(' ');
    for (const w of norm(res.words.join(' '))) if (!spoken.has(w) && !/^\d+$/.test(w) && !spokenList.some(s => s.startsWith(w))) { if (!unspoken.has(w)) unspoken.set(w, t); }
    const g = res.groups; const curKeys = new Set();
    for (let i = 0; i < g.length; i++) for (let j = i + 1; j < g.length; j++) {
      const A = g[i], B = g[j]; const ix = Math.min(A.r, B.r) - Math.max(A.l, B.l), iy = Math.min(A.b, B.b) - Math.max(A.t, B.t);
      if (ix > 14 && iy > 14 && A.o > .8 && B.o > .8) {  const k = A.id + ' x ' + B.id; curKeys.add(k); if (prevKeys.has(k) && !overlaps.has(k)) overlaps.set(k, [t, A.txt.trim().slice(0, 30), B.txt.trim().slice(0, 30)]); }
    }
    prevKeys = curKeys;
  }
  let fail = 0;
  for (const [w, t] of unspoken) { console.log(`FAIL not spoken: "${w}" (first seen at ${t.toFixed(2)}s)`); fail++; }
  for (const [k, v] of overlaps) { console.log(`FAIL overlap at ${v[0].toFixed(2)}s: [${v[1]}] with [${v[2]}]`); fail++; }
  if (errs.length) console.log('page errors:', errs);
  console.log(fail ? `RESULT: ${fail} problem(s)` : 'RESULT: PASS (no overlaps, all written words are spoken)');
  await b.close(); process.exit(fail ? 1 : 0);
})();
