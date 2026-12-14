// Optional project adapter. Supply a reviewed local Playwright installation.
import { chromium, firefox, webkit } from 'playwright';
import { strict as assert } from 'node:assert';
import { mkdir } from 'node:fs/promises';
import { join } from 'node:path';

const target = new URL(process.argv[2]);
assert.equal(target.protocol, 'http:');
assert.ok(['127.0.0.1', 'localhost', '[::1]'].includes(target.hostname));
assert.ok(!target.username && !target.password);
const folder = process.argv[3] || '.local-reports/browser';
await mkdir(folder, { recursive: true });
const engine = process.env.ENGINE || 'chromium';
const choice = new Map(Object.entries({ chromium, firefox, webkit })).get(engine);
assert.ok(choice, 'Unknown browser engine');
const executablePath = process.env[engine.toUpperCase() + '_PATH'];
const browser = await choice.launch(executablePath ? { executablePath } : {});
try {
  for (const width of [320, 390, 768, 1024, 1440]) {
    const page = await browser.newPage({ viewport: { width, height: 900 },
      reducedMotion: 'reduce', colorScheme: 'light', serviceWorkers: 'block' });
    const errors = [];
    page.setDefaultTimeout(8000);
    page.on('pageerror', () => errors.push('page error'));
    page.on('console', m => { if (m.type() === 'error') errors.push('console error'); });
    page.on('response', r => { if (r.status() >= 400) errors.push('HTTP ' + r.status()); });
    await page.route('**/*', route => new URL(route.request().url()).origin === target.origin
      ? route.continue() : route.abort());
    await page.goto(target.href);
    await page.getByRole('main').waitFor();
    await page.evaluate(() => document.fonts.ready);
    assert.equal(await page.getByRole('heading', { level: 1 }).count(), 1);
    if (process.env.AXE_PATH) await page.addScriptTag({ path: process.env.AXE_PATH });
    async function capture(state) {
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      if (process.env.AXE_PATH) {
        const issues = await page.evaluate(async () => (await window.axe.run({
          runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
        })).violations.map(item => item.id));
        assert.deepEqual(issues, []);
      }
      await page.screenshot({ path: join(folder, engine + '-' + width + '-' + state + '.png'),
        fullPage: true, animations: 'disabled' });
    }
    await capture('initial');
    // Replace this journey with the application's real user flow.
    await page.keyboard.press('Tab');
    assert.ok(await page.getByRole('link', { name: 'Skip to reading list' })
      .evaluate(el => el === document.activeElement));
    await page.keyboard.press('Enter');
    assert.ok(await page.getByRole('main').evaluate(el => el === document.activeElement));
    await page.getByLabel('Topic').selectOption('Design');
    assert.equal(await page.getByRole('article').count(), 1);
    assert.equal(await page.getByRole('status').innerText(), '1 guide');
    await page.getByRole('button', { name: 'Dark mode' }).click();
    assert.equal(await page.locator('html').getAttribute('data-theme'), 'dark');
    await capture('filtered-dark');
    assert.deepEqual(errors, []);
    await page.close();
    console.log(engine, width, 'PASS', process.env.AXE_PATH ? 'axe enabled' : 'axe NOT VERIFIED');
  }
} finally {
  await browser.close();
}
