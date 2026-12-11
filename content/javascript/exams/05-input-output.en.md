---
title: Exam: Input and output
---

<!-- quiz -->
1. How do you read every input line on codepedia?
   - [x] `while ((line = prompt()) !== null)`
   - [ ] `prompt(all)`
   - [ ] `for (line of input)`
   > `prompt()` returns `null` when the lines are used up.
2. What does `(3.14159).toFixed(2)` return?
   - [ ] `3.14` (a number)
   - [x] `"3.14"` (a string)
   - [ ] `"3.15"`
   > `toFixed` rounds and returns text for display.
3. Which call left-aligns `"tea"` in 8 characters?
   - [ ] `"tea".padStart(8)`
   - [x] `"tea".padEnd(8)`
   - [ ] `"tea".repeat(8)`
   > `padEnd` adds spaces after the text, keeping it on the left.
4. How do you read input in Node.js?
   - [ ] `prompt()`
   - [x] From `process.stdin`, e.g. with `readline` or `readFileSync(0)`
   - [ ] `input()`
   > Node.js has no `prompt`; standard input is a stream.
<!-- /quiz -->

<!-- task -->
## Sum and average

The first line holds `n`, the second `n` whole numbers separated by spaces (n ≥ 1). Print their sum, then their average with two decimals.

```javascript starter
const n = Number(prompt());
// your code here
```

```javascript solution
const n = Number(prompt());
const numbers = prompt().split(" ").map(Number);
const total = numbers.reduce((a, b) => a + b, 0);
console.log(total);
console.log((total / n).toFixed(2));
```

```tests
in:
4
2 9 4 5
out:
20
5.00
---
in:
1
7
out:
7
7.00
---
in:
3
1 2 2
out:
5
1.67
---
in:
5
-3 0 3 10 -10
out:
0
0.00
```

<!-- explain -->
**Theory.** One `prompt()` reads one whole line. `split(" ").map(Number)` turns it into numbers, and `reduce` adds them up.

**Practice.** Calling `prompt()` once per number fails here, because all numbers share one line. Format only when printing with `toFixed(2)`; `0` prints as `0.00`.
<!-- /task -->

<!-- task -->
## Receipt

Each input line holds an item (one word) and a price (whole number), until the input ends. Print each item with the name left-aligned in 10 characters and the price right-aligned in 8, then a line of 18 `-`, then `TOTAL` aligned the same way.

```javascript starter
let line;
let total = 0;
while ((line = prompt()) !== null) {
  // your code here
}
```

```javascript solution
let line;
let total = 0;
while ((line = prompt()) !== null) {
  const [name, price] = line.split(" ");
  total += Number(price);
  console.log(name.padEnd(10) + price.padStart(8));
}
console.log("-".repeat(18));
console.log("TOTAL".padEnd(10) + String(total).padStart(8));
```

```tests
in:
tea 4500
bread 12000
out:
tea           4500
bread        12000
------------------
TOTAL        16500
---
in:
rice 72000
out:
rice         72000
------------------
TOTAL        72000
---
in:
a 1
b 2
c 3
out:
a                1
b                2
c                3
------------------
TOTAL            6
```

<!-- explain -->
**Theory.** `padEnd(10)` fills with spaces on the right up to 10 characters; `padStart(8)` fills on the left. Both work on strings, so convert the total with `String()` first.

**Practice.** Keep a running total in the loop and print the summary after it. Destructuring `const [name, price] = line.split(" ")` names both parts in one step.
<!-- /task -->
