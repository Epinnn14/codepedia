---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: try, catch and finally, catching specific exception types, throwing with throw, custom exception classes, exception filters with when, using for cleanup, and the TryParse pattern for expected failures.
---

## try, catch and finally

Code that may fail goes in a `try` block. When an exception is thrown, .NET looks for the nearest `catch` whose type matches, skipping the rest of the `try`. List specific types first and general ones (`Exception`) last. A `finally` block runs whether or not an exception happened, which is where cleanup goes. An exception that nobody catches stops the program.

<!-- diagram: exception-flow -->

```csharp run
foreach (string input in new[] { "42", "abc", "0" })
{
    try
    {
        int n = int.Parse(input);
        Console.WriteLine($"100 / {n} = {100 / n}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"\"{input}\" is not a number");
    }
    catch (DivideByZeroException)
    {
        Console.WriteLine("cannot divide by zero");
    }
    finally
    {
        Console.WriteLine($"  done with {input}");
    }
}
```
```output
100 / 42 = 2
  done with 42
"abc" is not a number
  done with abc
cannot divide by zero
  done with 0
```

Each `catch` names the exception type it handles. Printing your own message keeps the output clear for users; log `e.Message` and the stack trace for developers.

## Throwing and custom exceptions

`throw new ArgumentException("…")` reports a problem to the caller. Choose a standard type when one fits (`ArgumentException`, `InvalidOperationException`, `KeyNotFoundException`), or derive your own from `Exception` to carry extra data. `catch (X e) when (condition)` catches only when the condition holds.

```csharp run
var shop = new Shop(stock: 5);
foreach (int qty in new[] { 3, 0, 9, 2 })
{
    try
    {
        int left = shop.Order("rice", qty);
        Console.WriteLine($"ordered {qty}, {left} left");
    }
    catch (OutOfStockException e) when (e.Left == 0)
    {
        Console.WriteLine("sold out");
    }
    catch (OutOfStockException e)
    {
        Console.WriteLine($"only {e.Left} {e.Item} left");
    }
    catch (ArgumentException e)
    {
        Console.WriteLine($"bad order: {e.Message}");
    }
}

class OutOfStockException(string item, int left) : Exception($"only {left} {item} left")
{
    public string Item { get; } = item;
    public int Left { get; } = left;
}

class Shop(int stock)
{
    public int Order(string item, int qty)
    {
        if (qty <= 0) throw new ArgumentException("quantity must be positive");
        if (qty > stock) throw new OutOfStockException(item, stock);
        stock -= qty;
        return stock;
    }
}
```
```output
ordered 3, 2 left
bad order: quantity must be positive
only 2 rice left
ordered 2, 0 left
```

The custom exception carries `Item` and `Left`, so the handler can make decisions without parsing a message.

## When not to use exceptions

Exceptions are for **unexpected** problems. When failure is a normal outcome (user typed letters, key not present), use the **Try pattern**: `int.TryParse`, `dict.TryGetValue`, or your own `bool TryX(…, out T result)`. It is faster and makes the caller handle the failure on purpose. Objects that hold resources implement `IDisposable`; `using` disposes them even when an exception passes through.

```csharp run
static bool TryParseAge(string text, out int age, out string error)
{
    error = "";
    if (!int.TryParse(text, out age))
        error = $"\"{text}\" is not a number";
    else if (age is < 0 or > 150)
        error = $"{age} is out of range";
    return error == "";
}

foreach (string input in new[] { "42", "abc", "200" })
    Console.WriteLine(TryParseAge(input, out int age, out string error) ? $"age {age}" : $"error: {error}");

try
{
    using var log = new Log("job");
    Console.WriteLine("working");
    throw new InvalidOperationException("something broke");
}
catch (InvalidOperationException e)
{
    Console.WriteLine($"caught: {e.Message}");
}

class Log(string name) : IDisposable
{
    public void Dispose() => Console.WriteLine($"closed {name}");
}
```
```output
age 42
error: "abc" is not a number
error: 200 is out of range
working
closed job
caught: something broke
```

`Dispose` ran before the `catch` block, as the exception left the `using` scope: cleanup happens on every way out.

<!-- quiz -->
1. Which catch block runs for a FormatException?
   - [x] The first one whose type matches
   - [ ] All of them
   - [ ] The last one
   > Put specific types before Exception.
2. When does `finally` run?
   - [x] Always, after try (and catch)
   - [ ] Only on errors
   - [ ] Never
   > It is for cleanup.
3. What does `catch (E e) when (e.Left == 0)` do?
   - [x] Catches E only when the condition is true
   - [ ] Always catches E
   - [ ] Throws again
   > An exception filter.
4. When is the Try pattern better than exceptions?
   - [x] When failure is an expected outcome, like bad user input
   - [ ] Never
   - [ ] For bugs
   > Exceptions are for the unexpected.
<!-- /quiz -->
