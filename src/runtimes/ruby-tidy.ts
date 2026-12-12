// Turns the error ruby.wasm raises from vm.eval into what `ruby main.rb` prints: no ANSI colours,
// no frames from the loader that runs the file, and <main> for the top level.
const ANSI = /\x1b\[[0-9;]*m/g;
const LOADER_PREFIX = /^eval:\d+:in 'Kernel[#.](?:eval|load)': /;
const LOADER_FRAME = /^(?:eval:\d+|main\.rb|-e:\d+):in '(?:<main>|Kernel[#.](?:eval|load))'$/;
const CLASS_LINE = /^ \((?:\w+::)*\w+\)$/;

export function tidyRubyError(raw: string): string {
  const lines = raw
    .replace(ANSI, '')
    .split('\n')
    .map((l) => l.replace(LOADER_PREFIX, ''))
    .filter((l) => !LOADER_FRAME.test(l.trim()))
    .map((l) => l.replaceAll('/main.rb', 'main.rb').replaceAll('<top (required)>', '<main>'));
  // a syntax error puts the exception class on its own line after the code frame; the CLI shows it on the first line
  const cls = lines.findIndex((l, i) => i > 0 && CLASS_LINE.test(l));
  if (cls > 0) {
    lines[0] += lines[cls];
    lines.splice(cls, 1);
  }
  return lines.join('\n').trim() + '\n';
}
