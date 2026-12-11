---
title: Exam: Files and data formats
---

<!-- quiz -->
1. Which module reads files in Node.js with promises?
   - [x] `node:fs/promises`
   - [ ] `node:path`
   - [ ] `fetch`
   > `readFile(path, "utf8")` returns a `Promise<string>`.
2. What does a type guard `function isUser(v: unknown): v is User` do when it returns true?
   - [ ] Converts v
   - [x] Narrows v to `User` for the checker
   - [ ] Throws
   > Nothing changes at run time.
3. What does `JSON.stringify({ a: undefined, b: 1 })` give?
   - [ ] `{"a":null,"b":1}`
   - [x] `{"b":1}`
   - [ ] `{"a":undefined,"b":1}`
   > `undefined` properties are dropped.
<!-- /quiz -->

<!-- task -->
## Validate JSON records

The input is one JSON array. Keep the elements that are objects with a string `name` and a number `score` between 0 and 100, and print `<name>: <score>` for each; then `<k> valid, <r> rejected`. If the input is not valid JSON or not an array, print `invalid input`.

```typescript starter
interface Entry {
  name: string;
  score: number;
}

function isEntry(v: unknown): v is Entry {
  // your code here
  return false;
}

const text = prompt() ?? "";
```

```typescript solution
interface Entry {
  name: string;
  score: number;
}

function isEntry(v: unknown): v is Entry {
  if (typeof v !== "object" || v === null) return false;
  const o = v as Record<string, unknown>;
  return typeof o.name === "string" && typeof o.score === "number" && o.score >= 0 && o.score <= 100;
}

const text = prompt() ?? "";
let data: unknown;
try {
  data = JSON.parse(text);
} catch {
  data = null;
}
if (!Array.isArray(data)) {
  console.log("invalid input");
} else {
  const valid = data.filter(isEntry);
  for (const e of valid) console.log(`${e.name}: ${e.score}`);
  console.log(`${valid.length} valid, ${data.length - valid.length} rejected`);
}
```

```tests
in:
[{"name":"Ana","score":90},{"name":"Budi","score":"80"},{"name":"Cici","score":101}]
out:
Ana: 90
1 valid, 2 rejected
---
in:
{"name":"Ana"}
out:
invalid input
---
in:
[1, null, {"name":"X","score":0}]
out:
X: 0
1 valid, 2 rejected
```

<!-- explain -->
**Theory.** Parsed JSON is `unknown` until proven otherwise. A type guard combines run-time checks with a compile-time promise: after `filter(isEntry)`, the array is `Entry[]`.

**Practice.** Catch the parse error separately from validation; `catch` without a variable is allowed when you do not need the error. Count rejections as the difference in length.
<!-- /task -->

<!-- task -->
## CSV totals

The input is CSV with the header `item,qty,price`. Parse each row into `{ item: string; qty: number; price: number }`, skipping rows with a wrong field count or non-numeric values (print `skip line <n>` with the 1-based line number in the input). Then print one JSON object per line with `item` and `total`, sorted by total from high to low.

```typescript starter
type Row = { item: string; qty: number; price: number };
const rows: Row[] = [];
prompt(); // header
let n = 1;
let line: string | null;
while ((line = prompt()) !== null) {
  n++;
  // your code here
}
```

```typescript solution
type Row = { item: string; qty: number; price: number };
const rows: Row[] = [];
prompt(); // header
let n = 1;
let line: string | null;
while ((line = prompt()) !== null) {
  n++;
  const fields = line.split(",");
  const [item, qty, price] = [fields[0], Number(fields[1]), Number(fields[2])];
  if (fields.length !== 3 || Number.isNaN(qty) || Number.isNaN(price)) {
    console.log(`skip line ${n}`);
    continue;
  }
  rows.push({ item, qty, price });
}
const totals = rows.map((r) => ({ item: r.item, total: r.qty * r.price })).toSorted((a, b) => b.total - a.total);
for (const t of totals) console.log(JSON.stringify(t));
```

```tests
in:
item,qty,price
tea,2,5000
cake,1,18000
out:
{"item":"cake","total":18000}
{"item":"tea","total":10000}
---
in:
item,qty,price
rice,x,12000
milk,1
salt,3,1000
out:
skip line 2
skip line 3
{"item":"salt","total":3000}
---
in:
item,qty,price
out:

```

<!-- explain -->
**Theory.** Typing each row as `Row` makes the rest of the program trust its fields; the parsing loop is the one place that must check. `Number` returns `NaN` for bad text.

**Practice.** Keep a line counter that includes the header, so reported numbers match what a person sees in the file. `JSON.stringify` of a small object prints it on one line.
<!-- /task -->
