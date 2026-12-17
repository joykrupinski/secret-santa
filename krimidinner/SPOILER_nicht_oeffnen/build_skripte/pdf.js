const { chromium } = require('playwright');
(async () => {
  const [,, inFile, outFile] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inFile, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const over = await page.evaluate(() => {
    const res = [];
    document.querySelectorAll('section.page').forEach((s, i) => {
      const c = s.querySelector('.content');
      if (c && c.scrollHeight > c.clientHeight + 1) res.push(`p${i + 1} ${s.dataset.label}: +${c.scrollHeight - c.clientHeight}px`);
      if (c) s.dataset.free = c.clientHeight - c.scrollHeight;
    });
    const free = [...document.querySelectorAll('section.page')].map((s, i) => `p${i + 1}:${s.dataset.free}`);
    return { res, free, n: document.querySelectorAll('section.page').length };
  });
  console.log('pages(html):', over.n);
  console.log('OVERFLOW:', over.res.length ? over.res.join('\n') : 'none');
  console.log('free px:', over.free.join(' '));
  await page.pdf({ path: outFile, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
})();
