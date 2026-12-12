---
title: Concurrency and async
level: advanced
minutes: 30
summary: Tasks and Task.Run, async and await, Task.WhenAll, locks and Interlocked for shared data, cancellation tokens, and iterators as cooperative tasks.
---

## Tasks, async and await

A `Task` represents work that finishes later; `Task<T>` also carries a result. `Task.Run` runs code on a thread-pool thread. An `async` method can `await` a task: the method pauses without blocking a thread and continues when the task completes, which is how ASP.NET Core serves thousands of requests with a few threads. `Task.WhenAll` awaits several tasks at once.

This page runs .NET in the browser on **one thread**, and `await` is not available in this build, so the async example is code to read. The runnable examples use what works on one thread.

```csharp
static async Task<string> FetchAsync(string name, int ms)
{
    await Task.Delay(ms);          // waits without blocking a thread
    return $"{name} done";
}

var stopwatch = System.Diagnostics.Stopwatch.StartNew();
string[] results = await Task.WhenAll(FetchAsync("a", 300), FetchAsync("b", 300));
Console.WriteLine(string.Join(", ", results));       // a done, b done
Console.WriteLine(stopwatch.ElapsedMilliseconds < 500); // True: both waited at the same time
```

## Shared data: lock and Interlocked

When several threads change the same data, updates can be lost. `lock (obj) { … }` lets one thread at a time into the block; `Interlocked.Increment` and `Interlocked.Add` update a single number atomically. Concurrent collections (`ConcurrentDictionary`, `ConcurrentQueue`) do the locking internally.

```csharp run
int visits = 0;
object gate = new();
var log = new List<string>();

void Handle(string path)
{
    int n = Interlocked.Increment(ref visits);
    lock (gate)
    {
        log.Add($"{path} #{n}");
    }
}

var tasks = new List<Task>();
foreach (string path in new[] { "/home", "/shop", "/cart" })
    tasks.Add(Task.Run(() => Handle(path)));
foreach (var t in tasks)
    t.Wait();
Console.WriteLine($"{visits} visits: {string.Join(", ", log)}");

var squares = Enumerable.Range(1, 4).Select(i => Task.Run(() => i * i)).ToList();
int sum = 0;
foreach (var t in squares)
    sum += t.Result; // Result waits for the task
Console.WriteLine(sum);

var cts = new CancellationTokenSource();
cts.Cancel();
Console.WriteLine($"cancelled: {cts.Token.IsCancellationRequested}");
```
```output
3 visits: /home #1, /shop #2, /cart #3
30
cancelled: True
```

On a real multi-core machine the three handlers could run at the same time and the order in `log` could vary; the lock and `Interlocked` keep the data correct either way. A `CancellationToken` is passed into long-running work, which checks it and stops early when cancellation is requested.

## Iterators as cooperative tasks

A method with `yield return` produces values one at a time and **pauses** between them, keeping its local variables. That makes it a simple cooperative task: a loop can advance several iterators in turn, the same idea an `async` state machine uses under the hood.

<!-- diagram: event-loop -->

```csharp run
static IEnumerable<string> Job(string name, int steps)
{
    for (int i = 1; i <= steps; i++)
        yield return $"{name} step {i}/{steps}"; // pause here
}

var jobs = new List<IEnumerator<string>>
{
    Job("download", 3).GetEnumerator(),
    Job("resize", 2).GetEnumerator(),
    Job("email", 1).GetEnumerator(),
};
int tick = 0;
while (jobs.Count > 0)
{
    tick++;
    foreach (var job in jobs.ToList())
    {
        if (job.MoveNext())
            Console.WriteLine($"tick {tick}: {job.Current}");
        else
            jobs.Remove(job);
    }
}
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

<!-- quiz -->
1. What does `await` do in an async method?
   - [x] Pauses the method without blocking the thread until the task completes
   - [ ] Blocks the thread
   - [ ] Starts a new process
   > The thread can do other work meanwhile.
2. What does `lock (gate) { … }` guarantee?
   - [x] Only one thread at a time runs the block
   - [ ] The block runs faster
   - [ ] Nothing
   > Everyone must lock the same object.
3. What does `Interlocked.Increment(ref n)` return?
   - [x] The new value
   - [ ] The old value
   - [ ] void
   > C++ fetch_add returns the old one.
4. What does `yield return` do?
   - [x] Hands out one value and pauses until the next is requested
   - [ ] Ends the method
   - [ ] Starts a thread
   > Locals survive between values.
<!-- /quiz -->
