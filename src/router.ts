import { useSyncExternalStore } from 'react';

/** Hash routes: #/, #/python, #/python/loops, #/difference/map (a concept) or #/difference/loops (a topic; #/compare/... still works), #/reference/python or #/reference?langs=go,rust, #/project/python, #/ide?lang=go */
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
