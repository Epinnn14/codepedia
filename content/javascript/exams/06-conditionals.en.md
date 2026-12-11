---
title: Exam: Making decisions
---

<!-- quiz -->
1. Which value is falsy?
   - [ ] `"0"`
   - [ ] `[]`
   - [x] `NaN`
   > Falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN` (and `-0`, `0n`). Strings and arrays with any content, even `"0"` and `[]`, are truthy.
2. What is wrong with a `switch` case that has no `break`?
   - [ ] Nothing
   - [x] Execution falls through into the next case
   - [ ] It is a syntax error
   > Add `break` (or `return`) unless falling through is intended and commented.
3. What does `score >= 60 ? "pass" : "fail"` give for 60?
   - [x] `"pass"`
   - [ ] `"fail"`
   - [ ] `true`
   > The condition is true, so the first value is chosen.
4. How do you test that an array `items` is empty?
   - [ ] `if (!items)`
   - [x] `if (items.length === 0)`
   - [ ] `if (items == [])`
   > An empty array is truthy, and `==` compares references, not contents.
<!-- /quiz -->

<!-- task -->
## Grade

Read a score from 0 to 100 and print its grade: `A` for 85 and above, `B` for 70 to 84, `C` for 55 to 69, `D` for 40 to 54 and `E` below 40. Outside 0 to 100, print `invalid`.

```javascript starter
const score = Number(prompt());
// your code here
```

```javascript solution
const score = Number(prompt());
if (score < 0 || score > 100) console.log("invalid");
else if (score >= 85) console.log("A");
else if (score >= 70) console.log("B");
else if (score >= 55) console.log("C");
else if (score >= 40) console.log("D");
else console.log("E");
```

```tests
in:
85
out:
A
---
in:
84
out:
B
---
in:
55
out:
C
---
in:
40
out:
D
---
in:
0
out:
E
---
in:
101
out:
invalid
---
in:
-5
out:
invalid
```

<!-- explain -->
**Theory.** An `if`/`else if` chain stops at the first true condition, so each later test only needs the lower bound. JavaScript has no chained comparison: `0 <= score <= 100` does not mean what it says (it compares `true` or `false` with 100). Write `score >= 0 && score <= 100`.

**Practice.** Reject invalid input first, then go from the highest grade down. Test the boundaries (84, 85, 55, 40), exactly as the tests do.
<!-- /task -->

<!-- task -->
## Triangle type

Read three side lengths on one line. Print `not a triangle` if any two sides together are not longer than the third, otherwise `equilateral`, `isosceles` (exactly two equal) or `scalene`.

```javascript starter
const [a, b, c] = prompt().split(" ").map(Number);
// your code here
```

```javascript solution
const [a, b, c] = prompt().split(" ").map(Number).sort((x, y) => x - y);
if (a + b <= c) console.log("not a triangle");
else if (a === c) console.log("equilateral");
else if (a === b || b === c) console.log("isosceles");
else console.log("scalene");
```

```tests
in:
3 3 3
out:
equilateral
---
in:
5 5 8
out:
isosceles
---
in:
3 4 5
out:
scalene
---
in:
1 2 3
out:
not a triangle
---
in:
8 5 5
out:
isosceles
---
in:
10 1 1
out:
not a triangle
```

<!-- explain -->
**Theory.** Sorting the sides means only the largest needs checking: `a + b <= c`. After sorting, "all equal" is simply `a === c`, and two equal sides must be neighbours.

**Practice.** Sort numbers with a compare function (`(x, y) => x - y`); the default sort compares text and would order 10 before 5. Check "equilateral" before "isosceles", since three equal sides also have two equal sides.
<!-- /task -->
