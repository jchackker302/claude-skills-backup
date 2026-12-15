#!/usr/bin/env node
/**
 * fetch-icon.js — Real SVG icon fetcher. NEVER use PIL-drawn icons again.
 *
 * Source order:
 *   1. Lucide local  (design-resources/lucide/icons/<name>.svg)
 *   2. Iconify API   (https://api.iconify.design/<set>/<name>.svg) — 200k+ icons
 *
 * Usage (CLI):
 *   node fetch-icon.js video "#FFFFFF" 1.75 > video.svg
 *   node fetch-icon.js lucide:camera white 2 > camera.svg
 *
 * Usage (module):
 *   const { fetchIcon, inlineIcon } = require('./fetch-icon');
 *   const svg = await fetchIcon('video', { color: '#FFFFFF', stroke: 1.75 });
 */
const fs = require('fs');
const path = require('path');
const https = require('https');

const LUCIDE_DIR = path.resolve(
  'C:/Users/jayso/OneDrive/Documents/GitHub/design-resources/lucide/icons'
);

function httpsGet(url) {
  return new Promise((resolve, reject) => {
    https.get(url, { headers: { 'User-Agent': 'deck-master' } }, (res) => {
      if (res.statusCode !== 200) { reject(new Error(`HTTP ${res.statusCode} for ${url}`)); return; }
      let data = '';
      res.on('data', (c) => (data += c));
      res.on('end', () => resolve(data));
    }).on('error', reject);
  });
}

/**
 * Recolor an SVG string. For stroke icons (Lucide/Tabler/Phosphor-thin) set stroke;
 * for solid icons set fill. We set both safely and bump stroke-width if requested.
 */
function recolor(svg, { color = '#FFFFFF', stroke = null } = {}) {
  let out = svg;
  // Normalize currentColor / black to target
  out = out.replace(/currentColor/g, color);
  out = out.replace(/stroke="#000000"/g, `stroke="${color}"`);
  out = out.replace(/stroke="#000"/g, `stroke="${color}"`);
  out = out.replace(/stroke="black"/g, `stroke="${color}"`);
  out = out.replace(/fill="#000000"/g, `fill="${color}"`);
  out = out.replace(/fill="#000"/g, `fill="${color}"`);
  out = out.replace(/fill="black"/g, `fill="${color}"`);
  // Lucide root uses stroke="currentColor" (handled) — ensure stroke present
  if (!/stroke=/.test(out) && !/fill="[^n]/.test(out)) {
    out = out.replace('<svg ', `<svg stroke="${color}" `);
  }
  if (stroke != null) {
    if (/stroke-width="[\d.]+"/.test(out)) {
      out = out.replace(/stroke-width="[\d.]+"/g, `stroke-width="${stroke}"`);
    } else {
      out = out.replace('<svg ', `<svg stroke-width="${stroke}" `);
    }
  }
  return out;
}

async function fetchIcon(spec, opts = {}) {
  let set = null, name = spec;
  if (spec.includes(':')) { [set, name] = spec.split(':'); }

  // 1. Lucide local (default when no set, or set === 'lucide')
  if (!set || set === 'lucide') {
    const p = path.join(LUCIDE_DIR, `${name}.svg`);
    if (fs.existsSync(p)) {
      return recolor(fs.readFileSync(p, 'utf8'), opts);
    }
    if (!set) set = 'lucide'; // fall through to Iconify lucide
  }

  // 2. Iconify API
  const url = `https://api.iconify.design/${set}/${name}.svg`;
  const svg = await httpsGet(url);
  if (svg.includes('<svg')) return recolor(svg, opts);
  throw new Error(`Icon not found: ${spec}`);
}

/** Return an inline-ready SVG sized to a box (width=height=size px). */
async function inlineIcon(spec, { color = '#FFFFFF', stroke = null, size = 24 } = {}) {
  let svg = await fetchIcon(spec, { color, stroke });
  // Force width/height
  svg = svg.replace(/width="[^"]*"/, `width="${size}"`).replace(/height="[^"]*"/, `height="${size}"`);
  if (!/width=/.test(svg)) svg = svg.replace('<svg ', `<svg width="${size}" height="${size}" `);
  return svg;
}

module.exports = { fetchIcon, inlineIcon, recolor };

// CLI
if (require.main === module) {
  (async () => {
    const [spec, color = '#FFFFFF', stroke] = process.argv.slice(2);
    if (!spec) { console.error('usage: node fetch-icon.js <name|set:name> [color] [strokeWidth]'); process.exit(1); }
    try {
      const svg = await fetchIcon(spec, { color, stroke: stroke ? parseFloat(stroke) : null });
      process.stdout.write(svg);
    } catch (e) { console.error(e.message); process.exit(1); }
  })();
}
