/// <reference lib="webworker" />
import { done, rtIn, type RunRequest, say } from './protocol';
import { PYTHON_PRELUDE, tidyTraceback as tidy } from './python-tidy';
import TRACE from './trace.py?raw';
import type { Trace } from './types';

interface Pyodide {
  runPython(code: string, opts?: { globals?: unknown; filename?: string }): unknown;
  setStdout(o: { write: (b: Uint8Array) => number }): void;
  setStderr(o: { write: (b: Uint8Array) => number }): void;
  setStdin(o: { stdin: () => string | undefined } | { error: true }): void;
  globals: { get(name: string): (...a: unknown[]) => unknown };
  FS: { writeFile(path: string, data: string): void };
  loadPackagesFromImports(code: string, opts?: { messageCallback?: (m: string) => void; errorCallback?: (m: string) => void }): Promise<unknown>;
}

// matplotlib draws off-screen; after the program, every open figure is saved as a PNG
const FIGURES_BEFORE = `import os; os.environ['MPLBACKEND'] = 'AGG'`;
const FIGURES_AFTER = `
def __codepedia_figures():
    import sys
    if 'matplotlib.pyplot' not in sys.modules:
        return []
    import base64, io, warnings
    import matplotlib.pyplot as plt
    out = []
    for n in plt.get_fignums():
        buf = io.BytesIO()
        # saving warns about matplotlib internals the learner did not write
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            plt.figure(n).savefig(buf, format='png', dpi=100, bbox_inches='tight')
        out.append('data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode())
    plt.close('all')
    return out
__codepedia_figures()
`;

let py: Promise<Pyodide> | null = null;

function load(base: string) {
  say('Loading Python…');
  const url = rtIn(base, 'pyodide/pyodide.mjs');
  return import(/* @vite-ignore */ url).then((m) => m.loadPyodide({ indexURL: rtIn(base, 'pyodide/'), stdout: () => {}, stderr: () => {} }) as Promise<Pyodide>);
}

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, stdin, base, echo = true, trace = false } = e.data;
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
    // NumPy, pandas, matplotlib: loaded from public/rt/pyodide the first time a program imports them
    if (/^\s*(import|from)\s+(numpy|pandas|matplotlib)/m.test(code)) {
      say('Loading Python packages…');
      await p.loadPackagesFromImports(code, { messageCallback: () => {}, errorCallback: () => {} });
    }
    say('Running…', true);
    try {
      // a real file, so tracebacks can quote the line that failed
      p.FS.writeFile('/home/pyodide/main.py', code);
      p.runPython('import linecache; linecache.checkcache()', { globals });
      p.runPython(PYTHON_PRELUDE, { filename: '<codepedia>' });
      p.runPython(`import builtins; builtins.input.echo = ${echo ? 'True' : 'False'}`);
      p.runPython(FIGURES_BEFORE);
      if (trace) {
        p.runPython(TRACE, { filename: '<codepedia>' });
        const t = JSON.parse(p.globals.get('__codepedia_trace')(code, globals) as string) as Trace;
        p.runPython('import sys; sys.stdout.flush()');
        if (t.error) err += tidy(t.error.message) + '\n';
        done({ stdout: out, stderr: err, ok: !t.error, trace: t });
        return;
      }
      p.runPython(code, { globals, filename: '/home/pyodide/main.py' });
      p.runPython('import sys; sys.stdout.flush(); sys.stderr.flush()');
      const figs = p.runPython(FIGURES_AFTER) as { toJs(): string[]; destroy(): void } | undefined;
      const images = figs ? figs.toJs() : [];
      figs?.destroy();
      done({ stdout: out, stderr: err, ok: true, images: images.length ? images : undefined });
    } catch (x) {
      const msg = tidy(String((x as Error).message ?? x));
      done({ stdout: out, stderr: err + msg + '\n', ok: false });
    }
  } catch (x) {
    done({ stdout: '', stderr: `Python could not start: ${String(x)}`, ok: false });
  }
};
