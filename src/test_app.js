const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + process.argv[2]);
  await p.waitForTimeout(800);
  await p.screenshot({ path: 'shot_start.png' });
  const res = await p.evaluate(() => {
    const kb = window.__kb, out = { runs: 0, short: {}, viol: [] };
    const combos = [];
    for (const theme of ['full','upper','lower','kneelfull'])
      for (const level of [1,2,3])
        for (const tg of [[], ['glutes'], ['biceps','triceps'], ['obliques','abs'], ['chest'], ['calves']]) {
          kb.S.kneeling = theme === 'kneelfull'; kb.S.theme = theme === 'kneelfull' ? 'full' : theme; kb.S.level = level; kb.S.targets = new Set(tg); kb.setMode(tg.length ? 'builder' : 'auto');
          for (let i = 0; i < 15; i++) {
            kb.generate(); out.runs++;
            const c = kb.current;
            const k = theme + '/' + level + '/' + tg.join('+');
            if (c.items.length < kb.S.moves) out.short[k] = (out.short[k] || 0) + 1;
            const ids = c.items.flatMap(it => it.steps.map(s => s.move));
            if (new Set(ids).size !== ids.length) out.viol.push('dup ' + k);
            const grip = c.picks.reduce((a, p) => a + p.info.grip, 0);
            if (grip > 5) out.viol.push('grip ' + k);
            if (theme === 'upper' && c.picks.some(p => p.info.regions.has('lower'))) out.viol.push('upper-lower ' + k);
            if (tg.length && i === 0 && level === 2 && theme === 'full') combos.push(k + ': ' + c.items.map(it => it.steps.map(s => s.move).join('>')).join(' | '));
            combos.length;
          }
        }
    out.samples = combos;
    kb.S.kneeling = false; kb.S.theme = 'full'; kb.S.level = 2; kb.S.targets = new Set(); kb.setMode('auto');
    out.full = [0,1,2].map(() => { kb.generate(); return kb.current.items.map(it => it.steps.map(s => s.move).join('>')).join(' | '); });
    return out;
  });
  console.log(JSON.stringify(res, null, 1));
  console.log('errors', errs);
  await p.reload(); await p.waitForTimeout(500); await p.click('#m-auto'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'shot_auto.png' });
  await p.click('#m-builder'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'shot_builder_empty.png' });
  await p.click('#mchips [data-m="glutes"]'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'shot_build.png', fullPage: true });
  await p.evaluate(() => { location.hash = '#moves'; });
  await p.waitForTimeout(300);
  await p.screenshot({ path: 'shot_moves.png' });
  await p.evaluate(() => { location.hash = '#build'; });
  await p.click('#go'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'shot_timer.png' });
  await b.close();
})();
