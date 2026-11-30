// usage: node pick-style.js            -> prints a fresh style combination (different from the last 3 reels)
//        node pick-style.js --save TOPIC  -> same, and appends it to styles-used.json (commit that file)
// Rule from the owners: every reel must look DIFFERENT. Change the background, hook, layout, devices, glass element,
// transition, camera and sound scale every time. This script picks values not used by the last 3 reels.
const fs = require('fs');
const S = JSON.parse(fs.readFileSync(__dirname + '/styles.json', 'utf8'));
const usedFile = __dirname + '/styles-used.json';
const used = fs.existsSync(usedFile) ? JSON.parse(fs.readFileSync(usedFile, 'utf8')) : [];
const recent = used.slice(-3);
const pick = {};
for (const k of Object.keys(S)) {
  const banned = new Set(recent.map(r => r[k]));
  let pool = S[k].filter(v => !banned.has(v));
  if (k === 'accent_mood') pool = pool.filter(v => !v.startsWith('navy') || recent.every(r => !String(r[k]).startsWith('navy')));
  if (!pool.length) pool = S[k];
  pick[k] = pool[Math.floor(Math.random() * pool.length)];
}
console.log(JSON.stringify(pick, null, 2));
const i = process.argv.indexOf('--save');
if (i > -1) { used.push({ date: new Date().toISOString().slice(0, 10), topic: process.argv[i + 1] || '', ...pick }); fs.writeFileSync(usedFile, JSON.stringify(used, null, 1)); console.log('saved to styles-used.json'); }
