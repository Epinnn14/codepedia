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

// lessons marked as read: "python/loops"
let read = new Set<string>(load<string[]>('read', []));
const listeners = new Set<() => void>();
export function toggleRead(id: string) {
  read = new Set(read);
  if (read.has(id)) read.delete(id);
  else read.add(id);
  save('read', [...read]);
  listeners.forEach((f) => f());
}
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
