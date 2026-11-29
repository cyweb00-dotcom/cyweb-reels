const { chromium } = require('playwright');
(async()=>{const [,,file,...ts]=process.argv;const b=await chromium.launch({args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1920,height:1080}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+require('path').resolve(file));await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(t=>window.frame(+t),t);await p.screenshot({path:`${process.env.OUT||'.'}/shot_${t}.jpg`,type:'jpeg',quality:85});}
console.log('errors:',errs.length?errs:'none');await b.close();})();
