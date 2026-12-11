---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Duck typing, describing contracts in comments and JSDoc, the iterable protocol, polymorphism without inheritance, and where TypeScript adds real interfaces and generics.
---

## Duck typing

JavaScript has no `interface` keyword. Code relies on **what an object can do**: if it has an `area()` method, you can treat it as a shape, whatever its class. This is called duck typing ("if it walks like a duck…").

```javascript run
class Circle {
  constructor(r) { this.r = r; }
  area() { return Math.PI * this.r ** 2; }
}
class Square {
  constructor(s) { this.s = s; }
  area() { return this.s ** 2; }
}
const triangle = { base: 4, height: 3, area() { return (this.base * this.height) / 2; } };
const shapes = [new Circle(1), new Square(2), triangle];
for (const s of shapes) console.log(s.constructor.name, s.area().toFixed(2));
const total = shapes.reduce((sum, s) => sum + s.area(), 0);
console.log("total", total.toFixed(2));
```
```output
Circle 3.14
Square 4.00
Object 6.00
total 13.14
```

The plain object `triangle` works too: nothing requires a common parent class. The price is that a missing method is only discovered when it is called.

## Checking a capability

When an argument may or may not support something, test for the method (`typeof x.area === "function"`) rather than its class. Describe the expected shape with **JSDoc** comments; editors such as VS Code read them and warn about mistakes even in plain JavaScript.

```javascript run
/**
 * @typedef {{ area(): number, name?: string }} Shape
 * @param {Shape[]} shapes
 * @returns {number}
 */
function totalArea(shapes) {
  let total = 0;
  for (const s of shapes) {
    if (typeof s?.area !== "function") {
      throw new TypeError(`not a shape: ${JSON.stringify(s)}`);
    }
    total += s.area();
  }
  return total;
}
console.log(totalArea([{ area: () => 2 }, { area: () => 3 }]));
console.log(totalArea([{ area: () => 1 }, { size: 4 }]));
```
```output
5
TypeError: not a shape: {"size":4}
    at main.js:10:13
```

## Protocols: the iterable

JavaScript does have built-in contracts, called **protocols**. An object is **iterable** if it has a method under the key `Symbol.iterator`; then `for…of`, spread and destructuring all work with it.

```javascript run
class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }
  *[Symbol.iterator]() {
    for (let i = this.from; i <= this.to; i++) yield i;
  }
}
const r = new Range(1, 5);
console.log([...r], Math.max(...r));
for (const n of new Range(3, 4)) console.log(n);
const [first, second] = r;
console.log(first, second);
```
```output
[ 1, 2, 3, 4, 5 ] 5
3
4
1 2
```

Other protocols work the same way: an object with a `then` method is treated like a promise ("thenable"), and `toString` or `Symbol.toPrimitive` decide how an object turns into text or a number.

## Generic code

Functions that work for any type are natural in JavaScript, because nothing is typed. A function that takes a `key` function, like `largest(items, key)`, works for words, numbers and objects alike.

```javascript run
function largest(items, key = (x) => x) {
  let best = items[0];
  for (const item of items.slice(1)) {
    if (key(item) > key(best)) best = item;
  }
  return best;
}
console.log(largest([3, 9, 4]));
console.log(largest(["kiwi", "banana", "fig"], (w) => w.length));
console.log(largest([{ name: "Ana", score: 80 }, { name: "Budi", score: 92 }], (p) => p.score));
```
```output
9
banana
{ name: 'Budi', score: 92 }
```

What JavaScript cannot do is **check** these contracts before running. TypeScript adds `interface`, `type` and generics (`function largest<T>(items: T[], key: (t: T) => number): T`) that are verified by the compiler and then erased; the TypeScript volume of codepedia covers them.

<!-- quiz -->
1. What is duck typing?
   - [ ] Checking an object’s class before every call
   - [x] Using any object that has the needed methods
   - [ ] Copying methods between classes
   > Behaviour matters, not ancestry.
2. What makes an object usable in `for…of`?
   - [ ] Extending `Array`
   - [x] A method under the key `Symbol.iterator`
   - [ ] A `length` property
   > That method returns an iterator; a generator method (`*[Symbol.iterator]`) is the easiest way to write one.
3. When is a missing method discovered in plain JavaScript?
   - [ ] When the file loads
   - [x] When the code tries to call it
   - [ ] Never
   > There is no compile-time check; TypeScript or JSDoc-aware editors catch it earlier.
4. What do JSDoc comments such as `@param {Shape[]} shapes` do?
   - [ ] Change how the code runs
   - [x] Document types so editors can check calls
   - [ ] Nothing at all
   > They are comments to the engine, but tools read them for checking and autocompletion.
<!-- /quiz -->
