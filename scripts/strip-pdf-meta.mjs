// Removes metadata (author, title, software, dates, XMP) from every PDF under the given folders.
// Runs after each build on dist/, so PDFs uploaded through the admin are cleaned automatically.
// Usage: node scripts/strip-pdf-meta.mjs <dir> [<dir> ...]
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { PDFDocument, PDFName } from 'pdf-lib';

async function* pdfs(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* pdfs(p);
    else if (/\.pdf$/i.test(e.name)) yield p;
  }
}
const KEYS = ['Title', 'Author', 'Subject', 'Keywords', 'Creator', 'Producer', 'CreationDate', 'ModDate', 'Trapped'];
let cleaned = 0, skipped = 0;
for (const dir of process.argv.slice(2)) {
  for await (const file of pdfs(dir)) {
    try {
      const bytes = await readFile(file);
      const doc = await PDFDocument.load(bytes, { updateMetadata: false });
      const info = doc.getInfoDict();
      for (const k of KEYS) info.delete(PDFName.of(k));
      for (const k of info.keys()) info.delete(k); // custom fields too
      doc.catalog.delete(PDFName.of('Metadata')); // XMP stream
      doc.catalog.delete(PDFName.of('PieceInfo'));
      const out = await doc.save({ updateFieldAppearances: false });
      await writeFile(file, out);
      cleaned++;
    } catch (err) {
      skipped++;
      console.warn(`[pdf-meta] skipped ${file}: ${err.message}`);
    }
  }
}
console.log(`[pdf-meta] cleaned ${cleaned} PDF(s), skipped ${skipped}`);
