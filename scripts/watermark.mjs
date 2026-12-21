// Puts a small, half-transparent УКРКОМ line logo in the bottom-right corner of our own photos
// (products and installs), in dist/ only: the originals in public/media stay clean.
// Which files get the mark is set in src/data/watermark.json: "collections" lists content folders
// (src/content/<name>) whose every photo gets the mark, so a new gallery entry is covered by itself;
// "include" and "exclude" are path prefixes under the site root (a folder ending in "/" or the start
// of a file name). "exclude" wins over both.
// Manufacturer photos, brand logos and drawings are not listed, so they stay as they are.
// The logo is white on dark corners and dark on light ones, with a soft opposite-colour halo.
// Usage: node scripts/watermark.mjs dist
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join, relative, sep, extname } from 'node:path';

let createCanvas, loadImage;
try {
  ({ createCanvas, loadImage } = await import('@napi-rs/canvas'));
} catch (err) {
  console.warn(`[watermark] canvas unavailable, photos left without the mark: ${err.message}`);
  process.exit(0);
}

const DIST = process.argv[2] || 'dist';
const { collections = [], include = [], exclude = [] } = JSON.parse(await readFile('src/data/watermark.json', 'utf8'));

// Every /media/... path mentioned in the listed content collections.
const fromCollections = new Set();
const collect = (v) => {
  if (typeof v === 'string') { if (v.startsWith('/media/')) fromCollections.add(decodeURI(v)); }
  else if (Array.isArray(v)) v.forEach(collect);
  else if (v && typeof v === 'object') Object.values(v).forEach(collect);
};
for (const name of collections) {
  const dir = join('src/content', name);
  for (const f of (await readdir(dir)).filter((n) => n.endsWith('.json'))) collect(JSON.parse(await readFile(join(dir, f), 'utf8')));
}
const WIDTH = 0.2; // logo width as a share of the photo width
const MARGIN = 0.03; // gap from the edges, share of the photo width
const OPACITY = 0.65;
const LOGO_CROP = 128; // px of public/logo*.png above the tagline (the tagline is unreadable this small)
const TYPES = { '.jpg': 'jpeg', '.jpeg': 'jpeg', '.png': 'png', '.webp': 'webp' };

const logoDark = await loadImage(await readFile('public/logo.png'));
const logoLight = await loadImage(await readFile('public/logo-light.png'));

/** A logo cropped above the tagline, painted in one colour (for the halo). */
function solid(logo, w, h, color) {
  const c = createCanvas(w, h);
  const x = c.getContext('2d');
  x.drawImage(logo, 0, 0, logo.width, LOGO_CROP, 0, 0, w, h);
  x.globalCompositeOperation = 'source-in';
  x.fillStyle = color;
  x.fillRect(0, 0, w, h);
  return c;
}

async function* files(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* files(p);
    else yield p;
  }
}

const matches = (url, list) => list.some((prefix) => url.startsWith(prefix));
let marked = 0, failed = 0;
for await (const file of files(join(DIST, 'media'))) {
  const type = TYPES[extname(file).toLowerCase()];
  const url = '/' + relative(DIST, file).split(sep).join('/');
  if (!type || !(fromCollections.has(url) || matches(url, include)) || matches(url, exclude)) continue;
  try {
    const img = await loadImage(await readFile(file));
    const W = img.width, H = img.height;
    const canvas = createCanvas(W, H);
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0);

    const w = Math.round(W * WIDTH);
    const h = Math.round((w * LOGO_CROP) / logoDark.width);
    const m = Math.round(W * MARGIN);
    const x = W - w - m, y = H - h - m;

    // Brightness of the corner under the logo decides light or dark logo.
    const px = ctx.getImageData(x, y, w, h).data;
    let sum = 0;
    for (let i = 0; i < px.length; i += 4) sum += 0.299 * px[i] + 0.587 * px[i + 1] + 0.114 * px[i + 2];
    const dark = sum / (px.length / 4) < 130;
    const logo = dark ? logoLight : logoDark;

    ctx.save();
    ctx.globalAlpha = 0.5;
    ctx.filter = `blur(${Math.max(1, Math.round(h * 0.15))}px)`;
    ctx.drawImage(solid(logo, w, h, dark ? '#000' : '#fff'), x, y);
    ctx.restore();
    ctx.globalAlpha = OPACITY;
    ctx.drawImage(logo, 0, 0, logo.width, LOGO_CROP, x, y, w, h);

    await writeFile(file, await canvas.encode(type, type === 'png' ? undefined : 88));
    marked++;
  } catch (err) {
    failed++;
    console.warn(`[watermark] ${url}: ${err.message}`);
  }
}
console.log(`[watermark] ${marked} photos marked${failed ? `, ${failed} failed (left as they were)` : ''}`);
