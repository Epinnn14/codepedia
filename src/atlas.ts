import { ML_ATLAS } from './content';

/** What this learner has done in ml-atlas. Both sites share an origin, so its localStorage is readable here. */
export interface AtlasStatus {
  exercises: number;
  levels: number;
  /** the lesson visited last, as an ml-atlas address */
  resume: string | null;
}

export function atlasStatus(storage: Storage = localStorage): AtlasStatus | null {
  try {
    const raw = storage.getItem('ml-atlas:progress');
    if (!raw) return null;
    const p = JSON.parse(raw) as { passed?: object; levels?: object; visited?: Record<string, number> };
    const last = Object.entries(p.visited ?? {}).sort((a, b) => b[1] - a[1])[0]?.[0];
    return {
      exercises: Object.keys(p.passed ?? {}).filter((k) => !k.startsWith('project-')).length,
      levels: Object.keys(p.levels ?? {}).length,
      resume: last ? `${ML_ATLAS}#/lesson/${encodeURIComponent(last)}` : null,
    };
  } catch {
    return null;
  }
}
