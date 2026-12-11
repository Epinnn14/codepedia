---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `"  Hai  ".trim().length` give?
   - [ ] `7`
   - [x] `3`
   - [ ] `5`
   > `trim` removes the spaces at both ends.
2. Which value fits `` type Id = `user-${number}` ``?
   - [x] `"user-42"`
   - [ ] `"user-ana"`
   - [ ] `42`
   > The part after `user-` must look like a number.
3. Why is `"🍵".length` equal to 2?
   - [ ] It is a bug
   - [x] The emoji takes two UTF-16 code units
   - [ ] Emoji count double on purpose
   > `[...s].length` counts code points.
<!-- /quiz -->

<!-- task -->
## Title case

For each line, print it in title case: every word (separated by single spaces) gets an upper-case first letter and lower-case rest. Leading and trailing spaces are removed first.

```typescript starter
function titleCase(text: string): string {
  // your code here
  return text;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(titleCase(line));
```

```typescript solution
function titleCase(text: string): string {
  return text
    .trim()
    .split(" ")
    .map((w) => w.slice(0, 1).toUpperCase() + w.slice(1).toLowerCase())
    .join(" ");
}

let line: string | null;
while ((line = prompt()) !== null) console.log(titleCase(line));
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO wORLD  
out:
Hello World
---
in:
a
TYPESCRIPT is fun
out:
A
Typescript Is Fun
```

<!-- explain -->
**Theory.** Strings are immutable: `trim`, `split`, `slice`, `toUpperCase` and `join` each return a new value, so the steps chain naturally.

**Practice.** `w.slice(0, 1)` is safe on an empty word (it gives `""`), where `w[0].toUpperCase()` would fail. The checker infers `string[]` after `split` and `string` after `join`.
<!-- /task -->

<!-- task -->
## Hashtags

Write `tags(text: string): `#${string}`[]` returning the words of a line that start with `#` and have at least one more character, lower-cased, without duplicates, in first-seen order. Print them joined with `, `, or `(none)`.

```typescript starter
type Tag = `#${string}`;

function tags(text: string): Tag[] {
  // your code here
  return [];
}

let line: string | null;
while ((line = prompt()) !== null) {
  const found = tags(line);
  console.log(found.length ? found.join(", ") : "(none)");
}
```

```typescript solution
type Tag = `#${string}`;

const isTag = (w: string): w is Tag => w.startsWith("#") && w.length > 1;

function tags(text: string): Tag[] {
  const words = text.split(" ").map((w) => w.toLowerCase()).filter(isTag);
  return [...new Set(words)];
}

let line: string | null;
while ((line = prompt()) !== null) {
  const found = tags(line);
  console.log(found.length ? found.join(", ") : "(none)");
}
```

```tests
in:
Belajar #TypeScript di #rumah #typescript
out:
#typescript, #rumah
---
in:
no tags here
out:
(none)
---
in:
# #a #B #a
out:
#a, #b
```

<!-- explain -->
**Theory.** A template literal type describes the shape of a string. A type guard (`w is Tag`) lets `filter` narrow `string[]` to `Tag[]`, so the return type is satisfied without a cast.

**Practice.** Lower-case before removing duplicates, so `#TypeScript` and `#typescript` count once. A `Set` keeps the first-seen order, and a lone `#` is excluded by the length check.
<!-- /task -->
