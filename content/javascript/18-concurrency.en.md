---
title: Concurrency
level: advanced
minutes: 40
summary: The event loop, callbacks and timers, promises, async and await, running work together with Promise.all, timeouts and cancellation, and Web Workers for heavy work.
---

## One thread, an event loop

JavaScript runs your code on one thread. Slow operations (timers, network, files) are started and then **handed off**; when they finish, their callbacks wait in a queue, and the **event loop** runs them one at a time whenever the current code has finished. While one task waits, others run.

<!-- diagram: event-loop -->

```javascript run
console.log("1: start");
setTimeout(() => console.log("4: timer after 0 ms"), 0);
Promise.resolve().then(() => console.log("3: promise callback"));
console.log("2: end of the script");
```
```output
1: start
2: end of the script
3: promise callback
4: timer after 0 ms
```

Even a 0 ms timer runs after the current code. Promise callbacks (**microtasks**) run before timers (**tasks**), which is why line 3 beats line 4.

## Promises and async/await

A **promise** stands for a value that will arrive later (or an error). An `async` function always returns a promise, and inside it `await` pauses that function, not the whole program, until the promise settles.

```javascript run
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function fetchData(name, ms) {
  console.log("start", name);
  await sleep(ms);
  console.log("done ", name);
  return `${name} data`;
}
async function oneByOne() {
  const t = performance.now();
  for (const name of ["users", "orders", "stock"]) await fetchData(name, 300);
  console.log(`one by one: ${((performance.now() - t) / 1000).toFixed(1)} s\n`);
}
async function together() {
  const t = performance.now();
  const results = await Promise.all([fetchData("users", 300), fetchData("orders", 300), fetchData("stock", 300)]);
  console.log(results, `together: ${((performance.now() - t) / 1000).toFixed(1)} s`);
}
await oneByOne();
await together();
```
```output
start users
done  users
start orders
done  orders
start stock
done  stock
one by one: 0.9 s

start users
start orders
start stock
done  users
done  orders
done  stock
[ 'users data', 'orders data', 'stock data' ] together: 0.3 s
```

`Promise.all` starts nothing by itself: the three calls already started when they were written, and `all` waits for every one and keeps the results **in the order given**. If any rejects, `all` rejects at once.

## The other combinators

| Function | Settles when | Result |
| --- | --- | --- |
| `Promise.all` | all fulfil, or the first rejects | array of values |
| `Promise.allSettled` | all settle | array of `{ status, value / reason }` |
| `Promise.race` | the first settles | that value or error |
| `Promise.any` | the first fulfils | that value (rejects only if all fail) |

```javascript run
const sleep = (ms, value, fail = false) =>
  new Promise((resolve, reject) => setTimeout(() => (fail ? reject(new Error(value)) : resolve(value)), ms));
const results = await Promise.allSettled([sleep(30, "a"), sleep(10, "b failed", true), sleep(20, "c")]);
console.log(results.map((r) => (r.status === "fulfilled" ? r.value : `error: ${r.reason.message}`)));
console.log(await Promise.race([sleep(50, "slow"), sleep(10, "fast")]));
console.log(await Promise.any([sleep(10, "x", true), sleep(30, "first success")]));
function withTimeout(promise, ms) {
  const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms));
  return Promise.race([promise, timeout]);
}
try {
  await withTimeout(sleep(500, "too late"), 100);
} catch (err) {
  console.log(err.message);
}
```
```output
[ 'a', 'error: b failed', 'c' ]
fast
first success
timed out after 100 ms
```

The timeout example does not stop the slow work, it only stops waiting for it. Real APIs such as `fetch` accept an `AbortSignal` (`AbortSignal.timeout(100)`) that actually cancels the request.

## Do not block the thread

A long calculation blocks everything: no timer fires and, in a browser, the page freezes. Split heavy work into chunks, or move it to a **Web Worker** (a separate thread with its own event loop that talks to the page by messages; this page runs your code in one).

```javascript run
const start = performance.now();
const elapsed = () => Math.round((performance.now() - start) / 100) * 100;
setTimeout(() => console.log("timer wanted 100 ms, ran at about", elapsed(), "ms"), 100);
let x = 0;
while (performance.now() - start < 500) x++;
console.log("busy loop finished at about", elapsed(), "ms");
```
```output
busy loop finished at about 500 ms
timer wanted 100 ms, ran at about 500 ms
```

```javascript
// main.js: hand heavy work to a worker
const worker = new Worker(new URL("./primes.js", import.meta.url), { type: "module" });
worker.postMessage(10_000_000);
worker.onmessage = (e) => console.log("primes below 10 million:", e.data);

// primes.js
self.onmessage = (e) => {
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
1. In what order do these print: a log, a 0 ms `setTimeout`, and a `Promise.resolve().then`?
   - [ ] Timer, promise, log
   - [x] Log, promise, timer
   - [ ] Log, timer, promise
   > Synchronous code first, then microtasks (promises), then tasks (timers).
2. What does `await` pause?
   - [ ] The whole program
   - [x] Only the async function it is in
   - [ ] All timers
   > Other code keeps running on the event loop meanwhile.
3. In what order does `Promise.all` return results?
   - [ ] Finishing order
   - [x] The order of the input array
   - [ ] Random
   > The result array lines up with the promises you passed.
4. How do you keep a 10-second calculation from freezing a web page?
   - [ ] Wrap it in `async`
   - [x] Run it in a Web Worker
   - [ ] Use `setTimeout(fn, 0)` once
   > `async` does not create a thread; a worker runs the calculation in parallel.
<!-- /quiz -->
