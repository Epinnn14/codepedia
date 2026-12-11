---
title: Lists, arrays and tuples
level: intermediate
minutes: 25
summary: Typed arrays (T[]), readonly arrays, tuples with labels, adding, removing, searching and sorting, and the non-copying versions of sort and reverse.
---

## Array types

`number[]` (or `Array<number>`) is an array of numbers. An empty array needs a type, otherwise the checker cannot know what goes in it. Arrays grow and shrink; indexing past the end gives `undefined` at run time.

<!-- diagram: list-index -->

```typescript run
const scores: number[] = [78, 92, 85];
const names: string[] = [];
names.push("Ana", "Budi");
scores.push(66);
console.log(scores, scores.length, scores[0], scores.at(-1));
console.log(names, names.includes("Ana"), names.indexOf("Cici"));
```
```output
[ 78, 92, 85, 66 ] 4 78 66
[ 'Ana', 'Budi' ] true -1
```

The element type is enforced on every change:

```typescript run
const scores: number[] = [78, 92];
scores.push("90");
```
```output
main.ts:2:13 - error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
```

## Adding and removing

| Method | Effect |
| --- | --- |
| `push(x)`, `pop()` | add or remove at the end |
| `unshift(x)`, `shift()` | add or remove at the start |
| `splice(i, n, ...items)` | remove `n` items at `i`, optionally inserting others |
| `slice(a, b)` | copy a part, leaving the array unchanged |
| `concat(...)`, `[...a, ...b]` | join arrays into a new one |

`pop()` and `shift()` return `T | undefined`, because the array may be empty.

```typescript run
const queue: string[] = ["Ana", "Budi", "Cici", "Dedi"];
const first = queue.shift();          // string | undefined
queue.splice(1, 1, "Eka", "Fajar");   // remove "Cici", insert two
console.log(first ?? "nobody", queue);
console.log(queue.slice(0, 2), [...queue, "Gita"].length, queue.length);
```
```output
Ana [ 'Budi', 'Eka', 'Fajar', 'Dedi' ]
[ 'Budi', 'Eka' ] 5 4
```

## Searching and sorting

`find` returns the first match or `undefined`; `findIndex` its position or `-1`; `some` and `every` answer yes or no. `sort` changes the array in place and, without a compare function, sorts as text, so `[10, 9, 1]` becomes `[1, 10, 9]`. Always pass `(a, b) => a - b` for numbers. `toSorted` and `toReversed` return a new array and leave the original alone.

```typescript run
const nums = [10, 9, 1, 25];
console.log(nums.toSorted(), nums.toSorted((a, b) => a - b), nums);
type Product = { name: string; price: number };
const products: Product[] = [{ name: "tea", price: 5000 }, { name: "cake", price: 18000 }, { name: "rice", price: 12000 }];
const cheapFirst = products.toSorted((a, b) => a.price - b.price).map((p) => p.name);
const pricey = products.find((p) => p.price > 15000);
console.log(cheapFirst, pricey?.name, products.some((p) => p.price < 1000), products.every((p) => p.price > 0));
```
```output
[ 1, 10, 25, 9 ] [ 1, 9, 10, 25 ] [ 10, 9, 1, 25 ]
[ 'tea', 'rice', 'cake' ] cake false true
```

## readonly arrays

`readonly string[]` (or `ReadonlyArray<string>`) has no `push`, `sort` or index assignment. Use it for parameters a function only reads: callers then know their array will not be changed.

```typescript run
function longest(words: readonly string[]): string {
  return words.toSorted((a, b) => b.length - a.length)[0] ?? "";
}
function sortInPlace(words: readonly string[]): void {
  words.sort();
}
console.log(longest(["fig", "banana", "kiwi"]));
```
```output
main.ts:5:9 - error TS2339: Property 'sort' does not exist on type 'readonly string[]'.
```

## Tuples

A **tuple** is an array with a fixed length and a type per position: `[string, number]`. Labels such as `[name: string, age: number]` document each position. Tuples are handy for returning a few values at once; for more than three, an object with named properties is clearer.

```typescript run
type Range = [min: number, max: number];

function minMax(values: number[]): Range {
  return [Math.min(...values), Math.max(...values)];
}
const [lo, hi] = minMax([7, 3, 9, 4]);
console.log(lo, hi, hi - lo);

const pairs: [string, number][] = [["a", 1], ["b", 2]];
for (const [letter, n] of pairs) console.log(letter.repeat(n));
```
```output
3 9 6
a
bb
```

## Two dimensions

An array of arrays is a grid: `number[][]`. Build each row separately (`Array.from` with a function); `Array(3).fill([])` would put the **same** array in every slot.

```typescript run
const rows = 3, cols = 4;
const grid: number[][] = Array.from({ length: rows }, (_, r) =>
  Array.from({ length: cols }, (_, c) => r * cols + c),
);
for (const row of grid) console.log(row.map((v) => String(v).padStart(3)).join(""));
console.log("column 2:", grid.map((row) => row[2]));
```
```output
  0  1  2  3
  4  5  6  7
  8  9 10 11
column 2: [ 2, 6, 10 ]
```

<!-- quiz -->
1. Why does `const xs = []` followed by `xs.push(1)` deserve a type?
   - [ ] Empty arrays cannot hold numbers
   - [x] Otherwise the checker cannot know the element type; write `const xs: number[] = []`
   - [ ] `push` needs it
   > Annotate empty collections.
2. What does `[10, 9, 1].toSorted()` give?
   - [ ] `[1, 9, 10]`
   - [x] `[1, 10, 9]`
   - [ ] `[10, 9, 1]`
   > Without a compare function it sorts as text.
3. What does `readonly string[]` prevent?
   - [ ] Reading elements
   - [x] Changing the array, such as `push` or `sort`
   - [ ] Passing it to functions
   > It is checked at compile time only.
4. What is `[name: string, age: number]`?
   - [ ] An object type
   - [x] A labelled tuple type
   - [ ] A function type
   > A fixed-length array with a type per position.
<!-- /quiz -->
