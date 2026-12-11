---
title: Strings and text
level: beginner
minutes: 25
summary: Template literals, indexing and slicing, the everyday string methods, immutability, Unicode length, and a first look at regular expressions.
---

## Characters and slices

A string is an immutable sequence of UTF-16 code units. Index with `[i]` or `.at(i)` (which accepts negative positions), and cut with `slice(start, end)`, where `end` is excluded.

```javascript run
const word = "javascript";
console.log(word.length, word[0], word.at(-1));
console.log(word.slice(0, 4), word.slice(4), word.slice(-6));
console.log(word.indexOf("a"), word.lastIndexOf("a"), word.includes("script"));
console.log(word.toUpperCase(), word[0].toUpperCase() + word.slice(1));
```
```output
10 j t
java script script
1 3 true
JAVASCRIPT Javascript
```

## Everyday methods

String methods never change the original; they return a new string. Chain them freely.

```javascript run
const raw = "  Rice, Eggs,  Tea ";
const items = raw.trim().split(",").map((s) => s.trim().toLowerCase());
console.log(items, items.join(" | "));
console.log("a-b-c".replace("-", "+"), "a-b-c".replaceAll("-", "+"));
console.log("7".padStart(3, "0"), "ok".padEnd(5, ".") + "|");
console.log("ha".repeat(3), "Hello".startsWith("He"), "file.js".endsWith(".js"));
const s = "cat";
s.toUpperCase();
console.log(s);
```
```output
[ 'rice', 'eggs', 'tea' ] rice | eggs | tea
a+b-c a+b+c
007 ok...|
hahaha true true
cat
```

The last line prints `cat`: `toUpperCase` returned a new string that was thrown away. Assign the result if you want to keep it.

## Building text

Template literals are the clearest way to combine text and values, including expressions and function calls.

```javascript run
const item = "coffee";
const qty = 3;
const price = 18000;
console.log(`${qty} × ${item} = Rp ${(qty * price).toLocaleString("id-ID")}`);
console.log(`${item.padEnd(10)}|${String(qty).padStart(4)}|`);
const lines = ["first", "second"].map((t, i) => `${i + 1}. ${t}`).join("\n");
console.log(lines);
```
```output
3 × coffee = Rp 54.000
coffee    |   3|
1. first
2. second
```

## Unicode and length

`length` counts UTF-16 code units, so an emoji can count as 2. Spread the string (`[...s]`) to count characters as people see them (code points).

```javascript run
const s = "café ☕ 😀";
console.log(s.length, [...s].length);
console.log([..."😀"], "😀".codePointAt(0).toString(16));
console.log("é".localeCompare("f"), ["b", "a", "C"].sort(), ["b", "a", "C"].sort((x, y) => x.localeCompare(y)));
```
```output
9 8
[ '😀' ] 1f600
-1 [ 'C', 'a', 'b' ] [ 'a', 'b', 'C' ]
```

Use `localeCompare` to sort words the way people expect; the default sort compares code units, so capitals come first.

## A first regular expression

Regular expressions describe patterns. `/\d+/g` means "one or more digits, everywhere". `test` checks, `match` and `matchAll` extract, `replace` rewrites.

```javascript run
const text = "Order 12 shipped, order 7 pending";
console.log(/\d+/.test(text), text.match(/\d+/g));
console.log(text.replace(/order/gi, "#"));
const email = "ana@example.com";
console.log(/^[^@\s]+@[^@\s]+\.[a-z]+$/i.test(email));
```
```output
true [ '12', '7' ]
# 12 shipped, # 7 pending
true
```

<!-- quiz -->
1. What does `"hello".slice(1, 3)` return?
   - [ ] `"he"`
   - [x] `"el"`
   - [ ] `"ell"`
   > Start at index 1 and stop before index 3.
2. After `const s = "hi"; s.toUpperCase();`, what is `s`?
   - [ ] `"HI"`
   - [x] `"hi"`
   - [ ] An error
   > Strings are immutable; the method returned a new string that was not stored.
3. Why can `"😀".length` be 2?
   - [x] Emoji are stored as two UTF-16 code units
   - [ ] A bug in the engine
   - [ ] `length` counts bytes
   > Characters outside the basic plane use a surrogate pair. `[..."😀"].length` is 1.
4. Which replaces **every** `-` in a string?
   - [ ] `s.replace("-", "+")`
   - [x] `s.replaceAll("-", "+")`
   - [ ] `s.split("-")`
   > `replace` with a string pattern changes only the first match; use `replaceAll` or a regex with the `g` flag.
<!-- /quiz -->
