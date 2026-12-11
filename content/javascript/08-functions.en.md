---
title: Functions
level: beginner
minutes: 30
summary: Declarations, expressions and arrow functions, parameters with defaults and rest, return values, scope and hoisting, and recursion.
---

## Three ways to write a function

A **declaration** (`function name() {}`) is hoisted: you can call it before the line where it is written. A **function expression** and an **arrow function** are values assigned to a name, available only after that line. Arrow functions are short and are the usual choice for callbacks.

```javascript run
console.log(area(3, 4));
function area(w, h) {
  return w * h;
}
const perimeter = function (w, h) {
  return 2 * (w + h);
};
const diagonal = (w, h) => Math.hypot(w, h);
const square = (x) => x * x;
console.log(perimeter(3, 4), diagonal(3, 4), square(9));
```
```output
12
14 5 81
```

An arrow function with an expression body returns that expression automatically; with braces you need `return`. A function without `return` gives `undefined`.

## Parameters

Missing arguments are `undefined` unless the parameter has a **default**. A **rest** parameter (`...items`) collects the remaining arguments into an array, and **destructuring** in the parameter list turns an options object into names.

```javascript run
function greet(name = "friend", greeting = "Hello") {
  return `${greeting}, ${name}!`;
}
console.log(greet(), greet("Sari"), greet("Budi", "Hi"));
function sum(...numbers) {
  return numbers.reduce((a, b) => a + b, 0);
}
console.log(sum(), sum(1, 2, 3), sum(...[10, 20]));
function order({ item, qty = 1, express = false }) {
  return `${qty} × ${item}${express ? " (express)" : ""}`;
}
console.log(order({ item: "tea" }), order({ item: "rice", qty: 2, express: true }));
```
```output
Hello, friend! Hello, Sari! Hi, Budi!
0 6 30
1 × tea 2 × rice (express)
```

## Scope

`let`, `const` and parameters live in the block `{ }` where they are declared. An inner function can read the names around it; the outer code cannot see inside. Shadowing (an inner name hiding an outer one) is legal but confusing.

```javascript run
const rate = 0.11;
function withTax(price) {
  const tax = price * rate;
  return price + tax;
}
console.log(withTax(10000));
{
  const rate = 0.5;
  console.log("inner rate", rate);
}
console.log("outer rate", rate);
console.log(typeof tax);
```
```output
11100
inner rate 0.5
outer rate 0.11
undefined
```

## Recursion and the call stack

Each call gets its own frame on the call stack with its own parameters. A recursive function calls itself on a smaller problem and needs a base case.

<!-- diagram: call-stack -->

```javascript run
function factorial(n) {
  if (n <= 1) return 1;
  return n * factorial(n - 1);
}
console.log(factorial(5), factorial(20), factorial(25));
const big = (n) => (n <= 1n ? 1n : n * big(n - 1n));
console.log(big(25n));
```
```output
120 2432902008176640000 1.5511210043330986e+25
15511210043330985984000000n
```

`factorial(25)` is beyond the safe integer range and loses precision; the `bigint` version is exact. Engines limit the stack depth (a few thousand frames in a worker like this one), so very deep recursion throws an error such as `RangeError: Maximum call stack size exceeded`; use a loop for long sequences.

<!-- quiz -->
1. Which function can be called before the line where it is defined?
   - [x] `function f() {}`
   - [ ] `const f = () => {}`
   - [ ] `const f = function () {}`
   > Function declarations are hoisted; `const` names are not usable before their line.
2. What does `const f = (x) => { x * 2 };` return for `f(3)`?
   - [ ] 6
   - [x] `undefined`
   - [ ] An error
   > With braces you must write `return`. Without braces, `(x) => x * 2` returns 6.
3. What is `args` in `function f(...args)` called as `f(1, 2)`?
   - [ ] `1`
   - [x] `[1, 2]`
   - [ ] `undefined`
   > A rest parameter collects the arguments into a real array.
4. Why use `bigint` for `factorial(25)`?
   - [ ] It is faster
   - [x] The result is larger than 2⁵³ and a normal number loses precision
   - [ ] Recursion requires it
   > Numbers are 64-bit floats; above `Number.MAX_SAFE_INTEGER` not every integer can be represented.
<!-- /quiz -->
