---
title: Exam: Loops
---

<!-- quiz -->
1. What does `for (const k in ["a", "b"])` give for `k`?
   - [ ] `"a"`, `"b"`
   - [x] `"0"`, `"1"`
   - [ ] `0`, `1`
   > `for…in` gives keys as strings; use `for…of` for values.
2. How many times does `for (let i = 0; i < 10; i += 3)` run?
   - [ ] 3
   - [x] 4
   - [ ] 10
   > i = 0, 3, 6, 9.
3. What does `continue` do?
   - [ ] Leaves the loop
   - [x] Skips to the next round
   - [ ] Restarts the loop from zero
   > `break` leaves; `continue` skips the rest of this round.
4. Why can you not `break` out of `forEach`?
   - [x] `forEach` calls a function per item; `break` is not allowed inside a function body
   - [ ] It can, with `return`
   - [ ] `forEach` is asynchronous
   > `return` only ends that one callback. Use `for…of`, `some` or `find` when you need to stop early.
<!-- /quiz -->

<!-- task -->
## Sum of digits

Read a non-negative whole number and print the sum of its digits, using a loop with `% 10` and `Math.floor(n / 10)`.

```javascript starter
let n = Number(prompt());
let total = 0;
// your code here
console.log(total);
```

```javascript solution
let n = Number(prompt());
let total = 0;
while (n > 0) {
  total += n % 10;
  n = Math.floor(n / 10);
}
console.log(total);
```

```tests
in:
9045
out:
18
---
in:
0
out:
0
---
in:
7
out:
7
---
in:
99999
out:
45
---
in:
1000000
out:
1
```

<!-- explain -->
**Theory.** `n % 10` is the last digit and `Math.floor(n / 10)` removes it; a `while` loop fits because the number of rounds depends on the data.

**Practice.** `n / 10` alone leaves a fraction (`904.5`), so the loop would never reach 0 cleanly; always floor. Declare `n` with `let` because it changes.
<!-- /task -->

<!-- task -->
## FizzBuzz

Read `n` and print 1 to `n`, one per line, but `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for multiples of both.

```javascript starter
const n = Number(prompt());
// your code here
```

```javascript solution
const n = Number(prompt());
for (let i = 1; i <= n; i++) {
  if (i % 15 === 0) console.log("FizzBuzz");
  else if (i % 3 === 0) console.log("Fizz");
  else if (i % 5 === 0) console.log("Buzz");
  else console.log(i);
}
```

```tests
in:
5
out:
1
2
Fizz
4
Buzz
---
in:
15
out:
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1
out:
1
---
in:
0
out:

```

<!-- explain -->
**Theory.** A counting `for` with `i <= n` includes `n`. Divisible by 3 and 5 means divisible by 15.

**Practice.** Test the combined case first, otherwise 15 prints `Fizz`. With `n = 0` the loop body never runs and nothing is printed.
<!-- /task -->
