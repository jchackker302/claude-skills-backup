#!/usr/bin/env node
/**
 * render-deck.js — Render an HTML deck to crisp PNGs (+ optional PDF) via Playwright.
 *
 * Each `.slide` element in the HTML becomes one PNG at 2x device-scale (retina-crisp).
 * Slides are expected to be fixed-size (e.g. 1280x720). The script reads the first
 * slide's box to set the viewport, then screenshots each slide element.
 *
 * Usage:
 *   node render-deck.js <deck.html> <outDir> [--pdf] [--scale=2] [--w=1280] [--h=720]
 *
 * Output: <outDir>/slide-01.png, slide-02.png, ... and optionally deck.pdf
 */
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

async function main() {
  const args = process.argv.slice(2);
  const htmlPath = args[0];
  const outDir = args[1] || path.dirname(htmlPath);
  const wantPdf = args.includes('--pdf');
  const scale = parseFloat((args.find(a => a.startsWith('--scale=')) || '--scale=2').split('=')[1]);
  const W = parseInt((args.find(a => a.startsWith('--w=')) || '--w=1280').split('=')[1]);
  const H = parseInt((args.find(a => a.startsWith('--h=')) || '--h=720').split('=')[1]);

  if (!htmlPath) { console.error('usage: node render-deck.js <deck.html> <outDir> [--pdf]'); process.exit(1); }
  fs.mkdirSync(outDir, { recursive: true });

  const fileUrl = 'file:///' + path.resolve(htmlPath).replace(/\\/g, '/');
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: W, height: H },
    deviceScaleFactor: scale,
  });

  await page.goto(fileUrl, { waitUntil: 'networkidle' });
  // Give webfonts time to settle
  try { await page.evaluate(() => document.fonts.ready); } catch {}
  await page.waitForTimeout(400);

  const slides = await page.$$('.slide');
  console.log(`Found ${slides.length} slides. Rendering at ${scale}x...`);

  for (let i = 0; i < slides.length; i++) {
    const n = String(i + 1).padStart(2, '0');
    const out = path.join(outDir, `slide-${n}.png`);
    await slides[i].screenshot({ path: out });
    console.log(`  slide-${n}.png`);
  }

  if (wantPdf) {
    // For PDF, stack slides as pages. Use print CSS @page sized to slide.
    const pdfOut = path.join(outDir, 'deck.pdf');
    await page.pdf({
      path: pdfOut,
      width: `${W}px`,
      height: `${H}px`,
      printBackground: true,
      pageRanges: '',
    });
    console.log(`  deck.pdf`);
  }

  await browser.close();
  console.log('Done.');
}

main().catch((e) => { console.error(e); process.exit(1); });
