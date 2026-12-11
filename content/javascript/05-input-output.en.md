---
title: Input and output
level: beginner
minutes: 25
summary: Reading input with prompt() here and readline in Node.js, parsing numbers, formatting output with toFixed, padStart and Intl, and console helpers.
---

## Reading input on this page

JavaScript has no single standard way to read typed input: browsers have `prompt()`, Node.js reads `process.stdin`. On codepedia, `prompt()` returns the **next line** of the input box (or `null` when there are no lines left), so the same code works for every example and exam. Values arrive as strings.

```javascript run stdin="Sari\n19\n"
const name = prompt();
const age = Number(prompt());
console.log(`Hello ${name}! Next year you will be ${age + 1}.`);
```
```output
Hello Sari! Next year you will be 20.
```

## Several values on one line, and every line

`split` breaks a line into pieces and `map(Number)` converts them. To read until the input ends, loop while `prompt()` is not `null`.

```javascript run stdin="3 8 1\n10\n20\n30\n"
const [a, b, c] = prompt().split(" ").map(Number);
console.log(a + b + c);
let line;
let total = 0;
while ((line = prompt()) !== null) {
  total += Number(line);
}
console.log("sum of the rest:", total);
```
```output
12
sum of the rest: 60
```

## In Node.js

Outside the browser you read the standard input stream. For small programs, read it all at once; for line-by-line work, use the `readline` module.

```javascript
// all input at once (Node.js)
import { readFileSync } from "node:fs";
const lines = readFileSync(0, "utf8").trim().split("\n");

// line by line (Node.js)
import * as readline from "node:readline/promises";
const rl = readline.createInterface({ input: process.stdin });
for await (const line of rl) {
  console.log(line.toUpperCase());
}
```

## Formatting numbers

`toFixed(n)` rounds to `n` decimals for display and returns a string. `Intl.NumberFormat` (and `toLocaleString`) adds thousands separators and currency in any language. `padStart` and `padEnd` line up columns.

```javascript run
const items = [["tea", 4500], ["bread", 12000], ["coffee", 18000]];
const rupiah = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
for (const [name, price] of items) {
  console.log(name.padEnd(8) + String(price).padStart(7));
}
const total = items.reduce((sum, [, price]) => sum + price, 0);
console.log("-".repeat(15));
console.log("TOTAL".padEnd(8) + String(total).padStart(7));
console.log(rupiah.format(total), (total / 3).toFixed(2), (0.257).toLocaleString("en-US", { style: "percent", minimumFractionDigits: 1 }));
```
```output
tea        4500
bread     12000
coffee    18000
---------------
TOTAL     34500
Rp 34.500 11500.00 25.7%
```

## More of console

`console.error` writes to the error stream, `console.table` and `console.dir` show structures, and `console.group` indents related lines. In a browser, the developer tools show these with extra formatting. Here the error stream is shown after the normal output, so the warning appears last.

```javascript run
console.group("order 17");
console.log("2 items");
console.log("paid");
console.groupEnd();
console.error("warning: stock low");
console.log({ id: 17, items: ["tea", "bread"], paid: true });
```
```output
order 17
  2 items
  paid
{ id: 17, items: [ 'tea', 'bread' ], paid: true }
warning: stock low
```

<!-- quiz -->
1. On codepedia, what does `prompt()` return when the input has no lines left?
   - [ ] An empty string
   - [x] `null`
   - [ ] It throws an error
   > Loop with `while ((line = prompt()) !== null)` to read everything.
2. What type is `(2.5).toFixed(1)`?
   - [ ] number
   - [x] string
   - [ ] bigint
   > `toFixed` is for display and returns a string.
3. How do you convert the line `"3 8 1"` into numbers?
   - [ ] `Number("3 8 1")`
   - [x] `"3 8 1".split(" ").map(Number)`
   - [ ] `parseInt("3 8 1")`
   > `Number` on the whole line gives `NaN`; `parseInt` stops at the first space and gives only 3.
4. Which call right-aligns `42` in 6 characters?
   - [ ] `String(42).padEnd(6)`
   - [x] `String(42).padStart(6)`
   - [ ] `(42).toFixed(6)`
   > `padStart` adds spaces on the left; `padEnd` on the right.
<!-- /quiz -->
