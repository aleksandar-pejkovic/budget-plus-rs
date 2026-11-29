import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import { readdir } from 'node:fs/promises';
const folders = await readdir(new URL('../..', import.meta.url), { withFileTypes: true });
const pages = ['/', ...folders.filter(f => f.isDirectory() && /^(iskra-|izvrsenje-|knjizenje-|obrazac-|oris-|osnovna-|rucni-|spiri-|uplate-|zatvaranje-)/.test(f.name)).map(f => `/${f.name}/`)];
if (pages.length !== 12) throw new Error(`Expected 12 public pages, found ${pages.length}`);

test.beforeEach(async ({ page }) => {
  await page.route(/google-analytics|googletagmanager|challenges.cloudflare.com/, route => route.abort());
});

test('introduction and contact choices are visible on the first screen', async ({ page }) => {
  for (const [width, height] of [[1366, 768], [1440, 900], [360, 800], [390, 844]]) {
    await page.setViewportSize({ width, height });
    await page.goto('/');
    await page.evaluate(() => document.fonts.ready);
    await expect(page.locator('.hero h1')).toHaveText(/Završite knjiženje\s*ranije\./);
    await expect(page.locator('.hero-intro')).toContainText('Budžet+ priprema nalog.');
    for (const selector of ['.hero h1', '.hero-intro', '.hero .btn.primary', '.hero .text-link', '.hero-phone a']) {
      const box = await page.locator(selector).boundingBox();
      expect(box.y, `${width}: ${selector} starts on screen`).toBeGreaterThanOrEqual(0);
      expect(box.y + box.height, `${width}: ${selector} fits on screen`).toBeLessThanOrEqual(height);
    }
    await page.screenshot({ path: `.cache/screens/first-screen-${width}.png` });
  }
});

test('mobile presentation link shows the first field before alternative contacts', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  for (const [width, height] of [[360, 800], [390, 844]]) {
    await page.setViewportSize({ width, height });
    await page.goto('/');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('.hero .text-link').click();
    await expect(page).toHaveURL(/#kontakt$/);
    await expect(page.locator('#contact-name')).toBeInViewport({ ratio: 1 });
    const form = await page.locator('#contact-form').boundingBox();
    const contacts = await page.locator('.contact-direct').boundingBox();
    expect(contacts.y).toBeGreaterThanOrEqual(form.y + form.height);
    await page.screenshot({ path: `.cache/screens/contact-mobile-${width}.png` });
  }
});

