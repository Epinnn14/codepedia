/// <reference lib="webworker" />
import ts from 'typescript';
import { execJs } from './js-exec';
import { done, rtIn, type RunRequest, say } from './protocol';

/** what the examples may use beyond the ECMAScript library */
const GLOBALS = `
declare var console: {
  log(...a: any[]): void; info(...a: any[]): void; debug(...a: any[]): void; error(...a: any[]): void; warn(...a: any[]): void;
  dir(v: any): void; table(v: any): void; group(...a: any[]): void; groupEnd(): void; count(label?: string): void;
  time(label?: string): void; timeEnd(label?: string): void; assert(ok: any, ...a: any[]): void;
};
/** reads the next line of the program's input (null when there is none) */
declare function prompt(question?: string): string | null;
declare function setTimeout(fn: (...a: any[]) => void, ms?: number, ...a: any[]): number;
declare function clearTimeout(id: number | undefined): void;
declare function setInterval(fn: (...a: any[]) => void, ms?: number, ...a: any[]): number;
declare function clearInterval(id: number | undefined): void;
declare function structuredClone<T>(v: T): T;
declare function queueMicrotask(fn: () => void): void;
interface AbortSignal {
  readonly aborted: boolean; readonly reason: any; throwIfAborted(): void;
  addEventListener(type: 'abort', fn: () => void, options?: { once?: boolean }): void;
  removeEventListener(type: 'abort', fn: () => void): void;
}
declare var AbortSignal: { prototype: AbortSignal; abort(reason?: any): AbortSignal; timeout(ms: number): AbortSignal; any(signals: AbortSignal[]): AbortSignal };
interface AbortController { readonly signal: AbortSignal; abort(reason?: any): void }
declare var AbortController: { prototype: AbortController; new (): AbortController };
declare var performance: { now(): number };
`;

const libCache = new Map<string, ts.SourceFile | undefined>();
let base = '';

function readLib(name: string): string | undefined {
  const req = new XMLHttpRequest();
  req.open('GET', rtIn(base, `ts/${name}`), false);
  req.send();
  return req.status === 200 ? req.responseText : undefined;
}

const OPTIONS: ts.CompilerOptions = {
  target: ts.ScriptTarget.ES2022,
  // a module, so top-level await works like in Deno, Bun and Node ES modules
  module: ts.ModuleKind.ES2022,
  lib: ['lib.esnext.d.ts'],
  strict: true,
  noEmitOnError: true,
  skipLibCheck: true,
  types: [],
  moduleDetection: ts.ModuleDetectionKind.Force,
};

function compile(code: string) {
  const files: Record<string, string> = { 'main.ts': code, 'globals.d.ts': GLOBALS };
  let js = '';
  const host: ts.CompilerHost = {
    getSourceFile(name, lang) {
      if (name in files) return ts.createSourceFile(name, files[name], lang, true);
      if (!libCache.has(name)) {
        const text = readLib(name);
        libCache.set(name, text === undefined ? undefined : ts.createSourceFile(name, text, lang, true));
      }
      return libCache.get(name);
    },
    getDefaultLibFileName: () => 'lib.esnext.d.ts',
    writeFile: (name, text) => {
      // the script runs as one function body, so drop the module marker TypeScript adds
      if (name.endsWith('.js')) js = text.replace(/^export \{\};\s*$/m, '');
    },
    getCurrentDirectory: () => '',
    getDirectories: () => [],
    fileExists: (name) => name in files || /^lib\..*\.d\.ts$/.test(name),
    readFile: (name) => files[name] ?? readLib(name),
    getCanonicalFileName: (n) => n,
    useCaseSensitiveFileNames: () => true,
    getNewLine: () => '\n',
  };
  const program = ts.createProgram(['main.ts', 'globals.d.ts'], OPTIONS, host);
  const diags = ts.getPreEmitDiagnostics(program).filter((d) => d.category === ts.DiagnosticCategory.Error);
  if (diags.length) {
    const text = diags
      .map((d) => {
        const msg = ts.flattenDiagnosticMessageText(d.messageText, '\n');
        if (!d.file) return `error TS${d.code}: ${msg}`;
        const { line, character } = d.file.getLineAndCharacterOfPosition(d.start ?? 0);
        return `${d.file.fileName}:${line + 1}:${character + 1} - error TS${d.code}: ${msg}`;
      })
      .join('\n');
    return { error: text };
  }
  program.emit();
  return { js };
}

onmessage = async (e: MessageEvent<RunRequest>) => {
  base = e.data.base;
  say('Type-checking…');
  const r = compile(e.data.code);
  if (r.error !== undefined) {
    done({ stdout: '', stderr: '', ok: false, compileError: r.error });
    return;
  }
  say('Running…', true);
  done(await execJs(r.js ?? '', e.data.stdin, 'main.js', 0, false));
};
