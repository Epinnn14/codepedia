---
title: Exam: Functional tools
---

<!-- quiz -->
1. What does `[1, 2, 3, 4].filter((x) => x % 2).map((x) => x * 10)` return?
   - [ ] `[20, 40]`
   - [x] `[10, 30]`
   - [ ] `[10, 20, 30, 40]`
   > `x % 2` is 1 (truthy) for odd numbers, which are kept and multiplied.
2. What does a closure capture?
   - [ ] Copies of values
   - [x] The variables themselves
   - [ ] Only constants
   > That is why a closure sees later changes to a captured `let`.
3. What does `function*` declare?
   - [ ] An async function
   - [x] A generator
   - [ ] A pointer
   > Generators yield values lazily.
4. Why pass an initial value to `reduce`?
   - [ ] It is optional decoration
   - [x] Without it, an empty array throws a `TypeError`
   - [ ] It makes `reduce` lazy
   > `[].reduce((a, b) => a + b)` throws; with `, 0` it returns 0.
<!-- /quiz -->

<!-- task -->
## Sort people

Each line holds `name age`. Print the people sorted by age from oldest to youngest (A to Z on ties) as `name (age)`, then the names of everyone under 18 in input order, separated by `, ` (or `-` if none). Use `toSorted`, `filter` and `map`.

```javascript starter
const people = [];
let line;
while ((line = prompt()) !== null) {
  const [name, age] = line.split(" ");
  people.push({ name, age: Number(age) });
}
// your code here
```

```javascript solution
const people = [];
let line;
while ((line = prompt()) !== null) {
  const [name, age] = line.split(" ");
  people.push({ name, age: Number(age) });
}
for (const p of people.toSorted((a, b) => b.age - a.age || a.name.localeCompare(b.name))) {
  console.log(`${p.name} (${p.age})`);
}
const young = people.filter((p) => p.age < 18).map((p) => p.name);
console.log(young.join(", ") || "-");
```

```tests
in:
Rina 17
Andi 30
Budi 30
Cici 9
out:
Andi (30)
Budi (30)
Rina (17)
Cici (9)
Rina, Cici
---
in:
Sam 40
out:
Sam (40)
-
---
in:
b 1
a 1
out:
a (1)
b (1)
b, a
```

<!-- explain -->
**Theory.** A compare function can combine keys: `b.age - a.age` sorts by age descending, and `|| a.name.localeCompare(b.name)` breaks ties by name. `filter` then `map` reads as "who, then what".

**Practice.** `toSorted` leaves `people` in input order, so the under-18 list keeps the original order without extra work. `join` of an empty array is `""`, which `||` turns into `-`.
<!-- /task -->

<!-- task -->
## Fibonacci generator

Write a generator `fib()` that yields 0, 1, 1, 2, 3, 5, … forever, and a generator `take(it, n)` that yields the first `n` values. Read `n`, print the first `n` Fibonacci numbers on one line, then the sum of the even ones among them.

```javascript starter
function* fib() {
  // your code here
}
function* take(it, n) {
}

const n = Number(prompt());
const first = [...take(fib(), n)];
console.log(first.join(" "));
console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
```

```javascript solution
function* fib() {
  let [a, b] = [0, 1];
  while (true) {
    yield a;
    [a, b] = [b, a + b];
  }
}
function* take(it, n) {
  if (n <= 0) return;
  for (const x of it) {
    yield x;
    if (--n === 0) return;
  }
}

const n = Number(prompt());
const first = [...take(fib(), n)];
console.log(first.join(" "));
console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
```

```tests
in:
7
out:
0 1 1 2 3 5 8
10
---
in:
1
out:
0
0
---
in:
12
out:
0 1 1 2 3 5 8 13 21 34 55 89
44
---
in:
0
out:

0
```

<!-- explain -->
**Theory.** A generator pauses at each `yield`; an infinite one is safe because values are computed only on request. `take` stops asking after `n` values, and returning from `take` also closes the inner generator.

**Practice.** Update both numbers at once with destructuring (`[a, b] = [b, a + b]`); two separate assignments would use the new `a`. Handle `n = 0` before the loop, or `take` would yield one value.
<!-- /task -->
