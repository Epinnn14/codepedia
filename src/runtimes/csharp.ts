import { type RunResult, type Runtime, type Status, TIME_LIMIT_MS, rtUrl } from './types';

/**
 * C#: Roslyn (the real C# compiler) and .NET built to WebAssembly (WasmSharp). WasmSharp runs
 * in its own Web Worker; we keep a handle on it so Stop and the time limit can end a program.
 */
interface Diag {
  id: string;
  message: string;
  location: { start: number };
  severity: string;
}
interface Mod {
  createCompilationAsync(code: string): Promise<{ run(): Promise<{ success: boolean; stdOut: string | null; stdErr: string | null; diagnostics: Diag[] }> }>;
}

let modP: Promise<{ mod: Mod; worker: Worker | null }> | null = null;

async function init() {
  const m = await import(/* @vite-ignore */ rtUrl('csharp/index.js'));
  const Original = window.Worker;
  let worker: Worker | null = null;
  window.Worker = class extends Original {
    constructor(url: string | URL, opts?: WorkerOptions) {
      super(url, opts);
      worker = this;
    }
  };
  try {
    const mod = (await m.WasmSharpModule.initializeAsync({ assembliesUrl: rtUrl('csharp/') })) as Mod;
    return { mod, worker };
  } finally {
    window.Worker = Original;
  }
}

/**
 * The browser build of .NET has no keyboard, so Console.ReadLine and a few Write overloads are
 * missing. This Console (in the program's own namespace, so it wins over System.Console) adds
 * them on top of Console.Out and reads the program's input.
 */
const shim = (stdin: string) => `
static class Console {
  static readonly System.IO.StringReader __in = new System.IO.StringReader(${JSON.stringify(stdin)});
  public static string ReadLine() { return __in.ReadLine(); }
  public static int Read() { return __in.Read(); }
  public static void WriteLine() { System.Console.Out.WriteLine(); }
  public static void WriteLine(object value) { System.Console.Out.WriteLine(value); }
  public static void WriteLine(string value) { System.Console.Out.WriteLine(value); }
  public static void WriteLine(string format, params object[] args) { System.Console.Out.WriteLine(string.Format(format, args)); }
  public static void Write(object value) { System.Console.Out.Write(value); }
  public static void Write(string value) { System.Console.Out.Write(value); }
  public static void Write(string format, params object[] args) { System.Console.Out.Write(string.Format(format, args)); }
  public static System.IO.TextWriter Out { get { return System.Console.Out; } }
  public static System.IO.TextWriter Error { get { return System.Console.Out; } }
  public static System.IO.TextReader In { get { return __in; } }
  public static void Clear() { }
}
`;

export function csharpRuntime(): Runtime {
  let stop: ((why: 'timeout' | 'user') => void) | null = null;
  return {
    async run(code: string, stdin: string, status: Status): Promise<RunResult> {
      const t0 = performance.now();
      const ms = () => Math.round(performance.now() - t0);
      const halted = new Promise<{ stopped: 'timeout' | 'user' }>((r) => (stop = (why) => r({ stopped: why })));
      const reset = (why: 'timeout' | 'user'): RunResult => {
        const old = modP;
        modP = null;
        void old?.then((x) => x.worker?.terminate());
        return { stdout: '', stderr: '', ok: false, stopped: why, ms: ms() };
      };
      try {
        if (!modP) status('Getting C# ready (Roslyn + .NET, 41 MB the first time, then it works offline)…');
        const ready = await Promise.race([(modP ??= init().catch((e) => ((modP = null), Promise.reject(e)))), halted]);
        if ('stopped' in ready) return reset(ready.stopped);
        status('Compiling C#…');
        const comp = await ready.mod.createCompilationAsync(code + '\n' + shim(stdin));
        status('Running…');
        const timer = setTimeout(() => stop?.('timeout'), TIME_LIMIT_MS);
        const r = await Promise.race([comp.run(), halted]);
        clearTimeout(timer);
        if ('stopped' in r) return reset(r.stopped);
        if (!r.success) {
          const own = r.diagnostics.filter((d) => d.severity === 'Error' && d.location.start < code.length);
          const lines = own.map((d) => {
            const before = code.slice(0, d.location.start).split('\n');
            return `Program.cs(${before.length},${before.at(-1)!.length + 1}): error ${d.id}: ${d.message}`;
          });
          const other = r.diagnostics.filter((d) => d.severity === 'Error' && d.location.start >= code.length).map((d) => `${d.id}: ${d.message}`);
          if (lines.length || other.length) return { stdout: r.stdOut ?? '', stderr: '', ok: false, compileError: [...lines, ...other].join('\n'), ms: ms() };
        }
        return { stdout: r.stdOut ?? '', stderr: r.stdErr ?? '', ok: r.success, ms: ms() };
      } catch (x) {
        return { stdout: '', stderr: String((x as Error)?.message ?? x), ok: false, ms: ms() };
      } finally {
        stop = null;
      }
    },
    stop() {
      stop?.('user');
    },
  };
}
