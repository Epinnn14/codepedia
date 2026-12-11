---
title: Exam: Modules and the standard library
---

<!-- quiz -->
1. What does `import type { Item } from "./cart.js"` leave in the JavaScript output?
   - [x] Nothing
   - [ ] An import of cart.js
   - [ ] A copy of Item
   > Type-only imports are erased.
2. Which import gets a default export?
   - [x] `import Cart from "./cart.js"`
   - [ ] `import { Cart } from "./cart.js"`
   - [ ] `import type * from "./cart.js"`
   > Braces import named exports.
3. What does `"strict": true` in tsconfig enable?
   - [ ] Faster builds
   - [x] A group of important checks such as null checks
   - [ ] Minified output
   > New projects should always use it.
<!-- /quiz -->

<!-- task -->
## Currency formatter

Each line is `code amount` where code is `IDR`, `USD` or `EUR`. Format with the standard library's `Intl.NumberFormat` in locale `en-US` with style `currency`; use 0 fraction digits for IDR and 2 for the others. Print the formatted amount, or `unsupported <code>` for other codes.

```typescript starter
const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
type Code = keyof typeof DIGITS;

function format(code: Code, amount: number): string {
  // your code here
  return String(amount);
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [code, amount] = line.split(" ");
  if (code in DIGITS) console.log(format(code as Code, Number(amount)));
  else console.log(`unsupported ${code}`);
}
```

```typescript solution
const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
type Code = keyof typeof DIGITS;

function format(code: Code, amount: number): string {
  const f = new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: code,
    minimumFractionDigits: DIGITS[code],
    maximumFractionDigits: DIGITS[code],
  });
  return f.format(amount);
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [code, amount] = line.split(" ");
  if (code in DIGITS) console.log(format(code as Code, Number(amount)));
  else console.log(`unsupported ${code}`);
}
```

```tests
in:
USD 1234.5
out:
$1,234.50
---
in:
IDR 1500000
EUR 9.999
out:
IDR 1,500,000
€10.00
---
in:
JPY 100
out:
unsupported JPY
```

<!-- explain -->
**Theory.** `Intl` is part of the standard library, available everywhere without an import, and fully typed: misspelling an option such as `currency` is a compile error.

**Practice.** An `as const` object doubles as a lookup table and a source for the `Code` type (`keyof typeof DIGITS`). Set both minimum and maximum fraction digits so amounts round consistently.
<!-- /task -->

<!-- task -->
## A module in one file

Simulate a module: put the cart logic in a namespace-like object `Cart` created by an immediately-invoked function that exposes only `add(name, price, qty)`, `total()` and `count()`, keeping the item list private. Each line is `name price qty`; print `items <count>` and `total <sum>` with an 11% tax rounded to a whole number.

```typescript starter
interface CartApi {
  add(name: string, price: number, qty: number): void;
  total(): number;
  count(): number;
}

const Cart: CartApi = (() => {
  // your code here
  return { add: () => {}, total: () => 0, count: () => 0 };
})();

let line: string | null;
while ((line = prompt()) !== null) {
  const [name, price, qty] = line.split(" ");
  Cart.add(name, Number(price), Number(qty));
}
console.log(`items ${Cart.count()}`);
console.log(`total ${Cart.total()}`);
```

```typescript solution
interface CartApi {
  add(name: string, price: number, qty: number): void;
  total(): number;
  count(): number;
}

const Cart: CartApi = (() => {
  const TAX = 0.11;
  const items: { name: string; price: number; qty: number }[] = [];
  return {
    add(name, price, qty) {
      items.push({ name, price, qty });
    },
    total: () => Math.round(items.reduce((s, i) => s + i.price * i.qty, 0) * (1 + TAX)),
    count: () => items.reduce((s, i) => s + i.qty, 0),
  };
})();

let line: string | null;
while ((line = prompt()) !== null) {
  const [name, price, qty] = line.split(" ");
  Cart.add(name, Number(price), Number(qty));
}
console.log(`items ${Cart.count()}`);
console.log(`total ${Cart.total()}`);
```

```tests
in:
tea 5000 2
cake 18000 1
out:
items 3
total 31080
---
in:
rice 12345 1
out:
items 1
total 13703
---
in:
out:
items 0
total 0
```

<!-- explain -->
**Theory.** A module's job is to hide details and expose a small surface. Before ES modules, JavaScript did this with a closure in an immediately-invoked function; the variables inside stay private just like unexported names.

**Practice.** The `CartApi` interface is the "exports" list, and the checker makes sure the returned object provides it. In a real project the same code would be `cart.ts` with `export function add…`.
<!-- /task -->
