---
title: Variables, values and types
level: beginner
minutes: 20
summary: let and const, the primitive types, typeof, converting between types, and why NaN and undefined appear.
---

## let and const

`const` binds a name that cannot be reassigned; `let` binds one that can. Prefer `const` and use `let` only when the value really changes. The old `var` still works but ignores block scope; avoid it in new code.

```javascript run
const city = "Bandung";
let visits = 1;
visits = visits + 1;
visits += 3;
console.log(city, visits);
city = "Medan";
```
```output
Bandung 5
TypeError: Assignment to constant variable.
    at main.js:6:6
```

The program stops at the reassignment of a `const` with a `TypeError`. Note that `const` protects the **name**, not the value: a `const` array can still be changed with `push` (lesson 17).

## The types

JavaScript has seven primitive types and objects. `typeof` tells you which one a value has.

```javascript run
console.log(typeof 42, typeof 3.14);       // one number type for both
console.log(typeof "text", typeof true);
console.log(typeof undefined, typeof null); // null says "object": a historic bug
console.log(typeof 10n, typeof Symbol("id"));
console.log(typeof [1, 2], typeof { a: 1 }, typeof (() => 1));
console.log(Number.MAX_SAFE_INTEGER, 2 ** 53 + 1, 2n ** 64n);
```
```output
number number
string boolean
undefined object
bigint symbol
object object function
9007199254740991 9007199254740992 18446744073709551616n
```

| Type | Examples | Notes |
| --- | --- | --- |
| `number` | `42`, `3.14`, `NaN`, `Infinity` | one 64-bit float type for all numbers |
| `bigint` | `10n` | whole numbers of any size |
| `string` | `"hi"` | text, immutable |
| `boolean` | `true`, `false` | |
| `undefined` | `undefined` | "no value assigned yet" |
| `null` | `null` | "deliberately empty" |
| `symbol` | `Symbol("id")` | unique keys |
| `object` | `{}`, `[]`, functions, dates | everything else |

Numbers are exact only up to `Number.MAX_SAFE_INTEGER` (2⁵³ − 1); beyond that, use `bigint`.

## Converting

Values from input are strings. Convert explicitly with `Number()`, `String()` and `Boolean()`; `parseInt` and `parseFloat` read a number from the start of a string.

```javascript run
console.log(Number("42") + 1, "42" + 1);
console.log(Number("3.5"), Number(""), Number("12px"));
console.log(parseInt("12px"), parseFloat("3.5kg"), parseInt("ff", 16));
console.log(String(99) + "!", (255).toString(2));
console.log(Boolean(""), Boolean("0"), Boolean(0), Boolean([]));
console.log(Number.isNaN(Number("abc")), Number.isInteger(5.0));
```
```output
43 421
3.5 0 NaN
12 3.5 255
99! 11111111
false true false true
true true
```

`"42" + 1` is `"421"`: with a string on either side, `+` joins text. `Number("12px")` gives `NaN` ("not a number") because the whole string must be numeric, while `parseInt` stops at the first non-digit. Test for `NaN` with `Number.isNaN`, because `NaN === NaN` is false.

## undefined and null

A declared variable without a value is `undefined`, as is a missing object property. `null` is a value you assign on purpose to mean "nothing". Both are "empty"; `??` (lesson 3) gives a default for either.

```javascript run
let answer;
const user = { name: "Ana" };
console.log(answer, user.age, user.name);
const middleName = null;
console.log(middleName ?? "(none)", user.age ?? 0);
```
```output
undefined undefined Ana
(none) 0
```

<!-- quiz -->
1. Which declaration should you use by default?
   - [ ] `var`
   - [x] `const`, and `let` when the value must change
   - [ ] `let` everywhere
   > `const` makes it clear the name will not be rebound; `var` has confusing function scope.
2. What is `"5" + 2`?
   - [ ] `7`
   - [x] `"52"`
   - [ ] `NaN`
   > With a string operand, `+` concatenates. Convert first: `Number("5") + 2`.
3. What does `typeof null` give?
   - [ ] `"null"`
   - [x] `"object"`
   - [ ] `"undefined"`
   > A bug from the first version of JavaScript that was never fixed. Test with `x === null`.
4. How do you check whether a value is `NaN`?
   - [ ] `x === NaN`
   - [x] `Number.isNaN(x)`
   - [ ] `x == undefined`
   > `NaN` is not equal to anything, itself included.
<!-- /quiz -->
