// WASM-OJ loads its compiler and runner workers at run time, next to the chunk that imports it;
// bundlers don't emit them, so copy them into dist/assets.
import { cpSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
const from = 'node_modules/@wasm-oj/browser/dist/assets';
for (const f of readdirSync(from)) cpSync(join(from, f), join('dist/assets', f));
console.log('post-build: WASM-OJ workers copied to dist/assets');
