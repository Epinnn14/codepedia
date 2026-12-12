---
title: Functions
level: beginner
minutes: 25
summary: Methods with parameters and return values, expression-bodied members, optional and named arguments, ref and out parameters, returning tuples, params arrays, overloading, recursion and the call stack.
---

## Methods

In C# every function is a **method** that belongs to a type; with top-level statements you can also write **local functions** that the compiler places in the hidden `Program` class. A method has a return type (or `void`), a name and typed parameters. A one-line method can use an **expression body**: `static int Square(int x) => x * x;`.

Parameters can have **default values**, and callers can pass arguments **by name** (`Line("tea", fill: '-')`), which keeps calls with several options readable.

<!-- diagram: call-stack -->

```csharp run
static decimal WithTax(decimal price, decimal rate = 0.11m) => price * (1 + rate);

static string Line(string label, int width = 10, char fill = '.')
{
    return label.PadRight(width, fill) + "|";
}

Console.WriteLine($"{WithTax(5000m)} {WithTax(5000m, 0.05m)}");
Console.WriteLine(Line("tea"));
Console.WriteLine(Line("rice", 6));
Console.WriteLine(Line("cake", fill: '-'));
```
```output
5550.00 5250.00
tea.......|
rice..|
cake------|
```

## Passing arguments

Arguments of value types are **copied**. `ref` passes the caller's variable itself, so the method can change it; `out` is a `ref` that the method must assign, used by `TryParse`. For several results, returning a **tuple** like `(int Min, int Max)` is usually cleaner than `out` parameters. `params int[] values` lets callers pass any number of arguments.

```csharp run
static void TryReset(int n) => n = 0;   // changes the copy
static void Reset(ref int n) => n = 0;  // changes the caller's variable

static (int Min, int Max) MinMax(params int[] values)
{
    int lo = values[0], hi = values[0];
    foreach (int v in values)
    {
        lo = Math.Min(lo, v);
        hi = Math.Max(hi, v);
    }
    return (lo, hi);
}

static bool TryHalve(int n, out int half)
{
    half = n / 2;
    return n % 2 == 0;
}

int score = 42;
TryReset(score);
Console.Write($"{score} ");
Reset(ref score);
Console.WriteLine(score);

var (lo, hi) = MinMax(7, 3, 9, 4);
var range = MinMax(5, 1);
Console.WriteLine($"{lo} {hi} {range.Min} {range.Max}");
Console.WriteLine(TryHalve(10, out int h) ? $"half {h}" : "odd");
Console.WriteLine(TryHalve(7, out _) ? "even" : "odd");
```
```output
42 0
3 9 1 5
half 5
odd
```

`out _` discards a result you do not need. `range.Min` works because the tuple elements were named in the return type.

## Overloading and recursion

Several methods of a class may share a name if their parameter lists differ (**overloading**); local functions cannot be overloaded, so the example puts them in a `static class`. A method may call itself (**recursion**); each call gets its own frame on the call stack, and a **base case** stops it. Very deep recursion throws a `StackOverflowException`, which cannot be caught, so prefer loops for long chains.

```csharp run
Console.WriteLine($"{Fmt.Show(3)}, {Fmt.Show(2.5)}, {Fmt.Show("hi")}");
Console.WriteLine($"{Fmt.Factorial(5)} {Fmt.Factorial(20)} {Fmt.Gcd(84, 36)}");
Fmt.Countdown(3);

static class Fmt
{
    // overloads: same name, different parameter types
    public static string Show(int n) => $"int {n}";
    public static string Show(double d) => $"double {d:F2}";
    public static string Show(string s) => $"string \"{s}\"";

    public static long Factorial(int n) => n <= 1 ? 1 : n * Factorial(n - 1);
    public static int Gcd(int a, int b) => b == 0 ? a : Gcd(b, a % b);

    public static void Countdown(int n, string indent = "")
    {
        if (n == 0)
        {
            Console.WriteLine(indent + "liftoff");
            return;
        }
        Console.WriteLine(indent + n);
        Countdown(n - 1, indent + "  ");
    }
}
```
```output
int 3, double 2.50, string "hi"
120 2432902008176640000 12
3
  2
    1
      liftoff
```

<!-- quiz -->
1. What does `ref int n` let a method do?
   - [x] Change the caller's variable
   - [ ] Nothing special
   - [ ] Return two values
   > Without ref, the int is copied.
2. What must a method do with an `out` parameter?
   - [x] Assign it before returning
   - [ ] Read it first
   - [ ] Nothing
   > TryParse uses out for the result.
3. What is a clean way to return min and max together?
   - [x] Return a tuple like (int Min, int Max)
   - [ ] Two return statements
   - [ ] Global variables
   > Deconstruct with var (lo, hi) = ...
4. What do named arguments like `fill: '-'` allow?
   - [x] Passing an argument by name, skipping optional ones before it
   - [ ] Renaming the parameter
   - [ ] Nothing
   > Calls stay readable.
<!-- /quiz -->
