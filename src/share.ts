import { compressToEncodedURIComponent, decompressFromEncodedURIComponent } from 'lz-string';
import type { LangId } from './langs';

/** #/ide?lang=python&code=… : the code itself travels in the link, nothing is stored anywhere. */
export const ideLink = (lang: LangId, code: string, stdin = '') =>
  `#/ide?lang=${lang}&code=${compressToEncodedURIComponent(code)}${stdin ? `&stdin=${compressToEncodedURIComponent(stdin)}` : ''}`;

export const unpack = (s: string | null) => (s ? decompressFromEncodedURIComponent(s) ?? null : null);
