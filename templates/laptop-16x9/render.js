// usage: node render.js <html file> <outdir> <seconds> [fps]
const { chromium } = require('playwright');
const path = require('path');
const [,, html, outDir, secs, fpsArg] = process.argv;
const fps = +(fpsArg || 30), total = Math.round(+secs * fps);
(async () => {
  const fs = require('fs'); fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  for (let i = 0; i < total; i++) {
    const t = i / fps;
    await page.evaluate(t => window.frame(t), t);
    await page.screenshot({ path: path.join(outDir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 95 });
  }
  await browser.close();
  console.log('frames', total);
})();
