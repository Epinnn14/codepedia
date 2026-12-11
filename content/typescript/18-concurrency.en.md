---
title: Concurrency
level: advanced
minutes: 30
summary: The event loop, Promise<T>, async and await, running work concurrently with Promise.all, allSettled and race, timeouts with AbortController, and Web Workers.
---

## One thread, an event loop

JavaScript runs your code on one thread. Slow operations (network, timers, files) do not block it: they are started, and a callback runs later when the result is ready. The **event loop** picks the next waiting callback whenever the current code finishes. Promise callbacks (**microtasks**) run before timers and I/O (**tasks**).

<!-- diagram: event-loop -->

```typescript run
console.log("1 start");
setTimeout(() => console.log("4 timer"), 0);
Promise.resolve().then(() => console.log("3 microtask"));
console.log("2 end of script");
```
```output
1 start
2 end of script
3 microtask
4 timer
```

## Promise<T>, async and await

A `Promise<T>` is a value that will be a `T` later (or fail). An `async` function always returns a promise: `async function f(): Promise<number>`. `await` pauses that function until the promise settles and gives you the `T`; other code runs meanwhile. Errors from awaited promises are thrown at the `await`, so `try`/`catch` works as usual.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

type User = { id: number; name: string };
async function fetchUser(id: number): Promise<User> {
  await sleep(50);
  if (id <= 0) throw new Error(`no user ${id}`);
  return { id, name: ["", "Ana", "Budi", "Cici"][id] ?? `user${id}` };
}

const user = await fetchUser(1);
console.log(user.name.toUpperCase());
try {
  await fetchUser(0);
} catch (e) {
  console.log("failed:", e instanceof Error ? e.message : e);
}
```
```output
ANA
failed: no user 0
```

Top-level `await` works here and in ES modules; in older setups wrap the code in an `async function main()`.

## Running work concurrently

Awaiting one call after another runs them in sequence. To run them at the same time, start them all and wait for the group:

- `Promise.all` waits for all and gives a typed tuple or array of results; it rejects as soon as one fails.
- `Promise.allSettled` waits for all and reports each outcome, success or failure.
- `Promise.race` settles with the first to finish; `Promise.any` with the first to succeed.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
async function task<T>(name: string, ms: number, value: T): Promise<T> {
  await sleep(ms);
  console.log(`  ${name} finished`);
  return value;
}

let t = Date.now();
await task("a", 100, 1);
await task("b", 100, 2);
console.log("sequential ms ≥ 200:", Date.now() - t >= 200);

t = Date.now();
const [count, label] = await Promise.all([task("c", 100, 3), task("d", 100, "four")]);
console.log("concurrent ms < 200:", Date.now() - t < 200, count + 1, label.toUpperCase());

const outcomes = await Promise.allSettled([task("e", 10, "ok"), Promise.reject(new Error("boom"))]);
for (const o of outcomes) console.log(o.status === "fulfilled" ? o.value : `rejected: ${(o.reason as Error).message}`);
```
```output
  a finished
  b finished
sequential ms ≥ 200: true
  c finished
  d finished
concurrent ms < 200: true 4 FOUR
  e finished
ok
rejected: boom
```

The tuple `[count, label]` keeps each position's own type (`number` and `string`).

## Timeouts and cancellation

An `AbortController` produces a **signal** that long-running work can watch; `AbortSignal.timeout(ms)` aborts automatically. `fetch` accepts `{ signal }`, and your own functions can too. Racing a promise against a timer is the other common pattern.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

function withTimeout<T>(work: Promise<T>, ms: number): Promise<T> {
  let timer: number | undefined;
  const timeout = new Promise<never>((_, reject) => {
    timer = setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms);
  });
  return Promise.race([work, timeout]).finally(() => clearTimeout(timer));
}

async function countSlowly(signal: AbortSignal): Promise<number> {
  let n = 0;
  while (!signal.aborted && n < 100) {
    await sleep(20);
    n++;
  }
  return n;
}

console.log(await withTimeout(sleep(30).then(() => "fast enough"), 200));
try {
  await withTimeout(sleep(300), 50);
} catch (e) {
  console.log((e as Error).message);
}
const controller = new AbortController();
setTimeout(() => controller.abort(), 110);
const counted = await countSlowly(controller.signal);
console.log("stopped early:", counted < 100);
```
```output
fast enough
timed out after 50 ms
stopped early: true
```

`new Promise<never>` says this promise never resolves with a value (it can only reject), so `Promise.race` still has type `Promise<T>`.

## Real parallelism: workers

`async` code shares one thread, so a long calculation still blocks everything. For CPU-heavy work, start a **Web Worker** (browsers, Deno, Bun) or a `worker_threads` Worker (Node.js): a separate thread with its own memory that talks through messages. This very page runs your code in a Web Worker so the editor stays responsive.

```typescript
// main.ts (browser)
const worker = new Worker(new URL("./primes.worker.ts", import.meta.url), { type: "module" });
worker.onmessage = (e: MessageEvent<number>) => console.log("primes below 10 million:", e.data);
worker.postMessage(10_000_000);

// primes.worker.ts
self.onmessage = (e: MessageEvent<number>) => {
  const limit = e.data;
  const sieve = new Uint8Array(limit);
  let count = 0;
  for (let i = 2; i < limit; i++) {
    if (sieve[i]) continue;
    count++;
    for (let j = i * i; j < limit; j += i) sieve[j] = 1;
  }
  self.postMessage(count);
};
```

<!-- quiz -->
1. What runs first: a resolved promise’s `.then` callback or a 0 ms timer?
   - [ ] The timer
   - [x] The promise callback (a microtask)
   - [ ] It is random
   > Microtasks run before the next task.
2. What does an `async` function with return type `number` need to declare?
   - [ ] `: number`
   - [x] `: Promise<number>`
   - [ ] `: async number`
   > An async function always returns a promise.
3. Which waits for all promises and reports failures without rejecting?
   - [ ] `Promise.all`
   - [x] `Promise.allSettled`
   - [ ] `Promise.race`
   > Each outcome has `status` "fulfilled" or "rejected".
4. How do you keep a heavy calculation from freezing a web page?
   - [ ] Mark it `async`
   - [x] Run it in a Web Worker
   - [ ] Wrap it in `setTimeout(…, 0)`
   > async code still runs on the main thread.
<!-- /quiz -->
