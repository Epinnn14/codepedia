/**
 * The Java toolchain (javac + TeaVM) compiles against a class library whose Throwable lacks
 * getMessage() at compile time, prints uncaught exceptions without their first line, and does
 * not support %n in format strings. These small source rewrites keep line numbers unchanged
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
`;

const MAIN = /public\s+static\s+void\s+main\s*\(\s*(?:final\s+)?String\s*(?:\[\]\s*([A-Za-z_]\w*)|\.\.\.\s*([A-Za-z_]\w*)|([A-Za-z_]\w*)\s*\[\])\s*\)/;

export function javaSource(code: string): string {
  let out = code.replace(MAIN, (_m, a, b, c) => {
    const args = a ?? b ?? c;
    return `public static void main(String[] ${args}) { __Codepedia.run(() -> __codepediaMain(${args})); } static void __codepediaMain(String[] ${args})`;
  });
  out = out.replace(/\b((?!super\b)[A-Za-z_]\w*(?:\.[A-Za-z_]\w*\(\))*)\.get(?:Localized)?Message\(\)/g, '__Codepedia.message($1)');
  // %n inside ordinary string literals (TeaVM's Formatter rejects it)
  out = out.replace(/"(?:[^"\\\n]|\\.)*"/g, (lit) => lit.replace(/(^|[^%])((?:%%)*)%n/g, '$1$2\\n'));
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
