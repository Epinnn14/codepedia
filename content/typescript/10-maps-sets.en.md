---
title: Maps, dictionaries and sets
level: intermediate
minutes: 25
summary: Object types and Record, index signatures, Map<K, V> and Set<T>, counting and grouping, and choosing between an object and a Map.
---

## Objects as dictionaries

When the keys are known in advance, describe the object with a type. When any string can be a key, use `Record<string, V>` (or an index signature `{ [key: string]: V }`). Reading an unknown key gives `undefined` at run time, but the type still says `V`; the `noUncheckedIndexedAccess` compiler option makes such reads `V | undefined` so you have to check them.

<!-- diagram: hash-buckets -->

```typescript run
type Level = "beginner" | "intermediate" | "advanced";
const minutes: Record<Level, number> = { beginner: 15, intermediate: 25, advanced: 40 };
const stock: Record<string, number> = { rice: 25, salt: 4 };

stock["coffee"] = 7;
stock.salt -= 1;
console.log(minutes.advanced, stock, "tea" in stock, stock["tea"] ?? 0);
console.log(Object.keys(stock), Object.values(stock));
```
```output
40 { rice: 25, salt: 3, coffee: 7 } false 0
[ 'rice', 'salt', 'coffee' ] [ 25, 3, 7 ]
```

`Record<Level, number>` must have **every** level: leave one out and it is a type error. That makes it a good fit for lookup tables keyed by a union.

## Map

`Map<K, V>` is a real dictionary: keys of any type (numbers, objects), insertion order kept, `size`, and no clash with built-in property names. `get` returns `V | undefined`, so the checker makes you handle a missing key.

```typescript run
const prices = new Map<string, number>([["tea", 5000], ["cake", 18000]]);
prices.set("rice", 12000);
prices.delete("cake");

const tea = prices.get("tea");      // number | undefined
console.log(tea !== undefined ? tea * 2 : "no tea");
console.log(prices.get("milk") ?? 0, prices.has("rice"), prices.size);
for (const [item, price] of prices) console.log(item, price);
console.log([...prices.keys()]);
```
```output
10000
0 true 2
tea 5000
rice 12000
[ 'tea', 'rice' ]
```

## Counting and grouping

Two everyday jobs: counting how often something appears, and grouping items by a key. `Map.groupBy` (and `Object.groupBy`) do the grouping in one call.

```typescript run
const words = "the cat and the hat and the bat".split(" ");
const counts = new Map<string, number>();
for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
const top = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
console.log(top.slice(0, 3));

type Sale = { city: string; amount: number };
const sales: Sale[] = [
  { city: "Bandung", amount: 120 },
  { city: "Medan", amount: 80 },
  { city: "Bandung", amount: 45 },
];
const byCity = Map.groupBy(sales, (s) => s.city);
for (const [city, list] of byCity) {
  console.log(city, list.length, list.reduce((sum, s) => sum + s.amount, 0));
}
```
```output
[ [ 'the', 3 ], [ 'and', 2 ], [ 'bat', 1 ] ]
Bandung 2 165
Medan 1 80
```

## Set

`Set<T>` holds unique values with fast `has`. Newer methods compute set algebra directly: `union`, `intersection`, `difference`, `symmetricDifference`, `isSubsetOf`.

```typescript run
const morning = new Set<string>(["Ana", "Budi", "Cici"]);
const evening = new Set<string>(["Cici", "Dedi"]);
morning.add("Ana");   // already there
console.log(morning.size, morning.has("Budi"));
console.log([...morning.intersection(evening)], [...morning.union(evening)]);
console.log([...morning.difference(evening)], new Set(["Cici"]).isSubsetOf(evening));
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);
```
```output
3 true
[ 'Cici' ] [ 'Ana', 'Budi', 'Cici', 'Dedi' ]
[ 'Ana', 'Budi' ] true
[ 3, 1, 2 ]
```

## Object or Map?

| Use an object type or `Record` when… | Use a `Map` when… |
| --- | --- |
| the keys are known names (a record of fields) | keys are added and removed while the program runs |
| you will turn it into JSON | keys are not strings (numbers, objects) |
| the keys form a union you want checked | you need `size` and guaranteed insertion order |

Objects become JSON directly; a Map needs converting first, for example with `Object.fromEntries(map)`.

```typescript run
const scores = new Map<string, number>([["Ana", 90], ["Budi", 75]]);
console.log(JSON.stringify(scores));
console.log(JSON.stringify(Object.fromEntries(scores)));
const back = new Map(Object.entries({ x: 1, y: 2 }));
console.log(back);
```
```output
{}
{"Ana":90,"Budi":75}
Map(2) { 'x' => 1, 'y' => 2 }
```

<!-- quiz -->
1. What does `Record<"a" | "b", number>` require?
   - [ ] At least one of the keys
   - [x] Both keys `a` and `b`, each with a number
   - [ ] Any string keys
   > Every member of the key union must be present.
2. What type does `map.get(key)` return for `Map<string, number>`?
   - [ ] `number`
   - [x] `number | undefined`
   - [ ] `any`
   > The key may be missing.
3. What does `JSON.stringify(new Map([["a", 1]]))` give?
   - [ ] `{"a":1}`
   - [x] `{}`
   - [ ] `[["a",1]]`
   > Convert with `Object.fromEntries` first.
4. Which removes duplicates from an array?
   - [x] `[...new Set(arr)]`
   - [ ] `arr.unique()`
   - [ ] `new Map(arr)`
   > A Set keeps each value once, in first-seen order.
<!-- /quiz -->
