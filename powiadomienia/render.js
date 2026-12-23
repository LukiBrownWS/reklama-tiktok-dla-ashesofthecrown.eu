// node powiadomienia/render.js            wszystkie klatki
// node powiadomienia/render.js 1.5,3,8    tylko podgląd wybranych sekund
const { chromium } = require('playwright');
const fs = require('fs');
const FPS = 30, W = 4, OUT = 'powiadomienia/out';
const only = process.argv[2] && process.argv[2].split(',').map(Number);
(async () => {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(OUT, { recursive: true });
  await Promise.all([...Array(only ? 1 : W).keys()].map(async w => {
    const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', e => { console.error('PAGE', e.message); process.exit(1); });
    await p.goto('file://' + process.cwd() + '/powiadomienia/film.html');
    await p.evaluate(() => window.ready);
    const n = FPS * await p.evaluate(() => window.DUR);
    const list = only ? only.map(s => Math.round(s * FPS)) : [...Array(n).keys()].filter(i => i % W === w);
    for (const i of list) {
      await p.evaluate(t => window.draw(t), i / FPS);
      await p.screenshot({ path: `${OUT}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 94 });
    }
    await b.close();
  }));
})().catch(e => { console.error(e); process.exit(1); });
