---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. How does JavaScript decide whether an object can be used as a "shape"?
   - [ ] It checks an `implements` clause
   - [x] It does not check: calling `area()` works if the method exists
   - [ ] By the class name
   > That is duck typing; TypeScript adds compile-time checks.
2. What makes an object iterable?
   - [x] A method under `Symbol.iterator`
   - [ ] A `forEach` method
   - [ ] Extending `Array`
   > Then `for…of`, spread and destructuring work with it.
3. How do you safely check that `x` has an `area` method?
   - [ ] `x instanceof Shape`
   - [x] `typeof x?.area === "function"`
   - [ ] `"area" == x`
   > Check the capability, not the ancestry; `?.` also handles `null`.
4. What do JSDoc type comments change at run time?
   - [ ] They add checks
   - [x] Nothing; editors and tools read them
   - [ ] They make code faster
   > They are comments to the engine.
<!-- /quiz -->

<!-- task -->
## Shapes by area

Each line describes a shape: `circle r`, `square s` or `rect w h`. Complete the three classes so each has `area()` and `name()`, then print `name: area` with two decimals, from the largest area to the smallest. Use `Math.PI`.

```javascript starter
class Circle {
  constructor(r) { this.r = r; }
  // your code here
}
class Square {
  constructor(s) { this.s = s; }
}
class Rect {
  constructor(w, h) { this.w = w; this.h = h; }
}

const kinds = { circle: Circle, square: Square, rect: Rect };
const shapes = [];
let line;
while ((line = prompt()) !== null) {
  const [kind, ...nums] = line.split(" ");
  shapes.push(new kinds[kind](...nums.map(Number)));
}
for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
```

```javascript solution
class Circle {
  constructor(r) { this.r = r; }
  area() { return Math.PI * this.r ** 2; }
  name() { return "circle"; }
}
class Square {
  constructor(s) { this.s = s; }
  area() { return this.s ** 2; }
  name() { return "square"; }
}
class Rect {
  constructor(w, h) { this.w = w; this.h = h; }
  area() { return this.w * this.h; }
  name() { return "rect"; }
}

const kinds = { circle: Circle, square: Square, rect: Rect };
const shapes = [];
let line;
while ((line = prompt()) !== null) {
  const [kind, ...nums] = line.split(" ");
  shapes.push(new kinds[kind](...nums.map(Number)));
}
for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
```

```tests
in:
circle 1
square 2
rect 2 3
out:
rect: 6.00
square: 4.00
circle: 3.14
---
in:
square 1.5
out:
square: 2.25
---
in:
rect 10 0.5
circle 2
out:
circle: 12.57
rect: 5.00
```

<!-- explain -->
**Theory.** The three classes share no parent, yet the sorting loop treats them alike because each has `area()` and `name()`: duck typing. A lookup object maps a word to a class, and `new kinds[kind](...)` creates the right one.

**Practice.** Keep each class small and give every class both methods; a missing `name()` would only fail when that shape is printed. TypeScript or JSDoc can enforce the shared contract.
<!-- /task -->

<!-- task -->
## A generic largest

Write `largest(items, key)` returning the item with the largest `key(item)`, keeping the **first** on ties, without `Math.max` or sorting. Read words on one line and print the longest; then numbers on the next line and print the one with the largest absolute value.

```javascript starter
function largest(items, key) {
  // your code here
  return items[0];
}

const words = prompt().split(" ");
const numbers = prompt().split(" ").map(Number);
console.log(largest(words, (w) => w.length));
console.log(largest(numbers, Math.abs));
```

```javascript solution
function largest(items, key) {
  let best = items[0];
  for (const item of items.slice(1)) {
    if (key(item) > key(best)) best = item;
  }
  return best;
}

const words = prompt().split(" ");
const numbers = prompt().split(" ").map(Number);
console.log(largest(words, (w) => w.length));
console.log(largest(numbers, Math.abs));
```

```tests
in:
kiwi banana fig cherry
3 -7 5
out:
banana
-7
---
in:
a bb cc
-4 4
out:
bb
-4
---
in:
solo
0
out:
solo
0
```

<!-- explain -->
**Theory.** Passing a function as `key` makes one algorithm work for any type: words by length, numbers by absolute value, objects by a field. `Math.abs` can be passed directly because functions are values.

**Practice.** Use a strict `>` so later ties do not replace the first item. In TypeScript the same function would be `largest<T>(items: T[], key: (t: T) => number): T`.
<!-- /task -->
