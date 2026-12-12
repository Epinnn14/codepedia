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
/** Math with the constants and overloads the trimmed browser System.Math left out. */
static class Math
{
    public const double PI = 3.14159265358979323846;
    public const double E = 2.7182818284590452354;
    public const double Tau = 6.283185307179586476925;
    public static int Abs(int v) { return System.Math.Abs(v); }
    public static long Abs(long v) { return System.Math.Abs(v); }
    public static double Abs(double v) { return System.Math.Abs(v); }
    public static decimal Abs(decimal v) { return v < 0 ? -v : v; }
    public static int Max(int a, int b) { return a > b ? a : b; }
    public static long Max(long a, long b) { return a > b ? a : b; }
    public static double Max(double a, double b) { return System.Math.Max(a, b); }
    public static decimal Max(decimal a, decimal b) { return a > b ? a : b; }
    public static int Min(int a, int b) { return a < b ? a : b; }
    public static long Min(long a, long b) { return a < b ? a : b; }
    public static double Min(double a, double b) { return System.Math.Min(a, b); }
    public static decimal Min(decimal a, decimal b) { return a < b ? a : b; }
    public static int Clamp(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }
    public static long Clamp(long v, long lo, long hi) { return v < lo ? lo : v > hi ? hi : v; }
    public static double Clamp(double v, double lo, double hi) { return v < lo ? lo : v > hi ? hi : v; }
    public static int Sign(int v) { return v > 0 ? 1 : v < 0 ? -1 : 0; }
    public static int Sign(long v) { return v > 0 ? 1 : v < 0 ? -1 : 0; }
    public static int Sign(double v) { return v > 0 ? 1 : v < 0 ? -1 : 0; }
    public static double Sqrt(double v) { return System.Math.Sqrt(v); }
    public static double Cbrt(double v) { return v < 0 ? -System.Math.Pow(-v, 1.0 / 3) : System.Math.Pow(v, 1.0 / 3); }
    public static double Pow(double a, double b) { return System.Math.Pow(a, b); }
    public static double Exp(double v) { return System.Math.Exp(v); }
    public static double Log(double v) { return System.Math.Log(v); }
    public static double Log(double v, double b) { return System.Math.Log(v) / System.Math.Log(b); }
    public static double Log10(double v) { return System.Math.Log10(v); }
    public static double Log2(double v) { return System.Math.Log(v) / System.Math.Log(2); }
    public static double Sin(double v) { return System.Math.Sin(v); }
    public static double Cos(double v) { return System.Math.Cos(v); }
    public static double Tan(double v) { return System.Math.Tan(v); }
    public static double Atan(double v) { return System.Math.Atan(v); }
    public static double Atan2(double y, double x) { return System.Math.Atan2(y, x); }
    public static double Floor(double v) { return System.Math.Floor(v); }
    public static decimal Floor(decimal v) { return decimal.Floor(v); }
    public static double Ceiling(double v) { return System.Math.Ceiling(v); }
    public static decimal Ceiling(decimal v) { return decimal.Ceiling(v); }
    public static double Truncate(double v) { return v < 0 ? System.Math.Ceiling(v) : System.Math.Floor(v); }
    public static double Round(double v) { return System.Math.Round(v); }
    public static double Round(double v, int digits) { return System.Math.Round(v, digits); }
    public static double Round(double v, System.MidpointRounding mode) { return System.Math.Round(v, mode); }
    public static double Round(double v, int digits, System.MidpointRounding mode) { return System.Math.Round(v, digits, mode); }
    public static decimal Round(decimal v) { return decimal.Round(v); }
    public static decimal Round(decimal v, int digits) { return decimal.Round(v, digits); }
    public static decimal Round(decimal v, int digits, System.MidpointRounding mode) { return decimal.Round(v, digits, mode); }
    public static int DivRem(int a, int b, out int rem) { rem = a % b; return a / b; }
}

