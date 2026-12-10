import LangDot from '../components/LangDot';
import { CONCEPTS, referenceOf, TOPICS } from '../content';
import { highlight } from '../highlight';
import { t, useLocale } from '../i18n';
import { LANG, LANGS, type LangId } from '../langs';
import { useRoute } from '../router';

export default function Reference() {
  const locale = useLocale();
  const { query } = useRoute();
  const withRef = LANGS.filter((l) => Object.keys(referenceOf(l.id)).length);
  const picked = (query.get('langs') ?? withRef.slice(0, 3).map((l) => l.id).join(','))
    .split(',')
    .filter((x): x is LangId => x in LANG && withRef.some((l) => l.id === x))
    .slice(0, 3);
  const toggle = (id: LangId) => {
    const next = picked.includes(id) ? picked.filter((x) => x !== id) : [...picked, id].slice(-3);
    location.hash = `/reference?langs=${next.join(',')}`;
  };
  return (
    <div className="reference">
      <header className="page-head">
        <h1>{t('referenceTitle')}</h1>
        <p>{t('referenceText')}</p>
        <div className="chips" role="group" aria-label={t('languages')}>
          {LANGS.map((l) => {
            const ok = withRef.some((x) => x.id === l.id);
            return (
              <button key={l.id} type="button" className="chip" aria-pressed={picked.includes(l.id)} disabled={!ok} onClick={() => toggle(l.id)} title={ok ? undefined : t('notWrittenYet')}>
                <LangDot lang={l.id} />
                {l.name}
              </button>
            );
          })}
        </div>
      </header>
      {picked.length === 0 ? (
        <p className="panel">{t('referenceText')}</p>
      ) : (
        <div className="ref-table" style={{ '--cols': picked.length } as React.CSSProperties}>
          {TOPICS.map((tp) => {
            const list = CONCEPTS.filter((c) => c.topic === tp.slug);
            if (!list.length) return null;
            return (
              <section key={tp.slug} aria-labelledby={`r-${tp.slug}`}>
                <h2 id={`r-${tp.slug}`}>{tp.title[locale]}</h2>
                {list.map((c) => (
                  <div key={c.id} className="ref-row">
                    <h3>
                      <a href={`#/compare/${c.id}`}>{c.title[locale]}</a>
                    </h3>
                    <div className="ref-cells">
                      {picked.map((id) => {
                        const code = referenceOf(id)[c.id];
                        return (
                          <div key={id} className="ref-cell">
                            <span className="ref-lang">
                              <LangDot lang={id} />
                              {LANG[id].name}
                            </span>
                            {code ? (
                              <pre className="code-static">
                                <code dangerouslySetInnerHTML={{ __html: highlight(code.replace(/\n$/, ''), id) }} />
                              </pre>
                            ) : (
                              <p className="muted small">{t('notWrittenYet')}</p>
                            )}
                          </div>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
}
