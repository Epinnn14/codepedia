---
title: Exam: Functions
---

<!-- quiz -->
1. Which signature has an optional second parameter?
   - [ ] `f(a: number, b: number)`
   - [x] `f(a: number, b?: number)`
   - [ ] `f(a?: number, b: number)`
   > Optional parameters must come after required ones.
2. What is the type `(n: number) => string`?
   - [ ] An arrow function call
   - [x] The type of a function from number to string
   - [ ] A generic
   > Function types use arrow notation.
3. What keeps `count` alive after `makeCounter()` returns?
   - [ ] A global variable
   - [x] The closure of the returned function
   - [ ] `static`
   > Inner functions keep their surrounding variables.
<!-- /quiz -->

<!-- task -->
## Format with a function

The first line names a format (`rupiah`, `percent` or `plain`), the following lines hold numbers. Write three functions of type `Formatter = (n: number) => string` and `formatAll(values, f)`. Rupiah: `Rp` + the number with dots for thousands (`id-ID`), percent: the number × 100 with no decimals plus `%`, plain: the number as is. Print one formatted value per line.

```typescript starter
type Formatter = (n: number) => string;

const formats: Record<string, Formatter> = {
  // your code here
};

function formatAll(values: number[], f: Formatter): string[] {
  return [];
}

const name = prompt() ?? "plain";
const values: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) values.push(Number(line));
for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
```

```typescript solution
type Formatter = (n: number) => string;

const formats: Record<string, Formatter> = {
  rupiah: (n) => "Rp" + n.toLocaleString("id-ID"),
  percent: (n) => `${(n * 100).toFixed(0)}%`,
  plain: (n) => String(n),
};

function formatAll(values: number[], f: Formatter): string[] {
  return values.map((v) => f(v));
}

const name = prompt() ?? "plain";
const values: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) values.push(Number(line));
for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
```

```tests
in:
rupiah
15000
1250000
out:
Rp15.000
Rp1.250.000
---
in:
percent
0.25
1
out:
25%
100%
---
in:
plain
3.5
out:
3.5
```

<!-- explain -->
**Theory.** A function type names a "shape" of function; any function with that shape fits. Inside the object, the arrows get their parameter types from `Formatter`, so `n` needs no annotation.

**Practice.** `formatAll` takes the formatter as a parameter, which keeps it reusable. Write `values.map((v) => f(v))` rather than `values.map(f)`, because `map` also passes an index and the array.
<!-- /task -->

<!-- task -->
## Running totals

Write `makeAccount(start = 0)` returning an object with `deposit(n)`, `withdraw(n)` and `balance()`. `withdraw` returns `false` (and changes nothing) when the balance is too small. The first input line is the starting balance; each further line is `d <n>` or `w <n>`. After each command print the balance, or `refused` for a refused withdrawal.

```typescript starter
type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

function makeAccount(start = 0): Account {
  // your code here
  return { deposit: () => {}, withdraw: () => false, balance: () => 0 };
}

const account = makeAccount(Number(prompt()));
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, amount] = line.split(" ");
  if (cmd === "d") {
    account.deposit(Number(amount));
    console.log(account.balance());
  } else if (!account.withdraw(Number(amount))) console.log("refused");
  else console.log(account.balance());
}
```

```typescript solution
type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

function makeAccount(start = 0): Account {
  let balance = start;
  return {
    deposit(n) { balance += n; },
    withdraw(n) {
      if (n > balance) return false;
      balance -= n;
      return true;
    },
    balance: () => balance,
  };
}

const account = makeAccount(Number(prompt()));
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, amount] = line.split(" ");
  if (cmd === "d") {
    account.deposit(Number(amount));
    console.log(account.balance());
  } else if (!account.withdraw(Number(amount))) console.log("refused");
  else console.log(account.balance());
}
```

```tests
in:
100
d 50
w 30
out:
150
120
---
in:
0
w 1
d 5
w 5
out:
refused
5
0
---
in:
10
w 10
w 1
out:
0
refused
```

<!-- explain -->
**Theory.** `balance` lives in the closure of the returned methods: nothing outside can change it except through `deposit` and `withdraw`, which is real encapsulation without a class.

**Practice.** Check before changing state, so a refused withdrawal leaves the balance untouched. The `Account` type documents the object's shape and checks every method you return.
<!-- /task -->
