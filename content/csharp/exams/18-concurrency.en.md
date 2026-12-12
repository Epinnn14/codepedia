---
title: Exam: Concurrency and async
---

<!-- quiz -->
1. Does `await` block the thread while it waits?
   - [x] No, the method pauses and the thread is free
   - [ ] Yes
   - [ ] Only on the UI thread
   > .Result and .Wait() do block.
2. Why use `Interlocked.Increment(ref count)` instead of `count++` from several threads?
   - [x] count++ is read, add, write and updates can be lost
   - [ ] It is shorter
   - [ ] count++ does not compile
   > Interlocked makes the update atomic.
3. What does a method with `yield return` produce?
   - [x] A sequence computed lazily, pausing between values
   - [ ] A thread
   - [ ] A Task
   > Locals survive between values.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks with iterators. Each input line is `name work`. Write `static IEnumerable<string> Job(string name, int work)` that, for each slice of at most 3 units, yields `<name> ran <units>, <left> left`. The scheduler advances every unfinished job once per round, in input order, and prints what it yields; when a job has no more slices, print `<name> finished at round <r>` in that same round (right after its last slice). Finish with `rounds <r>`.

```csharp starter
static IEnumerable<string> Job(string name, int work)
{
    // your code here
    yield break;
}

var jobs = new List<(string Name, int Work)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    jobs.Add((p[0], int.Parse(p[1])));
}
int round = 0;
Console.WriteLine($"rounds {round}");
```

```csharp solution
static IEnumerable<string> Job(string name, int work)
{
    while (work > 0)
    {
        int slice = Math.Min(3, work);
        work -= slice;
        yield return $"{name} ran {slice}, {work} left";
    }
}

var jobs = new List<(string Name, int Work)>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    jobs.Add((p[0], int.Parse(p[1])));
}
var running = jobs.Select(j => (j.Name, Steps: Job(j.Name, j.Work).GetEnumerator(), Left: j.Work)).ToList();
int round = 0;
while (running.Count > 0)
{
    round++;
    foreach (var job in running.ToList())
    {
        if (job.Steps.MoveNext())
            Console.WriteLine(job.Steps.Current);
        if (!job.Steps.Current.EndsWith(" 0 left"))
            continue;
        Console.WriteLine($"{job.Name} finished at round {round}");
        running.Remove(job);
    }
}
Console.WriteLine($"rounds {round}");
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Theory.** A method with `yield return` becomes a state machine: each `MoveNext()` runs it until the next `yield`, then it pauses with `work` remembered. Advancing several iterators in turn is cooperative multitasking: no threads, and each job decides where it can be paused. `async`/`await` is built on the same idea.

**Practice.** The scheduler loops over `running.ToList()`, a copy, so it can remove finished jobs from `running` during the round.
<!-- /task -->

<!-- task -->
## Atomic counters

A server counts visits in an `int[]` with one slot per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its slot with `Interlocked.Increment` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```csharp starter
string[] pages = { "/home", "/shop", "/cart", "/help" };
int[] visits = new int[pages.Length];
string? line;
while ((line = Console.ReadLine()) != null)
{
    // your code here
}
```

```csharp solution
string[] pages = { "/home", "/shop", "/cart", "/help" };
int[] visits = new int[pages.Length];
string? line;
while ((line = Console.ReadLine()) != null)
{
    int i = Array.IndexOf(pages, line);
    if (i < 0)
    {
        Console.WriteLine($"{line} 404");
        continue;
    }
    int n = Interlocked.Increment(ref visits[i]);
    Console.WriteLine($"{line} #{n}");
}
for (int i = 0; i < pages.Length; i++)
    if (visits[i] > 0)
        Console.WriteLine($"{pages[i]} {visits[i]}");
Console.WriteLine($"total {visits.Sum()}");
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Theory.** `Interlocked.Increment(ref visits[i])` adds one as a single atomic step and returns the **new** value, so two requests on different threads can never both read 1 and write 2. Using the returned value, rather than reading `visits[i]` again, gives each request its own number even under contention. A `ref` to an array element points at that slot.

**Practice.** `Array.IndexOf` returns `-1` for an unknown path, which makes the 404 case one comparison.
<!-- /task -->
