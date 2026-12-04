/* Browser checks of a built course. Readers need neither Node nor Playwright.
 *
 *   node verification/check_page.cjs [SITE_DIR] [OUTPUT_DIR]
 *
 * SITE_DIR defaults to the course directory (build.py writes in place); results and screenshots
 * go to OUTPUT_DIR (default: verification/). Set PLAYWRIGHT_MODULE to a playwright or
 * playwright-core package path and CHROMIUM_EXECUTABLE to an installed Chromium when needed.
 * Pages open from file:// with networking disabled, the way readers open a delivered course.
 */
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const fs = require('fs');
const path = require('path');
const {pathToFileURL} = require('url');

const site = path.resolve(process.argv[2] || path.join(__dirname, '..'));
const out = path.resolve(process.argv[3] || __dirname);
const base = pathToFileURL(path.join(site, 'index.html'));

(async () => {
  const browser = await chromium.launch({headless: true, executablePath: process.env.CHROMIUM_EXECUTABLE || undefined});
  const report = {site, checks: [], pages: []};
  const errors = [], failed = [];
  const check = (ok, name, detail) => {
    report.checks.push(detail === undefined ? {name, ok: Boolean(ok)} : {name, ok: Boolean(ok), detail});
    if (!ok) console.error('FAIL', name, detail === undefined ? '' : JSON.stringify(detail));
  };
  try {
    const context = await browser.newContext({viewport: {width: 1440, height: 1000}, deviceScaleFactor: 1});
    await context.setOffline(true);
    const page = await context.newPage();
    page.on('pageerror', error => errors.push(error.message));
    page.on('requestfailed', request => {
      // Leaving a page cancels its pending lazy images and videos (net::ERR_ABORTED). Missing files
      // fail with another reason and still count.
      const reason = (request.failure() || {}).errorText || 'failed';
      if (reason !== 'net::ERR_ABORTED') failed.push(`${request.url()} (${reason})`);
    });
    const go = async url => {
      await page.goto(url, {waitUntil: 'load'});
      await page.evaluate(() => document.fonts.ready);
    };
    const at = relative => new URL(relative, base).href;

    await go(base.href);
    const chapters = await page.evaluate(() => window.STUDY_CHAPTERS);
    const config = await page.evaluate(() => window.STUDY_CONFIG);
    await page.evaluate(key => localStorage.removeItem(key), config.storageKey);
    await go(base.href);
    check(await page.locator('.chapter-card').count() === chapters.length, 'home lists every chapter');
    check((await page.locator('.start-reading').textContent()).trim() === '从导读开始 →', 'a fresh course starts at the introduction');
    const first = chapters[0], second = chapters[1] || chapters[0];

    // Every page at the reference widths: no sideways scrolling and the 17/25 px reading text.
    for (const relative of ['index.html', ...chapters.map(chapter => chapter.url)]) {
      const entry = {page: relative};
      for (const [width, height] of [[1440, 1000], [390, 844], [320, 740]]) {
        await page.setViewportSize({width, height});
        await go(at(relative));
        entry[`overflow${width}`] = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
      }
      await page.setViewportSize({width: 1440, height: 1000});
      await go(at(relative));
      Object.assign(entry, await page.evaluate(() => {
        const style = getComputedStyle(document.body);
        return {body: `${style.fontSize}/${style.lineHeight}`, chapters: document.querySelectorAll('section.chapter').length,
                formulas: document.querySelectorAll('.katex').length, figures: document.querySelectorAll('figure').length};
      }));
      report.pages.push(entry);
      check(!entry.overflow1440 && !entry.overflow390 && !entry.overflow320, `no horizontal overflow: ${relative}`);
      check(entry.body === '17px/25px', `reading text is 17/25 px: ${relative}`, entry.body);
      check(entry.chapters === (relative === 'index.html' ? 0 : 1), `one chapter per page: ${relative}`);
    }

    await go(at(first.url));
    const typography = await page.evaluate(() => {
      const style = selector => getComputedStyle(document.querySelector(selector));
      return {h1: `${style('.chapter h1').fontSize}/${style('.chapter h1').lineHeight}`, h2: style('.chapter h2').fontSize,
              column: document.querySelector('.chapter-content').clientWidth};
    });
    check(typography.h1 === '40px/44px' && typography.h2 === '32px' && typography.column === 820,
          'chapter headings 40/44 and 32 px, reading column 820 px', typography);

    // The top bar names the section in view; clicking it reopens the chapter outline there.
    const rich = chapters.reduce((a, b) => b.headings.filter(h => h.level === 2).length > a.headings.filter(h => h.level === 2).length ? b : a);
    await go(at(rich.url));
    const target = await page.evaluate(() => {
      const heading = document.querySelectorAll('.chapter h2')[1];
      if (!heading) return null;
      heading.scrollIntoView({behavior: 'instant', block: 'start'});
      const scroller = document.scrollingElement;
      return {id: heading.id, text: heading.textContent,
              atBottom: Math.ceil(scroller.scrollTop + scroller.clientHeight) >= scroller.scrollHeight};
    });
    if (target && !target.atBottom) {
      await page.waitForFunction(id => document.querySelector('.chapter-outline [aria-current="location"]')?.hash === '#' + id,
                                 target.id, {timeout: 3000}).catch(() => {});
      const position = await page.locator('#reading-position').textContent();
      check(position === target.text, 'top bar follows the section in view', {position, expected: target.text});
    }
    await page.click('#menu-toggle');
    const collapsed = await page.evaluate(() => document.body.classList.contains('nav-collapsed'));
    await page.click('#reading-position');
    const reopened = await page.evaluate(() => document.activeElement.matches('.chapter-outline a'));
    check(collapsed && reopened, 'navigator collapses and reopens at the chapter outline');

    // Progress follows the end-of-chapter checkpoint across pages.
    await go(at(first.url));
    await page.locator(`[data-progress="${first.progressKey}"]`).first().check();
    check((await page.locator('#completion-text').textContent()).includes(`1 / ${chapters.length}`), 'checkpoint counts toward progress');
    await page.locator('.documentation-title > a').click();
    await page.waitForLoadState('load');
    check(await page.locator(`[data-chapter-card="${first.id}"]`).evaluate(el => el.classList.contains('done')), 'home card marks the finished chapter');
    if (chapters.length > 1) {
      check(await page.locator('.start-reading').getAttribute('href') === second.url, 'continue button opens the first unfinished chapter');
    }

    // Search over chapter and section titles, from the keyboard.
    await page.keyboard.press('Control+k');
    check(await page.evaluate(() => document.activeElement && document.activeElement.id === 'search'), '⌘K / Ctrl+K focuses search');
    const heading = second.headings.find(h => h.level === 2) || second.headings[0];
    const term = heading.title.replace(/^[\d.]+\s*/, '').slice(0, 6);
    await page.locator('#search').fill(term);
    const hrefs = await page.locator('#search-results a').evaluateAll(links => links.map(link => link.getAttribute('href')));
    check(hrefs.some(href => href.endsWith(`${second.url}#${heading.id}`)), 'search finds sections of other chapters', {term, hrefs: hrefs.slice(0, 5)});
    await page.keyboard.press('Escape');
    check(await page.locator('#search').inputValue() === '', 'Escape clears the search');

    for (const chapter of chapters) {
      await go(at(chapter.url));
      if (await page.locator('.copy-code').count()) {
        await page.locator('.copy-code').first().click();
        await page.waitForFunction(() => document.querySelector('.copy-code').textContent !== '复制', null, {timeout: 3000}).catch(() => {});
        const label = await page.locator('.copy-code').first().textContent();
        check(['已复制', '已选中'].includes(label), 'copy button copies or selects the code', label);
        break;
      }
    }
    for (const chapter of chapters) {
      await go(at(chapter.url));
      if (await page.locator('details').count()) {
        const opened = await page.evaluate(() => { dispatchEvent(new Event('beforeprint')); return [...document.querySelectorAll('details')].every(d => d.open); });
        await page.emulateMedia({media: 'print'});
        const hidden = await page.evaluate(() => ['.topbar', '.sidebar', '.chapter-pagination'].every(s => getComputedStyle(document.querySelector(s)).display === 'none'));
        await page.emulateMedia({media: 'screen'});
        const restored = await page.evaluate(() => { dispatchEvent(new Event('afterprint')); return [...document.querySelectorAll('details')].every(d => !d.open); });
        check(opened && hidden && restored, 'print opens folded answers and hides navigation', {opened, hidden, restored});
        break;
      }
    }

    await page.setViewportSize({width: 390, height: 844});
    await go(at(first.url));
    check(await page.locator('#menu-toggle').getAttribute('aria-expanded') === 'false', 'phone navigator starts closed');
    await page.click('#menu-toggle');
    check(await page.locator('.sidebar').evaluate(el => el.classList.contains('open')), 'phone navigator opens as an overlay');
    await page.keyboard.press('Escape');
    check(await page.locator('#menu-toggle').getAttribute('aria-expanded') === 'false', 'Escape closes the phone navigator');
    await page.click('#menu-toggle');
    await page.locator('.sidebar-backdrop').click({position: {x: 380, y: 20}});
    check(await page.locator('#menu-toggle').getAttribute('aria-expanded') === 'false', 'backdrop closes the phone navigator');

    const figured = report.pages.filter(p => p.page !== 'index.html').reduce((a, b) => (b.figures > a.figures ? b : a), {figures: -1, page: first.url});
    for (const [width, height] of [[1440, 1000], [390, 844]]) {
      await page.setViewportSize({width, height});
      await go(base.href);
      await page.screenshot({path: path.join(out, `home-${width}.png`)});
      await go(at(figured.page));
      await page.screenshot({path: path.join(out, `chapter-${width}.png`)});
    }
    await page.evaluate(key => localStorage.removeItem(key), config.storageKey);

    const noScript = await browser.newContext({javaScriptEnabled: false, viewport: {width: 1440, height: 1000}});
    await noScript.setOffline(true);
    const staticPage = await noScript.newPage();
    await staticPage.goto(base.href);
    await staticPage.locator(`[data-chapter-card="${first.id}"]`).click();
    check(await staticPage.locator('section.chapter').count() === 1, 'chapters read without JavaScript');
    if (chapters.length > 1) {
      await staticPage.locator('a[rel="next"]').click();
      check(staticPage.url().endsWith(second.url), 'pagination works without JavaScript');
    }
    await noScript.close();
    check(!errors.length && !failed.length, 'no script errors or failed requests', {errors, failed});
  } finally {
    report.passed = report.checks.every(item => item.ok);
    fs.writeFileSync(path.join(out, 'browser-check.json'), JSON.stringify(report, null, 2) + '\n');
    await browser.close();
  }
  console.log(`${report.checks.filter(item => item.ok).length}/${report.checks.length} browser checks passed`);
  if (!report.passed) process.exitCode = 1;
})().catch(error => { console.error(error); process.exitCode = 1; });
