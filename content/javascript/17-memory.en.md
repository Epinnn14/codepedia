---
title: Memory, references and mutability
level: advanced
minutes: 30
summary: Primitives versus objects, references and aliasing, const is not frozen, shallow and deep copies, equality of objects, and garbage collection.
---

## Primitives are copied, objects are shared

Primitive values (numbers, strings, booleans, `null`, `undefined`, bigints, symbols) are immutable, so assigning one to another variable behaves like a copy. Objects, arrays and functions are reached through a **reference**: assignment copies the reference, and both names point at one object.

<!-- diagram: names-objects -->

```javascript run
let a = 5;
let b = a;
b += 1;
console.log(a, b);
const list = [1, 2, 3];
const alias = list;
alias.push(4);
console.log(list, list === alias);
function addItem(cart, item) {
  cart.push(item);
}
function replaceCart(cart) {
  cart = ["new"];
}
const shopping = ["milk"];
addItem(shopping, "bread");
replaceCart(shopping);
console.log(shopping);
```
```output
5 6
[ 1, 2, 3, 4 ] true
[ 'milk', 'bread' ]
```

A function receives a copy of the reference: changing the object inside is visible outside, reassigning the parameter is not.

## const does not freeze

`const` stops the **name** from being rebound; the object itself can still change. `Object.freeze` makes an object's own properties read-only, but only one level deep.

```javascript run
const config = { theme: "dark", sizes: [12, 14] };
config.theme = "light";
config.sizes.push(16);
console.log(config);
const frozen = Object.freeze({ theme: "dark", sizes: [12] });
try {
  frozen.theme = "light";
} catch (err) {
  console.log(err.name);
}
frozen.sizes.push(99);
console.log(frozen, Object.isFrozen(frozen), Object.isFrozen(frozen.sizes));
```
```output
{ theme: 'light', sizes: [ 12, 14, 16 ] }
TypeError
{ theme: 'dark', sizes: [ 12, 99 ] } true false
```

In strict mode (every module, and this page) writing to a frozen property throws a `TypeError`; nested objects stay changeable.

## Shallow and deep copies

Spread (`[...arr]`, `{...obj}`), `Array.from`, `slice` and `Object.assign` make **shallow** copies: a new outer container that still shares the inner objects. `structuredClone` makes a **deep** copy, including dates, maps and sets (but not functions).

<!-- diagram: shallow-copy -->

```javascript run
const grid = [[0, 0], [0, 0]];
const shallow = [...grid];
const deep = structuredClone(grid);
shallow[0][0] = 1;
shallow.push([7, 7]);
deep[1][1] = 9;
console.log("grid   ", grid);
console.log("shallow", shallow);
console.log("deep   ", deep);
const bad = Array(2).fill([0, 0, 0]);
const good = Array.from({ length: 2 }, () => [0, 0, 0]);
bad[0][0] = 5;
good[0][0] = 5;
console.log(bad, good);
```
```output
grid    [ [ 1, 0 ], [ 0, 0 ] ]
shallow [ [ 1, 0 ], [ 0, 0 ], [ 7, 7 ] ]
deep    [ [ 0, 0 ], [ 0, 9 ] ]
[ [ 5, 0, 0 ], [ 5, 0, 0 ] ] [ [ 5, 0, 0 ], [ 0, 0, 0 ] ]
```

`Array(2).fill([0, 0, 0])` evaluates the inner array once and puts that one object in every slot.

## Equality of objects

`===` on objects asks "same object?", never "same content?". Compare content yourself: field by field, or with `JSON.stringify` for simple data (key order must match).

```javascript run
const p = { x: 1, y: 2 };
const q = { x: 1, y: 2 };
const r = p;
console.log(p === q, p === r);
const sameShape = (a, b) => Object.keys(a).length === Object.keys(b).length && Object.keys(a).every((k) => a[k] === b[k]);
console.log(sameShape(p, q), JSON.stringify(p) === JSON.stringify(q));
console.log(new Set([p, q, r]).size, [p, q].includes({ x: 1, y: 2 }));
```
```output
false true
true true
2 false
```

## Garbage collection

You never free memory yourself. The engine's garbage collector finds objects that can no longer be reached from your code and reclaims them, including groups that refer to each other. Memory "leaks" in JavaScript are objects you still reach by accident: a growing cache, a forgotten timer, an event listener that is never removed.

`WeakMap` and `WeakSet` hold their keys weakly: an entry does not keep its key object alive, which makes them right for attaching data to objects you do not own.

```javascript run
const visits = new WeakMap();
function track(user) {
  visits.set(user, (visits.get(user) ?? 0) + 1);
  return visits.get(user);
}
let ana = { name: "Ana" };
track(ana);
console.log(track(ana), visits.has(ana));
ana = null;
console.log("the entry can now be collected; a WeakMap has no size to check:", "size" in visits);
```
```output
2 true
the entry can now be collected; a WeakMap has no size to check: false
```

<!-- quiz -->
1. After `const b = a` where `a` is an array, what does `b.push(1)` change?
   - [ ] Only `b`
   - [x] The one array both names refer to
   - [ ] Nothing, `const` prevents it
   > Assignment copies the reference; `const` only stops rebinding the name.
2. What does `[...grid]` copy for an array of arrays?
   - [x] Only the outer array
   - [ ] Every level
   - [ ] Nothing
   > Spread is shallow; use `structuredClone` for a deep copy.
3. What is `{ a: 1 } === { a: 1 }`?
   - [ ] `true`
   - [x] `false`
   - [ ] An error
   > Two separate objects are never `===`, whatever their content.
4. When is an object freed?
   - [ ] When you call `delete` on it
   - [x] When nothing reachable refers to it any more
   - [ ] When the function that made it returns
   > The garbage collector reclaims unreachable objects; `delete` only removes a property.
<!-- /quiz -->
