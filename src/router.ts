import { useSyncExternalStore } from 'react';

/** Hash routes: #/, #/python, #/python/loops, #/compare/map (a concept) or #/compare/loops (a topic), #/reference, #/project/python, #/ide?lang=go */
export interface Route {
  parts: string[];
  query: URLSearchParams;
}

const read = (): Route => {
  const h = location.hash.replace(/^#\/?/, '');
  const [path, q = ''] = h.split('?');
  return { parts: path.split('/').filter(Boolean).map(decodeURIComponent), query: new URLSearchParams(q) };
};

let current = read();
let key = location.hash;
const listeners = new Set<() => void>();
window.addEventListener('hashchange', () => {
  current = read();
  key = location.hash;
  listeners.forEach((f) => f());
});

export function useRoute(): Route {
  useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => key,
  );
  return current;
}

export const go = (hash: string) => {
  location.hash = hash;
};
