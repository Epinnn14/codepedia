import { DATA_ATLAS, ML_ATLAS } from './content';

/** What this learner has done in a sister site (ml-atlas, data-atlas). The sites share an origin, so their localStorage is readable here. */
export interface AtlasStatus {
  exercises: number;
  levels: number;
  /** the lesson visited last, as an address on that site */
  resume: string | null;
}

function siteStatus(key: string, base: string, storage: Storage): AtlasStatus | null {
  try {
    const raw = storage.getItem(key);
    if (!raw) return null;
    const p = JSON.parse(raw) as { passed?: object; levels?: object; visited?: Record<string, number> };
    const last = Object.entries(p.visited ?? {}).sort((a, b) => b[1] - a[1])[0]?.[0];
    return {
      exercises: Object.keys(p.passed ?? {}).filter((k) => !k.startsWith('project-')).length,
      levels: Object.keys(p.levels ?? {}).length,
      resume: last ? `${base}#/lesson/${encodeURIComponent(last)}` : null,
    };
  } catch {
    return null;
  }
}

export const atlasStatus = (storage: Storage = localStorage) => siteStatus('ml-atlas:progress', ML_ATLAS, storage);
export const dataAtlasStatus = (storage: Storage = localStorage) => siteStatus('data-atlas:progress', DATA_ATLAS, storage);
