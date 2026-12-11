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
namespace System.Runtime.CompilerServices
{
    public ref struct DefaultInterpolatedStringHandler
    {
        private System.Text.StringBuilder _b;
        public DefaultInterpolatedStringHandler(int literalLength, int formattedCount) { _b = new System.Text.StringBuilder(literalLength + formattedCount * 8); }
        public DefaultInterpolatedStringHandler(int literalLength, int formattedCount, System.IFormatProvider provider) { _b = new System.Text.StringBuilder(literalLength + formattedCount * 8); }
        public void AppendLiteral(string value) { _b.Append(value); }
        public void AppendFormatted<T>(T value) { _b.Append(__F(value, null)); }
        public void AppendFormatted<T>(T value, string format) { _b.Append(__F(value, format)); }
        public void AppendFormatted<T>(T value, int alignment) { _b.Append(__P(__F(value, null), alignment)); }
        public void AppendFormatted<T>(T value, int alignment, string format) { _b.Append(__P(__F(value, format), alignment)); }
        public void AppendFormatted(string value) { _b.Append(value); }
        public void AppendFormatted(string value, int alignment = 0, string format = null) { _b.Append(__P(value ?? "", alignment)); }
        public void AppendFormatted(object value, int alignment = 0, string format = null) { _b.Append(__P(__F(value, format), alignment)); }
        static string __F<T>(T v, string f) { if (v is System.IFormattable x) return x.ToString(f, System.Globalization.CultureInfo.InvariantCulture); return v == null ? "" : v.ToString(); }
        static string __P(string s, int a) { return a >= 0 ? s.PadLeft(a) : s.PadRight(-a); }
        public override string ToString() { return _b.ToString(); }
        public string ToStringAndClear() { string s = _b.ToString(); _b.Clear(); return s; }
    }
}

namespace System.Linq
{
    // overloads the trimmed browser System.Linq left out
    static class CodepediaLinq
    {
        public static int Sum(this System.Collections.Generic.IEnumerable<int> s) { int t = 0; foreach (var x in s) t += x; return t; }
        public static long Sum(this System.Collections.Generic.IEnumerable<long> s) { long t = 0; foreach (var x in s) t += x; return t; }
        public static double Sum(this System.Collections.Generic.IEnumerable<double> s) { double t = 0; foreach (var x in s) t += x; return t; }
        public static decimal Sum(this System.Collections.Generic.IEnumerable<decimal> s) { decimal t = 0; foreach (var x in s) t += x; return t; }
        public static double Average(this System.Collections.Generic.IEnumerable<int> s) { long t = 0; int n = 0; foreach (var x in s) { t += x; n++; } if (n == 0) throw new System.InvalidOperationException("Sequence contains no elements"); return (double)t / n; }
        public static double Average(this System.Collections.Generic.IEnumerable<double> s) { double t = 0; int n = 0; foreach (var x in s) { t += x; n++; } if (n == 0) throw new System.InvalidOperationException("Sequence contains no elements"); return t / n; }
        public static System.Collections.Generic.IEnumerable<(A First, B Second)> Zip<A, B>(this System.Collections.Generic.IEnumerable<A> a, System.Collections.Generic.IEnumerable<B> b) { using var x = a.GetEnumerator(); using var y = b.GetEnumerator(); while (x.MoveNext() && y.MoveNext()) yield return (x.Current, y.Current); }
    }
}
`;

/**
 * .NET runs the program through reflection here, so an uncaught exception arrives wrapped in a
 * TargetInvocationException with the runner's own frames. Show it the way `dotnet run` does.
 */
export function tidyCsharpError(err: string): string {
  if (!err.includes('TargetInvocationException')) return err;
  const inner = err.split(' ---> ')[1] ?? err;
  const lines = inner
    .split('\n')
    .map((l) => l.trimEnd())
    .filter((l) => l && !/Exception_EndOfInnerExceptionStack|at System\.Reflection\.|at WasmSharp\./.test(l));
  return `Unhandled exception. ${lines.join('\n')}\n`;
}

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
        return { stdout: r.stdOut ?? '', stderr: tidyCsharpError(r.stdErr ?? ''), ok: r.success, ms: ms() };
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
