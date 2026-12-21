// Renders the icon sheet and the previews: node shot.js icons | previews
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch(), f = n => 'file://' + path.resolve('build', n);
  if (process.argv[2] === 'icons') {
    const m = JSON.parse(fs.readFileSync('build/icons.json'));
    const p = await b.newPage({ viewport: { width: m.w, height: m.h } });
    await p.goto(f('icons.html')); await p.screenshot({ path: 'build/icons.png', omitBackground: true });
  } else for (const v of ['light', 'dark', 'amoled']) {
    const p = await b.newPage({ viewport: { width: 1200, height: 836 }, deviceScaleFactor: 2 });
    await p.goto(f(v + '.html')); await p.screenshot({ path: `previews/${v}.png` });
  }
  await b.close();
})();
