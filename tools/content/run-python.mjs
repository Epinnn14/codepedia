// Runs Python programs in Pyodide (with NumPy, pandas and matplotlib) for the generators:
// reads [{ code, stdin }] as JSON on stdin and prints [{ stdout, stderr, ok }] as JSON.
import { runPython } from '../../scripts/runners.mjs';

let text = '';
for await (const chunk of process.stdin) text += chunk;
const out = [];
for (const { code, stdin } of JSON.parse(text)) out.push(await runPython(code, stdin, false));
process.stdout.write(JSON.stringify(out));
process.exit(0);
