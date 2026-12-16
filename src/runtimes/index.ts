import { LANG, type RunLang } from '../langs';
import { csharpRuntime } from './csharp';
import { kotlinRuntime } from './kotlin';
import type { Runtime } from './types';
import { wasmOjRuntime } from './wasmoj';
import { workerRuntime } from './worker-runtime';

export type { RunResult, Status } from './types';

const make: Record<RunLang, () => Runtime> = {
  sql: () => workerRuntime(() => new Worker(new URL('./sql.worker.ts', import.meta.url), { type: 'module' })),
  python: () => workerRuntime(() => new Worker(new URL('./python.worker.ts', import.meta.url), { type: 'module' })),
  javascript: () => workerRuntime(() => new Worker(new URL('./js.worker.ts', import.meta.url), { type: 'module' })),
  typescript: () => workerRuntime(() => new Worker(new URL('./ts.worker.ts', import.meta.url), { type: 'module' })),
  csharp: csharpRuntime,
  ruby: () => workerRuntime(() => new Worker(new URL('./ruby.worker.ts', import.meta.url), { type: 'module' })),
  php: () => workerRuntime(() => new Worker(new URL('./php.worker.ts', import.meta.url), { type: 'module' })),
  go: () => wasmOjRuntime('go', LANG.go.download),
  rust: () => wasmOjRuntime('rust', LANG.rust.download),
  c: () => wasmOjRuntime('c', LANG.c.download),
  cpp: () => wasmOjRuntime('cpp', LANG.cpp.download),
  java: () => wasmOjRuntime('java', LANG.java.download),
  kotlin: kotlinRuntime,
};

const cache = new Map<RunLang, Runtime>();
export function runtime(lang: RunLang): Runtime {
  let r = cache.get(lang);
  if (!r) cache.set(lang, (r = make[lang]()));
  return r;
}

/** the page must be cross-origin isolated for the WebAssembly compilers (see public/sw.js) */
export const isolated = () => typeof crossOriginIsolated !== 'undefined' && crossOriginIsolated;
