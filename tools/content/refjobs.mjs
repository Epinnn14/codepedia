// node refjobs.mjs <lang> [skip,ids] -> writes /tmp/ref-<lang>.json for probe.mjs
import { readFileSync, writeFileSync } from 'node:fs';
const [lang, skip = 'read-line'] = process.argv.slice(2);
const src = readFileSync(`content/${lang}/reference.md`, 'utf8');
const jobs = [];
for (const m of src.matchAll(/^## (\S+)\n```\w+\n([\s\S]*?)\n```/gm)) if (!skip.split(',').includes(m[1])) jobs.push([m[1], lang, m[2], '']);
writeFileSync(`/tmp/ref-${lang}.json`, JSON.stringify(jobs));
console.log(jobs.length, 'jobs');
