---
title: Exam: Files and data formats
---

<!-- quiz -->
1. What does `JSON.stringify({ d: new Date(0) })` produce for `d`?
   - [ ] A date object
   - [x] An ISO date string
   - [ ] `{}`
   > Dates have a `toJSON` method; parse them back yourself or with a reviver.
2. How does a web page read a file from the user’s computer?
   - [x] Through a `File` the user picks or drops, with `await file.text()`
   - [ ] `fs.readFileSync("C:/...")`
   - [ ] `fetch("file:///...")`
   > Pages are sandboxed; only files handed over by the user are readable.
3. Which Node.js module reads and writes files with promises?
   - [x] `node:fs/promises`
   - [ ] `node:path`
   - [ ] `node:url`
   > `readFile`, `writeFile` and `appendFile` return promises.
4. What is `new Blob(["é"]).size`?
   - [ ] 1
   - [x] 2
   - [ ] 0
   > Blob size counts UTF-8 bytes, and `é` takes two.
<!-- /quiz -->

<!-- task -->
## CSV to JSON

The input is a CSV table with the header `name,city,score`; values may be in quotes and contain commas. Print one JSON array with an object per row and `score` as a number, using `JSON.stringify` with default settings.

```javascript starter
function parseCsvLine(line) {
  // your code here
  return line.split(",");
}

const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const [header, ...rows] = lines.map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
console.log(JSON.stringify(records));
```

```javascript solution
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

const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const [header, ...rows] = lines.map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
console.log(JSON.stringify(records));
```

```tests
in:
name,city,score
Ana,Bandung,90
out:
[{"name":"Ana","city":"Bandung","score":90}]
---
in:
name,city,score
"Lee, Jr.",Medan,75
Budi,"Jakarta, Pusat",80
out:
[{"name":"Lee, Jr.","city":"Medan","score":75},{"name":"Budi","city":"Jakarta, Pusat","score":80}]
---
in:
name,city,score
out:
[]
```

<!-- explain -->
**Theory.** A quoted CSV field can contain commas and doubled quotes, so the parser must track whether it is inside quotes. `JSON.stringify` writes numbers without quotes only if they are numbers in JavaScript.

**Practice.** Read one character at a time, switching a `quoted` flag; `""` inside quotes is one literal quote. Convert `score` with `Number` while building each object. `Object.fromEntries` pairs header names with values.
<!-- /task -->

<!-- task -->
## Text statistics

Read text until the input ends and put it in a `Blob` (lines joined with `\n` plus a final `\n`). Print the number of lines, the number of non-empty lines, the longest line (first on ties), and the size in bytes from `blob.size`.

```javascript starter
const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const blob = new Blob([lines.join("\n") + "\n"]);
// your code here
```

```javascript solution
const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const blob = new Blob([lines.join("\n") + "\n"]);
const text = await blob.text();
const back = text.split("\n").slice(0, -1);
console.log(back.length);
console.log(back.filter((l) => l.trim() !== "").length);
console.log(back.reduce((a, b) => (b.length > a.length ? b : a), ""));
console.log(blob.size);
```

```tests
in:
first

the longest line
end
out:
4
3
the longest line
28
---
in:
only
out:
1
1
only
5
---
in:
Café crème
out:
1
1
Café crème
13
```

<!-- explain -->
**Theory.** A `Blob` holds file-like bytes in memory; `await blob.text()` decodes them as UTF-8. `size` counts **bytes**, so accented letters count twice.

**Practice.** Splitting text that ends with `\n` leaves an empty last item; drop it with `slice(0, -1)`. `reduce` with a strict `>` keeps the first longest line.
<!-- /task -->
