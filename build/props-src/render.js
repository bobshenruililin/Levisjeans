
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [name, html, out, prev] of jobs) {
    await p.goto('file://' + html, { waitUntil: 'load' });
    await p.waitForTimeout(300);
    await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
