import { atlasStatus, dataAtlasStatus } from '../atlas';
import { DATA_ATLAS, ML_ATLAS } from '../content';
import { t } from '../i18n';

/** After the Python data chapters: the two ways on, each on its own site. */
export default function MlAtlasCard() {
  const s = atlasStatus();
  const started = !!s && (s.exercises > 0 || s.resume !== null);
  const d = dataAtlasStatus();
  const dStarted = !!d && (d.exercises > 0 || d.resume !== null);
  return (
    <div className="next-sites">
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
      <section className="exam-card next-site" aria-labelledby="data-site-h">
        <p className="next-site-tag">{t('nextSiteTag')}</p>
        <h2 id="data-site-h">{t('dataSiteTitle')}</h2>
        <p>{t('dataSiteText')}</p>
        {dStarted && <p className="next-site-status">{t('dataAtlasStatus', { ex: d.exercises, lv: d.levels })}</p>}
        <p className="exam-card-row">
          <a className="btn" href={(dStarted && d.resume) || DATA_ATLAS}>
            {dStarted ? t('dataAtlasResume') : t('openDataAtlas')}
          </a>
        </p>
      </section>
    </div>
  );
}
