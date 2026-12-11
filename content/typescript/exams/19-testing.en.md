---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. What does `@ts-expect-error` do when the next line has no error?
   - [ ] Nothing
   - [x] Reports an unused directive error
   - [ ] Deletes the line
   > That is how it tests that wrong code is rejected.
2. Which runner is the usual choice in a Vite project?
   - [x] Vitest
   - [ ] JUnit
   - [ ] pytest
   > It shares Vite’s configuration.
3. Why pass the current time into a function instead of calling `new Date()` inside?
   - [ ] Dates are slow
   - [x] Tests can supply fixed times and get repeatable results
   - [ ] TypeScript requires it
   > Pure functions are easy to test.
<!-- /quiz -->

<!-- task -->
## Make the tests pass

The starter contains a small test harness and a buggy `slugify`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `slugify`; the program prints the harness results, then the slug of each input line.

```typescript starter
function slugify(title: string): string {
  // your code here
  return title.toLowerCase().replaceAll(" ", "-");
}

const cases: [string, string][] = [
  ["Hello World", "hello-world"],
  ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
  ["!!!", ""],
];
let failed = 0;
for (const [input, expected] of cases) {
  const actual = slugify(input);
  if (actual !== expected) {
    failed++;
    console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
  }
}
console.log(failed ? `${failed} failed` : "all tests pass");
let line: string | null;
while ((line = prompt()) !== null) console.log(slugify(line));
```

```typescript solution
function slugify(title: string): string {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

const cases: [string, string][] = [
  ["Hello World", "hello-world"],
  ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
  ["!!!", ""],
];
let failed = 0;
for (const [input, expected] of cases) {
  const actual = slugify(input);
  if (actual !== expected) {
    failed++;
    console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
  }
}
console.log(failed ? `${failed} failed` : "all tests pass");
let line: string | null;
while ((line = prompt()) !== null) console.log(slugify(line));
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Theory.** Table-driven tests list input and expected output together; the harness compares each and reports all failures, not just the first. The edge cases (spaces at the ends, punctuation, nothing left) are where naive code breaks.

**Practice.** `/[^a-z0-9]+/g` replaces each run of unwanted characters with one `-`, then `/^-+|-+$/g` trims dashes at both ends. Run the tests after each change until they all pass.
<!-- /task -->

<!-- task -->
## Testable time

Write `isOpen(day: number, minutes: number): boolean` for a shop open Monday to Friday (days 1–5) from 08:00 to 17:00 and Saturday (6) from 09:00 to 13:00, closed Sunday (0); closing time itself is closed. Each line is `day HH:MM`; print `open` or `closed`.

```typescript starter
function isOpen(day: number, minutes: number): boolean {
  // your code here
  return false;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [day, time] = line.split(" ");
  const [h, m] = time.split(":").map(Number);
  console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
}
```

```typescript solution
const HOURS: Record<number, [open: number, close: number] | undefined> = {
  1: [480, 1020], 2: [480, 1020], 3: [480, 1020], 4: [480, 1020], 5: [480, 1020],
  6: [540, 780],
};

function isOpen(day: number, minutes: number): boolean {
  const hours = HOURS[day];
  if (!hours) return false;
  const [open, close] = hours;
  return minutes >= open && minutes < close;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [day, time] = line.split(" ");
  const [h, m] = time.split(":").map(Number);
  console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
}
```

```tests
in:
1 08:00
out:
open
---
in:
5 16:59
5 17:00
6 12:30
6 13:00
out:
open
closed
open
closed
---
in:
0 10:00
3 07:59
6 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Theory.** Because the day and time are parameters, the function is pure: the same input always gives the same answer, so tests can check Sunday or 16:59 at any moment instead of waiting for the real clock.

**Practice.** Convert times to minutes and use half-open ranges (`open <= t < close`). A table of opening hours is easier to read and change than a chain of `if`s; `undefined` marks closed days.
<!-- /task -->
