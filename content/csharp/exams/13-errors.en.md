---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which block runs whether or not an exception was thrown?
   - [x] finally
   - [ ] catch
   - [ ] else
   > using is a shorthand for try/finally with Dispose.
2. Why is `catch (Exception)` around a whole program usually a bad idea?
   - [x] It hides bugs you did not expect
   - [ ] It does not compile
   - [ ] It is slow
   > Catch the specific exceptions you can handle.
3. What does `throw;` inside a catch block do?
   - [x] Rethrows the same exception and keeps its stack trace
   - [ ] Throws a new empty exception
   - [ ] Ends the program
   > throw e; resets the stack trace.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `static (string Key, int Value) ParseLine(string line)` that throws a custom `ConfigException` with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the exception per line and print `<key> = <value>` or `line <n>: <message>`.

```csharp starter
static (string Key, int Value) ParseLine(string line)
{
    // your code here
    return ("", 0);
}

int n = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
}

class ConfigException(string message) : Exception(message);
```

```csharp solution
static (string Key, int Value) ParseLine(string line)
{
    int eq = line.IndexOf('=');
    if (eq < 0)
        throw new ConfigException("missing '='");
    string key = line[..eq].Trim();
    string value = line[(eq + 1)..].Trim();
    if (key.Length == 0)
        throw new ConfigException("empty key");
    if (!int.TryParse(value, out int number) || number is < 0 or > 65535)
        throw new ConfigException("bad number");
    return (key, number);
}

int n = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
    try
    {
        var (key, value) = ParseLine(line);
        Console.WriteLine($"{key} = {value}");
    }
    catch (ConfigException e)
    {
        Console.WriteLine($"line {n}: {e.Message}");
    }
}

class ConfigException(string message) : Exception(message);
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** A custom exception class (`ConfigException : Exception`) lets callers catch exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. The message is passed to the base constructor and read back through `e.Message`. The `try` sits inside the loop, so one bad line does not stop the others.

**Practice.** A method that returns a tuple `(string Key, int Value)` can be deconstructed at the call site with `var (key, value) = …`.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Parse with `long.Parse` and let the exceptions tell what went wrong: print the result, `invalid` when a word on the line is not a number (`FormatException`), or `undefined` for a zero divisor (`DivideByZeroException`).

```csharp starter
static long Chain(List<long> nums)
{
    // your code here
    return 0;
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    Console.WriteLine(line);
}
```

```csharp solution
static long Chain(List<long> nums)
{
    long value = nums[0];
    foreach (long d in nums.Skip(1))
        value /= d;
    return value;
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    try
    {
        var nums = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(long.Parse).ToList();
        Console.WriteLine(Chain(nums));
    }
    catch (FormatException)
    {
        Console.WriteLine("invalid");
    }
    catch (DivideByZeroException)
    {
        Console.WriteLine("undefined");
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** Integer division by zero throws `DivideByZeroException` in C#; `long.Parse` throws `FormatException` for text that is not a number. Several `catch` blocks after one `try` handle each kind differently. `ToList()` parses every word before any division, so a bad word is reported even when a zero comes first.

**Practice.** `Chain` stays simple because it does not handle errors itself; the caller, which knows what to print, catches them.
<!-- /task -->
