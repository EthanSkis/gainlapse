// node render.js page.html out.mp4 [--still t1,t2,...]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

(async () => {
  const [page_, out, flag, stills] = process.argv.slice(2);
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  page.on('console', m => console.log('[page]', m.text()));
  page.on('pageerror', e => { console.error('PAGEERROR', e); process.exit(1); });
  await page.goto('file://' + path.resolve(page_));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => window.ready);
  const { duration, fps } = await page.evaluate(() => ({ duration: window.DURATION, fps: window.FPS || 30 }));
  const cues = await page.evaluate(() => window.CUES || []);
  fs.writeFileSync(out.replace(/\.mp4$/, '.cues.json'), JSON.stringify(cues, null, 1));
  const client = await ctx.newCDPSession(page);
  const shot = async () => Buffer.from((await client.send('Page.captureScreenshot', { format: 'png' })).data, 'base64');

  if (flag === '--still') {
    for (const ts of stills.split(',')) {
      const t = parseFloat(ts);
      await page.evaluate(([t, f]) => window.render(t, f), [t, Math.round(t * fps)]);
      fs.writeFileSync(out.replace(/\.mp4$/, `_${ts}.png`), await shot());
    }
    await browser.close();
    return;
  }
  const n = Math.round(duration * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'png', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-tune', 'grain', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < n; f++) {
    await page.evaluate(([t, f]) => window.render(t, f), [f / fps, f]);
    const buf = await shot();
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 60 === 0) process.stdout.write(`frame ${f}/${n}\n`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log('done', out);
})();
