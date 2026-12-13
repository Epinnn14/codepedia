import { Marked } from 'marked';
import { highlight } from '../highlight';
import { useLanguages } from '../editor-langs';
import { slugify } from '../lib/lesson';

const marked = new Marked({
  gfm: true,
  renderer: {
    heading({ tokens, depth }) {
      const text = this.parser.parseInline(tokens);
      const raw = tokens.map((t) => ('text' in t ? t.text : '')).join('');
      return `<h${depth} id="${slugify(raw)}">${text}</h${depth}>\n`;
    },
    code({ text, lang }) {
      const l = (lang ?? '').split(/\s+/)[0];
      return `<pre class="code-static" data-lang="${l}"><code>${highlight(text, l)}</code></pre>\n`;
    },
    link({ href, tokens }) {
      const text = this.parser.parseInline(tokens);
      const external = /^https?:/.test(href);
      return `<a href="${href}"${external ? ' target="_blank" rel="noopener noreferrer"' : ''}>${text}</a>`;
    },
    table(token) {
      const head = token.header.map((c) => `<th>${this.parser.parseInline(c.tokens)}</th>`).join('');
      const body = token.rows.map((r) => `<tr>${r.map((c) => `<td>${this.parser.parseInline(c.tokens)}</td>`).join('')}</tr>`).join('');
      return `<div class="table-wrap"><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></div>`;
    },
  },
});

export const renderMd = (md: string) => marked.parse(md) as string;
export const inlineMd = (md: string) => marked.parseInline(md) as string;

export default function Markdown({ text, className }: { text: string; className?: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  return <div className={className ?? 'prose'} dangerouslySetInnerHTML={{ __html: renderMd(text) }} />;
}
