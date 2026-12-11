---
title: Operators and expressions
level: beginner
minutes: 15
summary: Arithmetic, comparison with ===, logical operators, ?? and ?., and how the checker catches operations that make no sense.
---

## Arithmetic

The operators are JavaScript's: `+ - * / % **`. `/` always gives a fractional result; use `Math.floor` or `Math.trunc` for whole-number division. The checker refuses arithmetic on values that are not numbers or bigints, where JavaScript would quietly give `NaN`.

```typescript run
const a = 17, b = 5;
console.log(a + b, a - b, a * b, a / b);
console.log(Math.floor(a / b), a % b, 2 ** 10);
console.log(0.1 + 0.2, (0.1 + 0.2).toFixed(2));
```
```output
22 12 85 3.4
3 2 1024
0.30000000000000004 0.30
```

```typescript run
const price = 12_000;
const label = "items";
console.log(price * label);
```
```output
main.ts:3:21 - error TS2363: The right-hand side of an arithmetic operation must be of type 'any', 'number', 'bigint' or an enum type.
```

`+` with a string joins text, and TypeScript allows that, because building strings is common. Mixing a number into text by accident is still a classic bug, so prefer template literals, which make the intent clear.

## Comparison

Use `===` and `!==`. They compare without converting types. The checker also reports comparisons that can never be true, such as a number with a string.

```typescript run
const score: number = 72;
console.log(score >= 70, score === 72, score !== 70);
console.log("apple" < "banana", "Zebra" < "apple");
```
```output
true true true
true true
```

```typescript run
const id: number = 7;
const fromForm: string = "7";
console.log(id === fromForm);
```
```output
main.ts:3:13 - error TS2367: This comparison appears to be unintentional because the types 'number' and 'string' have no overlap.
```

In JavaScript `7 === "7"` is simply `false`; TypeScript reports it, because a comparison that can never be true is almost always a bug (here: convert the form value with `Number` first).

Strings compare by character code, so capital letters sort before lower case; lesson 4 shows `localeCompare` for proper ordering.

## Logical operators, ?? and ?.

`&&`, `||` and `!` work as in JavaScript and return one of their operands. `a ?? b` gives `b` only when `a` is `null` or `undefined` (not for `0` or `""`). `obj?.prop` reads a property only if `obj` exists. The checker understands both and removes `undefined` from the result type when you supply a default.

```typescript run
type User = { name: string; nickname?: string; address?: { city: string } };
const ana: User = { name: "Ana", address: { city: "Bandung" } };
const budi: User = { name: "Budi", nickname: "" };

const shown: string = budi.nickname ?? budi.name;   // "" is kept
console.log(JSON.stringify(shown), budi.nickname || budi.name);
console.log(ana.address?.city, budi.address?.city);
console.log(ana.address?.city ?? "unknown", budi.address?.city ?? "unknown");
```
```output
"" Budi
Bandung undefined
Bandung unknown
```

`nickname?: string` marks an **optional property**: its type is `string | undefined`. Without `??` or `?.`, using `budi.address.city` would be a type error, because `address` may be missing.

## Compound assignment and increments

`+=`, `-=`, `*=`, `??=` and `++` work as usual. `x ??= value` assigns only when `x` is `null` or `undefined`, handy for filling defaults.

```typescript run
let total = 0;
total += 5;
total *= 3;
total++;
let theme: string | undefined;
theme ??= "dark";
console.log(total, theme);
```
```output
16 dark
```

<!-- quiz -->
1. What does `Math.floor(17 / 5)` give?
   - [ ] 3.4
   - [x] 3
   - [ ] 4
   > `/` gives 3.4; `Math.floor` rounds it down.
2. What does TypeScript say about `12000 * "items"`?
   - [ ] It gives NaN
   - [x] It is a type error
   - [ ] It gives "12000items"
   > Arithmetic operands must be numbers or bigints.
3. What is `0 ?? 10`?
   - [x] `0`
   - [ ] `10`
   - [ ] `null`
   > `??` only replaces `null` and `undefined`; `0 || 10` would give 10.
4. What is the type of `user.nickname` when it is declared `nickname?: string`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `any`
   > Optional means it may be missing.
<!-- /quiz -->
