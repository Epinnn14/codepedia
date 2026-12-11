---
title: Files and data formats
level: intermediate
minutes: 25
summary: Reading and writing files with Node.js, why parsed JSON is unknown, validating data with type guards, and CSV into typed records.
---

## Files in Node.js

The language has no file API of its own; the runtime provides one. In Node.js, `node:fs/promises` reads and writes files asynchronously. The page you are on runs in a browser, which cannot touch your disk, so the file snippet is for reading; the data handling after it runs here.

```typescript
import { readFile, writeFile, appendFile } from "node:fs/promises";

await writeFile("notes.txt", "first line\nsecond line\n", "utf8");
await appendFile("notes.txt", "third line\n", "utf8");

const text: string = await readFile("notes.txt", "utf8");
for (const line of text.split("\n").filter(Boolean)) console.log(line);

try {
  await readFile("missing.txt", "utf8");
} catch (e) {
  if (e instanceof Error && "code" in e && e.code === "ENOENT") console.log("no such file");
  else throw e;
}
```

## JSON is unknown until checked

`JSON.parse` returns `any`, which silently trusts whatever the file contained. Assign it to `unknown` instead and check the shape before use. A **type guard** is a function returning `value is T`: when it returns true, the checker treats the value as `T`.

```typescript run
interface Book {
  title: string;
  year: number;
  tags: string[];
}

function isBook(v: unknown): v is Book {
  if (typeof v !== "object" || v === null) return false;
  const b = v as Record<string, unknown>;
  return typeof b.title === "string" && typeof b.year === "number" &&
    Array.isArray(b.tags) && b.tags.every((t) => typeof t === "string");
}

const text = '[{"title":"Laskar Pelangi","year":2005,"tags":["novel"]},{"title":"Bumi","year":"2014"}]';
const data: unknown = JSON.parse(text);
const books: Book[] = Array.isArray(data) ? data.filter(isBook) : [];
const rejected = Array.isArray(data) ? data.length - books.length : 0;
for (const b of books) console.log(`${b.title} (${b.year}) ${b.tags.join(", ")}`);
console.log(`${rejected} record(s) rejected`);
console.log(JSON.stringify(books, null, 2));
```
```output
Laskar Pelangi (2005) novel
1 record(s) rejected
[
  {
    "title": "Laskar Pelangi",
    "year": 2005,
    "tags": [
      "novel"
    ]
  }
]
```

Writing guards by hand gets long. Libraries such as **Zod** or **Valibot** let you describe the shape once and get both the check and the type from it, for example `const Book = z.object({ title: z.string(), year: z.number() })` and `type Book = z.infer<typeof Book>`.

## CSV into typed records

CSV is text in rows and columns. For simple files (no quoted commas), split lines and fields, then convert each field to the right type. Validate as you go and report the line number of bad rows.

```typescript run
type Row = { date: string; item: string; qty: number; price: number };

const csv = `date,item,qty,price
2026-08-01,tea,3,5000
2026-08-01,cake,1,18000
2026-08-02,tea,two,5000
2026-08-02,rice,2,12000`;

const [header, ...lines] = csv.split("\n");
console.log("columns:", header.split(","));
const rows: Row[] = [];
for (const [i, line] of lines.entries()) {
  const [date, item, qtyText, priceText] = line.split(",");
  const qty = Number(qtyText), price = Number(priceText);
  if (!Number.isInteger(qty) || !Number.isFinite(price)) {
    console.log(`line ${i + 2}: bad number in "${line}"`);
    continue;
  }
  rows.push({ date, item, qty, price });
}
const revenue = rows.reduce((sum, r) => sum + r.qty * r.price, 0);
console.log(rows.length, "rows, revenue", revenue.toLocaleString("id-ID"));
```
```output
columns: [ 'date', 'item', 'qty', 'price' ]
line 4: bad number in "2026-08-02,tea,two,5000"
3 rows, revenue 57.000
```

For real CSV (quoted fields, commas inside values, different line endings) use a library such as `csv-parse` or Papa Parse.

## Writing JSON

`JSON.stringify(value, null, 2)` produces readable JSON with two-space indentation. Dates become ISO strings, `undefined` properties are dropped, and Maps and Sets become `{}`, so convert those first.

```typescript run
const report = {
  created: new Date(Date.UTC(2026, 0, 2)),
  note: undefined,
  tags: new Set(["a", "b"]),
  totals: Object.fromEntries(new Map([["tea", 15000]])),
};
console.log(JSON.stringify(report));
console.log(JSON.stringify({ ...report, tags: [...report.tags] }, null, 2));
```
```output
{"created":"2026-01-02T00:00:00.000Z","tags":{},"totals":{"tea":15000}}
{
  "created": "2026-01-02T00:00:00.000Z",
  "tags": [
    "a",
    "b"
  ],
  "totals": {
    "tea": 15000
  }
}
```

<!-- quiz -->
1. Why assign `JSON.parse(text)` to `unknown`?
   - [x] `any` would trust any shape without checking
   - [ ] `JSON.parse` requires it
   - [ ] It parses faster
   > Then the checker forces you to validate.
2. What does a return type of `v is Book` mean?
   - [ ] The function returns a Book
   - [x] When it returns true, `v` is treated as a `Book`
   - [ ] It converts `v` to a Book
   > It is a type guard.
3. Can code on this page read files from your disk?
   - [ ] Yes, with `node:fs`
   - [x] No, it runs in a browser
   - [ ] Only JSON files
   > File APIs come from the runtime, such as Node.js.
4. What does `JSON.stringify` do with a `Set`?
   - [ ] Writes an array
   - [x] Writes `{}`
   - [ ] Throws
   > Spread it into an array first.
<!-- /quiz -->
