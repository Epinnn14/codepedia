---
title: Maps, dictionaries and sets
level: intermediate
minutes: 30
summary: Plain objects as dictionaries, Map for any keys, Set for unique values, counting and grouping, and when to choose which.
---

## Objects as dictionaries

A plain object maps string keys to values. Read with `obj.key` or `obj["key"]` (needed when the key is in a variable), test with `in` or `Object.hasOwn`, and remove with `delete`.

```javascript run
const stock = { rice: 25, sugar: 10, salt: 4 };
stock.coffee = 7;
stock["salt"] -= 1;
delete stock.sugar;
const item = "rice";
console.log(stock, stock[item], stock.tea);
console.log("salt" in stock, Object.hasOwn(stock, "tea"));
console.log(Object.keys(stock), Object.values(stock).reduce((a, b) => a + b));
```
```output
{ rice: 25, salt: 3, coffee: 7 } 25 undefined
true false
[ 'rice', 'salt', 'coffee' ] 35
```

## How lookups stay fast

Objects, `Map` and `Set` are hash tables: the engine turns each key into a number (a hash) and jumps almost directly to its slot. Lookups take about the same time with ten keys or ten million.

<!-- diagram: hash-buckets -->

## Map

`Map` is built for dictionaries: keys can be **any** value (numbers, objects), insertion order is kept, `size` is a property, and there are no inherited keys like `toString` to trip over.

```javascript run
const visits = new Map();
visits.set("home", 3).set("cart", 1);
visits.set("home", visits.get("home") + 1);
console.log(visits, visits.size, visits.get("missing"), visits.has("cart"));
for (const [page, n] of visits) console.log(page, n);
const byId = new Map([[101, "Ana"], [102, "Budi"]]);
console.log(byId.get(101), typeof [...byId.keys()][0]);
const plain = {};
plain[101] = "Ana";
console.log(typeof Object.keys(plain)[0], "toString" in plain);
```
```output
Map(2) { 'home' => 4, 'cart' => 1 } 2 undefined true
home 4
cart 1
Ana number
string true
```

Object keys are always converted to strings (`101` becomes `"101"`), and objects inherit names such as `toString`. Use `Map` for data whose keys come from users or files.

## Counting and grouping

Counting is the classic dictionary job. `Object.groupBy` and `Map.groupBy` group items by a key function.

```javascript run
const text = "the cat and the hat and the bat";
const counts = new Map();
for (const word of text.split(" ")) {
  counts.set(word, (counts.get(word) ?? 0) + 1);
}
const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
console.log(top);
const words = ["apple", "avocado", "banana", "cherry", "blueberry"];
console.log(Object.groupBy(words, (w) => w[0]));
```
```output
[ [ 'the', 3 ], [ 'and', 2 ], [ 'bat', 1 ] ]
[Object: null prototype] {
  a: [ 'apple', 'avocado' ],
  b: [ 'banana', 'blueberry' ],
  c: [ 'cherry' ]
}
```

## Set

A `Set` stores each value once. It removes duplicates and answers "is this in it?" quickly. Recent engines add `union`, `intersection` and `difference`.

```javascript run
const tags = new Set(["js", "web", "js", "css"]);
tags.add("web");
console.log(tags, tags.size, tags.has("css"));
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);
const a = new Set(["tea", "coffee", "milk"]);
const b = new Set(["milk", "juice", "tea"]);
console.log(a.intersection(b), a.difference(b), a.union(b));
```
```output
Set(3) { 'js', 'web', 'css' } 3 true
[ 3, 1, 2 ]
Set(2) { 'tea', 'milk' } Set(1) { 'coffee' } Set(4) { 'tea', 'coffee', 'milk', 'juice' }
```

| Need | Use |
| --- | --- |
| a fixed record with known field names | object |
| a dictionary with keys from data | `Map` |
| unique values, fast membership | `Set` |
| extra data attached to objects without keeping them alive | `WeakMap` |

<!-- quiz -->
1. What type are the keys of a plain object after `obj[1] = "a"`?
   - [ ] number
   - [x] string
   - [ ] bigint
   > Object keys are strings (or symbols). `Map` keeps the original key type.
2. What does `new Map().get("x")` return?
   - [ ] `null`
   - [x] `undefined`
   - [ ] It throws
   > Missing keys give `undefined`; combine with `??` for a default.
3. How do you remove duplicates from an array?
   - [ ] `arr.unique()`
   - [x] `[...new Set(arr)]`
   - [ ] `arr.sort()`
   > A `Set` keeps one copy of each value and keeps their first-seen order.
4. Why are `Map` and object lookups fast?
   - [ ] They are sorted
   - [x] They use hashing to jump to a key’s slot
   - [ ] They scan from the end
   > Hash tables make lookups about constant time.
<!-- /quiz -->
