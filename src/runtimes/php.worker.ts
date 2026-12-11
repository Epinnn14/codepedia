/// <reference lib="webworker" />
import { loadPHPRuntime, PHP, setPhpIniEntries } from '@php-wasm/universal';
// PHP 8.4 only (the package can load every version; we ship one)
import * as php84 from '../../node_modules/@php-wasm/web-8-4/asyncify/php_8_4.js';
import { done, type RunRequest, say } from './protocol';

let phpP: Promise<PHP> | null = null;

// plain-text errors (no HTML), STDIN and readline() reading the program's input
const PRELUDE =
  "ini_set('html_errors', '0'); ini_set('display_errors', '0'); ini_set('log_errors', '1'); error_reporting(E_ALL);" +
  " if (!defined('STDIN')) define('STDIN', fopen('/tmp/stdin.txt', 'r'));" +
  " if (!defined('STDOUT')) define('STDOUT', fopen('php://output', 'w'));" +
  " if (!defined('STDERR')) define('STDERR', fopen('php://stderr', 'w'));" +
  " if (!function_exists('readline')) { function readline($prompt = '') { if ($prompt !== '') echo $prompt; $l = fgets(STDIN); return $l === false ? false : rtrim($l, \"\\r\\n\"); } } ?>";

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, stdin } = e.data;
  try {
    if (!phpP) say('Getting PHP ready (20 MB the first time, then it works offline)…');
    const php = await (phpP ??= loadPHPRuntime(php84 as never, {}).then(async (id) => {
      const p = new PHP(id);
      await setPhpIniEntries(p, { html_errors: '0', display_errors: '0', log_errors: '1', error_reporting: String(32767) });
      return p;
    }));
    php.writeFile('/tmp/stdin.txt', stdin);
    // declare(strict_types=1) must be the first statement of the file, so it goes before the prelude
    const strict = /^\s*<\?php\s+declare\s*\(\s*strict_types\s*=\s*1\s*\)\s*;/.exec(code);
    const body = strict ? code.slice(0, strict.index) + '<?php ' + code.slice(strict.index + strict[0].length) : code;
    php.writeFile('/tmp/main.php', `<?php ${strict ? 'declare(strict_types=1); ' : ''}${PRELUDE}${body}`);
    say('Running…', true);
    try {
      const r = await php.run({ scriptPath: '/tmp/main.php' });
      done({ stdout: r.text.replaceAll('/tmp/main.php', 'index.php'), stderr: tidy(r.errors), ok: r.exitCode === 0 });
    } catch (x) {
      // a fatal error: PHP.run() throws with the output so far
      const msg = String((x as Error)?.message ?? x);
      const out = msg.match(/=== Stdout ===\n([\s\S]*?)\n\n=== Stderr ===/)?.[1] ?? '';
      const err = msg.match(/=== Stderr ===\n([\s\S]*)$/)?.[1] ?? msg;
      done({ stdout: out.replace(/^ /, '').replaceAll('/tmp/main.php', 'index.php'), stderr: tidy(err.replace(/^ /, '').replace(/\n\s+at [\s\S]*$/, '')), ok: false });
    }
  } catch (x) {
    done({ stdout: '', stderr: `PHP could not start: ${String(x)}`, ok: false });
  }
};

const tidy = (s: string) => s.replaceAll('/tmp/main.php', 'index.php').replace(/^PHP /gm, '').trim() + (s.trim() ? '\n' : '');
