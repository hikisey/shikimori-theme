// Общий запуск для быстрых проверок и регрессии. Без системного Chrome
// Playwright использует свой Chromium, установленный через playwright-core.
const fs = require('node:fs');
const pw = require('playwright-core');

module.exports = function launch(engine = 'chromium', args = []) {
  if (engine === 'webkit') return pw.webkit.launch();
  if (engine !== 'chromium') throw new Error(`Неизвестный движок: ${engine}`);
  const executablePath = process.env.CHROME_PATH ||
    ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => fs.existsSync(p));
  return pw.chromium.launch({ executablePath, args });
};
