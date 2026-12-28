// node tools/regress/ratings.js style.css — живые страницы без входа и сохранения стилей.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const launch = require('../browser');
const css = fs.readFileSync(process.argv[2], 'utf8');

async function check(browser, domain, width) {
  const phone = width === 390;
  const page = await browser.newPage({
    viewport: { width, height: phone ? 844 : 950 }, isMobile: phone, hasTouch: phone,
    reducedMotion: 'no-preference'
  });
  try {
    const response = await page.goto(`https://shikimori.${domain}/animes/1-cowboy-bebop`,
      { waitUntil: 'domcontentloaded' });
    assert.equal(response.status(), 200);
    await page.locator('#rates_scores_stats .line .bar').first().waitFor({ state: 'attached' });
    await page.evaluate(css => {
      const style = document.querySelector('#custom_css') || document.head.appendChild(document.createElement('style'));
      style.textContent = css;
    }, css);
    const animations = () => page.evaluate(() => ['scores', 'statuses'].map(type => {
      const bars = document.querySelectorAll(`#rates_${type}_stats .line .bar`);
      return [...new Set(Array.from(bars, bar => getComputedStyle(bar).animationName))];
    }));
    const active = [['shiki-score-bar'], ['shiki-score-bar']];
    const idle = [['none'], ['none']];
    assert.deepEqual(await animations(), active);
    await page.evaluate(() => document.documentElement.setAttribute('data-turbolinks-preview', ''));
    assert.deepEqual(await animations(), idle);
    await page.evaluate(() => document.documentElement.removeAttribute('data-turbolinks-preview'));
    assert.deepEqual(await animations(), active);
    await page.emulateMedia({ reducedMotion: 'reduce' });
    assert.deepEqual(await animations(), idle);
    if (domain === 'rip') {
      const buttons = page.locator('.b-scores_stats-view');
      assert.equal(await buttons.count(), 4);
      if (phone) await page.locator('.menu-toggler .toggler').click();
      const toggle = page.locator('.b-scores_stats-unknown');
      await toggle.waitFor({ state: 'attached' });
      assert.equal(await toggle.isVisible(), false);
      await page.locator('.b-scores_stats-view.is-age').click({ timeout: 8000 });
      await toggle.waitFor({ state: 'visible', timeout: 8000 });
      await buttons.first().click();
      await toggle.waitFor({ state: 'hidden', timeout: 8000 });
      await page.locator('#rates_scores_stats .line').last().waitFor({ state: 'visible' });
      const gap = await page.evaluate(() => {
        const lines = document.querySelectorAll('#rates_scores_stats .line');
        return document.querySelector('.b-scores_stats-views').getBoundingClientRect().top -
          lines[lines.length - 1].getBoundingClientRect().bottom;
      });
      assert.ok(gap >= 0, `Кнопки перекрывают оценки на ${-gap}px`);
    }
    console.log(`.${domain} ${width}: ok`);
  } finally {
    await page.close();
  }
}

(async () => {
  const browser = await launch();
  try {
    for (const width of [1280, 820, 390]) {
      await Promise.all(['io', 'rip'].map(domain => check(browser, domain, width)));
    }
  } finally {
    await browser.close();
  }
})();
