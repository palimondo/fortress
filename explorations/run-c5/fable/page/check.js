// Checks the page "C5 by Fable" in Chromium at a phone's width, light and dark, as the walk-through's
// check.js checks its pages:
//   python3 -m http.server 8767 --directory explorations/run-c5/fable/page/site &
//   node explorations/run-c5/fable/page/check.js [URL of the page] [folder for the screenshots]
// The page's content is wrapped in the artifact service's document skeleton, as it is served once published.
// The page is opened at 390 px, light and dark, in each of the three notations (Typeset, Unicode, ASCII).
// It fails on a page that scrolls sideways, on a source line that gives more than one typeset line, on a
// block whose line numbers or links differ between the notations, on an SVG that holds a font or a style,
// on a script error and on a request that leaves the page. It checks that a first visit shows Typeset and
// that the choice holds over a reload, that the typeset code draws with the shared fonts, and that each
// section's Select button selects the section without its sources. It saves a screenshot of the page in
// each notation, light and dark; read some of them, since the script does not judge how the text looks.
// It needs Playwright (NODE_PATH, or /opt/node-tools/node_modules, or the global node_modules).
let pw;
for (const m of ['playwright', '/opt/node-tools/node_modules/playwright', '/opt/node22/lib/node_modules/playwright']) {
  try { pw = require(m); break; } catch (e) { /* next */ }
}
const { chromium } = pw;
const path = require('path');
const U = process.argv[2] || 'http://localhost:8767/index.html';
const SHOTS = process.argv[3] || '/tmp';
const FORMS = ['typeset', 'unicode', 'source'];
let failed = 0;
const ok = (c, m) => { if (!c) failed++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, colorScheme: 'light' });
  const p = await c.newPage();
  const origin = new URL(U).origin;
  const ext = [], errs = [];
  p.on('request', r => { if (!r.url().startsWith(origin) && !r.url().startsWith('data:')) ext.push(r.url()); });
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  // the page as the artifact service serves it: its content inside the service's document skeleton
  const SKELETON = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n';
  await c.route(U, async route => {
    const r = await route.fetch();
    await route.fulfill({ response: r, contentType: 'text/html; charset=utf-8', body: SKELETON + (await r.text()) + '\n</body></html>' });
  });
  await p.goto(U);
  ok(await p.evaluate(() => document.compatMode === 'CSS1Compat' && document.title === 'C5 by Fable'), 'the page is in standards mode inside the skeleton, titled C5 by Fable');
  ok(await p.evaluate(() => document.documentElement.getAttribute('data-notation')) === 'typeset', 'a first visit shows the typeset form');
  for (const scheme of ['light', 'dark']) {
    await p.emulateMedia({ colorScheme: scheme });
    for (const form of FORMS) {
      await p.click(`.notation button[data-n="${form}"]`);
      await p.evaluate(() => document.fonts.ready);
      const shown = await p.evaluate(() => document.documentElement.getAttribute('data-notation'));
      const w = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      // one source line is one typeset line: a long one scrolls sideways inside its box, the page does not.
      // A line holds at most one SVG, and a block has as many typeset lines as source lines.
      const split = await p.evaluate(() => Array.from(document.querySelectorAll('.fx.n3')).filter(fx => {
        const rows = Array.from(fx.querySelectorAll(':scope > .fx-r .l'));
        const lines = [fx.querySelector(':scope > .fx-s:not(.fx-u)'), fx.querySelector(':scope > .fx-u')].map(e => e.querySelectorAll('.l').length);
        return rows.length !== lines[0] || rows.length !== lines[1] || rows.some(l => l.querySelectorAll('svg').length > 1);
      }).length);
      // the block of the chosen notation is the one that shows, and it stays inside the page's column
      const wrong = await p.evaluate(f => Array.from(document.querySelectorAll('.fx.n3')).filter(fx => {
        const sel = { typeset: ':scope > .fx-r', unicode: ':scope > .fx-u', source: ':scope > .fx-s:not(.fx-u)' };
        const shownKids = Array.from(fx.children).filter(k => getComputedStyle(k).display !== 'none');
        return shownKids.length !== 1 || shownKids[0] !== fx.querySelector(sel[f]) || fx.getBoundingClientRect().right > window.innerWidth;
      }).length, form);
      // the code words of the notes show one form each
      const words = await p.evaluate(() => Array.from(document.querySelectorAll('.fc')).filter(w =>
        Array.from(w.children).filter(k => getComputedStyle(k).display !== 'none').length !== 1).length);
      ok(shown === form && w === 0 && split === 0 && wrong === 0 && words === 0,
         `${scheme} ${form}: no sideways scroll (${w}); blocks whose typeset lines are not one for each source line: ${split}; blocks that show another notation or overflow: ${wrong}; code words not in one form: ${words}`);
      await p.screenshot({ path: path.join(SHOTS, `c5-fable-${form}-${scheme}.png`), fullPage: true });
    }
  }
  await p.emulateMedia({ colorScheme: 'light' });
  // the three notations of a block hold the same line numbers with the same links
  const differ = await p.evaluate(() => Array.from(document.querySelectorAll('.fx.n3')).filter(fx => {
    const nums = e => Array.from(e.querySelectorAll('.ln a')).map(a => a.textContent + ' ' + a.getAttribute('href')).join('|');
    const three = [fx.querySelector(':scope > .fx-r'), fx.querySelector(':scope > .fx-s:not(.fx-u)'), fx.querySelector(':scope > .fx-u')].map(nums);
    return three[0] !== three[1] || three[1] !== three[2];
  }).length);
  const blocks = await p.locator('.fx.n3').count();
  const lines = await p.locator('.fx.n3 > .fx-r .l').count();
  const held = await p.evaluate(() => /@font-face|<style/.test(Array.from(document.querySelectorAll('.page svg')).map(s => s.innerHTML).join('')));
  ok(differ === 0 && !held, `${blocks} blocks, ${lines} lines, each block with the same line numbers and links in the three notations; no SVG holds a font or a style`);
  // the typeset code draws with the shared fonts: every family that an SVG's text names has a piece loaded
  await p.click('.notation button[data-n="typeset"]');
  for (let y = 0; y < 30000; y += 700) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(30); }
  const fonts = await p.evaluate(async () => {
    await document.fonts.ready;
    const loaded = Array.from(document.fonts).filter(x => x.status === 'loaded');
    const named = new Set(Array.from(document.querySelectorAll('.fx-r svg text')).map(t => getComputedStyle(t).fontFamily.replace(/"/g, '')));
    const have = new Set(loaded.map(x => x.family.replace(/"/g, '')));
    return { pieces: loaded.length, named: Array.from(named).sort(), lacking: Array.from(named).filter(f => !have.has(f)) };
  });
  ok(fonts.pieces > 0 && fonts.lacking.length === 0, `the typeset code draws with the shared fonts: ${fonts.pieces} pieces loaded for ${fonts.named.join(' ')}` + (fonts.lacking.length ? '; none loaded for ' + fonts.lacking.join(' ') : ''));
  // the choice holds over a reload
  await p.click('.notation button[data-n="unicode"]');
  await p.reload();
  const again = await p.evaluate(() => [document.documentElement.getAttribute('data-notation'), document.querySelector('.notation button[aria-pressed="true"]').getAttribute('data-n')].join(' '));
  ok(again === 'unicode unicode', 'the choice holds over a reload: ' + again);
  await p.click('.notation button[data-n="typeset"]');
  const gutter = await p.evaluate(() => document.querySelector('.page').getBoundingClientRect().left);
  ok(gutter === 16, 'gutter 16px: ' + gutter);
  // Select: one button beside each section's heading; it selects the section, not its sources
  const secs = await p.locator('section.part').count();
  const buttons = await p.locator('section.part > h2 > button.sel').count();
  ok(secs > 0 && buttons === secs, `a Select button beside each section's heading: ${buttons} of ${secs}`);
  let bad = [];
  for (let i = 0; i < secs; i++) {
    await p.locator('section.part > h2 > button.sel').nth(i).click();
    const r = await p.evaluate(i => {
      const sec = document.querySelectorAll('section.part')[i], s = window.getSelection().toString();
      const title = sec.querySelector('h2').textContent.replace(/\s+/g, ' ').trim();
      const refs = sec.querySelector('.refs');
      return { len: s.length, head: s.replace(/\s+/g, ' ').trim().startsWith(title.slice(0, 12)), button: /Select/.test(s),
               refs: refs ? s.includes(refs.textContent.trim().slice(8, 60)) : false };
    }, i);
    if (r.len < 80 || !r.head || r.button || r.refs) bad.push(i + ':' + JSON.stringify(r));
  }
  ok(bad.length === 0, 'each Select selects its section from the heading, with no button text and without its sources' + (bad.length ? ': ' + bad.join(' ') : ''));
  ok(ext.length === 0, 'no request leaves the page: ' + ext.slice(0, 3).join(' '));
  ok(errs.length === 0, 'no script error: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(failed ? `FAILED: ${failed}` : 'ALL PASS');
  process.exit(failed ? 1 : 0);
})();
