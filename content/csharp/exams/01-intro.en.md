---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which statement prints a line in C#?
   - [x] `Console.WriteLine("hi");`
   - [ ] `print("hi")`
   - [ ] `System.out.println("hi");`
   > Console.Write prints without the newline.
2. What are top-level statements?
   - [x] Code written directly in Program.cs; the compiler wraps it in Main
   - [ ] Comments at the top of a file
   - [ ] Statements that run before using
   > Only one file per project may have them.
3. What does `dotnet run` do?
   - [x] Builds the project to IL, then runs it on the .NET runtime
   - [ ] Interprets the source line by line
   - [ ] Only checks syntax
   > The JIT turns IL into machine code while it runs.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to C#.` and `<name> has <n> characters.` where `n` is the name's length.

```csharp starter
string name = Console.ReadLine() ?? "";
// your code here
Console.WriteLine(name);
```

```csharp solution
string name = Console.ReadLine() ?? "";
Console.WriteLine($"Hello, {name}!");
Console.WriteLine("Welcome to C#.");
Console.WriteLine($"{name} has {name.Length} characters.");
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C#.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C#.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C#.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `Console.ReadLine()` returns the whole line without its newline, so names with spaces stay intact. It returns `null` at the end of input, which is why its type is `string?`; `?? ""` turns that into an empty string. An interpolated string (`$"…{expr}…"`) puts values straight into the text.

**Practice.** `name.Length` is a property, not a method, so it has no parentheses.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```csharp starter
string name = Console.ReadLine() ?? "";
// your code here
Console.WriteLine($"| {name} |");
```

```csharp solution
string name = Console.ReadLine() ?? "";
string edge = "+" + new string('-', name.Length + 2) + "+";
Console.WriteLine(edge);
Console.WriteLine($"| {name} |");
Console.WriteLine(edge);
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** `new string(ch, count)` builds a string of one repeated character, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

**Practice.** A variable named for what it holds (`edge`) makes the three output lines easy to read.
<!-- /task -->
