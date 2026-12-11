---
title: Exam: Testing
---

<!-- quiz -->
1. What does `console.assert(1 === 2, "math")` do?
   - [ ] Throws
   - [x] Reports "Assertion failed: math" and continues
   - [ ] Nothing
   > It only reports; `assert` from `node:assert` throws.
2. How do you run tests written with `node:test`?
   - [x] `node --test`
   - [ ] `npm test-runner`
   - [ ] `node test.js --assert`
   > It finds test files and runs them.
3. Why pass dependencies such as the clock into a function?
   - [ ] Speed
   - [x] So tests can control them and get repeatable results
   - [ ] It is required by JavaScript
   > Fakes replace what you cannot control.
4. Which framework is common in projects built with Vite?
   - [x] Vitest
   - [ ] JUnit
   - [ ] pytest
   > Vitest shares Vite’s configuration; Jest is common in older projects.
<!-- /quiz -->

<!-- task -->
## Make the tests pass

The starter has a buggy `slugify(title)` and tests. A slug is the title in lower case, with every run of characters that are not `a`–`z` or `0`–`9` replaced by one `-`, and no `-` at either end. Fix it so the tests pass; the program then prints `all tests pass` and the slug of the input line.

```javascript starter
function slugify(title) {
  // your code here
  return title.toLowerCase().replaceAll(" ", "-");
}

function check(actual, expected) {
  if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
}
check(slugify("Hello World"), "hello-world");
check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
check(slugify("a--b"), "a-b");
check(slugify("!!!"), "");
console.log("all tests pass");
console.log(slugify(prompt()));
```

```javascript solution
function slugify(title) {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

function check(actual, expected) {
  if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
}
check(slugify("Hello World"), "hello-world");
check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
check(slugify("a--b"), "a-b");
check(slugify("!!!"), "");
console.log("all tests pass");
console.log(slugify(prompt()));
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
?! ?!
out:
all tests pass
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Theory.** Each `check` line states one expected behaviour; when one throws, its message shows both values. The edge cases (leading spaces, punctuation, repeated separators, nothing left) are exactly where a one-line version breaks.

**Practice.** `/[^a-z0-9]+/g` matches each run of unwanted characters and replaces it with one `-`; `/^-+|-+$/g` trims dashes at both ends. `é` is not in `a`–`z`, so it acts as a separator; supporting accents would be a new requirement with new tests.
<!-- /task -->

<!-- task -->
## Test with a fake clock

`greeting(hours, minutes)` must return `Good morning` from 05:00 to 11:59, `Good afternoon` from 12:00 to 17:59 and `Good evening` otherwise. It takes the time as parameters, so it can be tested without the real clock. Implement it; the program reads `HH:MM` lines and prints the greeting for each.

```javascript starter
function greeting(hours, minutes) {
  // your code here
  return "";
}

let line;
while ((line = prompt()) !== null) {
  const [h, m] = line.split(":").map(Number);
  console.log(greeting(h, m));
}
```

```javascript solution
function greeting(hours, minutes) {
  const t = hours * 60 + minutes;
  if (t >= 5 * 60 && t < 12 * 60) return "Good morning";
  if (t >= 12 * 60 && t < 18 * 60) return "Good afternoon";
  return "Good evening";
}

let line;
while ((line = prompt()) !== null) {
  const [h, m] = line.split(":").map(Number);
  console.log(greeting(h, m));
}
```

```tests
in:
07:30
out:
Good morning
---
in:
11:59
12:00
17:59
18:00
out:
Good morning
Good afternoon
Good afternoon
Good evening
---
in:
04:59
05:00
00:00
out:
Good evening
Good morning
Good evening
```

<!-- explain -->
**Theory.** A function that calls `new Date()` itself gives a different answer every run; taking the time as input makes it a pure function that tests can drive with any value.

**Practice.** Convert to minutes since midnight and use half-open ranges (`start <= t < end`), so 11:59 and 12:00 land on the correct sides with no gap or overlap.
<!-- /task -->
