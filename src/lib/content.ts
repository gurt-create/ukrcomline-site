import docsData from '../data/docs.json';
export type Install = { title: string; slug: string; cover: string; text: string; photos: string[]; order: number };
export type Doc = { file: string; thumb: string; title: string };
export const installs = Object.values(import.meta.glob('../content/installs/*.json', { eager: true }))
  .map((m) => (m as { default: Install }).default)
  .sort((a, b) => (a.order || 0) - (b.order || 0));
export const docs = docsData.docs as Doc[];

// PDF documents. The page address comes from the FILE NAME (set once, when the document is created),
// so it never changes when the title or code is edited later: QR codes printed in manuals stay valid.
export type Document = { id: string; title: string; code?: string; file: string; description?: string; product?: string; order?: number };
export const documents = Object.entries(import.meta.glob('../content/documents/*.json', { eager: true }))
  .map(([path, m]) => ({ ...(m as { default: Document }).default, id: path.split('/').pop()!.replace(/\.json$/, '') }))
  .filter((d) => d.file)
  .sort((a, b) => (a.order || 0) - (b.order || 0) || a.title.localeCompare(b.title, 'uk'));
export const docUrl = (d: Document) => `/docs/${encodeURIComponent(d.id)}/`;
export const docPdfUrl = (d: Document) => `/docs/${encodeURIComponent(d.id)}/pdf/`;

// Document sections (e.g. «ODF Line-1U»): a subheading on /docs/ that groups documents. Document addresses don't change.
// The section lists its documents; documents that belong to no section are shown under «Інші документи».
export type DocGroup = { id: string; title: string; description?: string; documents?: string[]; order?: number; docs: Document[] };
const docById = new Map(documents.map((d) => [d.id, d]));
export const docGroups: DocGroup[] = Object.entries(import.meta.glob('../content/docgroups/*.json', { eager: true }))
  .map(([path, m]) => {
    const g = (m as { default: Omit<DocGroup, 'id' | 'docs'> }).default;
    const docs = [...new Set(g.documents || [])].map((id) => docById.get(id)).filter((d): d is Document => !!d);
    return { ...g, id: path.split('/').pop()!.replace(/\.json$/, ''), docs };
  })
  .sort((a, b) => (a.order ?? 999) - (b.order ?? 999) || a.title.localeCompare(b.title, 'uk'));
const grouped = new Set(docGroups.flatMap((g) => g.docs.map((d) => d.id)));
export const ungroupedDocuments = documents.filter((d) => !grouped.has(d.id));
