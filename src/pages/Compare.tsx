import LangDot from '../components/LangDot';
import { CONCEPTS, referenceOf, TOPICS } from '../content';
import { highlight } from '../highlight';
import { t, useLocale } from '../i18n';
import { LANGS } from '../langs';
import { ideLink } from '../share';

export default function Compare({ concept }: { concept?: string }) {
  const locale = useLocale();
  // a concept id (#/compare/map), or a topic slug that opens the topic's first concept (#/compare/loops)
  const c = CONCEPTS.find((x) => x.id === concept) ?? CONCEPTS.find((x) => x.topic === concept) ?? CONCEPTS[0];
  const have = LANGS.filter((l) => referenceOf(l.id)[c.id]);
  const missing = LANGS.filter((l) => !referenceOf(l.id)[c.id]);
  return (
    <div className="compare">
      <header className="page-head">
        <h1>{t('compareTitle')}</h1>
        <p>{t('compareText')}</p>
      </header>
      <div className="compare-body">
        <nav className="concepts" aria-label={t('compare')}>
          {TOPICS.map((tp) => {
            const list = CONCEPTS.filter((x) => x.topic === tp.slug);
            if (!list.length) return null;
            return (
              <div key={tp.slug}>
                <h2>{tp.title[locale]}</h2>
                <ul>
                  {list.map((x) => (
                    <li key={x.id}>
                      <a href={`#/compare/${x.id}`} aria-current={x.id === c.id ? 'true' : undefined}>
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
