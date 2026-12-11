---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. What does `Number("abc")` do?
   - [ ] Throws a `TypeError`
   - [x] Returns `NaN`
   - [ ] Returns 0
   > Conversions and arithmetic do not throw in JavaScript; check with `Number.isNaN`.
2. Which error does `JSON.parse("{bad}")` throw?
   - [x] `SyntaxError`
   - [ ] `TypeError`
   - [ ] `RangeError`
   > Invalid JSON text is a syntax problem.
3. What should a `catch` block do with errors it does not understand?
   - [ ] Ignore them
   - [x] Re-throw them
   - [ ] Log "ok"
   > Swallowing unknown errors hides real bugs.
4. What does the `cause` option of `new Error(msg, { cause })` store?
   - [ ] The line number
   - [x] The original error that led to this one
   - [ ] A retry count
   > It chains errors so no information is lost.
<!-- /quiz -->

<!-- task -->
## Robust number parsing

Read lines until the input ends. Each should hold a whole number (spaces around it are allowed). Print the sum of the valid numbers, then the count of invalid lines (including blank ones). Write a `parseWhole(text)` that **throws** a `RangeError` for invalid text and catch it in the loop.

```javascript starter
function parseWhole(text) {
  // your code here
  return Number(text);
}

let total = 0;
let bad = 0;
let line;
while ((line = prompt()) !== null) {
  total += parseWhole(line);
}
console.log(total);
console.log(bad);
```

```javascript solution
function parseWhole(text) {
  const trimmed = text.trim();
  const n = Number(trimmed);
  if (trimmed === "" || !Number.isInteger(n)) throw new RangeError(`not a whole number: "${text}"`);
  return n;
}

let total = 0;
let bad = 0;
let line;
while ((line = prompt()) !== null) {
  try {
    total += parseWhole(line);
  } catch (err) {
    if (!(err instanceof RangeError)) throw err;
    bad++;
  }
}
console.log(total);
console.log(bad);
```

```tests
in:
10
20
abc
-5
out:
25
1
---
in:
x
y
out:
0
2
---
in:
7

3.5
 8 
out:
15
2
---
in:
100
out:
100
0
```

<!-- explain -->
**Theory.** Because `Number("")` is 0 and `Number("abc")` is `NaN`, JavaScript never complains on its own; you decide what is invalid and `throw`. `Number.isInteger` rejects `NaN`, `Infinity` and fractions in one test.

**Practice.** Test the empty string explicitly, since it converts to 0. Catch only `RangeError` and re-throw the rest, so a typo in your code is not counted as bad input.
<!-- /task -->

<!-- task -->
## Safe calculator

Each line holds `a op b` with whole numbers and `op` one of `+ - * /`. Print each result (for `/` the result with two decimals). Print `error: division by zero`, `error: bad number` or `error: unknown operator` instead of crashing. Throw custom errors from `calc` and catch them in the loop.

```javascript starter
class CalcError extends Error {}

function calc(x, op, y) {
  // your code here
  return "";
}

let line;
while ((line = prompt()) !== null) {
  const [x, op, y] = line.split(" ");
  console.log(calc(x, op, y));
}
```

```javascript solution
class CalcError extends Error {}

function calc(x, op, y) {
  const a = Number(x);
  const b = Number(y);
  if (!Number.isInteger(a) || !Number.isInteger(b)) throw new CalcError("bad number");
  switch (op) {
    case "+": return String(a + b);
    case "-": return String(a - b);
    case "*": return String(a * b);
    case "/":
      if (b === 0) throw new CalcError("division by zero");
      return (a / b).toFixed(2);
    default:
      throw new CalcError("unknown operator");
  }
}

let line;
while ((line = prompt()) !== null) {
  const [x, op, y] = line.split(" ");
  try {
    console.log(calc(x, op, y));
  } catch (err) {
    if (!(err instanceof CalcError)) throw err;
    console.log(`error: ${err.message}`);
  }
}
```

```tests
in:
6 * 7
7 / 2
out:
42
3.50
---
in:
1 / 0
out:
error: division by zero
---
in:
two + 2
5 % 2
9 - 12
out:
error: bad number
error: unknown operator
-3
---
in:
10 / 4
0 - 0
out:
2.50
0
```

<!-- explain -->
**Theory.** `1 / 0` is `Infinity` and `Number("two")` is `NaN`, so you must detect both cases and throw yourself. A custom `CalcError` class lets the loop catch exactly the problems `calc` reports.

**Practice.** Validate the numbers before the operator, matching the expected order of messages. In a `switch`, `return` ends each case, so no `break` is needed.
<!-- /task -->
