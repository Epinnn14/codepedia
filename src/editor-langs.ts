import type { Language, LanguageSupport } from '@codemirror/language';
import { useSyncExternalStore } from 'react';
import type { LangId } from './langs';

/**
 * Syntax support, loaded per language the first time it is needed, so a Python page never downloads
 * the C++ or PHP grammars. Until a grammar has arrived, code is shown plain; components that use
 * highlighting call useLanguages() and render again once it is there.
 */
const LOADERS: Record<string, () => Promise<LanguageSupport>> = {
  python: () => import('@codemirror/lang-python').then((m) => m.python()),
  javascript: () => import('@codemirror/lang-javascript').then((m) => m.javascript()),
  typescript: () => import('@codemirror/lang-javascript').then((m) => m.javascript({ typescript: true })),
  go: () => import('@codemirror/lang-go').then((m) => m.go()),
  java: () => import('@codemirror/lang-java').then((m) => m.java()),
  rust: () => import('@codemirror/lang-rust').then((m) => m.rust()),
  cpp: () => import('@codemirror/lang-cpp').then((m) => m.cpp()),
  php: () => import('@codemirror/lang-php').then((m) => m.php()),
  csharp: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/clike')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.csharp))),
  kotlin: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/clike')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.kotlin))),
  ruby: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/ruby')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.ruby))),
  shell: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/shell')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.shell))),
  sql: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/sql')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.standardSQL))),
  yaml: () => Promise.all([import('@codemirror/language'), import('@codemirror/legacy-modes/mode/yaml')]).then(([l, m]) => new l.LanguageSupport(l.StreamLanguage.define(m.yaml))),
};
/** fence names that share a grammar */
const ALIAS: Record<string, string> = { json: 'javascript', c: 'cpp', bash: 'shell', sh: 'shell', yml: 'yaml' };

const cache = new Map<string, LanguageSupport>();
const pending = new Set<string>();
let version = 0;
const listeners = new Set<() => void>();

const keyOf = (id: string) => ALIAS[id] ?? id;

/** Starts loading a grammar (once) and resolves when it is ready. */
export function loadLanguage(id: string): Promise<void> {
  const key = keyOf(id);
  if (cache.has(key) || !LOADERS[key] || pending.has(key)) return Promise.resolve();
  pending.add(key);
  return LOADERS[key]()
    .then((s) => {
      cache.set(key, s);
      version++;
      listeners.forEach((f) => f());
    })
    .catch(() => {
      /* offline before the grammar was cached: the code stays plain */
    })
    .finally(() => pending.delete(key));
}

/** Syntax support for a language id (also "bash", "json" and friends), or null while it loads. */
export function languageSupport(id: LangId | string): LanguageSupport | null {
  const s = cache.get(keyOf(id));
  if (!s) void loadLanguage(id);
  return s ?? null;
}

export const parserOf = (id: string): Language | null => languageSupport(id)?.language ?? null;

/** A number that changes whenever another grammar has loaded: use it to render highlighted code again. */
export function useLanguages(): number {
  return useSyncExternalStore(
    (f) => (listeners.add(f), () => listeners.delete(f)),
    () => version,
  );
}
