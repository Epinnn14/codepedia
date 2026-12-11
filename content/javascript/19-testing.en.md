---
title: Testing
level: advanced
minutes: 35
summary: console.assert and a tiny test runner, choosing test cases, node:test and Vitest, testing async code, and replacing dependencies with fakes.
---

## Why test

A test runs your code with known input and checks the result. Tests catch mistakes when you make them, let you change code safely, and document what a function is meant to do.

## console.assert and a tiny runner

`console.assert(condition, message)` reports only when the condition is false, and keeps going. A small runner that collects named tests and counts results is the idea behind every test framework.

```javascript run
function discount(price, percent) {
  if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
  return Math.trunc(price * (100 - percent) / 100);
}
console.assert(discount(200000, 25) === 150000, "typical case");
console.assert(discount(999, 50) === 500, "rounds half up");
const tests = [];
const test = (name, fn) => tests.push({ name, fn });
const expectEqual = (actual, expected) => {
  if (actual !== expected) throw new Error(`expected ${expected}, got ${actual}`);
};
test("typical", () => expectEqual(discount(200000, 25), 150000));
test("no discount", () => expectEqual(discount(200000, 0), 200000));
test("rounds half up", () => expectEqual(discount(999, 50), 500));
test("rejects 120%", () => {
  try {
    discount(100, 120);
  } catch (err) {
    if (err instanceof RangeError) return;
  }
  throw new Error("expected RangeError");
});
let failed = 0;
for (const t of tests) {
  try {
    t.fn();
    console.log("PASS", t.name);
  } catch (err) {
    failed++;
    console.log("FAIL", t.name, "-", err.message);
  }
}
console.log(`${tests.length - failed} passed, ${failed} failed`);
```
```output
PASS typical
PASS no discount
FAIL rounds half up - expected 500, got 499
PASS rejects 120%
3 passed, 1 failed
Assertion failed: rounds half up
```

The failing test found a real bug: `Math.trunc` cuts `499.5` down to 499. Rounding half up in integer arithmetic fixes it.

```javascript run
function discount(price, percent) {
  if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
  return Math.floor((price * (100 - percent) + 50) / 100);
}
console.log(discount(999, 50), discount(200000, 25), discount(1, 50), discount(1, 51));
```
```output
500 150000 1 0
```

Why not `Math.round`? It rounds halves **up** towards +∞ (`Math.round(-2.5)` is −2), which differs from other languages; spell the rule out and test it.

## Choosing test cases

Test the typical case, then the edges: zero, empty input, one item, the largest and smallest values, values that need rounding, and invalid input that should throw.

## Real test frameworks

Node.js has a built-in runner, `node:test`, with `assert`; projects built with Vite usually use **Vitest**, and many older projects use **Jest**. They find files named `*.test.js`, run each test in isolation and print both values when an assertion fails.

```javascript
// shop.test.js, run with: node --test
import { test } from "node:test";
import assert from "node:assert/strict";
import { discount } from "./shop.js";

test("typical case", () => {
  assert.equal(discount(200000, 25), 150000);
});

test("rejects an invalid percent", () => {
  assert.throws(() => discount(100, 120), RangeError);
});

for (const [price, percent, expected] of [[999, 50, 500], [1, 50, 1], [0, 30, 0]]) {
  test(`discount(${price}, ${percent}) is ${expected}`, () => {
    assert.equal(discount(price, percent), expected);
  });
}
```

```text
$ node --test
✔ typical case (0.4ms)
✔ rejects an invalid percent (0.2ms)
✔ discount(999, 50) is 500 (0.1ms)
✔ discount(1, 50) is 1 (0.1ms)
✔ discount(0, 30) is 0 (0.1ms)
ℹ tests 5
ℹ pass 5
ℹ fail 0
```

## Testing async code and replacing dependencies

Test functions can be `async`: the runner waits for the promise. Code that talks to the network, reads the clock or uses randomness is easiest to test when those things are **passed in**, so a test can pass a fake.

```javascript run
async function priceInRupiah(dollars, getRate) {
  const rate = await getRate("USD", "IDR");
  return `Rp ${Math.round(dollars * rate).toLocaleString("en-US")}`;
}
function greeting(now = new Date()) {
  const h = now.getHours();
  return h >= 5 && h < 12 ? "Good morning" : h < 18 && h >= 12 ? "Good afternoon" : "Good evening";
}
const calls = [];
const fakeRate = async (from, to) => {
  calls.push([from, to]);
  return 16250;
};
console.log(await priceInRupiah(10, fakeRate), calls);
for (const hour of [4, 5, 11, 12, 17, 18]) {
  console.log(hour, greeting(new Date(2026, 0, 1, hour)));
}
```
```output
Rp 162,500 [ [ 'USD', 'IDR' ] ]
4 Good evening
5 Good morning
11 Good morning
12 Good afternoon
17 Good afternoon
18 Good evening
```

Frameworks also offer mocks (`vi.fn()`, `mock.fn()`) and fake timers. Mock only the boundaries you cannot control; if a test mocks everything, it no longer tests your code.

A habit worth keeping: before fixing a bug, write a test that fails because of it; fix the code until it passes; keep the test so the bug cannot return.

<!-- quiz -->
1. What does `console.assert(false, "msg")` do?
   - [ ] Stops the program
   - [x] Reports the message and continues
   - [ ] Nothing
   > Unlike `assert` in Node.js, `console.assert` never throws.
2. What is `Math.round(-2.5)`?
   - [ ] -3
   - [x] -2
   - [ ] -2.5
   > Halves round towards +∞ in JavaScript, which is why rounding rules deserve tests.
3. Which built-in Node.js module runs tests?
   - [x] `node:test`
   - [ ] `node:jest`
   - [ ] `node:spec`
   > Run it with `node --test`; pair it with `node:assert/strict`.
4. Why does `greeting(now = new Date())` take the time as a parameter?
   - [ ] To be faster
   - [x] So tests can pass any time and get repeatable results
   - [ ] Dates cannot be created inside functions
   > Passing dependencies in (here the clock) makes code testable.
<!-- /quiz -->
