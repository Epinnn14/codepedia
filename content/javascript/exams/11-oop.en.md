---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. What does `new` do?
   - [ ] Copies a class
   - [x] Creates an object and runs the constructor with `this` bound to it
   - [ ] Imports a module
   > Calling a class without `new` throws a `TypeError`.
2. Where do methods of a class live?
   - [x] On the prototype, shared by all instances
   - [ ] Copied into each instance
   - [ ] In a global table
   > That is why `a.deposit === b.deposit` is true.
3. Which field is truly private?
   - [ ] `this._balance`
   - [x] `this.#balance`
   - [ ] `private balance`
   > `#` fields are enforced by the language; `_` is only a convention.
4. What does `super.speak()` call?
   - [x] The parent class’s `speak`
   - [ ] The same method again
   - [ ] A static method
   > It lets an overriding method extend the parent behaviour.
<!-- /quiz -->

<!-- task -->
## Bank account

Complete the class `Account`: `deposit(amount)` adds money; `withdraw(amount)` removes it but must throw an `Error` if the balance is too small. The program reads commands until the input ends (`deposit 100`, `withdraw 30`, `balance`) and prints the balance for `balance` and `refused` when a withdrawal fails.

```javascript starter
class Account {
  #balance = 0;
  get balance() {
    return this.#balance;
  }
  deposit(amount) {
    // your code here
  }
  withdraw(amount) {}
}

const acc = new Account();
let line;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "deposit") acc.deposit(Number(arg));
  else if (cmd === "withdraw") {
    try {
      acc.withdraw(Number(arg));
    } catch {
      console.log("refused");
    }
  } else if (cmd === "balance") console.log(acc.balance);
}
```

```javascript solution
class Account {
  #balance = 0;
  get balance() {
    return this.#balance;
  }
  deposit(amount) {
    this.#balance += amount;
  }
  withdraw(amount) {
    if (amount > this.#balance) throw new Error("insufficient funds");
    this.#balance -= amount;
  }
}

const acc = new Account();
let line;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "deposit") acc.deposit(Number(arg));
  else if (cmd === "withdraw") {
    try {
      acc.withdraw(Number(arg));
    } catch {
      console.log("refused");
    }
  } else if (cmd === "balance") console.log(acc.balance);
}
```

```tests
in:
deposit 100
withdraw 30
balance
out:
70
---
in:
withdraw 5
balance
out:
refused
0
---
in:
deposit 50
withdraw 50
balance
withdraw 1
out:
0
refused
---
in:
balance
deposit 7
deposit 8
balance
out:
0
15
```

<!-- explain -->
**Theory.** A private field (`#balance`) can only be changed through the class's methods, so the rule "never below zero" lives in one place. The getter exposes the value read-only.

**Practice.** Check before subtracting, so a refused withdrawal leaves the balance unchanged. Throwing lets the caller decide how to report the problem.
<!-- /task -->

<!-- task -->
## Rectangles

Write a class `Rectangle` with `width`, `height`, `area()`, `perimeter()` and `toString()` returning `Rectangle(WxH)`. Read `width height` lines until the input ends and print each rectangle as `Rectangle(WxH) area=A perimeter=P`, sorted by area from largest to smallest (input order on ties).

```javascript starter
class Rectangle {
  // your code here
}

const shapes = [];
let line;
while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
  console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
}
```

```javascript solution
class Rectangle {
  constructor(width, height) {
    this.width = width;
    this.height = height;
  }
  area() {
    return this.width * this.height;
  }
  perimeter() {
    return 2 * (this.width + this.height);
  }
  toString() {
    return `Rectangle(${this.width}x${this.height})`;
  }
}

const shapes = [];
let line;
while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
  console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
}
```

```tests
in:
2 3
5 5
out:
Rectangle(5x5) area=25 perimeter=20
Rectangle(2x3) area=6 perimeter=10
---
in:
1 1
out:
Rectangle(1x1) area=1 perimeter=4
---
in:
2 6
3 4
10 1
out:
Rectangle(2x6) area=12 perimeter=16
Rectangle(3x4) area=12 perimeter=14
Rectangle(10x1) area=10 perimeter=22
```

<!-- explain -->
**Theory.** A template literal calls `toString()` on an object, so `${r}` prints `Rectangle(5x5)`. Sorting in JavaScript is stable: equal areas keep their input order.

**Practice.** Compute `area()` from the fields rather than storing it, so it is never stale. `new Rectangle(...nums)` spreads the two numbers into the constructor's parameters.
<!-- /task -->
