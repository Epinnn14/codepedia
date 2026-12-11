---
title: Exam: Idiomatic JavaScript
---

<!-- quiz -->
1. Which is idiomatic for "name, or a default if missing"?
   - [x] `user.name ?? "guest"`
   - [ ] `user.name == null ? "guest" : user.name`
   - [ ] `if (user.name === undefined) …`
   > `??` says exactly that in one operator.
2. What is wrong with `for (let i = 0; i < arr.length; i++) out.push(arr[i] * 2)`?
   - [ ] It does not work
   - [x] Nothing wrong, but `arr.map((x) => x * 2)` says it more directly
   - [ ] `push` is deprecated
   > Array methods name the intent (transform, filter, reduce).
3. What does `{ ...a, ...b }` do when both have `x`?
   - [ ] Keeps `a.x`
   - [x] Keeps `b.x`
   - [ ] Throws
   > Later spreads override earlier ones.
4. Which tool finds likely bugs such as unused variables?
   - [x] ESLint
   - [ ] Prettier
   - [ ] npm
   > Prettier only formats.
<!-- /quiz -->

<!-- task -->
## Rewrite in idiomatic style

The first line holds names, the second the matching scores. Print each as `rank. name score` from the highest score to the lowest (A to Z on ties), then `best: <name>` and `passed: <n>` (scores of 60 or more). Use destructuring, `map`, `toSorted`, `entries()` and `filter`; no index arithmetic.

```javascript starter
const names = prompt().split(" ");
const scores = prompt().split(" ").map(Number);
// your code here
```

```javascript solution
const names = prompt().split(" ");
const scores = prompt().split(" ").map(Number);
const ranked = names
  .map((name, i) => ({ name, score: scores[i] }))
  .toSorted((a, b) => b.score - a.score || a.name.localeCompare(b.name));
for (const [i, { name, score }] of ranked.entries()) console.log(`${i + 1}. ${name} ${score}`);
console.log(`best: ${ranked[0].name}`);
console.log(`passed: ${scores.filter((s) => s >= 60).length}`);
```

```tests
in:
Ana Budi Cici
95 58 95
out:
1. Ana 95
2. Cici 95
3. Budi 58
best: Ana
passed: 2
---
in:
Solo
60
out:
1. Solo 60
best: Solo
passed: 1
---
in:
d c b a
10 20 30 40
out:
1. a 40
2. b 30
3. c 20
4. d 10
best: a
passed: 0
```

<!-- explain -->
**Theory.** Pairing names and scores into objects first (`map` with the index) keeps each score with its name through the sort. `entries()` yields `[index, value]` pairs, which destructure straight into names.

**Practice.** Sorting the two arrays separately would break the pairing. `filter(...).length` counts matches clearly; template literals keep the output format readable.
<!-- /task -->

<!-- task -->
## Group words

Read words until the input ends (any number per line). Group them by first letter (lower case) and print one line per letter in alphabetical order as `letter: words`, the words sorted, unique and separated by `, `. Use `Map` (or `Map.groupBy`) and `Set`.

```javascript starter
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
// your code here
```

```javascript solution
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
const groups = Map.groupBy(new Set(words), (w) => w[0]);
for (const letter of [...groups.keys()].sort()) {
  console.log(`${letter}: ${groups.get(letter).sort().join(", ")}`);
}
```

```tests
in:
apple Avocado banana
cherry apple
out:
a: apple, avocado
b: banana
c: cherry
---
in:
zeta
out:
z: zeta
---
in:
b a b a
out:
a: a
b: b
```

<!-- explain -->
**Theory.** A `Set` removes duplicate words; `Map.groupBy` builds a map from a key function, here the first letter. Maps keep insertion order, so sort the keys before printing.

**Practice.** Lower-case once while reading, so `Avocado` and `apple` share a group. `filter(Boolean)` drops empty strings that `split(" ")` leaves for repeated spaces.
<!-- /task -->
