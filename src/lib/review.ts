import { useSyncExternalStore } from 'react';
import { load, save } from '../store';

/**
 * Questions answered wrongly come back. A wrong answer schedules the question for tomorrow; each
 * right answer on or after the due day pushes it further out (3, then 7 days), and after that it
 * is considered learned. A right answer before the due day changes nothing, so answering again
 * straight after reading the explanation does not count as remembering.
 */
const INTERVALS = [1, 3, 7];

interface Entry {
  due: string; // YYYY-MM-DD, local time
  step: number;
}

/** progress key of a question in a chapter's exam pool (the same in both languages) */
export const questionKey = (lang: string, slug: string, index: number) => `${lang}/${slug}/${index}`;

export function today(offset = 0, now = new Date()): string {
  const d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + offset);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

let missed: Record<string, Entry> = load<Record<string, Entry>>('missed', {});
const listeners = new Set<() => void>();

/** The next state of one question after an answer (exported for the tests). */
export function nextEntry(entry: Entry | undefined, right: boolean, now = new Date()): Entry | undefined {
  if (!right) return { due: today(INTERVALS[0], now), step: 0 };
  if (!entry || entry.due > today(0, now)) return entry;
  const step = entry.step + 1;
  return step >= INTERVALS.length ? undefined : { due: today(INTERVALS[step], now), step };
}

export function recordAnswer(key: string, right: boolean) {
  const before = missed[key];
  const after = nextEntry(before, right);
  if (after === before) return;
  const copy = { ...missed };
  if (after) copy[key] = after;
  else delete copy[key];
  missed = copy;
  save('missed', missed);
  listeners.forEach((f) => f());
}

export function useMissed(): Record<string, Entry> {
  return useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => missed,
  );
}

/** Questions of one language that are due today or earlier, oldest first. */
export function dueQuestions(all: Record<string, Entry>, lang: string): { slug: string; index: number }[] {
  const now = today();
  return Object.entries(all)
    .filter(([k, e]) => k.startsWith(`${lang}/`) && e.due <= now)
    .sort((a, b) => (a[1].due < b[1].due ? -1 : a[1].due > b[1].due ? 1 : 0))
    .map(([k]) => {
      const [, slug, index] = k.split('/');
      return { slug, index: Number(index) };
    });
}
