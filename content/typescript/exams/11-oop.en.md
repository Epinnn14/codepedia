---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. Which member can only be set in the constructor?
   - [x] `readonly`
   - [ ] `static`
   - [ ] `protected`
   > After construction it cannot be reassigned.
2. What does `override` add to a method?
   - [ ] It makes it private
   - [x] A check that the parent really has that method
   - [ ] It makes it static
   > A misspelt override becomes an error.
3. Who can call a `private constructor`?
   - [ ] Anyone
   - [x] Only code inside the class, such as static factories
   - [ ] Only subclasses
   > It forces use of the factory methods.
<!-- /quiz -->

<!-- task -->
## Bank account class

Implement class `Account` with a `readonly owner`, a private balance, `deposit(n)` and `withdraw(n)` that throw an `Error` with message `amount must be positive` for `n <= 0` and `insufficient funds` when the balance is too small, and a getter `balance`. Input: first line the owner, then commands `d n` / `w n`. Print the balance after each, or `error: <message>`.

```typescript starter
class Account {
  // your code here
  constructor(readonly owner: string) {}
  deposit(n: number): void {}
  withdraw(n: number): void {}
  get balance(): number {
    return 0;
  }
}

const acc = new Account(prompt() ?? "");
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, n] = line.split(" ");
  try {
    if (cmd === "d") acc.deposit(Number(n));
    else acc.withdraw(Number(n));
    console.log(`${acc.owner}: ${acc.balance}`);
  } catch (e) {
    console.log(`error: ${(e as Error).message}`);
  }
}
```

```typescript solution
class Account {
  #balance = 0;
  constructor(readonly owner: string) {}
  deposit(n: number): void {
    if (n <= 0) throw new Error("amount must be positive");
    this.#balance += n;
  }
  withdraw(n: number): void {
    if (n <= 0) throw new Error("amount must be positive");
    if (n > this.#balance) throw new Error("insufficient funds");
    this.#balance -= n;
  }
  get balance(): number {
    return this.#balance;
  }
}

const acc = new Account(prompt() ?? "");
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, n] = line.split(" ");
  try {
    if (cmd === "d") acc.deposit(Number(n));
    else acc.withdraw(Number(n));
    console.log(`${acc.owner}: ${acc.balance}`);
  } catch (e) {
    console.log(`error: ${(e as Error).message}`);
  }
}
```

```tests
in:
Nina
d 100
w 30
out:
Nina: 100
Nina: 70
---
in:
Budi
w 5
d -1
d 5
w 5
out:
error: insufficient funds
error: amount must be positive
Budi: 5
Budi: 0
---
in:
X
d 0
out:
error: amount must be positive
```

<!-- explain -->
**Theory.** The class guards its invariant (balance never negative) in one place: every change goes through methods that validate first. A getter exposes the value without allowing assignment.

**Practice.** A private field (`#balance` or `private balance`) keeps outside code from bypassing the checks. Validate the amount before the balance, so the error messages match the rules in order.
<!-- /task -->

<!-- task -->
## Employees and pay

Create an abstract class `Employee` with `name` and abstract `pay(): number`, and subclasses `Salaried(name, monthly)` and `Hourly(name, rate, hours)` where hours over 160 are paid 1.5×. Each line is `s name monthly` or `h name rate hours`. Print `name: pay` for each, then `total: <sum>`.

```typescript starter
abstract class Employee {
  constructor(readonly name: string) {}
  abstract pay(): number;
}
// your code here

const staff: Employee[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [kind, name, a, b] = line.split(" ");
}
```

```typescript solution
abstract class Employee {
  constructor(readonly name: string) {}
  abstract pay(): number;
}
class Salaried extends Employee {
  constructor(name: string, private monthly: number) {
    super(name);
  }
  pay(): number {
    return this.monthly;
  }
}
class Hourly extends Employee {
  constructor(name: string, private rate: number, private hours: number) {
    super(name);
  }
  pay(): number {
    const extra = Math.max(0, this.hours - 160);
    return this.rate * (this.hours - extra) + this.rate * 1.5 * extra;
  }
}

const staff: Employee[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [kind, name, a, b] = line.split(" ");
  staff.push(kind === "s" ? new Salaried(name, Number(a)) : new Hourly(name, Number(a), Number(b)));
}
for (const e of staff) console.log(`${e.name}: ${e.pay()}`);
console.log(`total: ${staff.reduce((sum, e) => sum + e.pay(), 0)}`);
```

```tests
in:
s Ana 8000000
h Budi 50000 100
out:
Ana: 8000000
Budi: 5000000
total: 13000000
---
in:
h Cici 40000 170
out:
Cici: 7000000
total: 7000000
---
in:
s A 1
s B 2
h C 10 160
out:
A: 1
B: 2
C: 1600
total: 1603
```

<!-- explain -->
**Theory.** The abstract class fixes the shape every employee must have; each subclass supplies its own `pay`. Code that works with `Employee[]` calls `pay()` without knowing the concrete class (polymorphism).

**Practice.** Parameter properties (`private monthly: number`) declare and assign fields in the constructor signature; `super(name)` must be called before `this` is used. Overtime is the hours above 160, never negative.
<!-- /task -->
