import { CONCEPTS, lessonInfo, TOPICS, trackChapters, TRACKS_META } from './content';
import type { Locale } from './i18n';
import { LANGS, type LangId } from './langs';

export interface Hit {
  href: string;
  title: string;
  sub: string;
  lang?: LangId;
  score: number;
}

const norm = (s: string) => s.toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '');

/** Lesson text by "lang/slug/locale"; loaded on demand because it is the biggest part of the index. */
export type SearchText = Record<string, string>;
export const loadSearchText = () => import('./generated/search-text.json').then((m) => m.default as SearchText);

/** Lessons (title, headings, text once loaded), concepts and languages, ranked by where the words appear. */
export function search(query: string, locale: Locale, texts: SearchText = {}): Hit[] {
  const words = norm(query).split(/\s+/).filter((w) => w.length > 1 || /[+#]/.test(w));
  if (!words.length) return [];
  const hits: Hit[] = [];
  const langWord = LANGS.find((l) => words.includes(norm(l.name)) || words.includes(l.id));
  const rest = langWord ? words.filter((w) => w !== norm(langWord.name) && w !== langWord.id) : words;
  for (const l of LANGS) {
    if (norm(l.name).includes(words.join(' ')) || words.includes(l.id)) hits.push({ href: `#/${l.id}`, title: l.name, sub: l.engine, lang: l.id, score: 50 });
  }
  for (const l of LANGS) {
    if (langWord && langWord.id !== l.id) continue;
    for (const t of TOPICS) {
      const info = lessonInfo(l.id, t.slug, locale);
      if (!info) continue;
      const title = norm(info.title);
      const heads = norm(info.headings.map((h) => h.text).join(' '));
      const text = norm(texts[`${l.id}/${t.slug}/${locale}`] ?? '');
      let score = 0;
      for (const w of rest.length ? rest : words) {
        if (title.includes(w)) score += 6;
        else if (heads.includes(w)) score += 3;
        else if (text.includes(w)) score += 1;
        else {
          score = 0;
          break;
        }
      }
      if (!rest.length && langWord) score = 1;
      if (score) hits.push({ href: `#/${l.id}/${t.slug}`, title: info.title, sub: `${l.name} · ${info.summary}`, lang: l.id, score });
    }
  }
  if (!langWord) {
    for (const meta of TRACKS_META) for (const g of trackChapters(meta.id)) {
      const info = g[locale];
      const title = norm(info.title);
      const heads = norm(info.headings.map((h) => h.text).join(' '));
      const text = norm(texts[`${meta.id}/${g.slug}/${locale}`] ?? '');
      let score = 0;
      for (const w of words) {
        if (title.includes(w)) score += 6;
        else if (heads.includes(w)) score += 3;
        else if (text.includes(w)) score += 1;
        else {
          score = 0;
          break;
        }
      }
      if (score) hits.push({ href: `#/${meta.id}/${g.slug}`, title: info.title, sub: `${meta.title[locale]} · ${info.summary}`, score: score + 1 });
    }
  }
  for (const c of CONCEPTS) {
    const title = norm(`${c.title.en} ${c.title.id}`);
    if (words.every((w) => title.includes(w))) hits.push({ href: `#/difference/${c.id}`, title: c.title[locale], sub: locale === 'id' ? 'Perbedaan di semua bahasa' : 'Difference across languages', score: 4 });
  }
  return hits.sort((a, b) => b.score - a.score).slice(0, 30);
}
