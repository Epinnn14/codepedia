/** Saving and loading progress as a file, so it survives clearing the browser and moves between computers. */
const PREFIX = 'codepedia:';

export interface ProgressFile {
  app: 'codepedia';
  version: 1;
  savedAt: string;
  data: Record<string, string>;
}

export function collectProgress(storage: Storage = localStorage): ProgressFile {
  const data: Record<string, string> = {};
  for (let i = 0; i < storage.length; i++) {
    const k = storage.key(i);
    if (k?.startsWith(PREFIX)) data[k.slice(PREFIX.length)] = storage.getItem(k) ?? '';
  }
  return { app: 'codepedia', version: 1, savedAt: new Date().toISOString(), data };
}

/** Throws with a short message when the text is not a codepedia progress file. Returns how many values were restored. */
export function restoreProgress(text: string, storage: Storage = localStorage): number {
  let file: Partial<ProgressFile>;
  try {
    file = JSON.parse(text);
  } catch {
    throw new Error('not a JSON file');
  }
  if (file?.app !== 'codepedia' || file.version !== 1 || typeof file.data !== 'object' || file.data === null) throw new Error('not a codepedia progress file');
  const entries = Object.entries(file.data).filter(([k, v]) => typeof k === 'string' && typeof v === 'string');
  for (const [k, v] of entries) storage.setItem(PREFIX + k, v);
  return entries.length;
}

export function downloadProgress() {
  const blob = new Blob([JSON.stringify(collectProgress(), null, 1)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `codepedia-progress-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
