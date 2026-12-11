---
title: Functions
level: beginner
minutes: 25
summary: Parameter and return types, optional and default parameters, rest parameters, arrow functions, function types, overloads and closures.
---

## Typing a function

Parameters need types (TypeScript cannot guess what callers will pass). The return type is inferred, but writing it documents the intent and catches a wrong `return` inside the function.

<!-- diagram: call-stack -->

```typescript run
function bmi(weightKg: number, heightM: number): number {
  return weightKg / heightM ** 2;
}
console.log(bmi(60, 1.65).toFixed(1));
```
```output
22.0
```

Calls are checked against the parameter types, so passing text where a number belongs is caught before running:

```typescript run
function bmi(weightKg: number, heightM: number): number {
  return weightKg / heightM ** 2;
}
console.log(bmi("60", 1.65));
```
```output
main.ts:4:17 - error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
```

## Optional, default and rest parameters

`name?: T` makes a parameter optional (its type includes `undefined`). `name = value` gives a default, and the type is inferred from it. `...rest: T[]` collects the remaining arguments into an array.

```typescript run
function greet(name: string, greeting = "Hello", punctuation?: string): string {
  return `${greeting}, ${name}${punctuation ?? "!"}`;
}
function total(...prices: number[]): number {
  return prices.reduce((sum, p) => sum + p, 0);
}
console.log(greet("Sari"), greet("Budi", "Hi"), greet("Cici", "Hey", "?"));
console.log(total(), total(5000, 12_500, 2500));
```
```output
Hello, Sari! Hi, Budi! Hey, Cici?
0 20000
```

## Arrow functions and function types

`(a: number) => a * 2` is an arrow function. The same arrow notation, written as a type, describes a function: `(n: number) => string`. When a function is passed as an argument, its parameters get their types from the context, so no annotations are needed there.

```typescript run
type Formatter = (n: number) => string;

const rupiah: Formatter = (n) => "Rp" + n.toLocaleString("id-ID");
const percent: Formatter = (n) => `${(n * 100).toFixed(0)}%`;

function showAll(values: number[], format: Formatter): string {
  return values.map(format).join(", ");
}
console.log(showAll([15000, 250000], rupiah));
console.log(showAll([0.25, 0.5], percent));
console.log([3, 1, 2].map((n) => n * 10));
```
```output
Rp15.000, Rp250.000
25%, 50%
[ 30, 10, 20 ]
```

## void and never

A function that returns nothing has return type `void`. A function that never returns normally (it always throws, or loops forever) has return type `never`; the checker then knows that code after a call to it cannot run.

```typescript run
function log(message: string): void {
  console.log(`[log] ${message}`);
}
function fail(message: string): never {
  throw new Error(message);
}
function parsePort(text: string): number {
  const port = Number(text);
  if (!Number.isInteger(port) || port < 1 || port > 65535) fail(`bad port: ${text}`);
  return port;
}
log("starting");
console.log(parsePort("8080"));
console.log(parsePort("http"));
```
```output
[log] starting
8080
Error: bad port: http
```

## Overloads

Sometimes the result type depends on the argument type. **Overload signatures** list the allowed combinations above one implementation, and callers see only the signatures.

```typescript run
function double(x: number): number;
function double(x: string): string;
function double(x: number | string): number | string {
  return typeof x === "number" ? x * 2 : x.repeat(2);
}
const a = double(21);     // number
const b = double("ha");   // string
console.log(a.toFixed(1), b.toUpperCase());
```
```output
42.0 HAHA
```

Often a union parameter or a generic (lesson 12) is simpler than overloads; use them when callers really benefit from the precise result type.

## Closures

A function keeps access to the variables around it when it was created, even after the outer function has returned. That is how the counter below keeps its own `count`.

```typescript run
function makeCounter(start = 0): { next: () => number; reset: () => void } {
  let count = start;
  return {
    next: () => ++count,
    reset: () => { count = start; },
  };
}
const a = makeCounter();
const b = makeCounter(100);
console.log(a.next(), a.next(), b.next(), a.next());
a.reset();
console.log(a.next(), b.next());
```
```output
1 2 101 3
1 102
```

<!-- quiz -->
1. Which part of a function usually needs an explicit type?
   - [x] The parameters
   - [ ] The return value only
   - [ ] Nothing ever
   > The return type can be inferred; parameters cannot.
2. What is the type of `p` in `function f(p?: string)`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `string | null`
   > An optional parameter may be left out.
3. What return type fits a function that always throws?
   - [ ] `void`
   - [x] `never`
   - [ ] `undefined`
   > It never returns normally.
4. Why does `[1, 2].map((n) => n * 2)` need no type on `n`?
   - [ ] `n` is `any`
   - [x] Its type comes from the context: `map` on a `number[]`
   - [ ] Arrow functions are untyped
   > This is called contextual typing.
<!-- /quiz -->
