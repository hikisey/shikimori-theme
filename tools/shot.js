// node tools/shot.js <saved.html> <style.css> <out.png> [pc|phone] [chromium|webkit]
// webkit — движок Safari (Playwright WebKit): не настоящий iPhone, но та же отрисовка.
// Скриншот сохранённой страницы Шикимори с собранной темой. Скрипты страницы
// вырезаются, сохранённый <base> определяет сайт (.io или .rip).
const fs = require('fs');
const launch = require('./browser');
const loadFixture = require('./regress/load_fixture');
const [page, style, out, dev = 'pc', engine = 'chromium'] = process.argv.slice(2);
(async () => {
  let html = fs.readFileSync(page, 'utf8')
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/g, '')
    .replace(/<style[^>]*id="custom_css"[^>]*>[\s\S]*?<\/style>/g, '');
  if (!/<base /.test(html)) html = html.replace('<head>', '<head><base href="https://shikimori.io/">');
  if (!html.includes('</head>')) throw new Error('В HTML нет </head>');
  html = html.replace('</head>', () => '<style id="custom_css">' + fs.readFileSync(style, 'utf8') + '</style></head>');
  const b = await launch(engine);
  const ctx = dev === 'phone'
    ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: engine !== 'webkit' ? true : undefined, hasTouch: true }
    : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 };
  const p = await (await b.newContext(ctx)).newPage();
  // Не ждём все картинки в длинной ленте, но без CSS сайта скриншот бесполезен.
  await loadFixture(p, html, 'domcontentloaded');
  await p.waitForTimeout(1500);
  await p.screenshot({ path: out, animations: 'disabled' });
  await b.close();
  console.log('скриншот:', out);
})();
