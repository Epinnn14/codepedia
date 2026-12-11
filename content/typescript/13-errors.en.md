---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: throw, try, catch and finally, why the caught value is unknown, custom error classes, error causes, and returning results instead of throwing.
---

## throw, try, catch, finally

`throw` stops the current function and unwinds until a `try` block's `catch` handles the problem. `finally` runs either way, which suits clean-up. Without any `catch`, the program stops and prints the error.

<!-- diagram: exception-flow -->

```typescript run
function withdraw(balance: number, amount: number): number {
  if (amount > balance) throw new Error(`only ${balance} available`);
  return balance - amount;
}

try {
  console.log(withdraw(100, 30));
  console.log(withdraw(100, 300));
  console.log("not reached");
} catch (e) {
  console.log("caught:", e instanceof Error ? e.message : e);
} finally {
  console.log("done");
}
```
```output
70
caught: only 100 available
done
```

## The caught value is unknown

JavaScript lets you `throw` anything, not just errors: a string, a number, an object. So in strict mode the `catch` variable has type `unknown`, and you must narrow it before reading `.message`. `instanceof Error` is the usual check.

```typescript run
try {
  JSON.parse("{oops");
} catch (e) {
  console.log(e.message);
}
```
```output
main.ts:4:15 - error TS18046: 'e' is of type 'unknown'.
```

```typescript run
function message(e: unknown): string {
  if (e instanceof Error) return `${e.name}: ${e.message}`;
  return `non-error thrown: ${String(e)}`;
}
for (const job of [() => JSON.parse("{oops"), () => { throw "plain text"; }, () => (1).toFixed(200)]) {
  try {
    job();
  } catch (e) {
    console.log(message(e));
  }
}
```
```output
SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)
non-error thrown: plain text
RangeError: toFixed() digits argument must be between 0 and 100
```

The third job type-checks (`toFixed` takes a number), but 200 digits is more than `toFixed` allows, which only shows up at run time as a `RangeError`. Types catch many mistakes, not all of them.

## Custom error classes

Extend `Error` to give a family of problems its own type. Callers can then catch your errors with `instanceof` and let everything else (real bugs) continue upward. Pass `{ cause }` to keep the original error attached.

```typescript run
class ValidationError extends Error {
  override name = "ValidationError";
  constructor(readonly field: string, message: string, options?: ErrorOptions) {
    super(message, options);
  }
}

function parseConfig(text: string): { port: number } {
  let data: unknown;
  try {
    data = JSON.parse(text);
  } catch (e) {
    throw new ValidationError("body", "config is not valid JSON", { cause: e });
  }
  if (typeof data !== "object" || data === null || !("port" in data) || typeof data.port !== "number") {
    throw new ValidationError("port", "port must be a number");
  }
  return { port: data.port };
}

for (const text of ['{"port": 8080}', '{"port": "80"}', "{bad"]) {
  try {
    console.log("ok", parseConfig(text));
  } catch (e) {
    if (!(e instanceof ValidationError)) throw e;
    const cause = e.cause instanceof Error ? ` (caused by ${e.cause.name})` : "";
    console.log(`${e.name} in ${e.field}: ${e.message}${cause}`);
  }
}
```
```output
ok { port: 8080 }
ValidationError in port: port must be a number
ValidationError in body: config is not valid JSON (caused by SyntaxError)
```

Notice how the checks on `data` narrow it step by step from `unknown` to "an object with a numeric `port`", so `data.port` is allowed at the end without any cast.

## Results instead of exceptions

The type of a function does not show which errors it may throw. When failure is an ordinary outcome (bad user input, a missing record), returning a **result union** makes it part of the type, and the caller cannot forget to handle it.

```typescript run
type Result<T, E = string> = { ok: true; value: T } | { ok: false; error: E };

function divide(a: number, b: number): Result<number> {
  if (b === 0) return { ok: false, error: "division by zero" };
  return { ok: true, value: a / b };
}

for (const [a, b] of [[10, 4], [1, 0]]) {
  const r = divide(a, b);
  if (r.ok) console.log(`${a} / ${b} = ${r.value}`);
  else console.log(`${a} / ${b}: ${r.error}`);
}
```
```output
10 / 4 = 2.5
1 / 0: division by zero
```

A sensible split: throw for programming mistakes and situations the caller cannot fix right there; return results for expected failures the caller should decide about.

<!-- quiz -->
1. What is the type of `e` in `catch (e)` in strict mode?
   - [ ] `Error`
   - [x] `unknown`
   - [ ] `any`
   > Anything can be thrown, so it must be narrowed.
2. When does `finally` run?
   - [ ] Only if no error happened
   - [ ] Only after a `catch`
   - [x] Always, error or not
   > Use it for clean-up.
3. Why rethrow errors that are not your own class?
   - [x] They are real bugs that should not be silenced
   - [ ] TypeScript requires it
   - [ ] To make the program faster
   > Catch only what you know how to handle.
4. What is an advantage of returning `Result<T>` over throwing?
   - [ ] It is shorter
   - [x] The failure is visible in the type and must be handled
   - [ ] It cannot fail
   > Function types do not list what they throw.
<!-- /quiz -->
