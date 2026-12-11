---
title: Files and data formats
level: intermediate
minutes: 30
summary: JSON with parse and stringify, reading CSV correctly, text as Blobs in the browser, and the fs module in Node.js.
---

## Where files live

A web page cannot open files on your disk by itself: the user picks a file (`<input type="file">`) or drops one, and the page receives a `File` object. Node.js, Deno and Bun read and write files directly with their file-system modules. In both places the **formats** are the same, and that is what this lesson focuses on, with runnable examples for the formats and the Node.js file code shown alongside.

## JSON

`JSON.stringify` turns objects, arrays, strings, numbers, booleans and `null` into text; `JSON.parse` reads it back. The third argument of `stringify` indents the output.

```javascript run
const settings = { theme: "dark", fontSize: 14, recent: ["a.js", "b.js"], beta: false, token: null };
const text = JSON.stringify(settings, null, 2);
console.log(text);
const back = JSON.parse(text);
console.log(back.recent[1], back.beta === false);
console.log(JSON.stringify({ when: new Date(0), set: new Set([1]), skip: undefined, n: NaN }));
```
```output
{
  "theme": "dark",
  "fontSize": 14,
  "recent": [
    "a.js",
    "b.js"
  ],
  "beta": false,
  "token": null
}
b.js true
{"when":"1970-01-01T00:00:00.000Z","set":{},"n":null}
```

JSON has no dates, sets, maps or `undefined`: a date becomes an ISO string, a `Set` becomes `{}`, `undefined` properties disappear and `NaN` becomes `null`. Convert those yourself, or pass a *replacer* to `stringify` and a *reviver* to `parse`.

```javascript run
const data = { name: "launch", at: new Date(Date.UTC(2026, 7, 17, 9, 0)), tags: new Set(["a", "b"]) };
const json = JSON.stringify(data, (key, value) => (value instanceof Set ? [...value] : value));
console.log(json);
const restored = JSON.parse(json, (key, value) => (key === "at" ? new Date(value) : key === "tags" ? new Set(value) : value));
console.log(restored.at.getUTCHours(), restored.tags.has("b"));
try {
  JSON.parse("{'single': 'quotes'}");
} catch (err) {
  console.log(err.name);
}
```
```output
{"name":"launch","at":"2026-08-17T09:00:00.000Z","tags":["a","b"]}
9 true
SyntaxError
```

## CSV

CSV looks simple, but a value can contain a comma inside quotes (`"Rice, 5 kg"`) and a quote is written twice (`""`). Splitting on commas breaks such rows. A small character-by-character parser handles the rules; in real projects use a library such as `papaparse` or Node's `csv-parse`.

```javascript run
function parseCsvLine(line) {
  const fields = [];
  let field = "";
  let quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (quoted) {
      if (ch === '"' && line[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ",") { fields.push(field); field = ""; }
    else field += ch;
  }
  fields.push(field);
  return fields;
}
const csv = `item,price,qty
"Rice, 5 kg",72000,1
"Tea ""Gold""",4500,10`;
const [header, ...rows] = csv.split("\n").map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, r[i]])));
console.log(records);
console.log("naive split:", csv.split("\n")[1].split(","));
console.log("total:", records.reduce((sum, r) => sum + Number(r.price) * Number(r.qty), 0));
```
```output
[
  { item: 'Rice, 5 kg', price: '72000', qty: '1' },
  { item: 'Tea "Gold"', price: '4500', qty: '10' }
]
naive split: [ '"Rice', ' 5 kg"', '72000', '1' ]
total: 117000
```

## Text as a file in the browser

A `Blob` is file-like data in memory; a `File` (what an `<input type="file">` gives you) is a `Blob` with a name. Both have `text()`, `arrayBuffer()` and `size`. To let users download text you created, you make a `Blob` and link to `URL.createObjectURL(blob)`.

```javascript run
const file = new File(["first line\nsecond line\nCafé ☕\n"], "notes.txt", { type: "text/plain" });
console.log(file.name, file.size, "bytes", file.type);
const text = await file.text();
const lines = text.trimEnd().split("\n");
console.log(lines.length, "lines, longest:", lines.reduce((a, b) => (b.length > a.length ? b : a)));
const bytes = new Uint8Array(await file.arrayBuffer());
console.log(bytes.slice(-7));
```
```output
notes.txt 33 bytes text/plain
3 lines, longest: second line
Uint8Array(7) [
  195, 169,  32,
  226, 152, 149,
   10
]
```

`size` is in **bytes** of UTF-8, so `é` and `☕` count as 2 and 3 bytes.

## Files in Node.js

The `fs/promises` module reads and writes whole files; streams (`fs.createReadStream` with `readline`) process big files line by line without loading them into memory.

```javascript
import { readFile, writeFile, appendFile } from "node:fs/promises";
import { createReadStream } from "node:fs";
import * as readline from "node:readline";

await writeFile("diary.txt", "Monday: started JavaScript\n", "utf8");
await appendFile("diary.txt", "Tuesday: wrote a loop\n", "utf8");
console.log(await readFile("diary.txt", "utf8"));

try {
  await readFile("missing.txt", "utf8");
} catch (err) {
  if (err.code === "ENOENT") console.log("no such file, starting empty");
  else throw err;
}

const rl = readline.createInterface({ input: createReadStream("big.log") });
let errors = 0;
for await (const line of rl) if (line.includes("ERROR")) errors++;
console.log(errors);
```

<!-- quiz -->
1. What does `JSON.stringify({ a: undefined, b: 1 })` produce?
   - [ ] `{"a":undefined,"b":1}`
   - [x] `{"b":1}`
   - [ ] `{"a":null,"b":1}`
   > JSON has no `undefined`; such properties are left out.
2. Why not parse CSV with `line.split(",")`?
   - [x] Quoted values may contain commas
   - [ ] `split` is slow
   - [ ] CSV uses tabs
   > The quoting rules need a real parser.
3. How does a web page get a file from the user’s disk?
   - [ ] `fs.readFile`
   - [x] The user picks or drops it and the page receives a `File`
   - [ ] Any path can be opened
   > Browsers sandbox pages; only files the user hands over are readable.
4. What does `err.code === "ENOENT"` mean in Node.js?
   - [ ] Permission denied
   - [x] No such file or directory
   - [ ] Disk full
   > Check the code to handle a missing file and re-throw anything else.
<!-- /quiz -->
