---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. Why use `Map` instead of a plain object for word counts?
   - [ ] Objects cannot store numbers
   - [x] A word like `constructor` or `toString` would clash with inherited properties
   - [ ] `Map` is required by `for…of`
   > `Map` has no inherited keys and keeps any key type.
2. What is `new Set([1, 1, 2]).size`?
   - [ ] 3
   - [x] 2
   - [ ] 1
   > Duplicates are stored once.
3. What does `map.get("missing") ?? 0` give?
   - [ ] `undefined`
   - [x] `0`
   - [ ] It throws
   > `get` returns `undefined` for a missing key and `??` supplies 0.
4. In what order does a `Map` iterate?
   - [ ] Sorted by key
   - [x] Insertion order
   - [ ] Random
   > Maps and Sets remember the order keys were first added.
<!-- /quiz -->

<!-- task -->
## Top words

Read text until the input ends. Count the words (split on whitespace, compare in lower case) and print the 3 most common as `word count`, most common first, alphabetical on ties. Print fewer lines if there are fewer than 3 different words.

```javascript starter
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\s+/).filter(Boolean));
// your code here
```

```javascript solution
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\s+/).filter(Boolean));
const counts = new Map();
for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
for (const [word, n] of top) console.log(word, n);
```

```tests
in:
the cat and the hat
the end
out:
the 3
and 1
cat 1
---
in:
B a b A c
out:
a 2
b 2
c 1
---
in:
one
out:
one 1
---
in:
x y x y x z z z
out:
x 3
z 3
y 2
```

<!-- explain -->
**Theory.** A `Map` from word to count is the classic counting structure: `(counts.get(w) ?? 0) + 1` starts missing words at zero. Spreading a map gives `[key, value]` pairs you can sort.

**Practice.** Sort by count descending (`b[1] - a[1]`), then alphabetically for ties with `||`. `split(/\s+/)` splits on any run of whitespace; `filter(Boolean)` drops the empty strings it can leave.
<!-- /task -->

<!-- task -->
## Common and only in one

Read two lines of words. Print three lines: the words in both lines, the words only in the first, and the words only in the second, each sorted alphabetically and separated by spaces (an empty line if there are none).

```javascript starter
const a = new Set(prompt().split(" "));
const b = new Set(prompt().split(" "));
// your code here
```

```javascript solution
const a = new Set(prompt().split(" "));
const b = new Set(prompt().split(" "));
const both = [...a].filter((w) => b.has(w));
const onlyA = [...a].filter((w) => !b.has(w));
const onlyB = [...b].filter((w) => !a.has(w));
for (const group of [both, onlyA, onlyB]) console.log(group.sort().join(" "));
```

```tests
in:
tea coffee milk
milk juice tea
out:
milk tea
coffee
juice
---
in:
a b
a b
out:
a b
---
in:
x
y
out:

x
y
---
in:
a a b
b b c c
out:
b
a
c
```

<!-- explain -->
**Theory.** `Set.has` answers membership in about constant time, so filtering one set by the other is fast. Intersection keeps words in both; difference keeps words in one but not the other.

**Practice.** Recent engines also offer `a.intersection(b)` and `a.difference(b)`; filtering works everywhere. Sort before joining, because sets keep insertion order.
<!-- /task -->
