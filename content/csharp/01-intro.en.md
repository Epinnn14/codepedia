---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What C# and .NET are for, top-level statements and Console.WriteLine, string interpolation, compile errors, and exceptions that stop a program.
---

## What C# is

C# is a statically typed, garbage-collected language from Microsoft that runs on .NET. It is used for web back ends (ASP.NET Core), desktop and mobile apps, cloud services, and games (Unity scripts are written in C#). It looks like Java and C++, and adds many conveniences: properties, records, LINQ queries, pattern matching and `async`/`await`.

On this page your program is compiled by **Roslyn**, the real C# compiler, and run on .NET built for WebAssembly. A few parts of .NET are not available in the browser (threads, `async`/`await` and parts of the file system); the lessons point them out where they matter.

<!-- diagram: how-code-runs -->

## Your first program

Modern C# lets a program start with **top-level statements**: the file's statements simply run from top to bottom, and the compiler wraps them in a `Main` method for you. `Console.WriteLine` prints a line, `Console.Write` prints without a newline. A string starting with `$` is **interpolated**: expressions in `{ }` are evaluated and inserted.

```csharp run
Console.WriteLine("hello what can we build now?");
int year = 2026;
Console.WriteLine($"{20} lessons in {year}");
Console.WriteLine("plain " + "concatenation also works");
Console.Write("no newline, ");
Console.WriteLine("then one");
```
```output
hello what can we build now?
20 lessons in 2026
plain concatenation also works
no newline, then one
```

Statements end with `;`. The same program written the classic way has a `class Program` with a `static void Main()` method; you will see both styles, and both are compiled the same way.

## Comments and compile errors

`//` comments run to the end of the line, `/* … */` can span lines, and `///` above a type or method is an XML documentation comment that editors show as help. C# is compiled before it runs: Roslyn checks every type, and when it refuses it prints the file, line and column, an error code such as `CS1503`, and the problem.

```csharp run
using System;

class Program
{
    /// <summary>Adds 11% tax to a price in rupiah.</summary>
    static int WithTax(int price)
    {
        return price + price * 11 / 100;
    }

    static void Main()
    {
        Console.WriteLine("start");
        int total = WithTax("12500");
        Console.WriteLine(total);
    }
}
```
```output
Program.cs(14,29): error CS1503: Argument 1: cannot convert from 'string' to 'int'
```

The error code (`CS1503`) can be searched online for a full explanation. Nothing runs until the program compiles, so `start` is not printed.

## Exceptions

Some mistakes can only be found while the program runs: dividing by zero, reading past the end of an array, converting `"abc"` to a number. C# reports them by **throwing an exception**. If nothing catches it (lesson 13), the program stops and prints the exception's type and where it happened. Output printed before that point stays.

```csharp run
int[] scores = { 90, 75 };
Console.WriteLine($"first {scores[0]}, length {scores.Length}");
Console.WriteLine("before");
Console.WriteLine(scores[2]);
Console.WriteLine("never printed");
```
```output
first 90, length 2
before
Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
   at Program.<Main>$(String[] args)
```

`IndexOutOfRangeException` names the problem. Unlike C and C++, .NET checks every array index, so this kind of bug is always caught instead of silently reading other memory.

<!-- quiz -->
1. What are top-level statements?
   - [x] Statements written directly in the file that the compiler wraps in Main
   - [ ] Comments
   - [ ] A kind of class
   > Only one file in a program may use them.
2. What does `$"{a} + {b}"` produce for a = 2, b = 3?
   - [x] "2 + 3"
   - [ ] "5"
   - [ ] "{a} + {b}"
   > Each {…} is replaced by the value.
3. What happens when code reads `arr[5]` from a 2-element array?
   - [x] An IndexOutOfRangeException is thrown
   - [ ] It returns 0
   - [ ] It reads random memory
   > .NET checks every index.
4. What does an error code like CS1503 tell you?
   - [x] A specific compiler error you can look up
   - [ ] The line number
   - [ ] A warning
   > The line and column come before it.
<!-- /quiz -->
