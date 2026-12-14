/**
 * Where a program's output stops being what it printed and becomes the error that ended it.
 * "Predict the output" asks only for the printed part; the error is explained underneath, so
 * nobody has to type out a traceback.
 */
export interface Crash {
  /** what the program printed before it stopped */
  printed: string;
  /** the whole error text, as the runtime printed it */
  error: string;
  /** the one line that names the error, e.g. "NameError: name 'Print' is not defined" */
  message: string;
  /** the line of the program that stopped it, when the error says so */
  line: number | null;
}

/** The first line of an uncaught error, per language. Errors a program catches and prints itself do not match. */
const START: Record<string, (lines: string[], i: number) => boolean> = {
  python: (l, i) => l[i].endsWith('Traceback (most recent call last):') || (/^ {2}File "[^"]+", line \d+/.test(l[i]) && !/^ {2}File/.test(l[i - 1] ?? '')),
  javascript: (l, i) => /^\w*(Error|Exception)\b/.test(l[i]) && /^\s+at /.test(l[i + 1] ?? ''),
  typescript: (l, i) => /^\w*(Error|Exception)\b/.test(l[i]) && /^\s+at /.test(l[i + 1] ?? ''),
  go: (l, i) => /^panic: /.test(l[i]),
  java: (l, i) => /^Exception in thread "/.test(l[i]),
  kotlin: (l, i) => /^Exception in thread "/.test(l[i]),
  csharp: (l, i) => /^Unhandled exception\./.test(l[i]),
  php: (l, i) => /^(PHP )?Fatal error: /.test(l[i]),
  ruby: (l, i) => /^\S+:\d+:in .*\([\w:]+\)$/.test(l[i]),
  rust: (l, i) => /^thread '[^']+'( \(\d+\))? panicked/.test(l[i]),
  c: (l, i) => /^Assertion failed: |^Segmentation fault|^Aborted/.test(l[i]),
  cpp: (l, i) => /was thrown in -fno-exceptions mode|^terminate called|^Assertion failed: |^Segmentation fault|^Aborted/.test(l[i]),
};

const LINE = /(?:line (\d+)|\.(?:py|js|ts|java|kt|go|php|rb|rs|cs)[:(](\d+)|\.cp{0,2}: \w+: (\d+)\))/;

export function splitCrash(lang: string, output: string): Crash | null {
  const starts = START[lang];
  if (!starts) return null;
  const lines = output.replace(/\n+$/, '').split('\n');
  const at = lines.findIndex((_, i) => starts(lines, i));
  if (at < 0) return null;
  // a prompt printed without a newline ends up on the same line as Python's "Traceback" header
  const marker = 'Traceback (most recent call last):';
  const before = lang === 'python' && lines[at].endsWith(marker) ? lines[at].slice(0, -marker.length) : '';
  if (before) lines.splice(at, 1, before, marker);
  const cut = before ? at + 1 : at;
  const errorLines = lines.slice(cut);
  const error = errorLines.join('\n');
  const first = errorLines[0]
    .replace(/^Exception in thread "[^"]+" /, '')
    .replace(/^Unhandled exception\. /, '')
    .replace(/^(PHP )?Fatal error:\s+(Uncaught )?/, '')
    .replace(/ in \S+\.php:\d+$/, '')
    .replace(/^panic: /, '')
    .replace(/^\S+:\d+:in [^:]+: /, '');
  // Rust prints where it panicked first and the message on the next line
  const message = lang === 'python' ? (errorLines.filter((l) => /^\w/.test(l)).at(-1) ?? errorLines.at(-1)!) : lang === 'rust' ? (errorLines[1] ?? first) : first;
  let line: number | null = null;
  // Python names every frame; the last one is where it stopped
  const frames = lang === 'python' ? errorLines.filter((l) => LINE.test(l)).reverse() : errorLines;
  for (const l of frames) {
    const m = LINE.exec(l);
    if (m) {
      line = Number(m[1] ?? m[2] ?? m[3]);
      break;
    }
  }
  return { printed: lines.slice(0, cut).join('\n').replace(/\s+$/, ''), error, message: message.trim(), line };
}