/** File reading and writing on top of FileStream, which the browser build keeps. */
static class File
{
    // the browser file system here cannot remove files, so deleted paths are remembered instead
    static readonly System.Collections.Generic.HashSet<string> __deleted = new System.Collections.Generic.HashSet<string>();
    static string __Write(string path) { __deleted.Remove(path); return path; }
    static string __Open(string path) { if (__deleted.Contains(path)) throw new System.IO.FileNotFoundException("Could not find file '" + path + "'.", path); return path; }
    public static bool Exists(string path) { return !__deleted.Contains(path) && new System.IO.FileInfo(path).Exists; }
    public static void Delete(string path) { if (new System.IO.FileInfo(path).Exists) { new System.IO.FileStream(__Write(path), System.IO.FileMode.Create).Dispose(); __deleted.Add(path); } }
    public static string ReadAllText(string path) { using var r = new System.IO.StreamReader(new System.IO.FileStream(__Open(path), System.IO.FileMode.Open, System.IO.FileAccess.Read)); return r.ReadToEnd(); }
    public static string[] ReadAllLines(string path) { var lines = new System.Collections.Generic.List<string>(); foreach (var l in ReadLines(path)) lines.Add(l); return lines.ToArray(); }
    public static System.Collections.Generic.IEnumerable<string> ReadLines(string path) { using var r = new System.IO.StreamReader(new System.IO.FileStream(__Open(path), System.IO.FileMode.Open, System.IO.FileAccess.Read)); string l; while ((l = r.ReadLine()) != null) yield return l; }
    public static void WriteAllText(string path, string text) { using var w = new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Create)); w.Write(text); }
    public static void AppendAllText(string path, string text) { using var w = new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Append)); w.Write(text); }
    public static void WriteAllLines(string path, System.Collections.Generic.IEnumerable<string> lines) { using var w = new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Create)); foreach (var l in lines) w.WriteLine(l); }
    public static void AppendAllLines(string path, System.Collections.Generic.IEnumerable<string> lines) { using var w = new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Append)); foreach (var l in lines) w.WriteLine(l); }
    public static System.IO.StreamWriter CreateText(string path) { return new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Create)); }
    public static System.IO.StreamWriter AppendText(string path) { return new System.IO.StreamWriter(new System.IO.FileStream(__Write(path), System.IO.FileMode.Append)); }
    public static System.IO.StreamReader OpenText(string path) { return new System.IO.StreamReader(new System.IO.FileStream(__Open(path), System.IO.FileMode.Open, System.IO.FileAccess.Read)); }
    public static byte[] ReadAllBytes(string path) { using var s = new System.IO.FileStream(__Open(path), System.IO.FileMode.Open, System.IO.FileAccess.Read); var m = new System.IO.MemoryStream(); s.CopyTo(m); return m.ToArray(); }
    public static void WriteAllBytes(string path, byte[] bytes) { using var s = new System.IO.FileStream(__Write(path), System.IO.FileMode.Create); s.Write(bytes, 0, bytes.Length); }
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
        public static T Max<T>(this System.Collections.Generic.IEnumerable<T> s) where T : System.IComparable<T> { bool any = false; T best = default; foreach (var x in s) { if (!any || x.CompareTo(best) > 0) best = x; any = true; } if (!any) throw new System.InvalidOperationException("Sequence contains no elements"); return best; }
        public static long Sum<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, long> f) { long t = 0; foreach (var x in s) t += f(x); return t; }
        public static double Sum<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, double> f) { double t = 0; foreach (var x in s) t += f(x); return t; }
        public static decimal Sum<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, decimal> f) { decimal t = 0; foreach (var x in s) t += f(x); return t; }
        public static decimal Average<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, decimal> f) { decimal t = 0; int n = 0; foreach (var x in s) { t += f(x); n++; } if (n == 0) throw new System.InvalidOperationException("Sequence contains no elements"); return t / n; }
        public static decimal Max<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, decimal> f) { bool any = false; decimal m = 0; foreach (var x in s) { var v = f(x); if (!any || v > m) m = v; any = true; } if (!any) throw new System.InvalidOperationException("Sequence contains no elements"); return m; }
        public static decimal Min<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, decimal> f) { bool any = false; decimal m = 0; foreach (var x in s) { var v = f(x); if (!any || v < m) m = v; any = true; } if (!any) throw new System.InvalidOperationException("Sequence contains no elements"); return m; }
        public static double Max<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, double> f) { bool any = false; double m = 0; foreach (var x in s) { var v = f(x); if (!any || v > m) m = v; any = true; } if (!any) throw new System.InvalidOperationException("Sequence contains no elements"); return m; }
        public static double Min<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, double> f) { bool any = false; double m = 0; foreach (var x in s) { var v = f(x); if (!any || v < m) m = v; any = true; } if (!any) throw new System.InvalidOperationException("Sequence contains no elements"); return m; }
        public static System.Linq.IOrderedEnumerable<T> OrderDescending<T>(this System.Collections.Generic.IEnumerable<T> s) { return s.OrderByDescending(x => x); }
        public static T MaxBy<T, K>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, K> key) where K : System.IComparable<K> { bool any = false; T best = default; K bk = default; foreach (var x in s) { var k = key(x); if (!any || k.CompareTo(bk) > 0) { best = x; bk = k; } any = true; } return best; }
        public static T MinBy<T, K>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, K> key) where K : System.IComparable<K> { bool any = false; T best = default; K bk = default; foreach (var x in s) { var k = key(x); if (!any || k.CompareTo(bk) < 0) { best = x; bk = k; } any = true; } return best; }
        public static System.Collections.Generic.IEnumerable<T> DistinctBy<T, K>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, K> key) { var seen = new System.Collections.Generic.HashSet<K>(); foreach (var x in s) if (seen.Add(key(x))) yield return x; }
        public static System.Collections.Generic.HashSet<T> ToHashSet<T>(this System.Collections.Generic.IEnumerable<T> s) { return new System.Collections.Generic.HashSet<T>(s); }
        public static double Average<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, int> f) { long t = 0; int n = 0; foreach (var x in s) { t += f(x); n++; } if (n == 0) throw new System.InvalidOperationException("Sequence contains no elements"); return (double)t / n; }
        public static double Average<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, double> f) { double t = 0; int n = 0; foreach (var x in s) { t += f(x); n++; } if (n == 0) throw new System.InvalidOperationException("Sequence contains no elements"); return t / n; }
        public static System.Collections.Generic.IEnumerable<T> Where<T>(this System.Collections.Generic.IEnumerable<T> s, System.Func<T, int, bool> f) { int i = 0; foreach (var x in s) if (f(x, i++)) yield return x; }
        public static T Find<T>(this System.Collections.Generic.List<T> l, System.Predicate<T> p) { foreach (var x in l) if (p(x)) return x; return default; }
        public static System.Collections.Generic.List<T> FindAll<T>(this System.Collections.Generic.List<T> l, System.Predicate<T> p) { var r = new System.Collections.Generic.List<T>(); foreach (var x in l) if (p(x)) r.Add(x); return r; }
        public static bool Exists<T>(this System.Collections.Generic.List<T> l, System.Predicate<T> p) { foreach (var x in l) if (p(x)) return true; return false; }
        public static bool TrueForAll<T>(this System.Collections.Generic.List<T> l, System.Predicate<T> p) { foreach (var x in l) if (!p(x)) return false; return true; }
        public static void ForEach<T>(this System.Collections.Generic.List<T> l, System.Action<T> a) { foreach (var x in l) a(x); }
        public static System.Collections.Generic.List<U> ConvertAll<T, U>(this System.Collections.Generic.List<T> l, System.Func<T, U> f) { var r = new System.Collections.Generic.List<U>(l.Count); foreach (var x in l) r.Add(f(x)); return r; }
        public static T Peek<T>(this System.Collections.Generic.Queue<T> q) { foreach (var x in q) return x; throw new System.InvalidOperationException("Queue empty."); }
        public static T Peek<T>(this System.Collections.Generic.Stack<T> s) { foreach (var x in s) return x; throw new System.InvalidOperationException("Stack empty."); }
        public static V GetValueOrDefault<K, V>(this System.Collections.Generic.IDictionary<K, V> d, K key, V fallback = default) { return d.TryGetValue(key, out var v) ? v : fallback; }
        public static System.Collections.Generic.IEnumerable<(A First, B Second)> Zip<A, B>(this System.Collections.Generic.IEnumerable<A> a, System.Collections.Generic.IEnumerable<B> b) { using var x = a.GetEnumerator(); using var y = b.GetEnumerator(); while (x.MoveNext() && y.MoveNext()) yield return (x.Current, y.Current); }
    }
}
`;

/**
 * `dotnet new console` projects import these namespaces implicitly (ImplicitUsings). They go on
 * the first line, in front of the program, so line numbers in compiler messages stay the same.
 */
export const USINGS =
  'global using System; global using System.Collections.Generic; global using System.IO; global using System.Linq; global using System.Text; global using System.Threading; global using System.Threading.Tasks; ';

/**
 * Some .NET messages arrive as resource keys in the browser build; these are the texts
 * `dotnet run` prints for the common ones.
 */
const MESSAGES: [RegExp, string][] = [
  [/Arg_IndexOutOfRangeException/, 'Index was outside the bounds of the array.'],
  [/Arg_DivideByZero/, 'Attempted to divide by zero.'],
  [/Arg_NullReferenceException/, 'Object reference not set to an instance of an object.'],
  [/Arg_OverflowException/, 'Arithmetic operation resulted in an overflow.'],
  [/Arg_InvalidCastException/, 'Specified cast is not valid.'],
  [/Format_InvalidStringWithValue, (.*)/, "The input string '$1' was not in a correct format."],
  [/Format_InvalidString/, 'The input string was not in a correct format.'],
  [/Arg_KeyNotFoundWithKey, (.*)/, "The given key '$1' was not present in the dictionary."],
  [/ArgumentOutOfRange_IndexMustBeLess/, 'Index was out of range. Must be non-negative and less than the size of the collection.'],
  [/InvalidOperation_EmptyQueue/, 'Queue empty.'],
  [/InvalidOperation_EmptyStack/, 'Stack empty.'],
  [/InvalidOperation_NoElements/, 'Sequence contains no elements.'],
];

/**
 * The runner calls Main with the command-line arguments, so `static void Main()` (no parameters,
 * which C# allows) would fail with a parameter-count error. Give it the usual string[] parameter.
 * The rewrite keeps the line so compiler messages point at the right place.
 */
export function csharpSource(code: string): string {
  return USINGS + code.replace(/\b(static\s+(?:async\s+)?(?:void|int|Task|Task<int>)\s+Main\s*)\(\s*\)/, '$1(string[] __args)');
}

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
  const first = MESSAGES.reduce((l, [re, text]) => l.replace(re, text), lines[0] ?? '');
  return `Unhandled exception. ${[first, ...lines.slice(1)].join('\n')}\n`;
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
        const src = csharpSource(code);
        const comp = await ready.mod.createCompilationAsync(src + '\n' + shim(stdin));
        status('Running…');
        const timer = setTimeout(() => stop?.('timeout'), TIME_LIMIT_MS);
        const r = await Promise.race([comp.run(), halted]);
        clearTimeout(timer);
        if ('stopped' in r) return reset(r.stopped);
        if (!r.success) {
          const inCode = (d: Diag) => d.location.start >= USINGS.length && d.location.start < src.length;
          const own = r.diagnostics.filter((d) => d.severity === 'Error' && inCode(d));
          const lines = own.map((d) => {
            const before = src.slice(USINGS.length, d.location.start).split('\n');
            return `Program.cs(${before.length},${before.at(-1)!.length + 1}): error ${d.id}: ${d.message}`;
          });
          const other = r.diagnostics.filter((d) => d.severity === 'Error' && !inCode(d)).map((d) => `${d.id}: ${d.message}`);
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
