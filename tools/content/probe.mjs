// node tools/content/probe.mjs jobs.json: runs [id, lang, code, stdin] jobs through the site's runtimes in a headless browser and prints the results (used to check reference snippets)
import { spawn } from 'node:child_process';
import { readFileSync } from 'node:fs';
const { chromium } = await import('playwright');
const server = spawn('npx', ['vite', '--port', '4392', '--strictPort'], { cwd: process.cwd(), stdio: 'ignore' });
for (let i = 0; i < 80; i++) { try { if ((await fetch('http://localhost:4392/')).ok) break; } catch {} await new Promise(r => setTimeout(r, 250)); }
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('http://localhost:4392/?harness');
await p.waitForFunction(() => typeof window.__codepediaRun === 'function' && crossOriginIsolated, null, { timeout: 120000 });
const jobs = JSON.parse(readFileSync(process.argv[2], 'utf8'));
for (const [name, lang, code, stdin] of jobs) {
  let r;
  for (let a = 0; a < 3; a++) { try { r = await p.evaluate(([l, c, s]) => window.__codepediaRun(l, c, s, { echoInput: false }), [lang, code, stdin ?? '']); break; } catch (e) { if (a == 2) r = { thrown: String(e) }; await p.waitForTimeout(2000); } }
  console.log(`=== ${name} [${lang}] ok=${r.ok}${r.stopped ? ' stopped=' + r.stopped : ''}\n--- stdout\n${r.stdout ?? ''}--- stderr/compile\n${(r.compileError ?? '') + (r.stderr ?? '') + (r.thrown ?? '')}`);
}
await b.close(); server.kill();
