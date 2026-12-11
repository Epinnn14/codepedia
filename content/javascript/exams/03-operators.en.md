---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 % 3`?
   - [ ] 2
   - [x] -1
   - [ ] 1
   > The remainder takes the sign of the left operand.
2. Which comparison should you use by default?
   - [ ] `==`
   - [x] `===`
   - [ ] `=`
   > `===` does not convert types; `=` is assignment.
3. What is `null ?? "x"` and `0 ?? "x"`?
   - [ ] `"x"` and `"x"`
   - [x] `"x"` and `0`
   - [ ] `null` and `0`
   > `??` replaces only `null` and `undefined`.
4. How do you get whole hours from `minutes`?
   - [ ] `minutes // 60`
   - [x] `Math.floor(minutes / 60)`
   - [ ] `minutes / 60`
   > `/` gives a fraction; `//` is a comment in JavaScript.
<!-- /quiz -->

<!-- task -->
## Minutes to hours

Read a number of minutes (0 or more) and print the hours and the remaining minutes, separated by a space.

```text
input: 135     output: 2 15
```

```javascript starter
const minutes = Number(prompt());
// your code here
```

```javascript solution
const minutes = Number(prompt());
console.log(Math.floor(minutes / 60), minutes % 60);
```

```tests
in:
135
out:
2 15
---
in:
59
out:
0 59
---
in:
60
out:
1 0
---
in:
0
out:
0 0
---
in:
1441
out:
24 1
```

<!-- explain -->
**Theory.** JavaScript has no integer division operator: divide with `/` and round down with `Math.floor`. `%` gives the minutes left over.

**Practice.** `minutes / 60` alone prints `2.25`. For non-negative numbers `Math.floor` and `Math.trunc` agree; they differ for negatives.
<!-- /task -->

<!-- task -->
## Leap year

Read a year and print `true` if it is a leap year, otherwise `false`: divisible by 4, except years divisible by 100, which must also be divisible by 400.

```javascript starter
const year = Number(prompt());
// your code here
```

```javascript solution
const year = Number(prompt());
console.log(year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0));
```

```tests
in:
2024
out:
true
---
in:
1900
out:
false
---
in:
2000
out:
true
---
in:
2023
out:
false
---
in:
2100
out:
false
```

<!-- explain -->
**Theory.** `n % k === 0` means "n is divisible by k". Comparisons give booleans, `&&` and `||` combine them, and `console.log` prints `true` or `false`.

**Practice.** Keep the brackets: `&&` binds tighter than `||`, and without them 1900 would come out as a leap year.
<!-- /task -->
