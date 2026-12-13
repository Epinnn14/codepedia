import { useEffect, useState } from 'react';
import { lessonInfo, loadExam, TOPICS, topicNumber } from '../content';
import { t, useLocale } from '../i18n';
import type { LangId } from '../langs';
import type { QuizQuestion } from '../lib/lesson';
import { dueQuestions, questionKey, recordAnswer, useMissed } from '../lib/review';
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
  const missed = useMissed();
  const [items, setItems] = useState<{ slug: string; index: number; q: QuizQuestion; again: boolean }[]>([]);
  const [answers, setAnswers] = useState<(number | null)[]>([]);
  const earlier = TOPICS.slice(0, Math.max(0, num - 1)).map((x) => x.slug);
  const readEarlier = earlier.filter((s) => read.has(`${lang}/${s}`));
  const from = (readEarlier.length >= 2 ? readEarlier : earlier).join(',');
  // questions answered wrongly before, from any earlier chapter, come first; read once per lesson
  const [due] = useState(() => dueQuestions(missed, lang).filter((d) => earlier.includes(d.slug)).slice(0, COUNT));
  useEffect(() => {
    let live = true;
    const slugs = from ? from.split(',') : [];
    if (slugs.length < 2 && !due.length) return setItems([]);
    const need = [...new Set([...slugs, ...due.map((d) => d.slug)])];
    void Promise.all(need.map(async (s) => ({ s, exam: await loadExam(lang, s, locale) }))).then((all) => {
      if (!live) return;
      const bySlug = new Map(all.map(({ s, exam }) => [s, exam]));
      const again = due.flatMap((d) => {
        const q = bySlug.get(d.slug)?.questions[d.index];
        return q ? [{ slug: d.slug, index: d.index, q, again: true }] : [];
      });
      const taken = new Set(again.map((x) => questionKey(lang, x.slug, x.index)));
      const pool = slugs.flatMap((s) => (bySlug.get(s)?.questions ?? []).map((q, index) => ({ slug: s, index, q, again: false }))).filter((x) => !taken.has(questionKey(lang, x.slug, x.index)));
      const r = rng(`${new Date().toISOString().slice(0, 10)}:${lang}:${slug}`);
      const picked: typeof pool = [...again];
      while (picked.length < COUNT && pool.length) picked.push(pool.splice(Math.floor(r() * pool.length), 1)[0]);
      setItems(picked);
      setAnswers([]);
    });
    return () => void (live = false);
  }, [lang, slug, locale, from, due]);
  if (!items.length) return null;
  const againCount = items.filter((x) => x.again).length;
  return (
    <details className="review" open={againCount > 0}>
      <summary>
        <strong>{t('warmUp')}</strong> <span className="muted">{againCount ? t('warmUpAgain', { n: items.length, k: againCount }) : t('warmUpText', { n: items.length })}</span>
      </summary>
      <ol className="exam-questions">
        {items.map(({ slug: s, index, q, again }, qi) => {
          const p = answers[qi] ?? null;
          return (
            <li key={`${s}-${qi}`}>
              <fieldset>
                <legend>
                  <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                </legend>
                <p className="q-from muted small">
                  {String(topicNumber(s)).padStart(2, '0')} · {lessonInfo(lang, s, locale)?.title}
                  {again && <span className="again"> · {t('missedBefore')}</span>}
                </p>
                {q.options.map((o, oi) => {
                  const state = p === null ? '' : o.correct ? ' is-right' : p === oi ? ' is-wrong' : ' is-dim';
                  return (
                    <label key={oi} className={`option${state}`}>
                      <input type="radio" name={`review-${slug}-${qi}`} checked={p === oi} disabled={p !== null} onChange={() => {
                          setAnswers((a) => Object.assign([...a], { [qi]: oi }));
                          recordAnswer(questionKey(lang, s, index), !!o.correct);
                        }} />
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
