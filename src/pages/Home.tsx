import { lazy, Suspense } from 'react';
import Continue from '../components/Continue';
import { gitUnlocked, hasLessons, lessonCount, lessonInfo, TOPICS } from '../content';
import { usePassed } from '../store';
import { t, useLocale } from '../i18n';
import { LANGS } from '../langs';

// the editor and the runtimes load after the page shows; until then the example is plain code
const Runnable = lazy(() => import('../components/Runnable'));

export default function Home() {
  const locale = useLocale();
  const first = LANGS.find((l) => hasLessons(l.id)) ?? LANGS[0];
  const gitOpen = gitUnlocked(usePassed());
  return (
    <div className="home">
      <section className="hero">
        <h1>
          code<span>pedia</span>
        </h1>
        <p className="lede">{t('tagline')}</p>
        <p className="hero-text">{t('intro')}</p>
        <p className="hero-cta">
          <a className="btn" href={`#/${first.id}`}>
            {t('startHere', { lang: first.name })}
          </a>
          <a className="btn ghost" href="#/ide">
            {t('openIde')}
          </a>
        </p>
      </section>

      <Continue />

      <section className="shelf-wrap" aria-labelledby="shelf-h">
        <h2 id="shelf-h">{t('shelfTitle')}</h2>
        <ol className="shelf">
          {LANGS.map((l, i) => {
            const n = lessonCount(l.id);
            return (
              <li key={l.id}>
                <a className="spine" href={`#/${l.id}`} style={{ '--spine': l.color } as React.CSSProperties}>
                  <span className="spine-no">{String(i + 1).padStart(2, '0')}</span>
                  <span className="spine-name">{l.name}</span>
                  <span className="spine-foot">{n ? `${n} ${t('topics')}` : t('comingSoon')}</span>
                </a>
              </li>
            );
          })}
        </ol>
        <p className="note">{t('offlineNote')}</p>
      </section>

      <section className="try" aria-labelledby="try-h">
        <h2 id="try-h">{t('tryIt')}</h2>
        <Suspense fallback={<pre className="code-wait">{LANGS[0].hello}</pre>}>
          <Runnable lang="python" code={LANGS[0].hello} stdin="" expected={'hello what can we build now?\n'} title="main.py" index={1} />
        </Suspense>
      </section>

      <section className={`ai-card git-card ${gitOpen ? '' : 'is-locked'}`} aria-labelledby="git-card-h">
        <h2 id="git-card-h">
          {!gitOpen && <span aria-hidden="true">🔒 </span>}
          {t('tracksTitle')}
        </h2>
        <p>{t('tracksCardText')}</p>
        {gitOpen ? (
          <a className="btn ghost" href="#/tracks">
            {t('tracksOpenBtn')}
          </a>
        ) : (
          <p className="muted small">{t('gitLockedText')}</p>
        )}
      </section>

      <section className="ai-card" aria-labelledby="ai-card-h">
        <h2 id="ai-card-h">{t('aiCardTitle')}</h2>
        <p>{t('aiCardText')}</p>
        <a className="btn ghost" href="#/ai">
          {t('aiNav')}
        </a>
      </section>

      <section className="topic-index" aria-labelledby="idx-h">
        <h2 id="idx-h">{t('indexTitle')}</h2>
        <p>{t('indexText')}</p>
        <div className="levels">
          {(['beginner', 'intermediate', 'advanced'] as const).map((lv) => (
            <div key={lv} className="level-col">
              <h3>{t(lv)}</h3>
              <ol start={TOPICS.findIndex((x) => x.level === lv) + 1}>
                {TOPICS.filter((x) => x.level === lv).map((x) => (
                  <li key={x.slug}>{lessonInfo(first.id, x.slug, locale) ? <a href={`#/${first.id}/${x.slug}`}>{x.title[locale]}</a> : x.title[locale]}</li>
                ))}
              </ol>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
