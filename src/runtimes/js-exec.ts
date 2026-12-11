import { formatArgs, inspect } from './inspect';

/**
 * Runs a script inside this worker the way a terminal would show it: console output collected,
 * prompt() reading the next line of the program's input, and the run counted as finished once
 * the script and every pending timer are done.
 */
export async function execJs(code: string, stdin: string, file: string, lineOffset = 0, showLine = true) {
  let out = '';
  let err = '';
  const lines = stdin.split('\n');
  if (lines.at(-1) === '') lines.pop();
  let next = 0;
  const g = self as unknown as Record<string, unknown>;
  const log = (...a: unknown[]) => (out += formatArgs(a) + '\n');
  const warn = (...a: unknown[]) => (err += formatArgs(a) + '\n');
  let groups = 0;
  const indent = (s: string) => s.split('\n').map((l) => '  '.repeat(groups) + l).join('\n');
  const counts = new Map<string, number>();
  const timers = new Map<string, number>();
  const con = {
    log: (...a: unknown[]) => (out += indent(formatArgs(a)) + '\n'),
    info: (...a: unknown[]) => (out += indent(formatArgs(a)) + '\n'),
    debug: (...a: unknown[]) => (out += indent(formatArgs(a)) + '\n'),
    error: warn,
    warn,
    dir: (v: unknown) => log(inspect(v)),
    table: (v: unknown) => log(inspect(v)),
    group: (...a: unknown[]) => (a.length && log(...a), groups++),
    groupEnd: () => (groups = Math.max(0, groups - 1)),
    count: (label = 'default') => (counts.set(label, (counts.get(label) ?? 0) + 1), log(`${label}: ${counts.get(label)}`)),
    time: (label = 'default') => timers.set(label, performance.now()),
    timeEnd: (label = 'default') => log(`${label}: ${(performance.now() - (timers.get(label) ?? performance.now())).toFixed(3)}ms`),
    assert: (ok: unknown, ...a: unknown[]) => ok || warn('Assertion failed' + (a.length ? ': ' + formatArgs(a) : '')),
  };

  // timers that keep the program alive, like in Node
  const realSet = setTimeout;
  const realClear = clearTimeout;
  const realSetI = setInterval;
  const realClearI = clearInterval;
  const live = new Set<number>();
  let wake: () => void = () => {};
  const check = () => live.size === 0 && wake();
  const sandbox = {
    console: con,
    prompt: (q?: string) => {
      if (q) out += q;
      const l = next < lines.length ? lines[next++] : null;
      if (q && l !== null) out += '\n';
      return l;
    },
    setTimeout: (fn: (...a: unknown[]) => void, ms?: number, ...a: unknown[]) => {
      const id = realSet(() => {
        live.delete(id as unknown as number);
        try {
          fn(...a);
        } catch (x) {
          report(x);
        }
        check();
      }, ms) as unknown as number;
      live.add(id);
      return id;
    },
    clearTimeout: (id: number) => (realClear(id), live.delete(id), check()),
    setInterval: (fn: (...a: unknown[]) => void, ms?: number, ...a: unknown[]) => {
      const id = realSetI(() => {
        try {
          fn(...a);
        } catch (x) {
          report(x);
        }
      }, ms) as unknown as number;
      live.add(id);
      return id;
    },
    clearInterval: (id: number) => (realClearI(id), live.delete(id), check()),
  };
  let failed = false;
  const report = (x: unknown) => {
    failed = true;
    err += describe(x, file, lineOffset, showLine) + '\n';
  };
  const onUnhandled = (e: PromiseRejectionEvent) => {
    e.preventDefault();
    report(e.reason);
  };
  self.addEventListener('unhandledrejection', onUnhandled);
  const saved: Record<string, unknown> = {};
  for (const k of Object.keys(sandbox)) {
    saved[k] = g[k];
    g[k] = (sandbox as Record<string, unknown>)[k];
  }
  try {
    const AsyncFunction = Object.getPrototypeOf(async () => {}).constructor;
    const fn = new AsyncFunction(`"use strict";\n${code}\n//# sourceURL=${file}`);
    await fn();
    // finished when no timer is pending and a couple of quiet turns of the event loop pass
    // (promise chains can start new timers after the last one fired)
    for (let quiet = 0; quiet < 3; ) {
      if (live.size) {
        await new Promise<void>((r) => (wake = r));
        quiet = 0;
      }
      await new Promise((r) => realSet(r, 0));
      quiet = live.size ? 0 : quiet + 1;
    }
  } catch (x) {
    report(x);
  } finally {
    for (const k of Object.keys(saved)) g[k] = saved[k];
    self.removeEventListener('unhandledrejection', onUnhandled);
  }
  return { stdout: out, stderr: err, ok: !failed };
}

/** "TypeError: x is not a function\n    at main.js:3:5" (line numbers of the learner's file) */
function describe(x: unknown, file: string, lineOffset: number, showLine: boolean) {
  if (!(x instanceof Error)) return `Uncaught ${inspect(x)}`;
  const head = `${x.name}: ${x.message}`;
  const at = (x.stack ?? '')
    .split('\n')
    .map((l) => l.match(new RegExp(`${file.replace('.', '\\.')}:(\\d+):(\\d+)`)))
    .find(Boolean);
  if (!at || !showLine) return head;
  // the AsyncFunction wrapper adds 2 lines and "use strict" one more before the code
  const line = Number(at[1]) - 3 - lineOffset;
  return line > 0 ? `${head}\n    at ${file}:${line}:${at[2]}` : head;
}
