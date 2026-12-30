const { chromium } = require('playwright');
(async () => {
  const [,, inFile, outFile] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inFile, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const r = await page.evaluate(() => {
    const res = [];
    const secs = [...document.querySelectorAll('section.page, section.kpage')];
    secs.forEach((s, i) => {
      const c = s.querySelector('.content');
      if (c && c.scrollHeight > c.clientHeight + 1) res.push(`Seite ${i + 1} (${s.dataset.label || ''}): ${c.scrollHeight - c.clientHeight}px zu viel`);
    });
    return { res, n: secs.length };
  });
  console.log('Seiten:', r.n);
  console.log('OVERFLOW:', r.res.length ? '\n' + r.res.join('\n') : 'none');
  await page.pdf({ path: outFile, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
})();
