import type { Trace } from './types';

/** Messages between a runtime worker and the page (see worker-runtime.ts). */
export interface RunRequest {
  code: string;
  stdin: string;
  /** the page's base URL, to find public/rt */
  base: string;
  /** Python: show what input() read (see RunOptions) */
  echo?: boolean;
  /** Python: record every step (see RunOptions.trace) */
  trace?: boolean;
}

export const say = (message: string, running = false) => postMessage({ type: 'status', message, running });
export const done = (result: { stdout: string; stderr: string; ok: boolean; compileError?: string; images?: string[]; trace?: Trace }) =>
  postMessage({ type: 'done', result });
export const rtIn = (base: string, path: string) => new URL(`rt/${path}`, base).href;
