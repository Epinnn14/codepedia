---
title: Exam: Functions
---

<!-- quiz -->
1. What does a function without `return` give?
   - [ ] `null`
   - [x] `undefined`
   - [ ] `0`
   > The result of calling it is `undefined`.
2. What is `x => { value: x }` returning?
   - [ ] An object `{ value: x }`
   - [x] `undefined`: the braces are a block with a label
   - [ ] An error
   > Wrap an object literal in brackets: `x => ({ value: x })`.
3. In `function f(a, b = a * 2)`, what is `b` for `f(3)`?
   - [ ] `undefined`
   - [x] 6
   - [ ] 2
   > Defaults are evaluated at call time and can use earlier parameters.
4. What does every recursive function need?
   - [x] A base case
   - [ ] A loop
   - [ ] `async`
   > Without one, the stack overflows with a `RangeError`.
<!-- /quiz -->

<!-- task -->
## Primes up to n

Write `isPrime(n)` returning `true` for prime numbers. Read `n` and print all primes from 2 to `n` on one line, separated by spaces (an empty line if there are none).

```javascript starter
function isPrime(n) {
  // your code here
  return false;
}

const n = Number(prompt());
const primes = [];
for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
console.log(primes.join(" "));
```

```javascript solution
function isPrime(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

const n = Number(prompt());
const primes = [];
for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
console.log(primes.join(" "));
```

```tests
in:
10
out:
2 3 5 7
---
in:
2
out:
2
---
in:
1
out:

---
in:
30
out:
2 3 5 7 11 13 17 19 23 29
---
in:
97
out:
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
```

<!-- explain -->
**Theory.** A function gives one job a name and a clear input and output. `return` ends the function at once, which makes early exits natural.

**Practice.** Trying divisors up to the square root (`d * d <= n`) is enough. Handle `n < 2` first. `primes.join(" ")` prints an empty line when the array is empty, which matches the test.
<!-- /task -->

<!-- task -->
## Greatest common divisor

Write a **recursive** `gcd(a, b)` with Euclid's rule: `gcd(a, 0) = a`, otherwise `gcd(b, a % b)`. Read two non-negative whole numbers on one line and print their gcd.

```javascript starter
function gcd(a, b) {
  // your code here
  return a;
}

const [a, b] = prompt().split(" ").map(Number);
console.log(gcd(a, b));
```

```javascript solution
function gcd(a, b) {
  if (b === 0) return a;
  return gcd(b, a % b);
}

const [a, b] = prompt().split(" ").map(Number);
console.log(gcd(a, b));
```

```tests
in:
48 18
out:
6
---
in:
17 5
out:
1
---
in:
0 9
out:
9
---
in:
100 0
out:
100
---
in:
1071 462
out:
21
```

<!-- explain -->
**Theory.** Each recursive call gets its own frame with its own `a` and `b`; `a % b` shrinks the numbers quickly, so few calls are needed.

**Practice.** Put the base case first and `return` the recursive result; forgetting `return` makes the function give `undefined`.
<!-- /task -->
