---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: throw and try/catch/finally, the built-in error types, custom error classes, error causes, and errors in asynchronous code.
---

## Errors travel up the call stack

`throw` stops the current function and the error travels to its callers until a `try`/`catch` handles it. If nothing does, the program ends with the error and its location.

<!-- diagram: exception-flow -->

```javascript run
function parseAge(text) {
  const n = Number(text);
  if (!Number.isInteger(n) || n < 0) {
    throw new RangeError(`not a valid age: "${text}"`);
  }
  return n;
}
for (const input of ["17", "abc", "-3", "42"]) {
  try {
    console.log("age", parseAge(input));
  } catch (err) {
    console.log(`${err.name}: ${err.message}`);
  } finally {
    console.log("  checked", input);
  }
}
```
```output
age 17
  checked 17
RangeError: not a valid age: "abc"
  checked abc
RangeError: not a valid age: "-3"
  checked -3
age 42
  checked 42
```

`finally` always runs, error or not; it is the place for cleanup. You can throw any value, but always throw an `Error` (or a subclass): it records a stack trace and a `name`.

## The built-in types

| Error | Typical cause |
| --- | --- |
| `TypeError` | calling something that is not a function, reading a property of `undefined` |
| `ReferenceError` | using a name that does not exist |
| `RangeError` | a number outside the allowed range |
| `SyntaxError` | invalid code, or `JSON.parse` on bad text |

Unlike many languages, arithmetic never throws: `1 / 0` is `Infinity` and `Number("x")` is `NaN`. Check for those values yourself.

```javascript run
const attempts = [
  () => null.length,
  () => undefinedFunction(),
  () => JSON.parse("{bad json}"),
  () => new Array(-1),
  () => 1 / 0,
];
for (const attempt of attempts) {
  try {
    console.log("result:", attempt());
  } catch (err) {
    console.log(err.constructor.name, err instanceof TypeError);
  }
}
```
```output
TypeError true
ReferenceError false
SyntaxError false
RangeError false
result: Infinity
```

## Your own error classes

Extend `Error` for errors that belong to your program, so callers can catch exactly those with `instanceof`. The `cause` option links a low-level error to the clearer one you throw.

```javascript run
class ShopError extends Error {
  constructor(message, options) {
    super(message, options);
    this.name = this.constructor.name;
  }
}
class OutOfStock extends ShopError {}

const stock = { tea: 0, coffee: 3 };
function buy(item) {
  if (!(item in stock)) throw new ShopError(`unknown item ${item}`);
  if (stock[item] === 0) throw new OutOfStock(`${item} is out of stock`);
  stock[item]--;
  return `bought ${item}`;
}
for (const item of ["coffee", "tea", "juice"]) {
  try {
    console.log(buy(item));
  } catch (err) {
    if (err instanceof OutOfStock) console.log("sorry,", err.message);
    else if (err instanceof ShopError) console.log("error:", err.name, err.message);
    else throw err;
  }
}
function loadSettings(text) {
  try {
    return JSON.parse(text);
  } catch (err) {
    throw new ShopError("settings are broken", { cause: err });
  }
}
try {
  loadSettings("{oops");
} catch (err) {
  console.log(err.message, "<-", err.cause.name);
}
```
```output
bought coffee
sorry, tea is out of stock
error: ShopError unknown item juice
settings are broken <- SyntaxError
```

Re-throw errors you do not know how to handle (`else throw err`), so real bugs are not swallowed.

## Errors in asynchronous code

An error inside an `async` function rejects its promise. Catch it with `try`/`catch` around `await`, or with `.catch()` on the promise. A rejection nobody handles is reported as an error, just like an uncaught exception.

```javascript run
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function fetchUser(id) {
  await wait(10);
  if (id < 0) throw new Error(`no user ${id}`);
  return { id, name: "Ana" };
}
async function main() {
  try {
    console.log(await fetchUser(1));
    console.log(await fetchUser(-1));
  } catch (err) {
    console.log("caught:", err.message);
  }
  fetchUser(-2).catch((err) => console.log("caught with .catch:", err.message));
}
main();
```
```output
{ id: 1, name: 'Ana' }
caught: no user -1
caught with .catch: no user -2
```

<!-- quiz -->
1. What does `1 / 0` do in JavaScript?
   - [ ] Throws a `RangeError`
   - [x] Gives `Infinity`
   - [ ] Gives `0`
   > Arithmetic does not throw; check for `Infinity` and `NaN` yourself.
2. When does `finally` run?
   - [ ] Only after an error
   - [ ] Only without an error
   - [x] Always
   > Use it for cleanup that must happen either way.
3. Why set `this.name` in a custom error class?
   - [x] So messages and stack traces show the right type
   - [ ] It is required for `instanceof`
   - [ ] To make it private
   > Otherwise `err.name` stays `"Error"`. `instanceof` works either way.
4. How do you catch an error from `await somePromise`?
   - [ ] You cannot
   - [x] Wrap it in `try`/`catch` inside an async function
   - [ ] Use `finally` only
   > `await` turns a rejection into a thrown error at that line.
<!-- /quiz -->
