---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `prompt()` return when the input has no more lines?
   - [ ] `""`
   - [x] `null`
   - [ ] It waits forever
   > That is why its type is `string | null`.
2. Which pads `"7"` to `"007"`?
   - [ ] `"7".padEnd(3, "0")`
   - [x] `"7".padStart(3, "0")`
   - [ ] `"7".repeat(3)`
   > `padStart` adds to the left.
3. What does `(2.5).toFixed(2)` return?
   - [ ] The number 2.5
   - [x] The string `"2.50"`
   - [ ] `2.50` as a number
   > It formats; the result is text.
<!-- /quiz -->

<!-- task -->
## Receipt

Each line is `item price qty`. Print one line per item: the name padded to 10 characters, then `qty x price` and the line total right-aligned in 10 characters. End with a line of 30 `-` and `TOTAL` padded to 20 characters followed by the grand total right-aligned in 10.

```typescript starter
let line: string | null;
let total = 0;
while ((line = prompt()) !== null) {
  // your code here
}
```

```typescript solution
let line: string | null;
let total = 0;
while ((line = prompt()) !== null) {
  const [name, priceText, qtyText] = line.split(" ");
  const price = Number(priceText), qty = Number(qtyText);
  const sum = price * qty;
  total += sum;
  console.log(name.padEnd(10) + `${qty} x ${price}`.padEnd(10) + String(sum).padStart(10));
}
console.log("-".repeat(30));
console.log("TOTAL".padEnd(20) + String(total).padStart(10));
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Theory.** `padEnd` and `padStart` build fixed-width columns from strings; numbers must be turned into text first (`String(n)` or a template literal).

**Practice.** Destructure the split line into named parts, convert with `Number`, and keep a running `total` declared outside the loop. The width of each column is fixed, so rows line up.
<!-- /task -->

<!-- task -->
## Statistics

Read whole numbers separated by spaces over any number of lines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` with the mean to 2 decimals. If there are no numbers, print only `no data`.

```typescript starter
const numbers: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  // your code here
}
```

```typescript solution
const numbers: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  for (const word of line.split(" ")) if (word !== "") numbers.push(Number(word));
}
if (numbers.length === 0) {
  console.log("no data");
} else {
  const mean = numbers.reduce((a, b) => a + b, 0) / numbers.length;
  console.log(`count ${numbers.length}`);
  console.log(`min ${Math.min(...numbers)}`);
  console.log(`max ${Math.max(...numbers)}`);
  console.log(`mean ${mean.toFixed(2)}`);
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Theory.** An empty array needs a type (`number[]`) so `push` knows what it accepts. `Math.min(...numbers)` spreads the array into arguments.

**Practice.** Skip empty words (two spaces in a row produce one) and handle the empty input before dividing, otherwise the mean would be `NaN` and `min` would be `Infinity`.
<!-- /task -->
