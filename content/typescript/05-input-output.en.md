---
title: Input and output
level: beginner
minutes: 20
summary: Printing with console.log, formatting numbers, reading lines with prompt() and dealing with string | null, and parsing input safely.
---

## Output

`console.log` prints its arguments separated by spaces; objects and arrays are shown the way Node.js shows them. `console.error` writes to the error stream. For exact layouts build the string yourself with template literals, `padStart`/`padEnd` and `toFixed`.

```typescript run
const items: [string, number][] = [["Coffee", 18_000], ["Croissant", 22_500], ["Water", 5_000]];
for (const [name, price] of items) {
  console.log(`${name.padEnd(10)}${price.toLocaleString("id-ID").padStart(8)}`);
}
const total = items.reduce((sum, [, price]) => sum + price, 0);
console.log("-".repeat(18));
console.log(`${"Total".padEnd(10)}${total.toLocaleString("id-ID").padStart(8)}`);
console.log({ total, count: items.length });
```
```output
Coffee      18.000
Croissant   22.500
Water        5.000
------------------
Total       45.500
{ total: 45500, count: 3 }
```

`toLocaleString("id-ID")` groups thousands with dots, the Indonesian way; `"en-US"` uses commas. `Intl.NumberFormat` does the same with more options, such as currency.

## Reading input

On this page `prompt()` reads the next line of the program's input (the box under the editor), and returns `null` when there are no more lines. Its type is `string | null`, so TypeScript makes you handle the `null` case before using the text.

```typescript run stdin="Sari\n"
const name = prompt("Your name?");
console.log(name.toUpperCase());
```
```output
main.ts:2:13 - error TS18047: 'name' is possibly 'null'.
```

```typescript run stdin="Sari\n24\n"
const name = prompt("Your name?") ?? "friend";
const ageText = prompt("Your age?") ?? "";
const age = Number(ageText);
if (Number.isNaN(age)) {
  console.log(`Hi ${name}, "${ageText}" is not a number`);
} else {
  console.log(`Hi ${name}, next year you will be ${age + 1}`);
}
```
```output
Your name?
Your age?
Hi Sari, next year you will be 25
```

When a question is passed, `prompt` prints it first, as a terminal program would (the answer itself comes from the input box, so it is not printed). In real programs: browsers have `prompt()` too (a dialog), while Node.js reads lines with the `readline` module, Deno also offers `prompt()`, and Bun reads `console` as an async iterator of lines.

## Reading until the input ends

`while ((line = prompt()) !== null)` reads every line. Inside the loop `line` is a `string`, because the condition has ruled out `null`.

```typescript run stdin="4 8 15\n16 23\nforty-two 42\n"
let line: string | null;
let count = 0;
let sum = 0;
while ((line = prompt()) !== null) {
  for (const word of line.split(" ")) {
    const n = Number(word);
    if (word !== "" && !Number.isNaN(n)) {
      sum += n;
      count++;
    }
  }
}
console.log(`${count} numbers, sum ${sum}, average ${count ? (sum / count).toFixed(2) : "-"}`);
```
```output
6 numbers, sum 108, average 18.00
```

## Parsing a structured line

Splitting and destructuring turn a line such as `Sari 85 92` into named values. Give the result a type so the rest of the program knows what it is working with.

```typescript run stdin="Sari 85 92 78\n"
type Student = { name: string; scores: number[] };

function parseStudent(line: string): Student {
  const [name, ...rest] = line.trim().split(/\s+/);
  return { name, scores: rest.map(Number) };
}

const s = parseStudent(prompt() ?? "");
const avg = s.scores.reduce((a, b) => a + b, 0) / s.scores.length;
console.log(s);
console.log(`${s.name}: ${avg.toFixed(1)}`);
```
```output
{ name: 'Sari', scores: [ 85, 92, 78 ] }
Sari: 85.0
```

<!-- quiz -->
1. What type does `prompt()` return on this page?
   - [ ] `string`
   - [x] `string | null`
   - [ ] `any`
   > It returns `null` when the input has no more lines.
2. Why does `prompt().toUpperCase()` fail to compile?
   - [ ] `toUpperCase` does not exist
   - [x] The value may be `null`
   - [ ] `prompt` needs an argument
   > Handle `null` first, for example with `?? ""`.
3. What does `(1234.5).toLocaleString("id-ID")` give?
   - [ ] `1,234.5`
   - [x] `1.234,5`
   - [ ] `1234.5`
   > Indonesian uses a dot for thousands and a comma for decimals.
4. Inside `while ((line = prompt()) !== null) { … }`, what is the type of `line`?
   - [ ] `string | null`
   - [x] `string`
   - [ ] `unknown`
   > The condition narrows away `null`.
<!-- /quiz -->
