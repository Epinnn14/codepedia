---
title: Testing and debugging
level: advanced
minutes: 25
summary: What the type checker already proves, writing tests with node:test and Vitest, testing type-level behaviour, and debugging with logs and the debugger.
---

## Types are tests you do not have to write

The checker proves a whole class of facts for every possible input: no method is called on `undefined`, every `switch` handles every case, every call passes the right kinds of values. Tests are still needed for **behaviour**: does the function compute the right answer? Together they cover far more than either alone.

## A test, by hand

A test calls the code with a known input and compares the result with the expected output. The tiny helper below is what every test framework does at its core: run named cases, compare, and report failures without stopping at the first one.

```typescript run
function slugify(title: string): string {
  return title.toLowerCase().trim().replace(/[^a-z0-9]+/g, "-");
}

const results: string[] = [];
function test(name: string, actual: unknown, expected: unknown): void {
  const ok = JSON.stringify(actual) === JSON.stringify(expected);
  results.push(`${ok ? "pass" : "FAIL"} ${name}${ok ? "" : `: expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`}`);
}

test("simple", slugify("Hello World"), "hello-world");
test("punctuation", slugify("TypeScript: 2026!"), "typescript-2026");
test("spaces", slugify("  a  b  "), "a-b");
console.log(results.join("\n"));
```
```output
pass simple
FAIL punctuation: expected "typescript-2026", got "typescript-2026-"
pass spaces
```

One case fails: punctuation at the end leaves a trailing `-`. Tests found an edge case the happy path hid. The fix is one more replacement, `.replace(/^-+|-+$/g, "")`; add it and run again.

## Real test runners

In a project you use a runner that finds test files, runs them and reports results:

- **Vitest**: the usual choice with Vite; Jest-compatible `describe`, `it`, `expect`, runs `.ts` directly.
- **node:test**: built into Node.js, no install; run with `node --test`.
- **Jest**: long-established, needs a transform (`ts-jest` or SWC) for TypeScript.

```typescript
// slugify.test.ts (Vitest)
import { describe, expect, it } from "vitest";
import { slugify } from "./slugify";

describe("slugify", () => {
  it("joins words with dashes", () => {
    expect(slugify("Hello World")).toBe("hello-world");
  });
  it.each([
    ["TypeScript: 2026!", "typescript-2026"],
    ["  a  b  ", "a-b"],
  ])("cleans %j", (input, expected) => {
    expect(slugify(input)).toBe(expected);
  });
  it("rejects nothing, returns empty for symbols only", () => {
    expect(slugify("!!!")).toBe("");
  });
});
```

Run it with `npx vitest`. Note the tests do not need type annotations: `input` and `expected` are inferred from the table.

## Testing types

Sometimes the types themselves are the product (a library's API). Vitest's `expectTypeOf` and the `@ts-expect-error` comment check them: `@ts-expect-error` makes compilation fail if the next line does **not** have an error, which proves that wrong usage is rejected.

```typescript run
type Money = number & { readonly __brand: "Money" };
const money = (n: number) => n as Money;
function addTax(m: Money): Money {
  return money(Math.round(m * 1.11));
}

console.log(addTax(money(10_000)));
// @ts-expect-error: a plain number is not Money
addTax(10_000);
console.log("wrong usage is rejected, as intended");
```
```output
11100
wrong usage is rejected, as intended
```

`Money` is a **branded type**: at run time just a number, but the checker keeps it apart from other numbers, so you cannot pass a raw amount by mistake. Remove the `@ts-expect-error` line and see the error it was expecting.

## Debugging

- `console.log` with labels, or `console.table` for arrays of objects.
- `debugger;` pauses execution when developer tools are open (browser, or Node with `--inspect`).
- VS Code debugs TypeScript directly with **source maps** (`"sourceMap": true`), so breakpoints sit on your `.ts` lines.
- Read the type: hover over a name in the editor to see what the checker thinks it is. A surprising type is often the bug.

<!-- quiz -->
1. What do tests check that the type checker cannot?
   - [ ] That methods exist
   - [x] That the function computes the right values
   - [ ] That parameters have types
   > Types prove consistency, not correctness of results.
2. What does `// @ts-expect-error` do?
   - [ ] Hides any error on the next line, forever
   - [x] Requires the next line to have a type error; compilation fails if it does not
   - [ ] Throws at run time
   > Unlike `@ts-ignore`, it reports when it becomes unnecessary.
3. Which runner is built into Node.js?
   - [ ] Vitest
   - [x] node:test
   - [ ] Jest
   > Run it with `node --test`.
4. What does a branded type like `Money` add at run time?
   - [ ] A hidden property
   - [x] Nothing; it is still a number
   - [ ] A class wrapper
   > The brand exists only for the checker.
<!-- /quiz -->
