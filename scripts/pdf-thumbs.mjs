// Renders the first page of every document PDF (src/content/documents/*.json) to a small WebP preview
// in public/media/pdf-thumbs/<document id>.webp, shown on /docs/ instead of the red «PDF» icon.
// Runs before each build, so a PDF uploaded through the admin gets its preview automatically.
// A preview is redrawn only when the PDF is newer. If a PDF can't be rendered, the page falls back to the icon.
// Usage: node scripts/pdf-thumbs.mjs
import { readdir, readFile, mkdir, stat, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

// If the renderer can't load on the build machine, the build goes on and the site shows the icons.
let createCanvas, getDocument;
try {
  ({ createCanvas } = await import('@napi-rs/canvas'));
  ({ getDocument } = await import('pdfjs-dist/legacy/build/pdf.mjs'));
} catch (err) {
  console.warn(`[pdf-thumbs] renderer unavailable, previews skipped: ${err.message}`);
  process.exit(0);
}

const DOCS = 'src/content/documents';
const OUT = 'public/media/pdf-thumbs';
const WIDTH = 240; // px; shown at ~80 px wide, so this is sharp on 3x screens
const mtime = (p) => stat(p).then((s) => s.mtimeMs, () => 0);

await mkdir(OUT, { recursive: true });
let made = 0, kept = 0, failed = 0;
for (const name of (await readdir(DOCS)).filter((n) => n.endsWith('.json'))) {
  const id = name.replace(/\.json$/, '');
  const out = join(OUT, `${id}.webp`);
  try {
    const { file } = JSON.parse(await readFile(join(DOCS, name), 'utf8'));
    const pdf = join('public', decodeURIComponent(file || ''));
    const pdfTime = await mtime(pdf);
    if (!pdfTime) throw new Error(`file not found: ${pdf}`);
    if ((await mtime(out)) > pdfTime) { kept++; continue; }
    const doc = await getDocument({ data: new Uint8Array(await readFile(pdf)), isEvalSupported: false, verbosity: 0 }).promise;
    const page = await doc.getPage(1);
    const base = page.getViewport({ scale: 1 });
    const viewport = page.getViewport({ scale: WIDTH / base.width });
    const canvas = createCanvas(Math.round(viewport.width), Math.round(viewport.height));
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = '#fff';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    await page.render({ canvasContext: ctx, canvas, viewport }).promise;
    await writeFile(out, await canvas.encode('webp', 82));
    await doc.cleanup();
    made++;
  } catch (err) {
    failed++;
    console.warn(`[pdf-thumbs] skipped ${id}: ${err.message}`);
  }
}
console.log(`[pdf-thumbs] made ${made}, up to date ${kept}, skipped ${failed}`);
