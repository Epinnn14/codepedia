---
title: Classes, structs and objects
level: intermediate
minutes: 35
summary: Classes with constructors and methods, getters and setters, private fields, static members, inheritance with extends and super, and the prototypes underneath.
---

## A class is a blueprint

A **class** describes the data (fields) and behaviour (methods) of a kind of object. `new` creates an **instance** and runs the `constructor`; inside methods, `this` is the object the method was called on.

<!-- diagram: class-instances -->

```javascript run
class Account {
  constructor(owner, balance = 0) {
    this.owner = owner;
    this.balance = balance;
  }
  deposit(amount) {
    this.balance += amount;
    return this;
  }
  describe() {
    return `${this.owner}: ${this.balance.toLocaleString("en-US")}`;
  }
}
const a = new Account("Nina", 50000);
const b = new Account("Omar");
a.deposit(25000);
console.log(a.describe());
console.log(b.describe(), b instanceof Account);
console.log(a);
```
```output
Nina: 75,000
Omar: 0 true
Account { owner: 'Nina', balance: 75000 }
```

Returning `this` from a method allows chaining (`a.deposit(5).deposit(10)`).

## Private fields, getters and setters

Fields whose names start with `#` are truly private: code outside the class cannot read them. A **getter** looks like a property but runs code; a **setter** can validate assignments.

```javascript run
class Temperature {
  #celsius = 0;
  static #count = 0;
  constructor(c) {
    this.celsius = c;
    Temperature.#count++;
  }
  get celsius() {
    return this.#celsius;
  }
  set celsius(value) {
    if (value < -273.15) throw new RangeError("below absolute zero");
    this.#celsius = value;
  }
  get fahrenheit() {
    return this.#celsius * 9 / 5 + 32;
  }
  static get created() {
    return Temperature.#count;
  }
}
const t = new Temperature(25);
t.celsius = 30;
console.log(t.celsius, t.fahrenheit, Temperature.created);
console.log(Object.keys(t), t.secret);
t.celsius = -300;
```
```output
30 86 1
[] undefined
RangeError: below absolute zero
    at main.js:12:32
```

`static` members belong to the class itself, not to instances. The last line shows a setter refusing a bad value.

## Inheritance

`extends` creates a subclass that inherits methods. The subclass constructor must call `super(...)` before using `this`, and a method can call the parent version with `super.method()`.

```javascript run
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    return `${this.name} makes a sound`;
  }
  toString() {
    return `${this.constructor.name}(${this.name})`;
  }
}
class Dog extends Animal {
  constructor(name, breed) {
    super(name);
    this.breed = breed;
  }
  speak() {
    return `${super.speak()}: woof`;
  }
}
const pets = [new Animal("Generic"), new Dog("Rex", "corgi")];
for (const p of pets) console.log(p.speak(), String(p));
console.log(pets[1] instanceof Animal, Object.getPrototypeOf(Dog) === Animal);
```
```output
Generic makes a sound Animal(Generic)
Rex makes a sound: woof Dog(Rex)
true true
```

## Prototypes underneath

Classes are syntax over **prototypes**: each object has a hidden link to another object, and a property not found on the object is looked up along that chain. Methods live once on the prototype and are shared by every instance.

```javascript run
class Point {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }
  length() {
    return Math.hypot(this.x, this.y);
  }
}
const p = new Point(3, 4);
const q = new Point(6, 8);
console.log(Object.keys(p), p.length(), q.length());
console.log(p.length === q.length, Object.getPrototypeOf(p) === Point.prototype);
console.log(Object.hasOwn(p, "length"), "length" in p);
```
```output
[ 'x', 'y' ] 5 10
true true
false true
```

For simple data you do not always need a class: an object literal `{ x: 3, y: 4 }` and a few functions are often enough. Reach for a class when objects carry behaviour and rules (like "never below absolute zero").

<!-- quiz -->
1. What must a subclass constructor do before using `this`?
   - [ ] Nothing
   - [x] Call `super(...)`
   - [ ] Call `new`
   > Until the parent constructor runs, `this` does not exist and using it throws a `ReferenceError`.
2. Where is a method defined in a class stored?
   - [ ] Copied into every instance
   - [x] Once, on the prototype, shared by all instances
   - [ ] In a global variable
   > `p.length === q.length` is true because both read the same function from `Point.prototype`.
3. What makes a field private?
   - [ ] Starting its name with `_`
   - [x] Starting its name with `#`
   - [ ] Declaring it with `const`
   > `_name` is only a convention; `#name` is enforced by the language.
4. What does a getter let you write?
   - [x] `t.fahrenheit` without brackets, running code
   - [ ] Faster loops
   - [ ] Private methods only
   > Getters compute a value on access, so it is never out of date.
<!-- /quiz -->
