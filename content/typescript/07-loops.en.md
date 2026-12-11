---
title: Loops
level: beginner
minutes: 20
summary: for, for…of, while and do…while, break and continue, labels, and iterating arrays, strings, maps and object entries with types intact.
---

## Counting loops

The classic `for (init; condition; step)` loop counts. `let i` is a `number`, scoped to the loop.

```typescript run
for (let i = 1; i <= 5; i++) {
  console.log(`${i} x 7 = ${i * 7}`);
}
const evens: number[] = [];
for (let i = 10; i > 0; i -= 2) evens.push(i);
console.log(evens);
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
4 x 7 = 28
5 x 7 = 35
[ 10, 8, 6, 4, 2 ]
```

## for…of

`for (const x of items)` visits every element; the element type comes from the array, so `x` here is a `string` without any annotation. Use `entries()` when you also need the index.

```typescript run
const fruits = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit.toUpperCase());
for (const [i, fruit] of fruits.entries()) console.log(i + 1, fruit);
for (const ch of "Hai!") console.log(ch);
```
```output
MANGO
SALAK
DURIAN
1 mango
2 salak
3 durian
H
a
i
!
```

## Objects and maps

`Object.entries(obj)` gives `[key, value]` pairs. With a `Map`, iterate it directly. Note that `for…in` loops over keys as strings and also visits inherited keys; prefer `Object.entries` or `Object.keys`.

```typescript run
const stock: Record<string, number> = { rice: 25, salt: 4, coffee: 7 };
for (const [item, qty] of Object.entries(stock)) {
  console.log(item.padEnd(8), qty);
}
const prices = new Map<string, number>([["tea", 5000], ["milk", 8000]]);
for (const [item, price] of prices) console.log(`${item}: ${price}`);
```
```output
rice     25
salt     4
coffee   7
tea: 5000
milk: 8000
```

`Record<string, number>` is "an object whose keys are strings and values are numbers" (lesson 10 covers it).

## while and do…while

`while` repeats while its condition holds and may run zero times. `do…while` runs the body first, so it runs at least once.

```typescript run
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

`break` leaves the loop, `continue` skips to the next round. A **label** (`outer:`) lets `break` or `continue` act on an outer loop from inside an inner one.

```typescript run
const grid = [
  [3, 8, 1],
  [9, -2, 7],
  [4, 6, 5],
];
let found: [number, number] | null = null;
outer: for (const [r, row] of grid.entries()) {
  for (const [c, value] of row.entries()) {
    if (value < 0) {
      found = [r, c];
      break outer;
    }
  }
}
console.log("first negative at", found);

for (let i = 1; i <= 10; i++) {
  if (i % 3 !== 0) continue;
  console.log(i);
}
```
```output
first negative at [ 1, 1 ]
3
6
9
```

## Loops or array methods?

For transforming or filtering arrays, `map`, `filter` and `reduce` (lesson 16) are usually clearer than a loop, and the checker infers their result types. Use loops when you need `break`, several results at once, or step-by-step state.

<!-- quiz -->
1. In `for (const fruit of ["mango", "salak"])`, what type is `fruit`?
   - [ ] `any`
   - [x] `string`
   - [ ] `string[]`
   > The element type comes from the array.
2. Which loop always runs its body at least once?
   - [ ] `while`
   - [x] `do…while`
   - [ ] `for…of`
   > The condition is checked after the body.
3. How do you leave two nested loops at once?
   - [ ] `break break`
   - [x] A label on the outer loop and `break label`
   - [ ] `return` is the only way
   > Labels name a loop for `break` and `continue`.
4. Why prefer `Object.entries` over `for…in`?
   - [x] It gives typed `[key, value]` pairs and skips inherited keys
   - [ ] `for…in` does not exist in TypeScript
   - [ ] It is the only way to get keys
   > `for…in` also walks the prototype chain.
<!-- /quiz -->
