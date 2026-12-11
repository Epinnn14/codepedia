---
title: Loops
level: beginner
minutes: 25
summary: for, while and do…while, for…of over values, for…in over keys, break and continue, labels, and forEach.
---

## The counting for

The classic `for` has three parts: setup, condition and step. Declare the counter with `let` so each round gets its own copy (this matters for closures, lesson 16).

```javascript run
for (let i = 1; i <= 5; i++) {
  console.log(i, "squared is", i * i);
}
for (let i = 10; i > 0; i -= 3) console.log("countdown", i);
```
```output
1 squared is 1
2 squared is 4
3 squared is 9
4 squared is 16
5 squared is 25
countdown 10
countdown 7
countdown 4
countdown 1
```

## for…of and for…in

`for…of` walks the **values** of anything iterable: arrays, strings, maps, sets. `for…in` walks the **keys** of an object (as strings). Do not use `for…in` on arrays: it gives indexes as strings and includes extra properties.

```javascript run
const fruits = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit);
for (const [i, fruit] of fruits.entries()) console.log(i, fruit);
for (const ch of "hey") console.log(ch);
const prices = { tea: 4500, bread: 12000 };
for (const key in prices) console.log(key, prices[key]);
for (const [key, value] of Object.entries(prices)) console.log(`${key}=${value}`);
```
```output
mango
salak
durian
0 mango
1 salak
2 durian
h
e
y
tea 4500
bread 12000
tea=4500
bread=12000
```

## while and do…while

`while` checks before each round, so it may run zero times. `do…while` checks after, so it runs at least once.

```javascript run
let n = 27;
let steps = 0;
while (n !== 1) {
  n = n % 2 === 0 ? n / 2 : 3 * n + 1;
  steps++;
}
console.log("Collatz steps for 27:", steps);
let tries = 0;
do {
  tries++;
} while (tries < 0);
console.log("do…while ran", tries, "time");
```
```output
Collatz steps for 27: 111
do…while ran 1 time
```

## break, continue and labels

`break` leaves the loop, `continue` skips to the next round. To leave an outer loop from an inner one, label the outer loop.

```javascript run
for (let i = 1; i <= 10; i++) {
  if (i % 2 === 0) continue;
  if (i > 7) break;
  console.log("odd", i);
}
const grid = [[1, 2], [3, 42], [5, 6]];
search: for (const [r, row] of grid.entries()) {
  for (const [c, value] of row.entries()) {
    if (value === 42) {
      console.log("found 42 at", r, c);
      break search;
    }
  }
}
```
```output
odd 1
odd 3
odd 5
odd 7
found 42 at 1 1
```

## forEach

Arrays also have `forEach(callback)`. It reads well for side effects, but you cannot `break` out of it and it ignores `await`; prefer `for…of` when you need either.

```javascript run
["a", "b", "c"].forEach((letter, i) => console.log(i, letter));
let total = 0;
[5, 10, 15].forEach((x) => (total += x));
console.log("total", total);
```
```output
0 a
1 b
2 c
total 30
```

<!-- quiz -->
1. Which loop gives the values of an array?
   - [ ] `for…in`
   - [x] `for…of`
   - [ ] Both the same
   > `for…of` gives values; `for…in` gives keys as strings.
2. How many times does `do { } while (false)` run its body?
   - [ ] 0
   - [x] 1
   - [ ] Forever
   > The condition is checked after the first round.
3. How do you leave an outer loop from inside an inner loop?
   - [ ] `break` twice
   - [x] Label the outer loop and use `break label`
   - [ ] It is impossible
   > A labelled `break` exits the named loop. Often a function with `return` reads even better.
4. Why is `for (let i ...)` preferred over `for (var i ...)`?
   - [ ] `let` is faster
   - [x] `let` creates a new binding per round, so closures capture the right value
   - [ ] `var` is not allowed in loops
   > With `var`, callbacks created in the loop all see the final value of `i`.
<!-- /quiz -->
