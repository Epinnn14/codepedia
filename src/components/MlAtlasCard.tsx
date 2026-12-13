import { atlasStatus } from '../atlas';
import { ML_ATLAS } from '../content';
import { t } from '../i18n';

/** After the Python data chapters: the way on to machine learning, on its own site. */
export default function MlAtlasCard() {
  const s = atlasStatus();
  const started = !!s && (s.exercises > 0 || s.resume !== null);
  return (
    <section className="exam-card next-site" aria-labelledby="next-site-h">
      <p className="next-site-tag">{t('nextSiteTag')}</p>
      <h2 id="next-site-h">{t('nextSiteTitle')}</h2>
      <p>{t('nextSiteText')}</p>
      {started && <p className="next-site-status">{t('atlasStatus', { ex: s.exercises, lv: s.levels })}</p>}
      <p className="exam-card-row">
        <a className="btn" href={(started && s.resume) || ML_ATLAS}>
          {started ? t('atlasResume') : t('openMlAtlas')}
        </a>
        <a className="btn ghost" href="#/ai">
          {t('aiNav')}
        </a>
      </p>
    </section>
  );
}
