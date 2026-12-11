---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What happens on `const x = 1; x = 2;`?
   - [ ] `x` becomes 2
   - [x] A `TypeError`: assignment to a constant
   - [ ] Nothing
   > `const` names cannot be rebound.
2. What is `typeof prompt()` when the user types `42`?
   - [ ] `"number"`
   - [x] `"string"`
   - [ ] `"bigint"`
   > Input is text; convert with `Number()`.
3. What does `Number("12px")` return?
   - [ ] 12
   - [x] `NaN`
   - [ ] An error
   > `Number` needs the whole string to be numeric; `parseInt("12px")` gives 12.
4. Which value means "deliberately empty"?
   - [ ] `undefined`
   - [x] `null`
   - [ ] `0`
   > `undefined` means "not assigned yet"; `null` is set on purpose.
<!-- /quiz -->

<!-- task -->
## Rectangle

Read the width and the height of a rectangle (two whole numbers, one per line). Print the area on the first line and the perimeter on the second.

```javascript starter
const width = prompt();
const height = prompt();
// your code here
```

```javascript solution
const width = Number(prompt());
const height = Number(prompt());
console.log(width * height);
console.log(2 * (width + height));
```

```tests
in:
4
3
out:
12
14
---
in:
10
10
out:
100
40
---
in:
1
250
out:
250
502
---
in:
0
7
out:
0
14
```

<!-- explain -->
**Theory.** `prompt()` returns strings, and `+` on strings joins them: `"4" + "3"` is `"43"`. `Number()` converts text to a number.

**Practice.** Convert right where you read (`Number(prompt())`). The multiplication happens to work on strings (`"4" * "3"` is 12, because `*` converts), but the perimeter would be wrong: `2 * ("4" + "3")` is 86.
<!-- /task -->

<!-- task -->
## Celsius to Fahrenheit

Read a temperature in degrees Celsius (it may have decimals) and print it in Fahrenheit with exactly one decimal. The formula is `F = C × 9 / 5 + 32`.

```javascript starter
const celsius = prompt();
// your code here
```

```javascript solution
const celsius = Number(prompt());
const fahrenheit = celsius * 9 / 5 + 32;
console.log(fahrenheit.toFixed(1));
```

```tests
in:
36.6
out:
97.9
---
in:
100
out:
212.0
---
in:
-40
out:
-40.0
---
in:
0
out:
32.0
```

<!-- explain -->
**Theory.** All numbers are floats, so results like `97.88000000000001` appear. `toFixed(1)` rounds for display and returns a string with exactly one decimal.

**Practice.** The tests expect `212.0`, not `212`, which is what `toFixed(1)` gives. Round only when printing, never in the middle of a calculation.
<!-- /task -->
