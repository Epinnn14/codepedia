---
title: Variables, values and types
level: beginner
minutes: 20
summary: let and const, the basic types, inference, literal types, any versus unknown, and converting values.
---

## let and const

`const` binds a name that cannot be reassigned; `let` binds one that can. Prefer `const`. Once a `let` has a type, every later assignment must fit it.

```typescript run
let count = 3;          // inferred: number
count = count + 1;
const name = "Sari";    // inferred: the literal type "Sari"
const price: number = 12_500;
console.log(count, name, price);
```
```output
4 Sari 12500
```

## The basic types

| Type | Values |
| --- | --- |
| `number` | every number, integer or not (a 64-bit float) |
| `bigint` | whole numbers of any size, written `10n` |
| `string` | text |
| `boolean` | `true` and `false` |
| `null`, `undefined` | "no value"; in strict mode they are **not** part of other types |
| `T[]` | an array of `T` (lesson 9) |

`typeof` at run time still reports the JavaScript type, because that is what exists when the program runs.

```typescript run
const age: number = 25;
const big: bigint = 2n ** 64n;
const ok: boolean = age >= 18;
let nickname: string | null = null;   // a union: string or null
nickname = "Sa";
console.log(typeof age, typeof big, ok, nickname, big);
```
```output
number bigint true Sa 18446744073709551616n
```

`string | null` is a **union type**: the value is one or the other. Unions are everywhere in TypeScript; lesson 6 shows how to find out which one you have.

## Literal types

A `const` string keeps its exact value as its type: `const name = "Sari"` has type `"Sari"`, not just `string`. A union of literals lists the allowed values, which catches typos.

```typescript run
type Size = "small" | "medium" | "large";
let cup: Size = "medium";
cup = "large";
cup = "huge";
console.log(cup);
```
```output
main.ts:4:1 - error TS2322: Type '"huge"' is not assignable to type 'Size'.
```

`type Size = …` gives a type a name (a **type alias**). Here the checker rejects `"huge"`; remove that line and the program runs.

## any and unknown

`any` switches checking off for a value: everything is allowed, so mistakes slip through. `unknown` means "some value, not checked yet": you must narrow it (find out what it is) before using it. Prefer `unknown` for data from outside, such as parsed JSON.

```typescript run
const loose: any = "text";
console.log(loose.toFixed(2));   // compiles, then fails at run time
```
```output
TypeError: loose.toFixed is not a function
```

```typescript run
const value: unknown = JSON.parse("42");
if (typeof value === "number") {
  console.log(value.toFixed(2));  // inside the if, value is a number
} else {
  console.log("not a number");
}
```
```output
42.00
```

## Converting values

Types do not convert anything; you still convert with JavaScript functions. `Number(text)` gives `NaN` for text that is not a number, so check with `Number.isNaN`.

```typescript run
const n: number = Number("42");
const bad: number = Number("4x2");
const s: string = String(99);
console.log(n + 1, bad, Number.isNaN(bad), s + "!", parseInt("12px"), Math.round(7.5));
```
```output
43 NaN true 99! 12 8
```

<!-- quiz -->
1. What type does `let count = 3` get?
   - [ ] `any`
   - [x] `number`
   - [ ] `3`
   > A `let` can change, so it gets the wider type; a `const` would keep `3`.
2. What does `string | null` mean?
   - [ ] A string that may be empty
   - [x] Either a string or `null`
   - [ ] An array of strings
   > It is a union type.
3. Why prefer `unknown` over `any` for parsed JSON?
   - [ ] `unknown` is faster
   - [x] `unknown` forces you to check the value before using it
   - [ ] `any` is not allowed in strict mode
   > With `any` mistakes pass the checker and fail at run time.
4. Does `const n: number = "5" as any` convert the string?
   - [ ] Yes, to 5
   - [x] No, it is still the string "5" at run time
   - [ ] It throws
   > Types never change values; use `Number(...)` to convert.
<!-- /quiz -->
