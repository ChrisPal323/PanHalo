// QA screenshots for the design-review page (headless Chromium via Playwright).
// Usage:
//   python3 /home/user/panhalo/page/make_test_harness.py
//   (cd /home/user/panhalo/page && python3 -m http.server 8811 &)
//   node /home/user/panhalo/page/qa_shoot.js [combo ...]        combos: desktop-light desktop-dark tablet-light tablet-dark phone-light phone-dark narrow-light nowebgl
// Writes screenshots and qa/report.json to /home/user/panhalo/page/qa/. three.js is served from cad/viewer_test
// because cdnjs is not reachable from this sandbox.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const BASE = process.env.BASE || 'http://127.0.0.1:8811/test_harness.html';
const OUT = path.join(__dirname, 'qa');
const THREE_LOCAL = '/home/user/panhalo/cad/viewer_test/three.min.js';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const VP = {
  desktop: { width: 1440, height: 900 },
  tablet: { width: 1024, height: 768 },
  phone: { width: 390, height: 844 },
  narrow: { width: 360, height: 760 }
};
const ALL = ['desktop-light', 'desktop-dark', 'tablet-light', 'tablet-dark', 'phone-light', 'phone-dark', 'narrow-light', 'nowebgl'];
const want = process.argv.slice(2).length ? process.argv.slice(2) : ALL;
const SECTIONS = ['s1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 's10', 's11', 's12', 's13'];

async function shotUnion(page, file, locators, pad) {
  // screenshot the viewport region covering several elements (the fixed tooltip included)
  pad = pad == null ? 8 : pad;
  const boxes = [];
  for (const l of locators) { const b = await l.boundingBox().catch(() => null); if (b && b.width > 0) boxes.push(b); }
  const vw = page.viewportSize();
  const x0 = Math.max(0, Math.min(...boxes.map(b => b.x)) - pad), y0 = Math.max(0, Math.min(...boxes.map(b => b.y)) - pad);
  const x1 = Math.min(vw.width, Math.max(...boxes.map(b => b.x + b.width)) + pad), y1 = Math.min(vw.height, Math.max(...boxes.map(b => b.y + b.height)) + pad);
  await page.screenshot({ path: file, clip: { x: x0, y: y0, width: x1 - x0, height: y1 - y0 } });
}

async function scrollCenter(page, sel) {
  await page.evaluate(s => { const el = document.querySelector(s); const r = el.getBoundingClientRect(); window.scrollBy(0, r.top + r.height / 2 - window.innerHeight / 2); }, sel);
  await sleep(250);
}

async function waitSeg(page, color, timeout) {
  // wait until any ring segment shows the given LED colour token
  const t0 = Date.now();
  while (Date.now() - t0 < (timeout || 5000)) {
    const ok = await page.evaluate(c => Array.from(document.querySelectorAll('#ringSegs path')).some(p => p.style.fill === 'var(' + c + ')'), color);
    if (ok) return true;
    await sleep(30);
  }
  return false;
}

async function mainPass(browser, combo, report) {
  const [vpName, theme] = combo.split('-');
  const vp = VP[vpName];
  const key = combo;
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, colorScheme: theme });
  const page = await ctx.newPage();
  const r = { msgs: [], failed: [] };
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') r.msgs.push(m.type() + ': ' + m.text()); });
  page.on('pageerror', e => r.msgs.push('pageerror: ' + e.message));
  page.on('requestfailed', q => r.failed.push(q.url() + ' ' + ((q.failure() || {}).errorText || '')));
  await page.route('https://cdnjs.cloudflare.com/**', route => route.fulfill({ path: THREE_LOCAL, contentType: 'application/javascript' }));
  await page.goto(BASE + '?theme=' + theme, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // the airflow and demo read reduced motion at start; the 3D viewer reads it when it mounts (lazily).
  // Reduced motion from here on stops the viewer's auto-rotation so software GL keeps up.
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await sleep(600);
  r.overflow = await page.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, clientWidth: document.documentElement.clientWidth, bodyScroll: document.body.scrollWidth }));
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
  r.theme = await page.evaluate(() => ({ bg: getComputedStyle(document.body).backgroundColor, ink: getComputedStyle(document.body).color }));
  if (vpName === 'narrow') {
    await page.screenshot({ path: path.join(OUT, key + '-full.jpg'), fullPage: true, type: 'jpeg', quality: 70 });
    report[key] = r; await ctx.close(); return;
  }

  // 3D viewer: bring it near, wait for the model
  await scrollCenter(page, '#pv');
  try { await page.waitForSelector('#pv.pv-ready, #pv.pv-failed', { timeout: 90000 }); } catch (e) { }
  r.viewerState = await page.evaluate(() => document.getElementById('pv').className);
  await sleep(1500);
  const pvShot = async name => { await scrollCenter(page, '#pv'); await sleep(300); await shotUnion(page, path.join(OUT, key + '-viewer-' + name + '.png'), [page.locator('#s4 .ctrls').first(), page.locator('#pv')], 6); };
  if (r.viewerState.indexOf('pv-ready') >= 0) {
    await pvShot('1-normal');
    await page.click('[data-pv="explode"]'); await sleep(4500);
    await pvShot('2-exploded');
    await page.click('[data-pv="explode"]'); await sleep(3500);
    await page.click('[data-pv="section"]'); await sleep(4500);
    await pvShot('3-cutaway');
    await page.click('[data-pv="section"]'); await sleep(2500);
    await page.click('[data-pv="view-hero"]'); await sleep(2500);
    await page.click('[data-hl="cartridge"]'); await sleep(2000);
    await pvShot('4-highlight-cartridge');
    await page.click('[data-hl=""]'); await sleep(1500);
  } else {
    await pvShot('0-fallback');
  }

  // full page and sections
  await page.evaluate(() => window.scrollTo(0, 0)); await sleep(300);
  await page.screenshot({ path: path.join(OUT, key + '-top.png') });
  await page.screenshot({ path: path.join(OUT, key + '-full.jpg'), fullPage: true, type: 'jpeg', quality: 72 });
  // the phone and tablet top bar is sticky; hide it while shooting the sections so it does not sit on top of them
  await page.addStyleTag({ content: '.topbar{visibility:hidden !important} .hero > figure{position:static !important}' }).then(h => h.evaluate(n => n.id = 'qaHideBar'));
  for (const id of SECTIONS) {
    const el = page.locator('#' + id);
    await el.scrollIntoViewIfNeeded(); await sleep(200);
    await el.screenshot({ path: path.join(OUT, key + '-sec-' + id.slice(1).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 86 });
  }
  await page.evaluate(() => document.getElementById('qaHideBar').remove());
  // wide tables that scroll inside their own box
  r.scrollingTables = await page.evaluate(() => Array.from(document.querySelectorAll('.tbl-wrap, .tree')).filter(w => w.scrollWidth > w.clientWidth + 1 && w.offsetParent).map(w => { const t = w.querySelector('table'); return (t && t.id ? '#' + t.id : (w.closest('[id]') || {}).id) + ' ' + w.scrollWidth + '>' + w.clientWidth; }));
  // navigation: sticky index mid-page (wide) or the open menu (narrow)
  await scrollCenter(page, '#chNoise');
  if (vp.width >= 1100) await page.screenshot({ path: path.join(OUT, key + '-nav-index.png') });
  else {
    await page.click('#menuBtn'); await sleep(250);
    await page.screenshot({ path: path.join(OUT, key + '-nav-menu.png') });
    await page.keyboard.press('Escape'); await sleep(150);
  }

  // airflow, mid-play, both states
  await page.click('#modeCaught');
  await scrollCenter(page, '#flowWrap'); await sleep(1200);
  const flowBox = [page.locator('#s3 .ctrls').first(), page.locator('#flowWrap'), page.locator('#s3 .keyrow').first(), page.locator('#flowParts')];
  await shotUnion(page, path.join(OUT, key + '-airflow-caught-a.png'), flowBox);
  await sleep(700);
  const a = await page.locator('#flowWrap').screenshot();
  await shotUnion(page, path.join(OUT, key + '-airflow-caught-b.png'), flowBox);
  const b = await page.locator('#flowWrap').screenshot();
  r.airflowAnimates = Buffer.compare(a, b) !== 0;
  await page.click('#modeFix'); await sleep(1200);
  await scrollCenter(page, '#flowWrap');
  await shotUnion(page, path.join(OUT, key + '-airflow-fix.png'), flowBox);
  r.fixStamp = await page.textContent('#flowStamp');
  await page.locator('#flowNoteFix').screenshot({ path: path.join(OUT, key + '-airflow-fix-note.png') });
  // close-up of the lid (fix), then the caught arrangement in close-up, then back to the whole pan
  await page.click('#flowZoom'); await sleep(900); await scrollCenter(page, '#flowWrap');
  await shotUnion(page, path.join(OUT, key + '-airflow-fix-closeup.png'), flowBox);
  await page.click('#modeCaught'); await sleep(900); await scrollCenter(page, '#flowWrap');
  await shotUnion(page, path.join(OUT, key + '-airflow-caught-closeup.png'), flowBox);
  await page.click('#modeFix'); await page.click('#flowZoom'); await sleep(600);
  r.flowLabelsInside = await page.evaluate(() => { const svg = document.querySelector('#flowWrap svg'); const vb = svg.viewBox.baseVal; return Array.from(svg.querySelectorAll('.af-l text')).every(t => { const b = t.getBBox(); return b.x >= vb.x - 0.5 && b.x + b.width <= vb.x + vb.width + 0.5 && b.y >= vb.y - 0.5 && b.y + b.height <= vb.y + vb.height + 0.5; }); });
  await page.click('#flowPlay'); await sleep(300);
  const c1 = await page.locator('#flowWrap').screenshot(); await sleep(500);
  const c2 = await page.locator('#flowWrap').screenshot();
  r.pauseStops = Buffer.compare(c1, c2) === 0;
  await page.click('#flowPlay');
  await page.click('#modeCaught'); await sleep(300);

  // charts with a tooltip showing
  const charts = [
    ['chBudget', '#chBudget svg rect[role="img"]', 7],
    ['chNoise', null, 0],
    ['chRuntime', '#chRuntime svg rect[role="img"]', 1],
    ['chCapture', '#chCapture svg rect[role="img"]', 2],
    ['chCost', '#chCost svg [role="img"]', 0],
    ['chBackers', '#chBackers svg rect[role="img"]', 3]
  ];
  r.tips = {};
  for (const [id, sel, n] of charts) {
    await scrollCenter(page, '#' + id);
    if (sel) {
      const t = page.locator(sel).nth(n);
      const bb = await t.boundingBox();
      await page.mouse.move(bb.x + Math.min(bb.width * 0.35, 260), bb.y + bb.height / 2);
    } else {
      const bb = await page.locator('#chNoise svg').boundingBox();
      await page.mouse.move(bb.x + bb.width * 0.46, bb.y + bb.height * 0.5);
    }
    await sleep(200);
    r.tips[id] = await page.evaluate(() => { const t = document.getElementById('tip'); return t.classList.contains('on') ? t.textContent : null; });
    await shotUnion(page, path.join(OUT, key + '-chart-' + id + '-tip.png'), [page.locator('#' + id), page.locator('#tip')]);
    await page.mouse.move(1, 1); await sleep(80);
  }
  // keyboard tooltip on the noise chart
  await page.locator('#chNoise svg').focus(); await page.keyboard.press('ArrowRight'); await sleep(150);
  r.tips.noiseKey = await page.evaluate(() => { const t = document.getElementById('tip'); return t.classList.contains('on') ? t.textContent : null; });
  await page.locator('#chNoise svg').blur();
  // a twin table opened
  await scrollCenter(page, '#chCost');
  await page.click('#chCost details.twin summary'); await sleep(200);
  await page.locator('#chCost').screenshot({ path: path.join(OUT, key + '-chart-chCost-table.png') });
  await page.click('#chCost details.twin summary');

  // button demo, each state
  const demo = page.locator('.demo');
  await scrollCenter(page, '.demo');
  const dshot = async name => { await demo.screenshot({ path: path.join(OUT, key + '-demo-' + name + '.png') }); };
  r.demo = {};
  const rd = async k => { r.demo[k] = await page.textContent('#ringReadout'); };
  await page.click('[data-sit="normal"]'); await sleep(100);
  await scrollCenter(page, '.demo');
  await dshot('00-off'); await rd('off');
  await page.click('#btnPress'); await sleep(250); await dshot('01-medium'); await rd('medium');
  await page.click('#btnPress'); await sleep(250); await dshot('02-high'); await rd('high');
  await page.click('#btnPress'); await sleep(250); await dshot('03-low'); await rd('low');
  await page.click('#btnHold'); await sleep(250); await dshot('04-off-after-hold'); await rd('offHold');
  await page.click('[data-sit="hot"]'); await page.click('#btnPress'); await page.click('#btnHold'); await sleep(900);
  await dshot('05-hot-runon-breathing'); await rd('hot');
  await page.click('[data-sit="normal"]'); await page.click('#btnHold'); await page.click('#btnPress'); await page.click('#btnHold');
  await page.click('[data-sit="filter"]'); await page.click('#btnPress');
  await waitSeg(page, '--led-amber', 1500); await dshot('06-filter-amber'); await rd('filter');
  await page.click('#btnHold'); await page.click('[data-sit="lowbatt"]'); await page.click('#btnPress');
  r.demo.redSeen = await waitSeg(page, '--led-red', 5000); await dshot('07-battery-low-red'); await rd('lowbatt');
  await page.click('#btnHold'); await page.click('[data-sit="fault"]'); await page.click('#btnPress');
  await waitSeg(page, '--led-red', 2000); await dshot('08-sensor-fault'); await rd('fault');
  await page.click('#btnHold'); await page.click('[data-sit="fire"]');
  await waitSeg(page, '--led-red', 2000); await dshot('09-fire-stop'); await rd('fire');
  await page.click('[data-sit="charging"]'); await sleep(700); await dshot('10-charging'); await rd('charging');
  await page.click('[data-sit="normal"]');

  // hero callout marker hover
  await scrollCenter(page, '#heroImg');
  const mk = page.locator('.mk').nth(2);
  if (await mk.count()) { await mk.hover(); await sleep(150); await page.locator('#s2 .hero').screenshot({ path: path.join(OUT, key + '-hero-callout-hover.png') }); }
  r.markers = await page.locator('.mk').count();
  report[key] = r;
  console.log(key, JSON.stringify({ overflow: r.overflow, offenders: r.offenders.length, msgs: r.msgs, failed: r.failed.length, viewer: r.viewerState, anim: r.airflowAnimates, pause: r.pauseStops, unfilled: r.unfilled, fonts: r.fonts }));
  await ctx.close();
}

