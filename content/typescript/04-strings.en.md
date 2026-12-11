---
title: Strings and text
level: beginner
minutes: 20
summary: Template literals, the most useful string methods, Unicode, and template literal types that describe the shape of a string.
---

## Writing strings

Single quotes, double quotes and backticks all make a `string`. Backticks (template literals) can span lines and insert values with `${…}`. Strings are immutable: every method returns a new string.

```typescript run
const name = "Sari";
const items: number = 3;
const line: string = `${name} bought ${items} item${items === 1 ? "" : "s"}`;
console.log(line, line.length);
console.log(line[0], line.at(-1), line.toUpperCase());
```
```output
Sari bought 3 items 19
S s SARI BOUGHT 3 ITEMS
```

## Useful methods

| Method | What it does |
| --- | --- |
| `trim()`, `trimStart()`, `trimEnd()` | removes surrounding whitespace |
| `toLowerCase()`, `toUpperCase()` | changes case |
| `includes(s)`, `startsWith(s)`, `endsWith(s)` | tests for a piece of text |
| `indexOf(s)` | position of `s`, or `-1` |
| `slice(start, end)` | part of the string; negative positions count from the end |
| `split(sep)`, `array.join(sep)` | text to array and back |
| `replace(a, b)`, `replaceAll(a, b)` | substitutes text |
| `padStart(n, c)`, `padEnd(n, c)` | pads to a width |
| `repeat(n)` | repeats the text |

The checker knows every method's parameters and result, so `"a,b".split(",")` is a `string[]` and a misspelt method name is caught before running.

```typescript run
const raw = "  Nasi Goreng, Mie Ayam, Sate  ";
const menu: string[] = raw.trim().split(", ");
console.log(menu);
console.log(menu.join(" | "));
console.log(raw.includes("Sate"), raw.trim().slice(0, 4), raw.trim().slice(-4));
console.log("7".padStart(3, "0"), "ab".repeat(3), "a-b-c".replaceAll("-", "/"));
```
```output
[ 'Nasi Goreng', 'Mie Ayam', 'Sate' ]
Nasi Goreng | Mie Ayam | Sate
true Nasi Sate
007 ababab a/b/c
```

```typescript run
const city = "Bandung";
console.log(city.toUppercase());
```
```output
main.ts:2:18 - error TS2551: Property 'toUppercase' does not exist on type '"Bandung"'. Did you mean 'toUpperCase'?
```

The error even suggests the right name (`toUpperCase`).

## Comparing and sorting text

`===` compares exactly. For human ordering use `a.localeCompare(b)`, which returns a negative number, zero or a positive number and handles case and accents sensibly. Pass a locale such as `"id"` when the language matters.

```typescript run
const names = ["budi", "Ana", "Zaki", "élodie"];
console.log(names.toSorted());
console.log(names.toSorted((a, b) => a.localeCompare(b)));
console.log("a".localeCompare("B"), "same" === "same");
```
```output
[ 'Ana', 'Zaki', 'budi', 'élodie' ]
[ 'Ana', 'budi', 'élodie', 'Zaki' ]
-1 true
```

## Unicode

A JavaScript string is a sequence of UTF-16 code units. Most characters take one unit, but emoji and some others take two, so `length` can surprise you. Spread the string (`[...text]`) to count characters by code point.

## Template literal types

Types can describe the **shape** of a string too. A template literal type such as `` `#${string}` `` accepts any string that starts with `#`, and a union inside it expands to every combination.

```typescript run
const word = "kopi🍵";
console.log(word.length, [...word].length);

type Tag = `#${string}`;
type Size = "s" | "m";
type Variant = `${Size}-${"red" | "blue"}`;   // "s-red" | "s-blue" | "m-red" | "m-blue"

const tag: Tag = "#home";
const variant: Variant = "m-blue";
console.log(tag, variant);
```
```output
6 5
#home m-blue
```

<!-- quiz -->
1. What does `"Nasi Goreng".slice(-6)` give?
   - [ ] `"Nasi G"`
   - [x] `"Goreng"`
   - [ ] `" Goreng"`
   > Negative positions count from the end.
2. What type does `"a,b".split(",")` have?
   - [ ] `string`
   - [x] `string[]`
   - [ ] `any[]`
   > The standard library declares the result type of each method.
3. Which sorts names the way people expect?
   - [ ] `names.sort()`
   - [x] `names.sort((a, b) => a.localeCompare(b))`
   - [ ] `names.reverse()`
   > The default sort compares UTF-16 codes, so capitals come first.
4. Which value fits the type `` `#${string}` ``?
   - [ ] `"home"`
   - [x] `"#home"`
   - [ ] `42`
   > It must be a string that starts with `#`.
<!-- /quiz -->
