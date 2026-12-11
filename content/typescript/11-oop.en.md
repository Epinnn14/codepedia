---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Object types, classes with typed fields, parameter properties, public, private and #private, readonly, getters, inheritance, abstract classes and static members.
---

## Plain objects with a type

Many TypeScript programs need no classes at all: an object type describes the data and functions work on it. This is the closest thing to a **struct**. The checker compares objects by **shape** (structural typing): any object with the right properties fits, whatever created it.

<!-- diagram: class-instances -->

```typescript run
type Point = { readonly x: number; readonly y: number };

function distance(a: Point, b: Point): number {
  return Math.hypot(a.x - b.x, a.y - b.y);
}
const origin: Point = { x: 0, y: 0 };
const p = { x: 3, y: 4, label: "P" };   // extra property is fine when passed along
console.log(distance(origin, p));
```
```output
5
```

```typescript run
type Point = { readonly x: number; readonly y: number };
const origin: Point = { x: 0, y: 0 };
origin.x = 5;
```
```output
main.ts:3:8 - error TS2540: Cannot assign to 'x' because it is a read-only property.
```

## Classes

A class bundles data with the methods that work on it, and can enforce rules in its constructor. Fields are declared with types. **Parameter properties** (`constructor(private balance: number)`) declare and assign a field in one go.

```typescript run
class Account {
  readonly owner: string;
  private balance: number;

  constructor(owner: string, balance = 0) {
    if (balance < 0) throw new Error("balance cannot be negative");
    this.owner = owner;
    this.balance = balance;
  }

  deposit(amount: number): void {
    if (amount <= 0) throw new Error("amount must be positive");
    this.balance += amount;
  }

  get current(): number {
    return this.balance;
  }
}

const a = new Account("Nina", 50_000);
a.deposit(25_000);
console.log(a.owner, a.current);
console.log(a);
```
```output
Nina 75000
Account { owner: 'Nina', balance: 75000 }
```

## Access modifiers

- `public` (the default): anyone can use it.
- `protected`: the class and its subclasses.
- `private`: only this class, **checked at compile time only**; at run time the field is an ordinary property.
- `#name`: JavaScript's own private field, enforced at run time as well.
- `readonly`: can be set in the constructor, never afterwards.

`private` is fine for most code; use `#` when the privacy must hold at run time too (for example in a library).

```typescript run
class Counter {
  #count = 0;
  constructor(public readonly name: string, private step = 1) {}
  tick(): number {
    this.#count += this.step;
    return this.#count;
  }
}
const c = new Counter("visits", 2);
c.tick();
console.log(c.name, c.tick());
```
```output
visits 4
```

```typescript run
class Counter {
  constructor(public readonly name: string, private step = 1) {}
}
const c = new Counter("visits", 2);
console.log(c.step);
```
```output
main.ts:5:15 - error TS2341: Property 'step' is private and only accessible within class 'Counter'.
```

## Inheritance and abstract classes

`extends` builds on another class; `super(...)` calls its constructor and `override` marks a method that replaces the parent's (the checker then complains if the parent has no such method). An `abstract` class cannot be created directly and can declare methods that subclasses must provide.

```typescript run
abstract class Shape {
  constructor(readonly name: string) {}
  abstract area(): number;
  describe(): string {
    return `${this.name} with area ${this.area().toFixed(2)}`;
  }
}

class Circle extends Shape {
  constructor(private radius: number) {
    super("circle");
  }
  area(): number {
    return Math.PI * this.radius ** 2;
  }
}

class Square extends Shape {
  constructor(private side: number) {
    super("square");
  }
  area(): number {
    return this.side ** 2;
  }
  override describe(): string {
    return `${super.describe()} (side ${this.side})`;
  }
}

const shapes: Shape[] = [new Circle(1), new Square(3)];
for (const s of shapes) console.log(s.describe());
```
```output
circle with area 3.14
square with area 9.00 (side 3)
```

## Static members

`static` fields and methods belong to the class itself, not to instances: counters shared by all objects, or factory functions such as `Temperature.fromFahrenheit`.

```typescript run
class Temperature {
  static created = 0;
  private constructor(readonly celsius: number) {
    Temperature.created++;
  }
  static fromCelsius(c: number): Temperature {
    return new Temperature(c);
  }
  static fromFahrenheit(f: number): Temperature {
    return new Temperature(((f - 32) * 5) / 9);
  }
  toString(): string {
    return `${this.celsius.toFixed(1)}°C`;
  }
}
const temps = [Temperature.fromCelsius(30), Temperature.fromFahrenheit(98.6)];
console.log(temps.join(", "), Temperature.created);
```
```output
30.0°C, 37.0°C 2
```

A `private constructor` forces callers to use the factory methods. `toString` is what `join` and template literals call to turn the object into text.

<!-- quiz -->
1. Does `{ x: 1, y: 2, label: "P" }` fit the type `{ x: number; y: number }` when passed from a variable?
   - [ ] No, extra properties are never allowed
   - [x] Yes, typing is structural: it has the needed properties
   - [ ] Only with a cast
   > Excess properties are only flagged for object literals written directly in place.
2. What is the difference between `private x` and `#x`?
   - [ ] None
   - [x] `private` is checked only at compile time; `#x` is private at run time too
   - [ ] `#x` is public
   > `#` fields are a JavaScript feature.
3. What does `constructor(private side: number) {}` do?
   - [x] Declares a private field `side` and assigns the argument to it
   - [ ] Nothing; the body is empty
   - [ ] Makes the constructor private
   > This shorthand is called a parameter property.
4. What can you not do with an abstract class?
   - [ ] Extend it
   - [x] Create it directly with `new`
   - [ ] Give it normal methods
   > Subclasses that implement the abstract methods can be created.
<!-- /quiz -->
