---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. Which is the better choice for counting words added while the program runs?
   - [x] `Map<string, number>`
   - [ ] A tuple
   - [ ] `Set<number>`
   > A Map is built for dynamic keys.
2. What does `new Set([1, 1, 2]).size` give?
   - [ ] 3
   - [x] 2
   - [ ] 1
   > Duplicates are stored once.
3. What is required by `Record<"a" | "b", number>`?
   - [ ] Only one of the keys
   - [x] Both keys
   - [ ] Any keys
   > Every member of the key union must exist.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all lines, split into words on spaces, lower-case them and strip the characters `.,!?` from both ends of each word; ignore empty words. Print the words with their counts as `word count`, most frequent first and A to Z on ties.

```typescript starter
const counts = new Map<string, number>();
let line: string | null;
while ((line = prompt()) !== null) {
  // your code here
}
```

```typescript solution
const counts = new Map<string, number>();
let line: string | null;
while ((line = prompt()) !== null) {
  for (const raw of line.split(" ")) {
    const word = raw.toLowerCase().replace(/^[.,!?]+|[.,!?]+$/g, "");
    if (word) counts.set(word, (counts.get(word) ?? 0) + 1);
  }
}
const sorted = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
for (const [word, n] of sorted) console.log(word, n);
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Theory.** `Map.get` returns `V | undefined`, so `(counts.get(word) ?? 0) + 1` is both correct and type-safe. Spreading a Map gives `[key, value]` tuples that sort like any array.

**Practice.** Normalise each word once (lower case, punctuation trimmed by an anchored regex) before counting, and skip words that became empty. The comparator sorts by count, then by word.
<!-- /task -->

<!-- task -->
## Course overlap

Two lines each list student names taking a course (separated by spaces). Print three lines: `both: …`, `only first: …`, `only second: …`, names sorted A to Z and joined with `, `, or `-` when empty. Use `Set` methods.

```typescript starter
const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
const first = toSet(prompt());
const second = toSet(prompt());
const show = (s: Set<string>): string => {
  // your code here
  return "-";
};
console.log(`both: ${show(first)}`);
```

```typescript solution
const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
const first = toSet(prompt());
const second = toSet(prompt());
const show = (s: Set<string>): string => (s.size ? [...s].toSorted().join(", ") : "-");
console.log(`both: ${show(first.intersection(second))}`);
console.log(`only first: ${show(first.difference(second))}`);
console.log(`only second: ${show(second.difference(first))}`);
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Theory.** Sets model membership: `intersection` keeps names in both, `difference` names in one but not the other. Each returns a new `Set<string>`, typed like its inputs.

**Practice.** A small `show` helper handles sorting, joining and the empty case once. `filter(Boolean)` drops empty strings, so blank input lines give empty sets.
<!-- /task -->
