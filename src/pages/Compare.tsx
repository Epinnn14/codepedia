import { useEffect } from 'react';
import LangDot from '../components/LangDot';
import { inlineMd } from '../components/Markdown';
import { CONCEPTS, TOPICS } from '../content';
import { DIFFERENCES, referenceOf } from '../reference-data';
import { highlight } from '../highlight';
import { useLanguages } from '../editor-langs';
import { t, useLocale } from '../i18n';
import { LANGS } from '../langs';
import { ideLink } from '../share';

export default function Compare({ concept }: { concept?: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  const locale = useLocale();
  // a concept id (#/difference/map), or a topic slug that opens the topic's first concept (#/difference/loops)
  const c = CONCEPTS.find((x) => x.id === concept) ?? CONCEPTS.find((x) => x.topic === concept) ?? CONCEPTS[0];
  const have = LANGS.filter((l) => referenceOf(l.id)[c.id]);
  const missing = LANGS.filter((l) => !referenceOf(l.id)[c.id]);
  const diff = DIFFERENCES[c.id];
  useEffect(() => {
    document.title = `${c.title[locale]} · ${t('difference')} · codepedia`;
  }, [c, locale]);
  return (
    <div className="compare">
      <header className="page-head">
        <h1>{t('compareTitle')}</h1>
        <p>{t('compareText')}</p>
      </header>
      <div className="compare-body">
        <nav className="concepts" aria-label={t('difference')}>
          {TOPICS.map((tp) => {
            const list = CONCEPTS.filter((x) => x.topic === tp.slug);
            if (!list.length) return null;
            return (
              <div key={tp.slug}>
                <h2>{tp.title[locale]}</h2>
                <ul>
                  {list.map((x) => (
                    <li key={x.id}>
                      <a href={`#/difference/${x.id}`} aria-current={x.id === c.id ? 'true' : undefined}>
                        {x.title[locale]}
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            );
          })}
        </nav>
        <section className="compare-grid" aria-labelledby="cmp-h">
          <h2 id="cmp-h">{c.title[locale]}</h2>
          {diff && (
            <>
              <div className="diff-intro">
                <section className="diff-note" aria-labelledby="diff-note-h">
                  <h3 id="diff-note-h">{t('keyDifferences')}</h3>
                  <p dangerouslySetInnerHTML={{ __html: inlineMd(diff.note[locale]) }} />
                </section>
                <aside className="diff-fact" aria-labelledby="diff-fact-h">
                  <h3 id="diff-fact-h">{t('funFact')}</h3>
                  <p dangerouslySetInnerHTML={{ __html: inlineMd(diff.fact[locale]) }} />
                </aside>
              </div>
              <div className="diff-table-wrap">
                <table className="diff-table">
                  <caption>{t('atAGlance', { what: diff.label[locale] })}</caption>
                  <thead>
                    <tr>
                      <th scope="col">{t('language')}</th>
                      <th scope="col">{diff.label[locale]}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {LANGS.map((l) => (
                      <tr key={l.id} style={{ '--accent': l.color } as React.CSSProperties}>
                        <th scope="row">
                          <LangDot lang={l.id} />
                          {l.name}
                        </th>
                        <td>
                          {typeof diff.table[l.id] === 'string' ? (
                            <code dangerouslySetInnerHTML={{ __html: highlight(diff.table[l.id] as string, l.id) }} />
                          ) : (
                            <span className="muted">{(diff.table[l.id] as { en: string; id: string })[locale]}</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <h3 className="diff-full">{t('fullExamples')}</h3>
            </>
          )}
          <div className="cards">
            {have.map((l) => {
              const code = referenceOf(l.id)[c.id];
              return (
                <figure key={l.id} className="ref-card" style={{ '--accent': l.color } as React.CSSProperties}>
                  <figcaption>
                    <a href={`#/${l.id}/${CONCEPTS.find((x) => x.id === c.id)!.topic}`}>
                      <LangDot lang={l.id} />
                      {l.name}
                    </a>
                  </figcaption>
                  <pre className="code-static">
                    <code dangerouslySetInnerHTML={{ __html: highlight(code.replace(/\n$/, ''), l.id) }} />
                  </pre>
                </figure>
              );
            })}
          </div>
          {missing.length > 0 && (
            <p className="muted small">
              {missing.map((l) => l.name).join(', ')}: {t('notWrittenYet')}.{' '}
              {missing[0] && <a href={ideLink(missing[0].id, missing[0].hello)}>{t('tryInIde', { lang: missing[0].name })}</a>}
            </p>
          )}
        </section>
      </div>
    </div>
  );
}
