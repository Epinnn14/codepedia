import { type RunOptions, type RunResult, type Runtime, type Status, TIME_LIMIT_MS } from './types';

interface Reply {
  type: 'status' | 'done';
  message?: string;
  /** the program itself started: the time limit starts now */
  running?: boolean;
  result?: Omit<RunResult, 'ms'>;
}

/**
 * A runtime that lives in a Web Worker: a slow or endless program never freezes the page,
 * and Stop (or the time limit) simply replaces the worker.
 */
export function workerRuntime(make: () => Worker, opts: { base?: () => Record<string, unknown> } = {}): Runtime {
  let worker: Worker | null = null;
  let cancel: ((why: 'timeout' | 'user') => void) | null = null;

  const fresh = () => (worker ??= make());

  return {
    run(code: string, stdin: string, status: Status, runOpts: RunOptions = {}) {
      const w = fresh();
      const t0 = performance.now();
      return new Promise<RunResult>((resolve) => {
        const finish = (r: Omit<RunResult, 'ms'>) => {
          clearTimeout(timer);
          w.removeEventListener('message', onMessage);
          w.removeEventListener('error', onError);
          cancel = null;
          resolve({ ...r, ms: Math.round(performance.now() - t0) });
        };
        const onMessage = (e: MessageEvent<Reply>) => {
          if (e.data.type === 'status') {
            status(e.data.message ?? '');
            if (e.data.running) {
              clearTimeout(timer);
              timer = setTimeout(() => cancel?.('timeout'), TIME_LIMIT_MS);
            }
          }
          else if (e.data.type === 'done') finish(e.data.result!);
        };
        const onError = (e: ErrorEvent) => {
          e.preventDefault();
          kill();
          finish({ stdout: '', stderr: `The runtime crashed: ${e.message || 'unknown error'}`, ok: false });
        };
        const kill = () => {
          w.terminate();
          if (worker === w) worker = null;
        };
        cancel = (why) => {
          kill();
          finish({ stdout: '', stderr: '', ok: false, stopped: why });
        };
        // downloading a compiler the first time can take a while; the program itself gets TIME_LIMIT_MS
        let timer = setTimeout(() => cancel?.('timeout'), 10 * 60_000);
        w.addEventListener('message', onMessage);
        w.addEventListener('error', onError);
        w.postMessage({ code, stdin, base: document.baseURI, limit: TIME_LIMIT_MS, echo: runOpts.echoInput ?? true, trace: runOpts.trace ?? false, ...(opts.base?.() ?? {}) });
      });
    },
    stop() {
      cancel?.('user');
    },
  };
}
