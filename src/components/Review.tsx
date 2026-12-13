import { useEffect, useState } from 'react';
import { lessonInfo, loadExam, TOPICS, topicNumber } from '../content';
import { t, useLocale } from '../i18n';
import type { LangId } from '../langs';
import type { QuizQuestion } from '../lib/lesson';
import { useRead } from '../store';
import { inlineMd } from './Markdown';

const COUNT = 3;

/** A small seeded random generator, so the warm-up stays the same for a day and changes the next. */
function rng(seed: string) {
  let h = 2166136261;
  for (const c of seed) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return () => {
    h = Math.imul(h ^ (h >>> 15), 2246822507);
    h = Math.imul(h ^ (h >>> 13), 3266489909);
    return ((h ^= h >>> 16) >>> 0) / 4294967296;
  };
}

/**
 * Spaced review: three questions from earlier chapters at the top of a lesson, preferring chapters
 * marked as read. Answering shows the explanation at once. Bringing old material back now and then
 * is what makes it stick.
 */
export default function Review({ lang, slug }: { lang: LangId; slug: string }) {
  const locale = useLocale();
  const read = useRead();
  const num = topicNumber(slug);
  const [items, setItems] = useState<{ slug: string; q: QuizQuestion }[]>([]);
  const [answers, setAnswers] = useState<(number | null)[]>([]);
  const earlier = TOPICS.slice(0, Math.max(0, num - 1)).map((x) => x.slug);
  const readEarlier = earlier.filter((s) => read.has(`${lang}/${s}`));
  const from = (readEarlier.length >= 2 ? readEarlier : earlier).join(',');
  useEffect(() => {
    let live = true;
    const slugs = from ? from.split(',') : [];
    if (slugs.length < 2) return setItems([]);
    void Promise.all(slugs.map(async (s) => ({ s, exam: await loadExam(lang, s, locale) }))).then((all) => {
      if (!live) return;
      const pool = all.flatMap(({ s, exam }) => (exam?.questions ?? []).map((q) => ({ slug: s, q })));
      const r = rng(`${new Date().toISOString().slice(0, 10)}:${lang}:${slug}`);
      const picked: typeof pool = [];
      const copy = [...pool];
      while (picked.length < COUNT && copy.length) picked.push(copy.splice(Math.floor(r() * copy.length), 1)[0]);
      setItems(picked);
      setAnswers([]);
    });
    return () => void (live = false);
  }, [lang, slug, locale, from]);
  if (!items.length) return null;
  return (
    <details className="review">
      <summary>
        <strong>{t('warmUp')}</strong> <span className="muted">{t('warmUpText', { n: items.length })}</span>
      </summary>
      <ol className="exam-questions">
        {items.map(({ slug: s, q }, qi) => {
          const p = answers[qi] ?? null;
          return (
            <li key={`${s}-${qi}`}>
              <fieldset>
                <legend>
                  <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                </legend>
                <p className="q-from muted small">
                  {String(topicNumber(s)).padStart(2, '0')} · {lessonInfo(lang, s, locale)?.title}
                </p>
                {q.options.map((o, oi) => {
                  const state = p === null ? '' : o.correct ? ' is-right' : p === oi ? ' is-wrong' : ' is-dim';
                  return (
                    <label key={oi} className={`option${state}`}>
                      <input type="radio" name={`review-${slug}-${qi}`} checked={p === oi} disabled={p !== null} onChange={() => setAnswers((a) => Object.assign([...a], { [qi]: oi }))} />
                      <span dangerouslySetInnerHTML={{ __html: inlineMd(o.text) }} />
                    </label>
                  );
                })}
                {p !== null && (
                  <p className={`explain ${q.options[p]?.correct ? 'ok' : 'no'}`}>
                    <strong>{q.options[p]?.correct ? t('correct') : t('notQuite')}</strong> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.explain) }} />{' '}
                    <a href={`#/${lang}/${s}`}>{t('readChapter')}</a>
                  </p>
                )}
              </fieldset>
            </li>
          );
        })}
      </ol>
    </details>
  );
}
