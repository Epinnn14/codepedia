---
title: Lists, arrays and tuples
level: intermediate
minutes: 30
summary: Arrays that grow and shrink, indexing, slice and splice, sorting correctly, searching, destructuring and spread, and nested arrays.
---

## Arrays

An array holds values in order and can mix types. Reading `scores[i]` is instant whatever the length. `length` is the count; `at(-1)` reads from the end.

<!-- diagram: list-index -->

```javascript run
const scores = [72, 88, 95];
scores.push(64);          // add at the end
console.log(scores, scores.length, scores[0], scores.at(-1));
console.log(scores.slice(1, 3), scores[10]);
scores.unshift(100);      // add at the start
const last = scores.pop();
const first = scores.shift();
console.log(first, last, scores);
```
```output
[ 72, 88, 95, 64 ] 4 72 64
[ 88, 95 ] undefined
100 64 [ 72, 88, 95 ]
```

Reading past the end gives `undefined`, not an error. `push`/`pop` at the end are fast; `unshift`/`shift` at the start must move every item.

## splice: change in the middle

`slice(start, end)` copies a part and leaves the array alone. `splice(start, count, ...items)` **changes** the array: it removes `count` items at `start` and inserts new ones, returning the removed items.

```javascript run
const letters = ["a", "b", "c", "d", "e"];
const removed = letters.splice(1, 2, "X", "Y", "Z");
console.log(removed, letters);
letters.splice(-1, 1);
console.log(letters, letters.toSpliced(0, 1), letters);
```
```output
[ 'b', 'c' ] [ 'a', 'X', 'Y', 'Z', 'd', 'e' ]
[ 'a', 'X', 'Y', 'Z', 'd' ] [ 'X', 'Y', 'Z', 'd' ] [ 'a', 'X', 'Y', 'Z', 'd' ]
```

Newer methods (`toSpliced`, `toSorted`, `toReversed`, `with`) return a changed **copy** instead of mutating, which avoids surprises when an array is shared.

## Sorting correctly

`sort()` without arguments converts items to strings and compares those, so `10` comes before `9`. Always pass a compare function for numbers. `sort` changes the array in place; `toSorted` returns a new one.

```javascript run
const nums = [10, 9, 1, 100, 25];
console.log([...nums].sort());
console.log(nums.toSorted((a, b) => a - b), nums.toSorted((a, b) => b - a));
const people = [{ name: "Rina", age: 30 }, { name: "Andi", age: 25 }, { name: "Budi", age: 30 }];
const byAgeThenName = people.toSorted((p, q) => q.age - p.age || p.name.localeCompare(q.name));
console.log(byAgeThenName.map((p) => `${p.name} ${p.age}`));
```
```output
[ 1, 10, 100, 25, 9 ]
[ 1, 9, 10, 25, 100 ] [ 100, 25, 10, 9, 1 ]
[ 'Budi 30', 'Rina 30', 'Andi 25' ]
```

A compare function returns a negative number when `a` comes first, positive when `b` comes first, and 0 to keep their order. `||` chains a second key for ties. Sorting is stable: equal items keep their original order.

## Searching and transforming

`includes` and `indexOf` look for a value; `find`, `findIndex`, `some` and `every` take a test function. `map` transforms every item and `filter` keeps some of them (lesson 16 goes further).

```javascript run
const prices = [12000, 4500, 30000, 8000];
console.log(prices.includes(4500), prices.indexOf(999));
console.log(prices.find((p) => p > 10000), prices.findIndex((p) => p > 10000));
console.log(prices.some((p) => p > 25000), prices.every((p) => p > 1000));
console.log(prices.map((p) => p * 2), prices.filter((p) => p < 10000));
console.log(Math.max(...prices), prices.reduce((a, b) => a + b, 0));
```
```output
true -1
12000 0
true true
[ 24000, 9000, 60000, 16000 ] [ 4500, 8000 ]
30000 54500
```

## Destructuring, spread and "tuples"

JavaScript has no tuple type; a short fixed-length array plays that role. Destructuring unpacks it into names, and spread (`...`) copies or combines arrays.

```javascript run
const point = [3, 4];
const [x, y] = point;
const [head, ...rest] = [1, 2, 3, 4];
let a = 1, b = 2;
[a, b] = [b, a];
console.log(x, y, head, rest, a, b);
const merged = [...rest, ...point, 99];
const grid = Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => r * 3 + c));
console.log(merged, grid, grid[1][2], grid.flat());
```
```output
3 4 1 [ 2, 3, 4 ] 2 1
[ 2, 3, 4, 3, 4, 99 ] [ [ 0, 1, 2 ], [ 3, 4, 5 ], [ 6, 7, 8 ] ] 5 [
  0, 1, 2, 3, 4,
  5, 6, 7, 8
]
```

Build a nested array with `Array.from` and a function. `Array(3).fill([])` would put the **same** inner array in every slot (lesson 17 explains why).

<!-- quiz -->
1. What does `[10, 9, 1].sort()` return?
   - [ ] `[1, 9, 10]`
   - [x] `[1, 10, 9]`
   - [ ] `[10, 9, 1]`
   > Without a compare function items are compared as strings: "1" < "10" < "9".
2. What is the difference between `slice` and `splice`?
   - [ ] None
   - [x] `slice` copies a part; `splice` changes the array
   - [ ] `splice` only works on strings
   > `splice` removes and inserts in place and returns the removed items.
3. What does `arr[100]` give for a short array?
   - [x] `undefined`
   - [ ] A `RangeError`
   - [ ] `null`
   > Reading past the end is not an error in JavaScript.
4. Which returns a sorted **copy** and leaves the original alone?
   - [ ] `arr.sort()`
   - [x] `arr.toSorted()`
   - [ ] `arr.reverse()`
   > `sort` and `reverse` mutate; the `to…` versions copy.
<!-- /quiz -->
