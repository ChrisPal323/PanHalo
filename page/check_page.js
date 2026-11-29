// Browser check for the design-review page (headless Chromium via Playwright).
// Usage:
//   python3 /home/user/panhalo/page/make_test_harness.py
//   (cd /home/user/panhalo/page && python3 -m http.server 8811 &)
//   node /home/user/panhalo/page/check_page.js
// Writes screenshots and report.json to /home/user/panhalo/page/checks/.
// three.js is served from the local copy in cad/viewer_test when cdnjs is not reachable from here.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const BASE = process.env.BASE || 'http://localhost:8811/test_harness.html';
const OUT = path.join(__dirname, 'checks');
const THREE_LOCAL = '/home/user/panhalo/cad/viewer_test/three.min.js';
const sleep = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const report = {};
  const runs = [
    { name: 'desktop', width: 1440, height: 900 },
    { name: 'phone', width: 390, height: 844 },
    { name: 'narrow', width: 360, height: 760 }
  ];
  for (const vp of runs) {
    for (const theme of ['light', 'dark']) {
      if (vp.name === 'narrow' && theme === 'dark') continue;
      const key = vp.name + '-' + theme;
      const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 1, colorScheme: theme });
      const page = await ctx.newPage();
      const msgs = [], failed = [];
      page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') msgs.push(m.type() + ': ' + m.text()); });
      page.on('pageerror', e => msgs.push('pageerror: ' + e.message));
      page.on('requestfailed', r => failed.push(r.url() + ' ' + ((r.failure() || {}).errorText || '')));
      // main pass: the 3D library is blocked, which also checks the still-image fallback (the viewer has its own pass below)
      await page.route('https://cdnjs.cloudflare.com/**', route => route.abort());
      await page.goto(BASE + '?theme=' + theme, { waitUntil: 'networkidle' });
      await sleep(900);
      const r = { msgs, failed };
      r.overflow = await page.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, clientWidth: document.documentElement.clientWidth }));
      r.offenders = await page.evaluate(() => {
        const W = document.documentElement.clientWidth, out = [];
        document.querySelectorAll('body *').forEach(el => {
          const b = el.getBoundingClientRect();
          if (b.width === 0 || b.right <= W + 1) return;
          let p = el.parentElement, clipped = false;
          while (p && p !== document.body) { const ox = getComputedStyle(p).overflowX; if (ox === 'auto' || ox === 'scroll' || ox === 'hidden') { clipped = true; break; } p = p.parentElement; }
          if (!clipped) out.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.split(' ')[0] : '') + ' right=' + Math.round(b.right));
        });
        return out.slice(0, 20);
      });
      r.fonts = await page.evaluate(() => ({ plex: document.fonts.check('16px "IBM Plex Sans"'), mono: document.fonts.check('16px "IBM Plex Mono"'), archivo: document.fonts.check('700 32px "Archivo"') }));
      r.unfilled = await page.evaluate(() => Array.from(document.querySelectorAll('[data-k]')).filter(e => !e.textContent.trim() || e.textContent.trim() === '?').map(e => e.dataset.k));
      r.theme = await page.evaluate(() => ({ dataTheme: document.documentElement.getAttribute('data-theme'), bg: getComputedStyle(document.body).backgroundColor, ink: getComputedStyle(document.body).color }));
      await page.screenshot({ path: path.join(OUT, key + '-full.jpg'), fullPage: true, type: 'jpeg', quality: 55 });
      await page.screenshot({ path: path.join(OUT, key + '-top.png') });

      // airflow animation: two frames must differ
      const flow = page.locator('#flowWrap');
      await flow.scrollIntoViewIfNeeded();
      await sleep(600);
      const a = await flow.screenshot({ path: path.join(OUT, key + '-airflow-caught-a.png') });
      await sleep(700);
      const b = await flow.screenshot({ path: path.join(OUT, key + '-airflow-caught-b.png') });
      r.airflowAnimates = Buffer.compare(a, b) !== 0;
      await page.click('#modeFix');
      await sleep(700);
      await flow.screenshot({ path: path.join(OUT, key + '-airflow-fix.png') });
      r.fixStamp = await page.textContent('#flowStamp');
      await page.click('#modeCaught');

      // charts with a hover tooltip
      for (const id of ['chBudget', 'chNoise', 'chCost', 'chBackers', 'chRuntime', 'chCapture']) {
        const el = page.locator('#' + id);
        await el.scrollIntoViewIfNeeded();
        await el.screenshot({ path: path.join(OUT, key + '-' + id + '.png') });
      }
      const bar = page.locator('#chBudget svg rect[role="img"]').nth(7);
      await bar.hover();
      await sleep(150);
      r.tooltip = await page.evaluate(() => { const t = document.getElementById('tip'); return t.classList.contains('on') ? t.textContent : null; });
      const noise = page.locator('#chNoise svg');
      await noise.scrollIntoViewIfNeeded();
      const nb = await noise.boundingBox();
      await page.mouse.move(nb.x + nb.width * 0.45, nb.y + nb.height * 0.5);
      await sleep(150);
      r.noiseTooltip = await page.evaluate(() => { const t = document.getElementById('tip'); return t.classList.contains('on') ? t.textContent : null; });
      await page.locator('#chNoise').screenshot({ path: path.join(OUT, key + '-chNoise-hover.png') });
      await page.mouse.move(2, 2);

      // button demo
      await page.locator('#btnPress').scrollIntoViewIfNeeded();
      await page.click('#btnPress');
      await sleep(250);
      r.demo1 = await page.textContent('#ringReadout');
      await page.click('#btnPress');
      await sleep(250);
      r.demo2 = await page.textContent('#ringReadout');
      await page.locator('.demo').screenshot({ path: path.join(OUT, key + '-demo.png') });
      await page.click('[data-sit="hot"]');
      await page.click('#btnHold');
      await sleep(400);
      r.demo3 = await page.textContent('#ringReadout');

      // other sections
      for (const id of ['s1', 's2', 's5', 's6', 's8', 's9', 's10', 's11', 's12', 's13']) {
        const el = page.locator('#' + id);
        await el.scrollIntoViewIfNeeded();
        await sleep(120);
        await el.screenshot({ path: path.join(OUT, key + '-' + id + '.jpg'), type: 'jpeg', quality: 70 });
      }

      // 3D viewer fallback in this pass (library blocked)
      await page.locator('#pv').scrollIntoViewIfNeeded();
      await sleep(400);
      r.viewerFallback = await page.evaluate(() => document.getElementById('pv').className + ' | ' + document.querySelector('#pv .pv-status').textContent);
      report[key] = r;
      console.log(key, JSON.stringify({ overflow: r.overflow, offenders: r.offenders.length, msgs: r.msgs.length, failed: r.failed.length, anim: r.airflowAnimates, viewer: r.viewerState, fonts: r.fonts, unfilled: r.unfilled }));
      await ctx.close();
    }
  }
  // 3D viewer pass: three.js served from the local copy; reduced motion stops the auto-rotation so software GL keeps up
  for (const v of [{ key: 'desktop-light', width: 1440, height: 900, theme: 'light' }, { key: 'desktop-dark', width: 1440, height: 900, theme: 'dark' }, { key: 'phone-light', width: 390, height: 844, theme: 'light' }]) {
    const ctx = await browser.newContext({ viewport: { width: v.width, height: v.height }, deviceScaleFactor: 1, colorScheme: v.theme, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    const msgs = [];
    page.on('console', m => { if (m.type() === 'error') msgs.push(m.text()); });
    page.on('pageerror', e => msgs.push('pageerror: ' + e.message));
    await page.route('https://cdnjs.cloudflare.com/**', route => route.fulfill({ path: THREE_LOCAL, contentType: 'application/javascript' }));
    await page.goto(BASE + '?theme=' + v.theme, { waitUntil: 'networkidle' });
    const pv = page.locator('#pv');
    await pv.scrollIntoViewIfNeeded();
    const t0 = Date.now();
    try { await page.waitForSelector('#pv.pv-ready, #pv.pv-failed', { timeout: 90000 }); } catch (e) { }
    const r = { msgs, loadSeconds: (Date.now() - t0) / 1000 };
    r.state = await page.evaluate(() => document.getElementById('pv').className);
    await sleep(1500);
    const shot = async name => { const b = await pv.screenshot({ path: path.join(OUT, v.key + '-viewer' + name + '.png'), timeout: 120000 }); return b; };
    const a = await shot('');
    await page.locator('.ctrls').nth(1).scrollIntoViewIfNeeded().catch(() => {});
    if (r.state.indexOf('pv-ready') >= 0) {
      await page.click('[data-pv="explode"]'); await sleep(5000);
      const b = await shot('-explode');
      r.explodeChanges = Buffer.compare(a, b) !== 0;
      await page.click('[data-pv="explode"]'); await sleep(4000);
      await page.click('[data-pv="section"]'); await sleep(5000);
      await shot('-section');
      await page.click('[data-pv="section"]'); await sleep(3000);
      await page.click('[data-hl="cartridge"]'); await sleep(2500);
      const c = await shot('-highlight');
      r.highlightChanges = Buffer.compare(a, c) !== 0;
      await page.click('[data-hl=""]');
      // drag to turn
      const bb = await pv.boundingBox();
      await page.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.mouse.down(); await page.mouse.move(bb.x + bb.width / 2 + 160, bb.y + bb.height / 2 + 30, { steps: 6 }); await page.mouse.up();
      await sleep(3000);
      const d = await shot('-dragged');
      r.dragChanges = Buffer.compare(a, d) !== 0;
    }
    report['viewer-' + v.key] = r;
    console.log('viewer-' + v.key, JSON.stringify(r));
    await ctx.close();
  }
  // the page with no WebGL at all must keep the still image
  {
    const ctx = await browser.newContext({ viewport: { width: 1200, height: 900 } });
    const page = await ctx.newPage();
    await page.addInitScript(() => { const orig = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t) { if (/webgl/.test(t)) return null; return orig.apply(this, arguments); }; });
    await page.route('https://cdnjs.cloudflare.com/**', route => route.fulfill({ path: THREE_LOCAL, contentType: 'application/javascript' }));
    await page.goto(BASE, { waitUntil: 'networkidle' });
    await page.locator('#pv').scrollIntoViewIfNeeded();
    await sleep(1500);
    report.noWebGL = await page.evaluate(() => document.getElementById('pv').className + ' | ' + document.querySelector('#pv .pv-status').textContent);
    await page.locator('#pv').screenshot({ path: path.join(OUT, 'nowebgl-viewer.png') });
    await ctx.close();
  }
  fs.writeFileSync(path.join(OUT, 'report.json'), JSON.stringify(report, null, 1));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
