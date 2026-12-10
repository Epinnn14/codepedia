import { type RunResult, type Runtime, type Status, TIME_LIMIT_MS } from './types';

/**
 * Kotlin: no Kotlin compiler runs in a browser yet, so the program goes to JetBrains' compiler
 * service, the one behind play.kotlinlang.org. Needs an internet connection.
 */
const API = 'https://api.kotlinlang.org';
let versionP: Promise<string> | null = null;

const latest = () =>
  fetch(`${API}/versions`)
    .then((r) => r.json() as Promise<{ version: string; latestStable?: boolean }[]>)
    .then((v) => (v.find((x) => x.latestStable) ?? v.at(-1))!.version);

const MAIN = '__codepediaMain';

/**
 * The compiler service has no program input, so when there is some, the user's main is renamed
 * (on the same line, so line numbers stay right) and a second file feeds the input to System.in
 * before calling it. readln(), readLine() and Scanner then read it as from a terminal.
 */
export function kotlinFiles(code: string, stdin: string) {
  const files = [{ name: 'File.kt', text: code, publicId: '' }];
  const m = /^(\s*(?:suspend\s+)?)fun\s+main\s*\(([^)]*)\)/m.exec(code);
  if (!stdin || !m) return files;
  const hasArgs = m[2].trim() !== '';
  const bytes = new TextEncoder().encode(stdin);
  let bin = '';
  for (const b of bytes) bin += String.fromCharCode(b);
  files[0].text = code.slice(0, m.index) + m[0].replace(/fun\s+main/, `fun ${MAIN}`) + code.slice(m.index + m[0].length);
  const suspend = /suspend/.test(m[1]);
  files.push({
    name: 'CodepediaStdin.kt',
    text:
      `${suspend ? 'suspend ' : ''}fun main(args: Array<String>) {\n` +
      `    System.setIn(java.io.ByteArrayInputStream(java.util.Base64.getDecoder().decode("${btoa(bin)}")))\n` +
      `    ${MAIN}(${hasArgs ? 'args' : ''})\n}\n`,
    publicId: '',
  });
  return files;
}

const unescape = (s: string) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');

export function kotlinRuntime(): Runtime {
  let ctrl: AbortController | null = null;
  let why: 'timeout' | 'user' | null = null;
  return {
    async run(code: string, stdin: string, status: Status): Promise<RunResult> {
      const t0 = performance.now();
      const ms = () => Math.round(performance.now() - t0);
      if (!navigator.onLine) return { stdout: '', stderr: 'Kotlin runs on JetBrains\' compiler service, which needs an internet connection.', ok: false, ms: ms() };
      ctrl = new AbortController();
      why = null;
      const timer = setTimeout(() => ((why = 'timeout'), ctrl?.abort()), TIME_LIMIT_MS);
      try {
        status('Sending to the Kotlin compiler (JetBrains)…');
        const version = await (versionP ??= latest().catch((e) => ((versionP = null), Promise.reject(e))));
        const res = await fetch(`${API}/api/${version}/compiler/run`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ args: '', files: kotlinFiles(code, stdin), confType: 'java' }),
          signal: ctrl.signal,
        });
        const r = (await res.json()) as {
          errors?: Record<string, { message: string; severity: string; interval?: { start: { line: number; ch: number } } }[]>;
          exception?: { fullName?: string; message?: string; stackTrace?: { methodName: string; lineNumber: number; fileName?: string | null }[] } | null;
          text?: string;
        };
        const errors = (r.errors?.['File.kt'] ?? [])
          .filter((e) => e.severity === 'ERROR')
          .map((e) => `Main.kt:${(e.interval?.start.line ?? 0) + 1}:${(e.interval?.start.ch ?? 0) + 1}: error: ${e.message.replaceAll(MAIN, 'main')}`);
        if (errors.length) return { stdout: '', stderr: '', ok: false, compileError: errors.join('\n'), ms: ms() };
        const text = r.text ?? '';
        const stdout = unescape([...text.matchAll(/<outStream>([\s\S]*?)<\/outStream>/g)].map((m) => m[1]).join(''));
        let stderr = unescape([...text.matchAll(/<errStream>([\s\S]*?)<\/errStream>/g)].map((m) => m[1]).join(''));
        if (r.exception) {
          const at = r.exception.stackTrace?.find((f) => f.lineNumber > 0 && f.fileName === 'File.kt');
          stderr += `Exception in thread "main" ${r.exception.fullName ?? 'Exception'}${r.exception.message ? `: ${r.exception.message}` : ''}${at ? `\n    at ${at.methodName.replace(MAIN, 'main')} (Main.kt:${at.lineNumber})` : ''}\n`;
        }
        return { stdout, stderr, ok: !r.exception, ms: ms() };
      } catch (x) {
        if (why) return { stdout: '', stderr: '', ok: false, stopped: why, ms: ms() };
        return { stdout: '', stderr: `Could not reach the Kotlin compiler service: ${String((x as Error)?.message ?? x)}`, ok: false, ms: ms() };
      } finally {
        clearTimeout(timer);
        ctrl = null;
      }
    },
    stop() {
      why = 'user';
      ctrl?.abort();
    },
  };
}
