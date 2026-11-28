import installsRaw from '../data/installs.json';
import docsRaw from '../data/docs.json';
export type Install = { slug: string; title: string; cover: string; photos: string[]; html: string };
export type Doc = { file: string; thumb: string; title: string };
export const installs = installsRaw as Install[];
export const docs = docsRaw as Doc[];
