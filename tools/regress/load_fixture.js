// setContent на about:blank даёт origin null: .io блокирует шрифты и значки.
// Отдаём сохранённый HTML локально в новом контексте с адресом его сайта.
module.exports = async function loadFixture(page, html, waitUntil = 'load') {
  const domain = html.match(/<base\b[^>]*\bhref=["']https:\/\/shikimori\.(io|rip)\//i)?.[1];
  if (domain) {
    const url = `https://shikimori.${domain}/__shiki_glass_fixture__`;
    await page.route(url, route => route.fulfill({
      contentType: 'text/html; charset=utf-8', body: html,
      headers: { 'Content-Security-Policy': "script-src 'none'; frame-src 'none'; form-action 'none'" }
    }));
    await page.goto(url, { waitUntil, timeout: 60000 });
  } else {
    await page.setContent(html, { waitUntil, timeout: 60000 });
  }
  await page.waitForFunction(() => Array.from(document.querySelectorAll('link[rel="stylesheet"]'))
    .every(link => link.disabled || link.sheet), null, { timeout: 30000 });
  await page.evaluate(() => document.fonts.ready);
};
