---
title: Exam: Concurrency
---

<!-- quiz -->
1. What runs first: a resolved promise’s `.then` or a 0 ms `setTimeout`?
   - [ ] The timer
   - [x] The promise callback
   - [ ] Random
   > Microtasks (promise callbacks) run before the next task (timer).
2. What does `Promise.all` do when one promise rejects?
   - [ ] Waits for the others and ignores it
   - [x] Rejects immediately with that error
   - [ ] Retries it
   > Use `Promise.allSettled` to wait for all regardless.
3. Does `async` make a function run on another thread?
   - [ ] Yes
   - [x] No; it returns a promise and can `await`, on the same thread
   - [ ] Only in Node.js
   > Parallel work needs Web Workers or worker threads.
4. What does a long synchronous loop do to timers?
   - [ ] Nothing
   - [x] Delays them until the loop finishes
   - [ ] Cancels them
   > The event loop cannot run callbacks while your code is running.
<!-- /quiz -->

<!-- task -->
## Finish order

Each line holds a task name and a delay in milliseconds (delays differ by at least 30 ms). Start all tasks **concurrently**: each waits its delay with a promise around `setTimeout` and then prints `done <name>`. After all finish, print the names in input order on one line, as returned by `Promise.all`.

```javascript starter
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function task(name, ms) {
  // your code here
  return name;
}
const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
console.log(results.join(" "));
```

```javascript solution
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function task(name, ms) {
  await sleep(ms);
  console.log("done", name);
  return name;
}
const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
console.log(results.join(" "));
```

```tests
in:
slow 120
fast 30
mid 70
out:
done fast
done mid
done slow
slow fast mid
---
in:
a 40
b 80
out:
done a
done b
a b
---
in:
only 10
out:
done only
only
```

<!-- explain -->
**Theory.** `jobs.map((j) => task(...))` starts every task immediately; each one awaits its own timer, so "done" lines appear in order of delay. `Promise.all` keeps results in the order of its input array.

**Practice.** Awaiting inside a `for` loop (`for (const j of jobs) await task(...)`) would run them one after another, in input order, and take the sum of the delays.
<!-- /task -->

<!-- task -->
## Limited concurrency

The first line holds a limit `k`, the following lines `name ms` jobs. Run the jobs so that **at most `k` run at the same time**: start the first `k`; whenever one finishes, start the next in input order. Each job prints `start <name>` when it starts and `done <name>` when it finishes. Finally print `max <m>`, the largest number of jobs that ran at once.

```javascript starter
const k = Number(prompt());
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
let running = 0;
let max = 0;
// your code here
console.log("max", max);
```

```javascript solution
const k = Number(prompt());
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
let running = 0;
let max = 0;
let next = 0;
async function worker() {
  while (next < jobs.length) {
    const job = jobs[next++];
    running++;
    max = Math.max(max, running);
    console.log("start", job.name);
    await sleep(job.ms);
    console.log("done", job.name);
    running--;
  }
}
await Promise.all(Array.from({ length: k }, worker));
console.log("max", max);
```

```tests
in:
2
a 100
b 40
c 40
out:
start a
start b
done b
start c
done c
done a
max 2
---
in:
1
x 20
y 20
out:
start x
done x
start y
done y
max 1
---
in:
3
p 30
out:
start p
done p
max 1
```

<!-- explain -->
**Theory.** Starting `k` "worker" loops that each take the next job from a shared index is a simple way to limit concurrency (a pool). Only one piece of code runs at a time, so `next++` and `running` need no lock.

**Practice.** If there are fewer jobs than `k`, extra workers find no work and finish at once, so `max` stays correct. Libraries such as `p-limit` package the same idea.
<!-- /task -->