async function noWebGL(browser, report) {
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 900 } });
  const page = await ctx.newPage();
  await page.addInitScript(() => { const orig = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t) { if (/webgl/.test(t)) return null; return orig.apply(this, arguments); }; });
  await page.route('https://cdnjs.cloudflare.com/**', route => route.fulfill({ path: THREE_LOCAL, contentType: 'application/javascript' }));
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await scrollCenter(page, '#pv'); await sleep(1500);
  report.noWebGL = await page.evaluate(() => document.getElementById('pv').className + ' | ' + document.querySelector('#pv .pv-status').textContent);
  await shotUnion(page, path.join(OUT, 'nowebgl-viewer.png'), [page.locator('#s4 .ctrls').first(), page.locator('#pv')], 6);
  await ctx.close();
  const ctx2 = await browser.newContext({ viewport: { width: 1200, height: 900 } });
  const page2 = await ctx2.newPage();
  await page2.route('https://cdnjs.cloudflare.com/**', route => route.abort());
  await page2.goto(BASE, { waitUntil: 'networkidle' });
  await scrollCenter(page2, '#pv'); await sleep(1500);
  report.noLibrary = await page2.evaluate(() => document.getElementById('pv').className + ' | ' + document.querySelector('#pv .pv-status').textContent);
  await shotUnion(page2, path.join(OUT, 'nolibrary-viewer.png'), [page2.locator('#s4 .ctrls').first(), page2.locator('#pv')], 6);
  await ctx2.close();
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const rp = path.join(OUT, 'report.json');
  const report = fs.existsSync(rp) ? JSON.parse(fs.readFileSync(rp, 'utf8')) : {};
  for (const c of want) {
    try {
      if (c === 'nowebgl') await noWebGL(browser, report); else await mainPass(browser, c, report);
    } catch (e) { console.error(c, e.message); report[c + '-error'] = e.message; }
    fs.writeFileSync(rp, JSON.stringify(report, null, 1));
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