for (const width of [360, 390, 768, 1024, 1440]) {
  test(`all pages fit at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 960 });
    for (const path of pages) {
      await page.goto(path);
      await expect(page.locator('h1')).toHaveCount(1);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), path).toBeTruthy();
      if (width === 1440 || width === 390) await page.screenshot({ path: `.cache/screens/${width}-${path.replaceAll('/', '') || 'home'}.png`, fullPage: true });
    }
  });
}
test('all pages pass automated WCAG A/AA checks', async ({ page }) => {
  for (const path of pages) {
    await page.goto(path);
    const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa']).analyze();
    expect(result.violations, path).toEqual([]);
  }
});
test('mobile menu, image dialog and solution links work with keyboard', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  const menu = page.getByRole('button', { name: 'Meni' });
  await menu.click(); await expect(menu).toHaveAttribute('aria-expanded', 'true');
  await page.keyboard.press('Escape'); await expect(menu).toBeFocused(); await expect(menu).toHaveAttribute('aria-expanded', 'false');
  const example = page.locator('.hero-journal .zoom-image');
  await example.focus(); await page.keyboard.press('Enter');
  const dialog = page.getByRole('dialog');
  await expect(dialog).toBeVisible();
  await expect(dialog.locator('img')).toHaveAttribute('src', /demo-spiri-izvod\.png$/);
  await page.keyboard.press('Escape');
  await expect(dialog).not.toBeVisible(); await expect(example).toBeFocused();
  await page.goto('/spiri-izvodi-skole/');
  const advanceLink = page.locator('#avansi > .text-link');
  await advanceLink.focus(); await page.keyboard.press('Enter');
  await expect(page).toHaveURL(/knjizenje-e-faktura-za-skole\/#avansi$/);
  await expect(page.locator('#avansi')).toBeInViewport();
  await page.locator('.related-links a[href="../spiri-izvodi-skole/"]').click();
  await expect(page).toHaveURL(/spiri-izvodi-skole\/$/);
  await page.locator('.landing-cta a').click();
  await expect(page).toHaveURL(/\?tema=spiri-izvodi-skole#kontakt$/);
  await expect(page.locator('#contact-form')).toBeVisible();
});
test('form validation, accepted submission, retry and mode switch', async ({ page }) => {
  await page.route('**/assets/contact-config.js', route => route.fulfill({ contentType: 'application/javascript', body: "window.BUDZET_CONTACT={endpoint:'https://api.budzetplus.rs/contact',sitekey:'test'};" }));
  await page.route('https://challenges.cloudflare.com/**', route => route.fulfill({ contentType: 'application/javascript', body: "window.turnstile={render:(s,o)=>{window.testWidget=o;o.callback('fresh');return 'widget';},reset:()=>window.testWidget.callback('fresh')};window.budzetTurnstileReady();" }));
  let calls = 0; let success = false;
  await page.route('https://api.budzetplus.rs/contact', async route => {
    calls++; const data = route.request().postDataJSON(); expect(data.jbkjs).toBe('00123');
    await route.fulfill({ status: success ? 200 : 503, contentType: 'application/json', body: JSON.stringify({ ok: success }) });
  });
  await page.goto('/#kontakt');
  const form = page.locator('#contact-form');
  await form.getByRole('button', { name: 'Prijavite se za prezentaciju' }).click();
  await expect(page.locator('#contact-name')).toHaveAttribute('aria-invalid', 'true'); expect(calls).toBe(0);
  await page.locator('#contact-name').fill('Demo korisnik'); await page.locator('#contact-org').fill('Demo škola');
  await page.locator('#contact-jbkjs').fill('00123'); await page.locator('#contact-email').fill('demo@example.com');
  await page.locator('#contact-message').fill('Sačuvana napomena');
  await form.getByRole('button', { name: 'Prijavite se za prezentaciju' }).click();
  await expect(form.locator('.form-feedback')).toHaveAttribute('data-state', 'error');
  await expect(page.locator('#contact-message')).toHaveValue('Sačuvana napomena');
  await page.locator('.form-mode-switch').click(); await expect(page.locator('#contact-message')).toHaveValue('Sačuvana napomena');
  success = true; await form.getByRole('button', { name: 'Pošaljite pitanje' }).click();
  await expect(form.locator('.form-feedback')).toHaveAttribute('data-state', 'success');
  expect(calls).toBe(2); await expect(page.locator('#contact-email')).toHaveValue('');
});

test('local preview validates without contacting production or Turnstile', async ({ page }) => {
  const requests = [];
  page.on('request', request => {
    if (/workers\.dev|challenges\.cloudflare\.com/.test(request.url())) requests.push(request.url());
  });
  await page.goto('/#kontakt');
  const form = page.locator('#contact-form');
  await expect(form.locator('.form-feedback')).toContainText('Lokalni pregled');
  await page.locator('#contact-name').fill('Demo korisnik');
  await page.locator('#contact-org').fill('Demo škola');
  await page.locator('#contact-jbkjs').fill('00123');
  await page.locator('#contact-email').fill('demo@example.com');
  await form.getByRole('button', { name: 'Prijavite se za prezentaciju' }).click();
  await expect(form.locator('.form-feedback')).toContainText('Podaci su ispravni.');
  await expect(page.locator('#contact-email')).toHaveValue('demo@example.com');
  expect(requests).toEqual([]);
});

test('removed overview is absent from pages, links and sitemap', async ({ page }) => {
  expect(folders.some(f => f.name === 'program-za-racunovodstvo-skola')).toBe(false);
  expect((await page.request.get('/program-za-racunovodstvo-skola/')).status()).toBe(404);
  for (const path of pages) {
    await page.goto(path);
    await expect(page.locator('a[href*="program-za-racunovodstvo-skola"]')).toHaveCount(0);
  }
  expect(await (await page.request.get('/sitemap.xml')).text()).not.toContain('program-za-racunovodstvo-skola');
});

for (const width of [360, 1440]) {
  test(`homepage examples switch and open the matching procedures at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('/');
    const cta = page.getByRole('link', { name: 'Pogledajte kako se knjiži' });
    await cta.click();
    await expect(page).toHaveURL(/#svakodnevni-poslovi$/);
    await expect(page.getByRole('heading', { name: 'Šta danas imate da završite?' })).toBeInViewport();

    const workflows = [
      ['spiri', 'SPIRI izvod', 'spiri-izvodi-skole', 'Budžet+ proknjiži stavke izvoda.'],
      ['fakture', 'E-fakture', 'knjizenje-e-faktura-za-skole', 'Budžet+ knjiži odabrane fakture u nalog.'],
      ['godina', 'Zatvaranje poslovne godine', 'zatvaranje-poslovne-godine', 'Budžet+ pripremi završna knjiženja.'],
    ];
    const first = page.getByRole('radio', { name: 'SPIRI izvod', exact: true });
    await expect(first).toBeChecked();
    await first.focus();
    await page.keyboard.press('ArrowRight');
    await expect(page.getByRole('radio', { name: 'E-fakture', exact: true })).toBeChecked();
    await expect(page.locator('#steps-fakture')).toBeVisible();

    for (const [key, label, slug, result] of workflows) {
      await page.locator(`label[for="workflow-${key}"]`).click();
      await expect(page.getByRole('radio', { name: label, exact: true })).toBeChecked();
      const panel = page.locator(`#steps-${key}`);
      await expect(panel).toBeVisible();
      await expect(panel.getByRole('listitem')).toHaveCount(3);
      await expect(panel).toContainText(result);
      if (key === 'spiri') {
        await expect(panel).not.toContainText(/period/i);
        await expect(panel).toContainText('Kliknite na „Proknjiži“.');
      }
      if (key === 'godina') await expect(panel).toContainText('Kliknite da pokrenete zatvaranje.');
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
      for (const [other] of workflows.filter(([candidate]) => candidate !== key)) {
        await expect(page.locator(`#steps-${other}`)).toBeHidden();
      }
      await panel.getByRole('link').click();
      await expect(page).toHaveURL(`/${slug}/#postupak`);
      await expect(page.locator('#postupak')).toBeInViewport();
      await page.goto('/#svakodnevni-poslovi');
    }
  });
}

