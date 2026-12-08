const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file:///home/user/VA/drafts/mancave/content.html', { waitUntil: 'load' });
  await p.pdf({ path: '/home/user/VA/drafts/mancave/Yannick Bernard - Content Piece.pdf',
                format: 'A4', printBackground: true });
  await b.close();
})();
