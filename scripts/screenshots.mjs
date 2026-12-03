import { mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { chromium } from 'playwright';

const baseUrl =
  process.argv.find((a) => a.startsWith('--url='))?.slice(6) ||
  process.env.BASE_URL ||
  'http://localhost:4000';

const outDir =
  process.argv.find((a) => a.startsWith('--out='))?.slice(6) || 'screenshots';

const pages = [
  { name: 'home', path: '/' },
  { name: 'research', path: '/research/' },
  { name: 'articles', path: '/articles/' },
  { name: 'cv', path: '/cv/' },
];

const viewports = [
  { name: 'mobile', width: 375, height: 812 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'desktop', width: 1280, height: 800 },
];

async function launchBrowser() {
  for (const channel of ['chrome', 'msedge', undefined]) {
    try {
      return await chromium.launch(channel ? { channel } : {});
    } catch {
      // Try next browser channel
    }
  }
  throw new Error('Could not launch Chrome, Edge, or Playwright Chromium.');
}

async function main() {
  await mkdir(outDir, { recursive: true });
  const browser = await launchBrowser();

  try {
    const overflows = [];

    for (const vp of viewports) {
      const context = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
      });
      const page = await context.newPage();

      for (const route of pages) {
        const url = new URL(route.path, baseUrl).toString();
        await page.goto(url, { waitUntil: 'networkidle' });

        const metrics = await page.evaluate(() => ({
          scrollWidth: document.documentElement.scrollWidth,
          innerWidth: window.innerWidth,
        }));

        const overflowPx = metrics.scrollWidth - metrics.innerWidth;
        if (overflowPx > 0) {
          overflows.push({ route: route.path, viewport: vp.name, overflowPx });
        }

        const file = join(outDir, `${route.name}-${vp.name}.png`);
        await page.screenshot({ path: file, fullPage: true });
        console.log(
          `[ok] ${route.path.padEnd(12)} ${vp.name.padEnd(8)} (${vp.width}x${vp.height}) -> ${file}` +
            (overflowPx > 0 ? `  [OVERFLOW +${overflowPx}px]` : '')
        );
      }

      await context.close();
    }

    if (overflows.length > 0) {
      console.warn('\nHorizontal overflow detected:');
      for (const o of overflows) {
        console.warn(`  - ${o.route} @ ${o.viewport}: +${o.overflowPx}px`);
      }
      process.exitCode = 1;
    } else {
      console.log('\nNo horizontal overflow detected across all pages and viewports.');
    }
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
