import { useCallback, useEffect, useRef, useState } from 'react';
import type { RunLang } from './langs';
import { runtime, type RunResult } from './runtimes';
import type { RunOptions } from './runtimes/types';

export interface RunState {
  running: boolean;
  status: string;
  result: RunResult | null;
}

/** Run code with a language's runtime; only one run at a time per hook. */
export function useRun(lang: RunLang) {
  const [state, setState] = useState<RunState>({ running: false, status: '', result: null });
  const alive = useRef(true);
  useEffect(() => {
    alive.current = true; // StrictMode mounts twice in development
    return () => void (alive.current = false);
  }, []);

  const run = useCallback(
    async (code: string, stdin: string, opts?: RunOptions) => {
      setState({ running: true, status: '', result: null });
      const result = await runtime(lang).run(code, stdin, (status) => alive.current && setState((s) => ({ ...s, status })), opts);
      if (alive.current) setState({ running: false, status: '', result });
      return result;
    },
    [lang],
  );
  const stop = useCallback(() => runtime(lang).stop(), [lang]);
  const clear = useCallback(() => setState({ running: false, status: '', result: null }), []);
  return { ...state, run, stop, clear };
}
