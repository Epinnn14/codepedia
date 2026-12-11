---
title: Exam: Concurrency
---

<!-- quiz -->
1. What does `await Promise.all([a(), b()])` do if `b()` rejects?
   - [ ] Returns `[result, undefined]`
   - [x] Throws b’s error at the await
   - [ ] Waits forever
   > Use `allSettled` to get every outcome.
2. What is the return type of `async function f() { return 1; }`?
   - [ ] `number`
   - [x] `Promise<number>`
   - [ ] `void`
   > async functions always return promises.
3. Two `await sleep(100)` in a row take about…
   - [ ] 100 ms
   - [x] 200 ms
   - [ ] 0 ms
   > Sequential awaits add up.
<!-- /quiz -->

<!-- task -->
## Concurrent fetches

Each line is `name delay` (milliseconds, all different). Simulate fetching each with `fetchItem(name, ms): Promise<string>` that waits `ms` and resolves to `<name>:ok`, or rejects with `Error("<name> failed")` when the name starts with `x`. Start all at once, print `done <name>` as each finishes successfully, then print the `allSettled` results in input order as `ok <value>` or `failed <message>`.

```typescript starter
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function fetchItem(name: string, ms: number): Promise<string> {
  // your code here
  return "";
}

const jobs: [string, number][] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push([name, Number(ms)]);
}
```

```typescript solution
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function fetchItem(name: string, ms: number): Promise<string> {
  await sleep(ms);
  if (name.startsWith("x")) throw new Error(`${name} failed`);
  console.log(`done ${name}`);
  return `${name}:ok`;
}

const jobs: [string, number][] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push([name, Number(ms)]);
}
const results = await Promise.allSettled(jobs.map(([name, ms]) => fetchItem(name, ms)));
for (const r of results) {
  console.log(r.status === "fulfilled" ? `ok ${r.value}` : `failed ${(r.reason as Error).message}`);
}
```

```tests
in:
slow 90
fast 10
mid 50
out:
done fast
done mid
done slow
ok slow:ok
ok fast:ok
ok mid:ok
---
in:
a 40
xb 10
out:
done a
ok a:ok
failed xb failed
---
in:
xonly 5
out:
failed xonly failed
```

<!-- explain -->
**Theory.** Calling `fetchItem` for every job before awaiting starts them all; each finishes after its own delay. `allSettled` waits for all and keeps input order, reporting each outcome without rejecting.

**Practice.** Narrow each settled result with `r.status`: `value` exists only on fulfilled results and `reason` (typed `any`) only on rejected ones. Top-level `await` keeps the code flat.
<!-- /task -->

<!-- task -->
## Retry with backoff

The first line holds `failures maxTries`. An operation fails (throws `Error("busy")`) the first `failures` times it is called and then returns `"done"`. Write `retry<T>(op: () => Promise<T>, maxTries: number): Promise<T>` that waits 10, 20, 40 … ms between attempts and prints `attempt <n> failed: busy` after each failure. Print the final result, or `gave up after <maxTries>` when every attempt failed.

```typescript starter
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
let calls = 0;
const op = async (): Promise<string> => {
  calls++;
  if (calls <= failures) throw new Error("busy");
  return "done";
};

async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
  // your code here
  return fn();
}

try {
  console.log(await retry(op, maxTries));
} catch {
  console.log(`gave up after ${maxTries}`);
}
```

```typescript solution
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
let calls = 0;
const op = async (): Promise<string> => {
  calls++;
  if (calls <= failures) throw new Error("busy");
  return "done";
};

async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
  let delay = 10;
  for (let attempt = 1; ; attempt++) {
    try {
      return await fn();
    } catch (e) {
      console.log(`attempt ${attempt} failed: ${(e as Error).message}`);
      if (attempt >= tries) throw e;
      await sleep(delay);
      delay *= 2;
    }
  }
}

try {
  console.log(await retry(op, maxTries));
} catch {
  console.log(`gave up after ${maxTries}`);
}
```

```tests
in:
2 5
out:
attempt 1 failed: busy
attempt 2 failed: busy
done
---
in:
0 3
out:
done
---
in:
3 3
out:
attempt 1 failed: busy
attempt 2 failed: busy
attempt 3 failed: busy
gave up after 3
```

<!-- explain -->
**Theory.** `return await fn()` inside `try` is needed: without `await`, a rejected promise would be returned unhandled and the `catch` would never see it. The generic `T` passes the operation's result type through.

**Practice.** Double the delay after each failure (exponential backoff) and rethrow after the last attempt, so the caller decides what "giving up" means.
<!-- /task -->
