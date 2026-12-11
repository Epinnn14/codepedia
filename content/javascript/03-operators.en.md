---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic, === versus ==, logical operators and short-circuiting, ?? and ?., the ternary, and floating-point surprises.
---

## Arithmetic

`+ - * /` work as expected, `%` is the remainder, `**` raises to a power. There is only one number type, so `/` always gives a fractional result; use `Math.trunc` or `Math.floor` for whole-number division.

```javascript run
console.log(7 + 2, 7 - 2, 7 * 2, 7 / 2);
console.log(7 % 2, -7 % 2, 2 ** 10);
console.log(Math.trunc(7 / 2), Math.floor(-7 / 2), Math.trunc(-7 / 2));
console.log(Math.round(2.5), Math.round(-2.5), Math.max(3, 9, 4), Math.abs(-5));
let n = 5;
n++;
n *= 2;
console.log(n, 1 / 0, 0 / 0);
```
```output
9 5 14 3.5
1 -1 1024
3 -4 -3
3 -2 9 5
12 Infinity NaN
```

The remainder keeps the sign of the left side (`-7 % 2` is `-1`). `Math.floor` rounds toward −∞, `Math.trunc` toward 0. Dividing by zero does not throw: it gives `Infinity` or `NaN`.

## Comparing: always ===

`===` compares value **and** type without conversion. `==` converts first and has rules few people remember. Use `===` and `!==`.

```javascript run
console.log(1 === 1, "1" === 1, "1" == 1);
console.log(0 == "", null == undefined, null === undefined);
console.log("b" > "a", "B" > "a", "10" < "9", 10 < 9);
console.log(NaN === NaN, [1] === [1]);
```
```output
true false true
true true false
true false true false
false false
```

Strings compare character by character by code (`"B"` is less than `"a"`, and `"10"` is less than `"9"`). Two objects or arrays are `===` only if they are the **same** object, not merely equal-looking.

## Logical operators and short-circuiting

`&&` and `||` return one of their operands, not necessarily `true` or `false`, and stop as soon as the answer is known. `??` returns the right side only when the left is `null` or `undefined`, unlike `||`, which also replaces `0` and `""`.

```javascript run
const count = 0;
console.log(count || 10, count ?? 10);
console.log("" || "default", null ?? "default");
console.log(true && "yes", false && "yes", !true, !!"text");
const user = { profile: { city: "Solo" } };
console.log(user.profile?.city, user.settings?.theme, user.settings?.theme ?? "light");
const age = 20;
console.log(age >= 18 ? "adult" : "minor");
```
```output
10 0
default default
yes false false true
Solo undefined light
adult
```

`?.` (optional chaining) stops and returns `undefined` instead of throwing when the left side is `null` or `undefined`. Combined with `??` it reads missing settings safely.

## Floating point

Numbers are binary floats, so most decimals are approximations.

```javascript run
console.log(0.1 + 0.2, 0.1 + 0.2 === 0.3);
console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
console.log((0.1 + 0.2).toFixed(2), 1.005 * 100);
console.log(Math.round(19.99 * 100), 1999 / 100);
```
```output
0.30000000000000004 false
true
0.30 100.49999999999999
1999 19.99
```

For money, compute in whole units (cents or rupiah) and divide only to display. `toFixed` returns a **string** for display, not a rounded number.

Precedence follows maths: `**` first, then `* / %`, then `+ -`, then comparisons, then `&&`, then `||` and `??`. Use brackets whenever a reader might hesitate.

<!-- quiz -->
1. What does `"3" == 3` give, and what does `"3" === 3` give?
   - [ ] `true` and `true`
   - [x] `true` and `false`
   - [ ] `false` and `false`
   > `==` converts the string to a number first; `===` does not convert.
2. What is `0 || 5` and `0 ?? 5`?
   - [ ] 5 and 5
   - [x] 5 and 0
   - [ ] 0 and 0
   > `||` replaces any falsy value; `??` only `null` and `undefined`.
3. What does `user.address?.street` give when `address` is missing?
   - [ ] A `TypeError`
   - [x] `undefined`
   - [ ] `null`
   > Optional chaining short-circuits to `undefined` instead of throwing.
4. How do you get the whole-number part of 7 / 2?
   - [ ] `7 // 2`
   - [x] `Math.trunc(7 / 2)`
   - [ ] `7 % 2`
   > `//` starts a comment in JavaScript. `Math.trunc` drops the fraction.
<!-- /quiz -->
