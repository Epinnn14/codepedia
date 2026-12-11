---
title: Functional tools
level: advanced
minutes: 35
summary: Functions as values, closures, map, filter and reduce, chaining, generators and lazy iteration, and composing small functions.
---

## Functions are values

A function can be stored, passed and returned like any value. Functions that take or return functions are **higher-order**; `sort`, `map` and `setTimeout` are examples you already used.

```javascript run
const shout = (s) => s.toUpperCase() + "!";
const whisper = (s) => s.toLowerCase() + "...";
const styles = { loud: shout, quiet: whisper };
for (const [name, style] of Object.entries(styles)) console.log(name, style("Hello"));
const twice = (f) => (x) => f(f(x));
const addThree = (x) => x + 3;
console.log(twice(addThree)(10), twice(shout)("hi"));
```
```output
loud HELLO!
quiet hello...
16 HI!!
```

## Closures

An inner function remembers the variables of the call that created it, even after that call returned. Each call creates a separate set of variables.

```javascript run
function makeCounter(step = 1) {
  let count = 0;
  return () => (count += step);
}
const byOne = makeCounter();
const byTen = makeCounter(10);
console.log(byOne(), byOne(), byOne(), byTen(), byTen(), byOne());
const callbacks = [];
for (var i = 0; i < 3; i++) callbacks.push(() => i);
const fixed = [];
for (let j = 0; j < 3; j++) fixed.push(() => j);
console.log(callbacks.map((f) => f()), fixed.map((f) => f()));
```
```output
1 2 3 10 20 4
[ 3, 3, 3 ] [ 0, 1, 2 ]
```

The `var` loop has one shared `i`, so every callback sees its final value 3; `let` gives each round its own binding.

## map, filter, reduce

`map` transforms every item, `filter` keeps the items that pass a test, and `reduce` folds the array into one value. They return new arrays and chain naturally.

```javascript run
const orders = [
  { item: "tea", price: 4500, qty: 3 },
  { item: "rice", price: 72000, qty: 1 },
  { item: "eggs", price: 2500, qty: 12 },
  { item: "salt", price: 3000, qty: 0 },
];
const lines = orders
  .filter((o) => o.qty > 0)
  .map((o) => ({ ...o, total: o.price * o.qty }))
  .toSorted((a, b) => b.total - a.total);
console.log(lines.map((o) => `${o.item}: ${o.total}`));
const grand = lines.reduce((sum, o) => sum + o.total, 0);
const byFirstLetter = orders.reduce((acc, o) => ({ ...acc, [o.item[0]]: (acc[o.item[0]] ?? 0) + 1 }), {});
console.log(grand, byFirstLetter);
```
```output
[ 'rice: 72000', 'eggs: 30000', 'tea: 13500' ]
115500 { t: 1, r: 1, e: 1, s: 1 }
```

Each step creates a whole new array. That is fine for most data; for huge or endless sequences, generators process one item at a time.

## Generators and lazy pipelines

A function declared with `function*` is a **generator**: calling it returns an iterator, and the body runs only as far as the next `yield` each time a value is requested. Chained generators form a lazy pipeline.

<!-- diagram: pipeline -->

```javascript run
function* naturals() {
  let n = 1;
  while (true) yield n++;
}
function* filter(it, test) {
  for (const x of it) if (test(x)) yield x;
}
function* map(it, f) {
  for (const x of it) yield f(x);
}
function* take(it, count) {
  if (count <= 0) return;
  for (const x of it) {
    yield x;
    if (--count === 0) return;
  }
}
const evenSquares = take(map(filter(naturals(), (n) => n % 2 === 0), (n) => n * n), 5);
console.log([...evenSquares]);
console.log([...evenSquares]);
const gen = naturals();
console.log(gen.next(), gen.next().value);
```
```output
[ 4, 16, 36, 64, 100 ]
[]
{ value: 1, done: false } 2
```

`naturals()` is infinite, yet the pipeline computes only five values. A generator is used up after one pass: the second spread gives an empty array. (Recent engines also have iterator helpers: `naturals().filter(...).map(...).take(5)`.)

## Composing small functions

Small pure functions (same input, same output, no side effects) can be combined into bigger ones. A `pipe` helper applies functions from left to right.

```javascript run
const pipe = (...fns) => (x) => fns.reduce((acc, f) => f(acc), x);
const trim = (s) => s.trim();
const lower = (s) => s.toLowerCase();
const dashes = (s) => s.replace(/[^a-z0-9]+/g, "-");
const tidyEnds = (s) => s.replace(/^-+|-+$/g, "");
const slugify = pipe(trim, lower, dashes, tidyEnds);
console.log(slugify("  Learn JavaScript in 2026!  "));
function memoize(f) {
  const cache = new Map();
  return (n) => {
    if (!cache.has(n)) cache.set(n, f(n));
    return cache.get(n);
  };
}
let calls = 0;
const fib = memoize((n) => (calls++, n < 2 ? n : fib(n - 1) + fib(n - 2)));
console.log(fib(70), "with", calls, "calls");
```
```output
learn-javascript-in-2026
190392490709135 with 71 calls
```

<!-- quiz -->
1. What does `[1, 2, 3].map((x) => x * 2)` return?
   - [ ] `12`
   - [x] `[2, 4, 6]`
   - [ ] `undefined`
   > `map` returns a new array with each item transformed.
2. Why do callbacks created in `for (var i …)` all see 3?
   - [x] `var` has one binding for the whole loop
   - [ ] Callbacks copy the value
   - [ ] It is random
   > Closures capture variables, not values; `let` creates a fresh binding per round.
3. What does `reduce((a, b) => a + b, 0)` do on an empty array?
   - [x] Returns 0, the initial value
   - [ ] Throws a `TypeError`
   - [ ] Returns `undefined`
   > Without the initial value, `reduce` on an empty array throws.
4. When does the body of a generator run?
   - [ ] Immediately when called
   - [x] Step by step, as values are requested
   - [ ] Only once at load time
   > Each `next()` resumes it until the following `yield`.
<!-- /quiz -->
