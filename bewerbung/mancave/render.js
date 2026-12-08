const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const f = process.argv[2];
  await p.goto('file://' + f, { waitUntil: 'networkidle' });
  await p.waitForTimeout(1500);
  await p.pdf({ path: f.replace('.html', '.pdf'), format: 'A4', printBackground: true });
  await p.setViewportSize({ width: 794, height: 1123 });
  await p.screenshot({ path: f.replace('.html', '.png'), fullPage: false });
  await b.close();
})();
