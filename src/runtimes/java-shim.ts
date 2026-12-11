/**
 * The Java toolchain (javac + TeaVM) compiles against a class library whose Throwable lacks
 * getMessage() at compile time, prints uncaught exceptions without their first line, and does
 * not support %n in format strings; its LinkedHashSet loses insertion order and some Math
 * functions need a JavaScript host. These small source rewrites keep line numbers unchanged
 * and make programs behave the way they do on a desktop JVM.
 */
const HELPER = `
final class __Codepedia {
    interface Body { void run() throws Throwable; }
    static final class Exit extends Error {}
    static void run(Body body) {
        try {
            body.run();
        } catch (Throwable t) {
            System.out.flush();
            System.err.print("Exception in thread \\"main\\" ");
            t.printStackTrace();
            throw new Exit();
        }
    }
    static String message(Throwable t) {
        String s = String.valueOf(t);
        int i = s.indexOf(": ");
        return i < 0 ? null : s.substring(i + 2);
    }
}

final class __CodepediaLinkedHashSet<E> extends java.util.AbstractSet<E> {
    private final java.util.LinkedHashMap<E, Boolean> map = new java.util.LinkedHashMap<>();
    __CodepediaLinkedHashSet() {}
    __CodepediaLinkedHashSet(int capacity) {}
    __CodepediaLinkedHashSet(java.util.Collection<? extends E> items) { addAll(items); }
    public java.util.Iterator<E> iterator() { return map.keySet().iterator(); }
    public int size() { return map.size(); }
    public boolean add(E e) { return map.put(e, Boolean.TRUE) == null; }
    public boolean remove(Object o) { return map.remove(o) != null; }
    public boolean contains(Object o) { return map.containsKey(o); }
    public void clear() { map.clear(); }
}

final class __CodepediaMath {
    static double floor(double x) {
        if (Double.isNaN(x) || Double.isInfinite(x) || x == 0 || Math.abs(x) >= 4503599627370496.0) return x;
        double r = (long) x;
        return r > x ? r - 1 : r;
    }
    static double ceil(double x) {
        return -floor(-x);
    }
    static double rint(double x) {
        double f = floor(x), d = x - f;
        if (d < 0.5) return f;
        if (d > 0.5) return f + 1;
        return floor(f / 2) * 2 == f ? f : f + 1;
    }
    static double sqrt(double x) {
        if (Double.isNaN(x) || x < 0) return Double.NaN;
        if (x == 0 || Double.isInfinite(x)) return x;
        double y = Math.pow(x, 0.5), best = y;
        java.math.BigDecimal target = new java.math.BigDecimal(x), bestErr = null;
        for (double c : new double[] { Math.nextDown(y), y, Math.nextUp(y) }) {
            java.math.BigDecimal b = new java.math.BigDecimal(c);
            java.math.BigDecimal err = b.multiply(b).subtract(target).abs();
            if (bestErr == null || err.compareTo(bestErr) < 0) {
                bestErr = err;
                best = c;
            }
        }
        return best;
    }
    static double hypot(double a, double b) {
        return sqrt(a * a + b * b);
    }
}
`;

const MAIN = /public\s+static\s+void\s+main\s*\(\s*(?:final\s+)?String\s*(?:\[\]\s*([A-Za-z_]\w*)|\.\.\.\s*([A-Za-z_]\w*)|([A-Za-z_]\w*)\s*\[\])\s*\)/;

/**
 * TeaVM in this toolchain crashes on annotations such as @Override, so they are removed before
 * compiling (outside strings, chars and comments; newlines are kept so line numbers stay the same).
 */
