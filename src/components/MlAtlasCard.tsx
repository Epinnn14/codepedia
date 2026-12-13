import { ML_ATLAS } from '../content';
import { t } from '../i18n';

/** After the last Python data chapter: the way on to machine learning, on its own site. */
export default function MlAtlasCard() {
  return (
    <section className="exam-card next-site" aria-labelledby="next-site-h">
      <p className="next-site-tag">{t('nextSiteTag')}</p>
      <h2 id="next-site-h">{t('nextSiteTitle')}</h2>
      <p>{t('nextSiteText')}</p>
      <p className="exam-card-row">
        <a className="btn" href={ML_ATLAS} target="_blank" rel="noopener">
          {t('openMlAtlas')} ↗
        </a>
        <a className="btn ghost" href="#/ai">
          {t('aiNav')}
        </a>
      </p>
    </section>
  );
}

