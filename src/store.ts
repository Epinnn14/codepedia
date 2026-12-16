import { useSyncExternalStore } from 'react';

/** Small localStorage-backed values (progress, IDE code and settings), safe in private mode. */
export function load<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(`codepedia:${key}`);
    return raw === null ? fallback : (JSON.parse(raw) as T);
  } catch {
    return fallback;
  }
}
export function save(key: string, value: unknown) {
  try {
    localStorage.setItem(`codepedia:${key}`, JSON.stringify(value));
  } catch {
    /* full or blocked: the session still works */
  }
}

// lessons marked as read: "python/loops", with the day each was finished
let read = new Set<string>(load<string[]>('read', []));
let doneAt = load<Record<string, string>>('doneAt', {});
const listeners = new Set<() => void>();
const today = () => new Date().toISOString().slice(0, 10);
function setRead(id: string, on: boolean) {
  read = new Set(read);
  doneAt = { ...doneAt };
  if (on) {
    read.add(id);
    doneAt[id] ??= today();
  } else {
    read.delete(id);
    delete doneAt[id];
  }
  save('read', [...read]);
  save('doneAt', doneAt);
  listeners.forEach((f) => f());
}
export function toggleRead(id: string) {
  setRead(id, !read.has(id));
}
/** Marks a chapter as finished (once); used when its progress reaches 100%. */
export function markRead(id: string) {
  if (!read.has(id)) setRead(id, true);
}
/** The day a chapter was finished, as YYYY-MM-DD, if known. */
export const doneDate = (id: string): string | undefined => doneAt[id];
export function useRead(): Set<string> {
  return useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => read,
  );
}

// chapter exams passed with 100%: "python/loops"
let passed = new Set<string>(load<string[]>('passed', []));
const examListeners = new Set<() => void>();
export function markPassed(id: string) {
  if (passed.has(id)) return;
  passed = new Set(passed).add(id);
  save('passed', [...passed]);
  examListeners.forEach((f) => f());
}
export function usePassed(): Set<string> {
  return useSyncExternalStore(
    (f) => (examListeners.add(f), () => examListeners.delete(f)),
    () => passed,
  );
}

export type Theme = 'light' | 'dark';
export function setTheme(theme: Theme) {
  document.documentElement.dataset.theme = theme;
  try {
    localStorage.setItem('codepedia:theme', theme);
  } catch {
    /* fine */
  }
}
