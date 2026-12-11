---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: interface versus type, implements, optional and readonly members, generic functions and types, constraints with extends, keyof, and the built-in utility types.
---

## Interfaces

An `interface` names the shape of an object: its properties and methods. A class can promise to match it with `implements`, but any object with the right shape fits, class or not. `type` aliases can describe the same shapes; the difference is small:

- `interface` can be extended with `extends` and **merged** (declaring it twice adds members), which libraries use.
- `type` can also name unions, tuples, functions and computed types.

A common rule: `interface` for object shapes, `type` for everything else.

```typescript run
interface Shape {
  readonly name: string;
  area(): number;
  perimeter?(): number;   // optional method
}

class Rect implements Shape {
  readonly name = "rect";
  constructor(private w: number, private h: number) {}
  area() { return this.w * this.h; }
  perimeter() { return 2 * (this.w + this.h); }
}

const circle: Shape = { name: "circle", area: () => Math.PI };   // no class needed

function report(s: Shape): string {
  const p = s.perimeter?.();
  return `${s.name}: area ${s.area().toFixed(2)}${p === undefined ? "" : `, perimeter ${p}`}`;
}
console.log(report(new Rect(2, 3)));
console.log(report(circle));
```
```output
rect: area 6.00, perimeter 10
circle: area 3.14
```

```typescript run
interface Named { name: string }
interface Employee extends Named { salary: number }

class Intern implements Employee {
  name = "Eka";
}
```
```output
main.ts:4:7 - error TS2420: Class 'Intern' incorrectly implements interface 'Employee'.
  Property 'salary' is missing in type 'Intern' but required in type 'Employee'.
```

The error says exactly what is missing. `implements` is optional, but it moves the error to the class instead of to the place where the object is used.

## Generic functions

A **type parameter** `<T>` lets one function work with many types while keeping them connected: `first<T>(items: T[]): T | undefined` returns the same type its array holds. Callers rarely write `<T>`; it is inferred from the arguments.

```typescript run
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function pair<A, B>(a: A, b: B): [A, B] {
  return [a, b];
}
const n = first([3, 4]);          // number | undefined
const s = first(["a", "b"]);      // string | undefined
const p = pair("age", 30);        // [string, number]
console.log(n, s?.toUpperCase(), p, first([]));
```
```output
3 A [ 'age', 30 ] undefined
```

## Constraints

`<T extends Something>` limits what `T` can be, so the function may use what `Something` guarantees. `keyof T` is the union of `T`'s property names, and `T[K]` is the type of property `K`; together they type-check property access by name.

```typescript run
function longest<T extends { length: number }>(a: T, b: T): T {
  return b.length > a.length ? b : a;
}
function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

type User = { name: string; age: number };
const users: User[] = [{ name: "Ana", age: 31 }, { name: "Budi", age: 24 }];
console.log(longest("kiwi", "banana"), longest([1, 2], [1, 2, 3]));
console.log(pluck(users, "name"), pluck(users, "age"));
```
```output
banana [ 1, 2, 3 ]
[ 'Ana', 'Budi' ] [ 31, 24 ]
```

Asking for a property that does not exist is caught, because `"email"` is not in `keyof User`:

```typescript run
function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}
const users = [{ name: "Ana", age: 31 }];
console.log(pluck(users, "email"));
```
```output
main.ts:5:26 - error TS2345: Argument of type '"email"' is not assignable to parameter of type '"name" | "age"'.
```

## Generic types and classes

Types and classes take type parameters too. `Result<T>` below is a discriminated union that holds either a value or an error message; `Stack<T>` is a small typed container.

```typescript run
type Result<T> = { ok: true; value: T } | { ok: false; error: string };

function parseAge(text: string): Result<number> {
  const n = Number(text);
  return Number.isInteger(n) && n >= 0 ? { ok: true, value: n } : { ok: false, error: `"${text}" is not an age` };
}

class Stack<T> {
  private items: T[] = [];
  push(item: T): void { this.items.push(item); }
  pop(): T | undefined { return this.items.pop(); }
  get size(): number { return this.items.length; }
}

for (const text of ["42", "-1"]) {
  const r = parseAge(text);
  console.log(r.ok ? `age ${r.value}` : `error: ${r.error}`);
}
const stack = new Stack<string>();
stack.push("a");
stack.push("b");
console.log(stack.pop(), stack.size);
```
```output
age 42
error: "-1" is not an age
b 1
```

## Utility types

The standard library includes generic types that transform other types. The most used:

| Type | Meaning |
| --- | --- |
| `Partial<T>` | every property optional (for updates) |
| `Required<T>` | every property required |
| `Readonly<T>` | every property readonly |
| `Pick<T, "a" \| "b">`, `Omit<T, "a">` | keep or drop some properties |
| `Record<K, V>` | an object with keys `K` and values `V` |
| `ReturnType<typeof f>`, `Parameters<typeof f>` | a function's result or parameter types |
| `NonNullable<T>` | `T` without `null` and `undefined` |

```typescript run
interface Product {
  id: number;
  name: string;
  price: number;
  stock: number;
}
type ProductUpdate = Partial<Omit<Product, "id">>;
type Summary = Pick<Product, "name" | "price">;

function update(p: Product, changes: ProductUpdate): Product {
  return { ...p, ...changes };
}
const tea: Product = { id: 1, name: "tea", price: 5000, stock: 10 };
const cheaper = update(tea, { price: 4500 });
const summary: Summary = { name: cheaper.name, price: cheaper.price };
console.log(cheaper, summary);
```
```output
{ id: 1, name: 'tea', price: 4500, stock: 10 } { name: 'tea', price: 4500 }
```

<!-- quiz -->
1. Must a class say `implements Shape` to be used where a `Shape` is expected?
   - [ ] Yes
   - [x] No, having the right shape is enough
   - [ ] Only for abstract classes
   > `implements` only asks the checker to verify the class early.
2. What does `<T extends { length: number }>` allow inside the function?
   - [x] Using `.length` on values of type `T`
   - [ ] Only strings
   - [ ] Changing `T` at run time
   > The constraint guarantees the property exists.
3. What is `keyof { name: string; age: number }`?
   - [ ] `string`
   - [x] `"name" | "age"`
   - [ ] `string | number`
   > It is the union of property names.
4. Which type makes every property of `Product` optional?
   - [ ] `Readonly<Product>`
   - [x] `Partial<Product>`
   - [ ] `Pick<Product>`
   > Useful for "update some fields" objects.
<!-- /quiz -->
