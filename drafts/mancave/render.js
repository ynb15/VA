const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file:///home/user/VA/drafts/mancave/content.html', { waitUntil: 'networkidle' });
  await p.waitForTimeout(1500);
  await p.pdf({ path: '/home/user/VA/drafts/mancave/YNB-Content-Piece.pdf',
                format: 'A4', printBackground: true });
  await b.close();
})();
