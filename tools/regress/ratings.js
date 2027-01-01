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
      const pie = page.locator('.b-scores_stats-view.is-pie');
      await pie.click();
      await page.locator('.b-scores_stats-pie:not(.is-loading) .donut svg').waitFor();
      // Задерживаем ответ, чтобы проверить старую легенду после смены сетки.
      const pattern = '**/scores_stats*';
      let release;
      const gate = new Promise(resolve => { release = resolve; });
      const held = [];
      const hold = route => {
        const wait = gate.then(() => route.continue());
        held.push(wait);
        return wait;
      };
      await page.route(pattern, hold);
      try {
        const request = page.waitForRequest(pattern, { timeout: 8000 });
        await page.locator('.b-scores_stats-view.is-age').click({ timeout: 8000 });
        await request;
        const loading = page.locator('.b-scores_stats-pie.is-loading');
        await loading.waitFor({ timeout: 5000 });
        const gap = await loading.evaluate(el =>
          el.clientHeight - el.querySelector('.b-scores_pie').offsetHeight);
        assert.ok(gap >= 0, `При загрузке возраста обрезано ${-gap}px диаграммы`);
        // Если перейти на пол до ответа, старая легенда всё ещё содержит 10 строк.
        await page.locator('.b-scores_stats-view.is-sex').click();
        await page.locator('.b-scores_stats-view.is-sex.is-active').waitFor();
        const sexGap = await loading.evaluate(el =>
          el.clientHeight - el.querySelector('.b-scores_pie').offsetHeight);
        assert.ok(sexGap >= 0, `При загрузке пола обрезано ${-sexGap}px диаграммы`);
      } finally {
        release();
        await Promise.all(held);
        await page.unroute(pattern, hold);
      }
      await page.locator('.b-scores_stats-pie:not(.is-loading) .donut svg').waitFor();
      await page.locator('.b-scores_stats-view.is-age').click();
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
      await page.emulateMedia({ reducedMotion: 'no-preference' });
      await pie.click();
      await page.locator('.b-scores_stats-pie .donut svg').waitFor();
      await pie.evaluate(el => Promise.all(el.closest('.b-scores_stats')
        .getAnimations({ subtree: true }).filter(a => a.effect.getTiming().iterations !== Infinity)
        .map(a => a.finished.catch(() => {}))));
      const box = await pie.boundingBox();
      await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
      await page.mouse.down();
      await page.waitForTimeout(120);
      assert.ok((await pie.boundingBox()).width < box.width);
      await page.mouse.up();
      const widths = await pie.evaluate(async el => {
        const samples = [], start = performance.now();
        do {
          await new Promise(requestAnimationFrame);
          samples.push(el.getBoundingClientRect().width);
        } while (performance.now() - start < 360);
        return samples;
      });
      assert.ok(widths.every((w, i) => w <= box.width + .01 && (!i || w >= widths[i - 1] - .01)));
      assert.deepEqual(await pie.boundingBox(), box);
      assert.equal(await pie.getAttribute('aria-pressed'), 'true');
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
