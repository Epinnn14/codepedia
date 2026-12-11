---
title: Exam: Functional style and iterators
---

<!-- quiz -->
1. What does `[1, 2, 3].map((n) => n * 2)` return?
   - [x] `[2, 4, 6]` as a new array
   - [ ] Nothing; it changes the array
   - [ ] `12`
   > `map` never changes the original.
2. What type is `function* gen(): Generator<number>`’s output when spread: `[...gen()]`?
   - [x] `number[]`
   - [ ] `Generator[]`
   - [ ] `any[]`
   > Spreading collects the yielded values.
3. Why can `naturals().map(…).take(3)` work on an endless generator?
   - [ ] It computes everything first
   - [x] Iterator helpers are lazy and stop after 3 results
   - [ ] It cannot
   > Values are produced on demand.
<!-- /quiz -->

<!-- task -->
## Sales pipeline

Each line is `region product amount`. Without loops, compute per region the total of amounts of at least 100, and print `region total` for regions with a positive total, highest first (A to Z on ties). Use `filter`, `reduce` and `toSorted`.

```typescript starter
type Sale = { region: string; product: string; amount: number };
const sales: Sale[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [region, product, amount] = line.split(" ");
  sales.push({ region, product, amount: Number(amount) });
}
// your code here
```

```typescript solution
type Sale = { region: string; product: string; amount: number };
const sales: Sale[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [region, product, amount] = line.split(" ");
  sales.push({ region, product, amount: Number(amount) });
}
const totals = sales
  .filter((s) => s.amount >= 100)
  .reduce<Record<string, number>>((acc, s) => ({ ...acc, [s.region]: (acc[s.region] ?? 0) + s.amount }), {});
Object.entries(totals)
  .toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
  .forEach(([region, total]) => console.log(region, total));
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Theory.** A pipeline states what to compute rather than how to loop: keep the big sales, sum them per region, sort. `reduce<Record<string, number>>` gives the empty accumulator a type.

**Practice.** Filtering first means regions with only small sales never appear, so no extra "positive total" check is needed. `Object.entries` turns the record into `[region, total]` tuples for sorting.
<!-- /task -->

<!-- task -->
## Lazy primes

Write a generator `primes(): Generator<number>` yielding 2, 3, 5, 7, … forever. The input line holds `skip take`: print the primes after skipping the first `skip`, taking `take` of them, on one line separated by spaces. Use iterator helpers (`drop`, `take`, `toArray`).

```typescript starter
function* primes(): Generator<number> {
  // your code here
}

const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
console.log(primes().drop(skip).take(take).toArray().join(" "));
```

```typescript solution
function* primes(): Generator<number> {
  const found: number[] = [];
  for (let n = 2; ; n++) {
    if (found.every((p) => p * p > n || n % p !== 0)) {
      found.push(n);
      yield n;
    }
  }
}

const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
console.log(primes().drop(skip).take(take).toArray().join(" "));
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Theory.** A generator yields values only when asked, so an endless loop inside it is fine. Iterator helpers are lazy too: `drop` and `take` pull exactly the values they need.

**Practice.** Test `n` against the primes found so far, stopping once `p * p > n` (no larger divisor can exist). `every` stops at the first failing prime.
<!-- /task -->
