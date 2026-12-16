import { useSyncExternalStore } from 'react';
import { load, save } from '../store';

/**
 * How far a learner got in one chapter, saved in the browser as it happens: the sections they
 * scrolled through, whether they ran an example, and their quiz answers. A chapter whose sections
 * are all read and whose quiz is fully answered counts as finished.
 */
export interface ChapterState {
  seen: string[];
  ran: boolean;
  quiz: (number | null)[];
}
const EMPTY: ChapterState = { seen: [], ran: false, quiz: [] };

let all = load<Record<string, ChapterState>>('chapters', {});
const listeners = new Set<() => void>();
function update(id: string, f: (c: ChapterState) => ChapterState) {
  const next = f(all[id] ?? EMPTY);
  all = { ...all, [id]: next };
  save('chapters', all);
  listeners.forEach((l) => l());
}

export function useChapter(id: string): ChapterState {
  return useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => all[id] ?? EMPTY,
  );
}
export const markSeen = (id: string, heading: string) => {
  if (!(all[id]?.seen ?? []).includes(heading)) update(id, (c) => ({ ...c, seen: [...c.seen, heading] }));
};
export const markRan = (id: string) => {
  if (!all[id]?.ran) update(id, (c) => ({ ...c, ran: true }));
};
export const saveQuiz = (id: string, quiz: (number | null)[]) => update(id, (c) => ({ ...c, quiz }));

/** Sections read and quiz questions answered, out of all of them. */
export function chapterProgress(c: ChapterState, headings: string[], questions: number) {
  const seen = headings.filter((h) => c.seen.includes(h)).length;
  const answered = c.quiz.slice(0, questions).filter((x) => x !== null).length;
  const total = headings.length + questions;
  return { seen, answered, pct: total ? Math.round(((seen + answered) / total) * 100) : 0, complete: seen === headings.length && answered === questions };
}