export function stripAnnotations(code: string): string {
  let out = '';
  let i = 0;
  const n = code.length;
  while (i < n) {
    const c = code[i];
    const two = code.slice(i, i + 2);
    if (two === '//') {
      const end = code.indexOf('\n', i);
      const stop = end < 0 ? n : end;
      out += code.slice(i, stop);
      i = stop;
    } else if (two === '/*') {
      const end = code.indexOf('*/', i + 2);
      const stop = end < 0 ? n : end + 2;
      out += code.slice(i, stop);
      i = stop;
    } else if (code.startsWith('"""', i)) {
      const end = code.indexOf('"""', i + 3);
      const stop = end < 0 ? n : end + 3;
      out += code.slice(i, stop);
      i = stop;
    } else if (c === '"' || c === "'") {
      let j = i + 1;
      while (j < n && code[j] !== c && code[j] !== '\n') j += code[j] === '\\' ? 2 : 1;
      out += code.slice(i, j + 1);
      i = j + 1;
    } else if (c === '@' && /[A-Za-z_]/.test(code[i + 1] ?? '') && !code.startsWith('@interface', i)) {
      let j = i + 1;
      while (j < n && /[\w.]/.test(code[j])) j++;
      let k = j;
      while (k < n && (code[k] === ' ' || code[k] === '\t')) k++;
      if (code[k] === '(') {
        let depth = 0;
        for (; k < n; k++) {
          if (code[k] === '"') {
            k++;
            while (k < n && code[k] !== '"') k += code[k] === '\\' ? 2 : 1;
          } else if (code[k] === '(') depth++;
          else if (code[k] === ')' && --depth === 0) break;
        }
        j = k + 1;
      }
      out += code.slice(i, j).replace(/[^\n]/g, '');
      i = j;
    } else {
      out += c;
      i++;
    }
  }
  return out;
}

export function javaSource(code: string): string {
  let out = stripAnnotations(code).replace(MAIN, (_m, a, b, c) => {
    const args = a ?? b ?? c;
    return `public static void main(String[] ${args}) { __Codepedia.run(() -> __codepediaMain(${args})); } static void __codepediaMain(String[] ${args})`;
  });
  out = out.replace(/\b((?!super\b)[A-Za-z_]\w*(?:\.[A-Za-z_]\w*\(\))*)\.get(?:Localized)?Message\(\)/g, '__Codepedia.message($1)');
  // %n inside ordinary string literals (TeaVM's Formatter rejects it)
  out = out.replace(/"(?:[^"\\\n]|\\.)*"/g, (lit) => lit.replace(/(^|[^%])((?:%%)*)%n/g, '$1$2\\n'));
  // java.lang.Math functions that TeaVM imports from its JavaScript host
  out = out.replace(/\b(?:java\.lang\.)?(?:Strict)?Math\s*(\.|::)\s*(sqrt|floor|ceil|rint|hypot)\b/g, '__CodepediaMath$1$2');
  // Long.sum is missing from TeaVM's class library (Collectors.counting uses it)
  out = out
    .replace(/\b(?:java\.util\.stream\.)?Collectors\.counting\(\)/g, 'java.util.stream.Collectors.reducing(0L, __e -> 1L, (__a, __b) -> __a + __b)')
    .replace(/\bLong::sum\b/g, '((__a, __b) -> __a + __b)');
  // TeaVM's LinkedHashSet forgets insertion order; this one keeps it
  out = out
    .split('\n')
    .map((l) => (/^\s*import\b/.test(l) ? l : l.replace(/\b(?:java\.util\.)?LinkedHashSet\b/g, '__CodepediaLinkedHashSet')))
    .join('\n');
  return out + HELPER;
}

/** Keeps the learner's own frames: "at Main.main(Main.java:5)". */
export function tidyJavaStderr(stderr: string): string {
  const cut = stderr.search(/^\s+at __Codepedia\.run\(/m);
  return (cut < 0 ? stderr : stderr.slice(0, cut))
    .split('\n')
    .filter((l) => !/^\s+at (org\.teavm\.|java\.|__Codepedia|\S*\$lambda\$|\S+\.lambda\$main\$)/.test(l))
    .filter((l, i, all) => !(/^\s+at \S+\.main\(/.test(l) && all.slice(0, i).some((p) => /__codepediaMain/.test(p))))
    .join('\n')
    .replace(/__codepediaMain/g, 'main');
}
