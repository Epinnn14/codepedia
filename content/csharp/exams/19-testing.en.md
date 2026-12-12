---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. In xUnit, what is the order of arguments to `Assert.Equal`?
   - [x] Expected first, then actual
   - [ ] Actual first
   - [ ] It does not matter for the message
   > Swapping them makes failure messages misleading.
2. What does `[Theory]` with `[InlineData(...)]` rows do?
   - [x] Runs one test method once per row of data
   - [ ] Skips the test
   - [ ] Runs tests in parallel only
   > [Fact] runs once with no data.
3. A test checks `Discount(999, 50) == 499` but the method returns 499.5 by design. What should change?
   - [x] The test's expectation
   - [ ] The method
   - [ ] The test runner
   > Decide from the specification, not from which side is easier to edit.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`SplitBill(total, people)` should return each person's share as a `long[]`, where the first `total % people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the method so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```csharp starter
static long[]? SplitBill(long total, int people)
{
    // your code here
    if (people == 0)
        return null;
    return Enumerable.Repeat(total / people, people).ToArray();
}

static int RunTests()
{
    int passed = 0;
    if (SplitBill(100, 4) is { } a && a.SequenceEqual(new long[] { 25, 25, 25, 25 }))
        passed++;
    if (SplitBill(10, 3) is { } b && b.SequenceEqual(new long[] { 4, 3, 3 }))
        passed++;
    if (SplitBill(5, 0) is null)
        passed++;
    return passed;
}

Console.WriteLine($"tests {RunTests()}/3");
```

```csharp solution
static long[]? SplitBill(long total, int people)
{
    if (people == 0)
        return null;
    long baseShare = total / people;
    long extra = total % people;
    return Enumerable.Range(0, people).Select(i => i < extra ? baseShare + 1 : baseShare).ToArray();
}

static int RunTests()
{
    int passed = 0;
    if (SplitBill(100, 4) is { } a && a.SequenceEqual(new long[] { 25, 25, 25, 25 }))
        passed++;
    if (SplitBill(10, 3) is { } b && b.SequenceEqual(new long[] { 4, 3, 3 }))
        passed++;
    if (SplitBill(5, 0) is null)
        passed++;
    return passed;
}

Console.WriteLine($"tests {RunTests()}/3");
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long[]? shares = SplitBill(long.Parse(p[0]), int.Parse(p[1]));
    Console.WriteLine(shares is null ? "error: no people" : string.Join(" ", shares));
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The starter passed 2 of 3 tests: the failing case `SplitBill(10, 3)` shows that the remainder was lost (3 + 3 + 3 = 9). Spreading `total % people` extra units over the first people makes the shares add up. Running the tests before reading input means a broken method is noticed first.

**Practice.** Arrays compare by reference with `==`, so the runner uses `SequenceEqual` to compare contents.
<!-- /task -->

<!-- task -->
## Check helper

Write a generic `Check<T>(string name, T got, T want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it with `long`, call `Check`, and finish with `<passed> passed, <failed> failed`.

```csharp starter
int passed = 0, failed = 0;

void Check<T>(string name, T got, T want)
{
    // your code here
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}
Console.WriteLine($"{passed} passed, {failed} failed");
```

```csharp solution
int passed = 0, failed = 0;

void Check<T>(string name, T got, T want)
{
    if (EqualityComparer<T>.Default.Equals(got, want))
    {
        passed++;
        Console.WriteLine($"ok {name}");
    }
    else
    {
        failed++;
        Console.WriteLine($"FAIL {name}: got {got}, want {want}");
    }
}

static long Evaluate(string expr)
{
    int at = expr.IndexOfAny(['+', '-', '*'], 1);
    long a = long.Parse(expr[..at]);
    long b = long.Parse(expr[(at + 1)..]);
    return expr[at] switch
    {
        '+' => a + b,
        '-' => a - b,
        _ => a * b,
    };
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    Check(p[0], Evaluate(p[1]), long.Parse(p[2]));
}
Console.WriteLine($"{passed} passed, {failed} failed");
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** `EqualityComparer<T>.Default.Equals` compares any `T` correctly: by value for numbers, strings and records, and through `Equals` for other types, whereas `==` is not available on an unconstrained `T`. Printing both values on failure is what makes a test useful. The local function `Check` captures `passed` and `failed`, so it can update them.

**Practice.** Searching for the operator from index 1 (`IndexOfAny(..., 1)`) skips a leading minus sign that belongs to the first number.
<!-- /task -->
