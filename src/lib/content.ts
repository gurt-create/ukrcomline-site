import docsData from '../data/docs.json';
export type Install = { title: string; slug: string; cover: string; text: string; photos: string[]; order: number };
export type Doc = { file: string; thumb: string; title: string };
export const installs = Object.values(import.meta.glob('../content/installs/*.json', { eager: true }))
  .map((m) => (m as { default: Install }).default)
  .sort((a, b) => (a.order || 0) - (b.order || 0));
export const docs = docsData.docs as Doc[];
