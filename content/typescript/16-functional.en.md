---
title: Functional style and iterators
level: advanced
minutes: 25
summary: map, filter and reduce with inferred types, higher-order and generic helpers, composing functions, generators, and iterator helpers.
---

## map, filter, reduce

Array methods take functions and return new values, so data flows through a pipeline without loops or temporary variables. Every step's type is inferred: after `map((p) => p.price)` the checker knows you have a `number[]`.

<!-- diagram: pipeline -->

```typescript run
type Order = { customer: string; total: number; paid: boolean };
const orders: Order[] = [
  { customer: "Ana", total: 120_000, paid: true },
  { customer: "Budi", total: 45_000, paid: false },
  { customer: "Ana", total: 80_000, paid: true },
  { customer: "Cici", total: 200_000, paid: true },
];

const paidTotals = orders.filter((o) => o.paid).map((o) => o.total);
const revenue = paidTotals.reduce((sum, t) => sum + t, 0);
const perCustomer = orders.reduce<Record<string, number>>((acc, o) => {
  acc[o.customer] = (acc[o.customer] ?? 0) + o.total;
  return acc;
}, {});
console.log(paidTotals, revenue);
console.log(perCustomer);
console.log(orders.some((o) => !o.paid), orders.every((o) => o.total > 0));
```
```output
[ 120000, 80000, 200000 ] 400000
{ Ana: 200000, Budi: 45000, Cici: 200000 }
true true
```

`reduce<Record<string, number>>` tells `reduce` the type of the accumulator, because an empty `{}` gives the checker nothing to infer from. `flatMap` maps and flattens one level in a single step.

## Narrowing filters

`filter` with an ordinary condition keeps the element type as it was. Since TypeScript 5.5 a simple check such as `(x) => x !== null` is understood as a type guard, so `filter` removes `null` from the type as well.

```typescript run
const raw: (string | null)[] = ["12", null, "7", "x", null];
const present = raw.filter((s) => s !== null);         // string[]
const numbers = present.map(Number).filter((n) => !Number.isNaN(n));
console.log(present.map((s) => s.padStart(3, "0")), numbers);

const sentences = ["the cat sat", "on the mat"];
console.log(sentences.flatMap((s) => s.split(" ")));
```
```output
[ '012', '007', '00x' ] [ 12, 7 ]
[ 'the', 'cat', 'sat', 'on', 'the', 'mat' ]
```

## Higher-order and generic helpers

Functions that take or return functions are **higher-order**. With generics they stay fully typed: `memoize` below works for any function of one string argument and returns a function of the same type.

```typescript run
function memoize<R>(fn: (key: string) => R): (key: string) => R {
  const cache = new Map<string, R>();
  return (key) => {
    if (!cache.has(key)) cache.set(key, fn(key));
    return cache.get(key)!;
  };
}

let calls = 0;
const slowLength = (s: string): number => { calls++; return s.length; };
const fastLength = memoize(slowLength);
console.log(fastLength("hello"), fastLength("hello"), fastLength("hi"), "calls:", calls);

const compose = <A, B, C>(f: (a: A) => B, g: (b: B) => C) => (a: A): C => g(f(a));
const shout = compose((s: string) => s.trim(), (s) => s.toUpperCase() + "!");
console.log(shout("  hai  "));
```
```output
5 5 2 calls: 2
HAI!
```

`cache.get(key)!` uses the **non-null assertion** `!`: "I know this is not undefined". Here it is safe because the line above guarantees the key exists; use `!` sparingly, because a wrong assertion is a bug the checker can no longer catch.

## Generators

A generator function (`function*`) produces values one at a time with `yield`, only when asked. Its type is `Generator<T>`. Generators can describe endless sequences, because nothing is computed until it is consumed.

```typescript run
function* fibonacci(): Generator<number> {
  let [a, b] = [0, 1];
  while (true) {
    yield a;
    [a, b] = [b, a + b];
  }
}

function* take<T>(items: Iterable<T>, n: number): Generator<T> {
  if (n <= 0) return;
  for (const item of items) {
    yield item;
    if (--n === 0) return;
  }
}

console.log([...take(fibonacci(), 10)]);
```
```output
[
  0, 1,  1,  2,  3,
  5, 8, 13, 21, 34
]
```

## Iterator helpers

Iterators now have their own `map`, `filter`, `take`, `drop`, `flatMap`, `reduce` and `toArray`, so lazy pipelines no longer need hand-written generators. They process one item at a time and stop as soon as enough results exist.

```typescript run
function* naturals(): Generator<number> {
  for (let n = 1; ; n++) yield n;
}
const firstSquaresOver50 = naturals()
  .map((n) => n * n)
  .filter((sq) => sq > 50)
  .take(4)
  .toArray();
console.log(firstSquaresOver50);
```
```output
[ 64, 81, 100, 121 ]
```

<!-- quiz -->
1. Why write `reduce<Record<string, number>>(…, {})`?
   - [x] To give the accumulator a type the empty `{}` cannot provide
   - [ ] It is faster
   - [ ] `reduce` needs two type arguments
   > Otherwise the accumulator would be typed `{}`.
2. What does `x!` mean?
   - [ ] Negate x
   - [x] Assert that x is not null or undefined
   - [ ] Convert x to boolean
   > It removes null and undefined from the type without any check at run time.
3. When does a generator compute its next value?
   - [ ] All values are computed at the start
   - [x] Only when the next value is requested
   - [ ] In a background thread
   > That makes endless sequences possible.
4. What is the type of `[1, null, 2].filter((x) => x !== null)` in TypeScript 5.5+?
   - [ ] `(number | null)[]`
   - [x] `number[]`
   - [ ] `null[]`
   > Simple checks are inferred as type guards.
<!-- /quiz -->
