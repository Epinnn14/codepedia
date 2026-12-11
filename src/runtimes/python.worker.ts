/// <reference lib="webworker" />
import { done, rtIn, type RunRequest, say } from './protocol';
import { PYTHON_PRELUDE, tidyTraceback as tidy } from './python-tidy';

interface Pyodide {
  runPython(code: string, opts?: { globals?: unknown; filename?: string }): unknown;
  setStdout(o: { write: (b: Uint8Array) => number }): void;
  setStderr(o: { write: (b: Uint8Array) => number }): void;
  setStdin(o: { stdin: () => string | undefined } | { error: true }): void;
  globals: { get(name: string): (...a: unknown[]) => unknown };
  FS: { writeFile(path: string, data: string): void };
}

let py: Promise<Pyodide> | null = null;

function load(base: string) {
  say('Loading Python…');
  const url = rtIn(base, 'pyodide/pyodide.mjs');
  return import(/* @vite-ignore */ url).then((m) => m.loadPyodide({ indexURL: rtIn(base, 'pyodide/'), stdout: () => {}, stderr: () => {} }) as Promise<Pyodide>);
}

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, stdin, base, echo = true } = e.data;
  try {
    const p = await (py ??= load(base));
    let out = '';
    let err = '';
    const dec = new TextDecoder();
    const dec2 = new TextDecoder();
    p.setStdout({ write: (b) => ((out += dec.decode(b, { stream: true })), b.length) });
    p.setStderr({ write: (b) => ((err += dec2.decode(b, { stream: true })), b.length) });
    const lines = stdin.split('\n');
    if (lines.at(-1) === '') lines.pop();
    let i = 0;
    p.setStdin({ stdin: () => (i < lines.length ? lines[i++] + '\n' : undefined) });
    const globals = p.globals.get('dict')() as { set(key: string, value: unknown): void };
    globals.set('__name__', '__main__');
    globals.set('__file__', '/home/pyodide/main.py');
    say('Running…', true);
    try {
      // a real file, so tracebacks can quote the line that failed
      p.FS.writeFile('/home/pyodide/main.py', code);
      p.runPython('import linecache; linecache.checkcache()', { globals });
      p.runPython(PYTHON_PRELUDE, { filename: '<codepedia>' });
      p.runPython(`import builtins; builtins.input.echo = ${echo ? 'True' : 'False'}`);
      p.runPython(code, { globals, filename: '/home/pyodide/main.py' });
      p.runPython('import sys; sys.stdout.flush(); sys.stderr.flush()');
      done({ stdout: out, stderr: err, ok: true });
    } catch (x) {
      const msg = tidy(String((x as Error).message ?? x));
      done({ stdout: out, stderr: err + msg + '\n', ok: false });
    }
  } catch (x) {
    done({ stdout: '', stderr: `Python could not start: ${String(x)}`, ok: false });
  }
};
