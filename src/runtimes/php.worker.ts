/// <reference lib="webworker" />
import { loadPHPRuntime, PHP } from '@php-wasm/universal';
// PHP 8.4 only (the package can load every version; we ship one)
import * as php84 from '../../node_modules/@php-wasm/web-8-4/asyncify/php_8_4.js';
import { done, type RunRequest, say } from './protocol';

let phpP: Promise<PHP> | null = null;

// plain-text errors (no HTML), STDIN and readline() reading the program's input
const PRELUDE =
  "<?php ini_set('html_errors', '0'); ini_set('display_errors', '0'); ini_set('log_errors', '1'); error_reporting(E_ALL);" +
  " if (!defined('STDIN')) define('STDIN', fopen('/tmp/stdin.txt', 'r'));" +
  " if (!defined('STDOUT')) define('STDOUT', fopen('php://output', 'w'));" +
  " if (!defined('STDERR')) define('STDERR', fopen('php://stderr', 'w'));" +
  " if (!function_exists('readline')) { function readline($prompt = '') { if ($prompt !== '') echo $prompt; $l = fgets(STDIN); return $l === false ? false : rtrim($l, \"\\r\\n\"); } } ?>";

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, stdin } = e.data;
  try {
    if (!phpP) say('Getting PHP ready (20 MB the first time, then it works offline)…');
    const php = await (phpP ??= loadPHPRuntime(php84 as never, {}).then((id) => new PHP(id)));
    php.writeFile('/tmp/stdin.txt', stdin);
    php.writeFile('/tmp/main.php', PRELUDE + code);
    say('Running…', true);
    try {
      const r = await php.run({ scriptPath: '/tmp/main.php' });
      done({ stdout: r.text, stderr: tidy(r.errors), ok: r.exitCode === 0 });
    } catch (x) {
      // a fatal error: PHP.run() throws with the output so far
      const msg = String((x as Error)?.message ?? x);
      const out = msg.match(/=== Stdout ===\n([\s\S]*?)\n\n=== Stderr ===/)?.[1] ?? '';
      const err = msg.match(/=== Stderr ===\n([\s\S]*)$/)?.[1] ?? msg;
      done({ stdout: out.replace(/^ /, ''), stderr: tidy(err.replace(/^ /, '').replace(/\n\s+at [\s\S]*$/, '')), ok: false });
    }
  } catch (x) {
    done({ stdout: '', stderr: `PHP could not start: ${String(x)}`, ok: false });
  }
};

const tidy = (s: string) => s.replaceAll('/tmp/main.php', 'index.php').replace(/^PHP /gm, '').trim() + (s.trim() ? '\n' : '');
