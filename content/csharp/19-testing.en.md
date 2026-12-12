---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with xUnit, Assert.Equal and theories with InlineData, testing exceptions with Assert.Throws, a small check helper with caller information attributes, and debugging tools.
---

## Unit tests with xUnit

.NET projects test with **xUnit**, NUnit or MSTest, run by `dotnet test`. A test is a method marked `[Fact]`; a `[Theory]` with several `[InlineData]` rows runs the same test with different inputs. `Assert.Equal(expected, actual)` prints both values on failure, and `Assert.Throws<T>(() => …)` checks that code throws. Tests usually live in a separate project that references the code under test.

```csharp
using Xunit;

public class DiscountTests
{
    [Fact]
    public void TenPercent() => Assert.Equal(45_000m, Prices.Discount(50_000m, 10));

    [Theory]
    [InlineData(1000, 0, 1000)]
    [InlineData(999, 50, 499.5)]
    public void Discounts(decimal price, int percent, decimal expected) =>
        Assert.Equal(expected, Prices.Discount(price, percent));

    [Fact]
    public void NegativePercentThrows() =>
        Assert.Throws<ArgumentOutOfRangeException>(() => Prices.Discount(100m, -5));
}
```

```text
$ dotnet test
Passed!  - Failed: 0, Passed: 4, Skipped: 0, Total: 4
```

## A check helper with caller information

Without a framework, a few lines do the core job. The `[CallerLineNumber]` and `[CallerArgumentExpression]` attributes let the compiler fill in the line and the source text of the argument, so a failing check can say exactly which expression failed.

```csharp run
using System.Runtime.CompilerServices;

int run = 0, failed = 0;

void CheckEqual<T>(T actual, T expected,
                   [CallerArgumentExpression("actual")] string expr = "",
                   [CallerLineNumber] int line = 0)
{
    run++;
    if (!EqualityComparer<T>.Default.Equals(actual, expected))
    {
        failed++;
        Console.WriteLine($"FAIL line {line}: {expr} is {actual}, expected {expected}");
    }
}

static decimal Discount(decimal price, int percent) => price - price * percent / 100;

static string Initials(string name) =>
    string.Concat(name.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(w => w[0] + "."));

CheckEqual(Discount(50_000m, 10), 45_000m);
CheckEqual(Discount(999m, 50), 499m);
CheckEqual(Initials("budi santoso"), "B.S.");
CheckEqual(Initials("Ana"), "A.");
Console.WriteLine($"{run} run, {failed} failed");
```
```output
FAIL line 23: Discount(999m, 50) is 499.5, expected 499
FAIL line 24: Initials("budi santoso") is b.s., expected B.S.
4 run, 2 failed
```

Two checks fail for different reasons. `Discount(999, 50)` is `499.5` because `decimal` keeps the fraction, so the **expectation** was wrong. `Initials("budi santoso")` copies the letters as they are, so the **code** needs `char.ToUpper`. Printing the expression and both values tells you which one to fix.

## Debugging

- Set breakpoints in Visual Studio, Rider or VS Code and inspect variables while the program is paused.
- `Debug.WriteLine` and `Debug.Assert` (in `System.Diagnostics`) run only in debug builds.
- Read exceptions from the top: the type and message, then the first stack frame in your own code.
- Turn on nullable reference types and treat warnings as errors (`<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`) to catch null bugs before they run.

<!-- quiz -->
1. Which attribute marks a single xUnit test?
   - [x] `[Fact]`
   - [ ] `[Test]`
   - [ ] `[Theory]` only
   > [Theory] with [InlineData] runs several cases.
2. How do you test that code throws?
   - [x] `Assert.Throws<T>(() => …)`
   - [ ] try/catch in every test
   - [ ] You cannot
   > It also returns the exception for more checks.
3. What does `[CallerArgumentExpression("actual")]` fill in?
   - [x] The source text of the actual argument
   - [ ] Its value
   - [ ] The line number
   > CallerLineNumber gives the line.
4. A test fails. What can be wrong?
   - [x] The code or the test's expectation
   - [ ] Only the code
   - [ ] Only the test runner
   > Read both values to decide.
<!-- /quiz -->
