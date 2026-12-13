import type { LangId } from '../langs';
import { javaSource, tidyJavaStderr } from './java-shim';
import { type RunResult, type Runtime, type Status, TIME_LIMIT_MS, rtUrl } from './types';

/**
 * Go, Rust, C, C++ and Java: real compilers built to WebAssembly (WASM-OJ). The program is
 * compiled to a WebAssembly module and run in a sandbox with its own files, stdin and clock.
 */
type Engine = Awaited<ReturnType<typeof import('@wasm-oj/browser').createBrowserEngine>>;

const WASM_LANG: Partial<Record<LangId, string>> = { go: 'go', rust: 'rust', c: 'c', cpp: 'cpp', java: 'java' };
const NAMES: Partial<Record<LangId, string>> = { go: 'Go', rust: 'Rust', c: 'C', cpp: 'C++', java: 'Java' };
let engineP: Promise<Engine> | null = null;
const warm = new Set<string>();

async function makeEngine(): Promise<Engine> {
  const [{ createBrowserEngine }, go, rust, clang, java] = await Promise.all([
    import('@wasm-oj/browser'),
    import('@wasm-oj/toolchain-go'),
    import('@wasm-oj/toolchain-rust'),
    import('@wasm-oj/toolchain-clang'),
    import('@wasm-oj/toolchain-java'),
  ]);
  const base = rtUrl('toolchains/');
  return createBrowserEngine({
    toolchains: [go.browserSource(base), rust.browserSource(base), clang.browserSource(base), java.browserSource(base)],
    artifactCache: true,
  });
}

/** Java needs the file named after its public class. */
function entryFor(lang: LangId, code: string): string {
  if (lang === 'java') return `${code.match(/public\s+(?:final\s+|abstract\s+)*class\s+([A-Za-z_]\w*)/)?.[1] ?? 'Main'}.java`;
  return { go: 'main.go', rust: 'main.rs', c: 'main.c', cpp: 'main.cpp' }[lang as 'go'] ?? 'main';
}

export function wasmOjRuntime(lang: LangId, downloadMb: number): Runtime {
  let stopped: ((why: 'timeout' | 'user') => void) | null = null;
  return {
    async run(code: string, stdin: string, status: Status): Promise<RunResult> {
      const t0 = performance.now();
      const language = WASM_LANG[lang]!;
      const name = NAMES[lang]!;
      const stop = new Promise<'timeout' | 'user'>((r) => (stopped = r));
      try {
        status(warm.has(language) ? `Compiling ${name}…` : `Getting the ${name} compiler ready (${downloadMb} MB the first time, then it works offline)…`);
        const engine = await (engineP ??= makeEngine());
        const entry = entryFor(lang, code);
        const build = await Promise.race([
          engine.compile({ language, target: 'wasip1', optimization: 'debug', entry, files: { [entry]: lang === 'java' ? javaSource(code) : code } }),
          stop.then((why) => ({ stopped: why }) as const),
        ]);
        warm.add(language);
        if ('stopped' in build) return reset(build.stopped, t0);
        if (!build.success || !build.artifact) {
          return { stdout: '', stderr: '', ok: false, compileError: compileMessage(build, entry), ms: Math.round(performance.now() - t0) };
        }
        status('Running…');
        const timer = setTimeout(() => stopped?.('timeout'), TIME_LIMIT_MS);
        const res = await Promise.race([
          engine.run(build.artifact, {
            stdin,
            determinism: { randomSeed: (Math.random() * 2 ** 32) >>> 0, realtimeEpochMs: Date.now(), clockStepNs: 1000 },
            resources: { logicalTimeLimitMs: TIME_LIMIT_MS, memoryLimitBytes: 1024 * 1024 * 1024, outputLimitBytes: 4 * 1024 * 1024 },
          }),
          stop.then((why) => ({ stopped: why }) as const),
        ]);
        clearTimeout(timer);
        if ('stopped' in res) return reset(res.stopped, t0);
        const limit: Record<string, string> = {
          'instruction-limit': 'The program ran too long and was stopped.',
          'logical-time-limit': 'The program ran too long and was stopped.',
          'wall-time-limit': 'The program ran too long and was stopped.',
          'memory-limit': 'The program used too much memory and was stopped.',
          'output-limit': 'The program printed too much and was stopped.',
        };
        const note = limit[res.termination] ? `\n${limit[res.termination]}` : '';
        return { stdout: res.stdout, stderr: (lang === 'java' ? tidyJavaStderr(res.stderr) : res.stderr) + note, ok: res.code === 0 && res.termination === 'exited', ms: Math.round(performance.now() - t0) };
      } catch (x) {
        const msg = String((x as Error)?.message ?? x);
        if (lang === 'java' && msg.includes('teavmMath')) {
          const fn = 'java.lang.Math functions such as sin, cos, tan, log and exp';
          return { stdout: '', stderr: '', ok: false, compileError: `This program uses ${fn}, which Java in the browser (TeaVM) cannot run. sqrt, floor, ceil, pow, abs, round, min and max work; run the rest with a JDK.`, ms: Math.round(performance.now() - t0) };
        }
        return { stdout: '', stderr: `The ${name} toolchain failed: ${msg}`, ok: false, ms: Math.round(performance.now() - t0) };
      } finally {
        stopped = null;
      }
    },
    stop() {
      stopped?.('user');
    },
  };
}

/** Stop or time limit: throw the engine away (its workers too); the next run starts a new one. */
function reset(why: 'timeout' | 'user', t0: number): RunResult {
  const old = engineP;
  engineP = null;
  void old?.then((e) => e.dispose()).catch(() => {});
  return { stdout: '', stderr: '', ok: false, stopped: why, ms: Math.round(performance.now() - t0) };
}

interface Build {
  diagnostics: { severity: string; file: string; line: number; column: number; message: string }[];
  stdout: string;
  stderr: string;
}

/** The compiler's own message, as a terminal shows it (rustc's rendered text, clang's carets…). */
function compileMessage(build: Build, entry: string): string {
  // rustc colours its rendered messages; a page shows text, not terminal colours
  const clean = (s: string) => s.replace(/\x1b\[[0-9;]*m/g, '').replace(/\/(?:project|work)\//g, '').trim();
  const rendered = (build.stderr ?? '')
    .split('\n')
    .map((l) => {
      if (!l.startsWith('{')) return null;
      try {
        const j = JSON.parse(l) as { $message_type?: string; rendered?: string | null; level?: string };
        return j.$message_type === 'diagnostic' && j.rendered && j.level !== 'failure-note' ? j.rendered : null;
      } catch {
        return null;
      }
    })
    .filter(Boolean)
    .join('');
  if (rendered) return clean(rendered);
  const raw = clean(`${build.stderr ?? ''}\n${build.stdout ?? ''}`);
  if (raw) return raw;
  const diags = build.diagnostics.filter((d) => d.severity === 'error').map((d) => `${d.file || entry}:${d.line}:${d.column}: error: ${d.message}`);
  return diags.join('\n') || 'The compiler stopped without saying why.';
}
