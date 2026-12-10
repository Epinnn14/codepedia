import { classHighlighter, highlightTree } from '@lezer/highlight';
import { parserOf } from './editor-langs';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

/** Static syntax highlighting with the same token classes the editor uses (tok-keyword, …). */
export function highlight(code: string, lang: string): string {
  const language = parserOf(lang);
  if (!language) return esc(code);
  const tree = language.parser.parse(code);
  let html = '';
  let pos = 0;
  highlightTree(tree, classHighlighter, (from, to, classes) => {
    if (from > pos) html += esc(code.slice(pos, from));
    html += `<span class="${classes}">${esc(code.slice(from, to))}</span>`;
    pos = to;
  });
  return html + esc(code.slice(pos));
}