test('homepage runs the real SPIRI example once, then leaves zoom and replay available', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 820 });
  await page.emulateMedia({ reducedMotion: 'no-preference' });
  await page.goto('/');
  const demo = page.locator('#primer-knjizenja');
  const overlay = demo.locator('.hero-demo-overlay');
  await demo.scrollIntoViewIfNeeded();
  await expect(overlay).toHaveAttribute('data-phase', 'izvod');
  await expect(overlay).toHaveAttribute('data-phase', 'klik');
  await expect(overlay).toHaveAttribute('data-phase', 'nalog');
  await expect(overlay).toBeHidden();
  await expect(demo.getByRole('link', { name: /ceo prikaz naloga/ })).toBeVisible();
  await demo.getByRole('button', { name: 'Pogledajte ponovo' }).click();
  await expect(overlay).toHaveAttribute('data-phase', 'izvod');
  await demo.getByRole('button', { name: 'Zaustavite prikaz' }).click();
  await expect(overlay).toBeHidden();
  await demo.getByRole('link', { name: /ceo prikaz naloga/ }).click();
  await expect(page.getByRole('dialog')).toBeVisible();
});

test('homepage leaves a static journal when motion is reduced or JavaScript is off', async ({ browser, baseURL }) => {
  for (const opts of [{ reducedMotion: 'reduce' }, { javaScriptEnabled: false }]) {
    const context = await browser.newContext({ ...opts, baseURL });
    try {
      const page = await context.newPage();
      await page.goto('/');
      const demo = page.locator('#primer-knjizenja');
      await expect(demo.locator('.hero-demo-overlay')).toBeHidden();
      await expect(demo.locator('.hero-demo-replay')).toBeHidden();
      const link = demo.getByRole('link', { name: /ceo prikaz naloga/ });
      await expect(link).toBeVisible();
      await expect(link).toHaveAttribute('href', 'assets/img/demo-spiri-izvod.png');
    } finally {
      await context.close();
    }
  }
});
