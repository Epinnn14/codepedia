---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic and integer division, %, increment and compound assignment, comparisons and logic with short-circuiting, the null operators ?? and ?., bitwise operators, and checked overflow.
---

## Arithmetic

`+ - * /` follow the usual precedence. Dividing two integers truncates toward zero, and `%` gives the remainder with the sign of the left operand. `x += 5` updates in place and `x++` adds one. `Math` provides `Pow`, `Sqrt`, `Round`, `Abs`, `Max` and friends.

```csharp run
Console.WriteLine($"{17 + 5} {17 - 5} {17 * 5} {17 / 5} {17 % 5}");
Console.WriteLine($"{-7 / 2} {-7 % 2} {17 / 5.0}");
Console.WriteLine($"{Math.Pow(2, 10)} {Math.Sqrt(81)} {Math.Round(2.5)} {Math.Round(2.5, MidpointRounding.AwayFromZero)} {Math.Abs(-4)}");
int stock = 10;
stock -= 3;
stock *= 2;
stock++;
Console.WriteLine(stock);
int seconds = 3725;
Console.WriteLine($"{seconds / 3600}:{seconds % 3600 / 60:D2}:{seconds % 60:D2}");
```
```output
22 12 85 3 2
-3 -1 3.4
1024 9 2 3 4
15
1:02:05
```

`Math.Round(2.5)` gives 2: by default .NET rounds halves to the nearest even number. Pass `MidpointRounding.AwayFromZero` for the school rule. `{x:D2}` pads an integer to two digits.

## Comparison, logic and null operators

Comparisons return `bool`. `&&` and `||` **short-circuit**: the right side runs only when needed, so `n != 0 && total / n > 10` is safe. Two operators help with `null`: `a ?? b` gives `b` when `a` is null, and `a?.Length` gives `null` instead of throwing when `a` is null.

```csharp run
int age = 20, n = 0, total = 50;
Console.WriteLine($"{age >= 18} {age == 21} {age != 21}");
Console.WriteLine($"{age > 18 && age < 30} {age < 13 || age > 60} {!(age > 18)}");
Console.WriteLine(n != 0 && total / n > 10 ? "high average" : "no average");

string? nickname = null;
Console.WriteLine(nickname ?? "(no nickname)");
Console.WriteLine(nickname?.Length ?? 0);
nickname ??= "Sari"; // assign only if null
Console.WriteLine($"{nickname} {nickname.Length}");
Console.WriteLine($"{"apple" == "apple"} {string.Compare("apple", "banana") < 0}");
```
```output
True False True
True False False
no average
(no nickname)
0
Sari 4
True True
```

`==` on strings compares their contents in C#. `string.Compare` orders them.

## Bits and overflow

`& | ^ ~ << >>` work on bits; `[Flags]` enums use them for sets of options. By default integer arithmetic **wraps around** silently on overflow. Wrap a calculation in `checked(…)` (or enable checking for the whole project) to get an `OverflowException` instead.

```csharp run
var perms = Permission.Read | Permission.Write;
Console.WriteLine($"{perms} {perms.HasFlag(Permission.Write)} {(perms & Permission.Exec) != 0}");
perms &= ~Permission.Write;
Console.WriteLine($"{perms} {1 << 10} {0x2A ^ 0xFF}");

int big = int.MaxValue;
Console.WriteLine(unchecked(big + 1));
try
{
    int next = checked(big + 1);
    Console.WriteLine(next);
}
catch (OverflowException)
{
    Console.WriteLine("checked: overflow detected");
}

[Flags]
enum Permission { None = 0, Read = 1, Write = 2, Exec = 4 }
```
```output
Read, Write True False
Read 1024 213
-2147483648
checked: overflow detected
```

A `[Flags]` enum prints the names of the set bits. Type declarations such as the `enum` go after the top-level statements in the same file.

<!-- quiz -->
1. What is `Math.Round(2.5)` in .NET?
   - [x] 2
   - [ ] 3
   - [ ] 2.5
   > Halves go to the nearest even number by default.
2. What does `name?.Length` give when name is null?
   - [x] null
   - [ ] 0
   - [ ] An exception
   > Combine with ?? for a default.
3. What does `int.MaxValue + 1` give without checked?
   - [x] int.MinValue (it wraps)
   - [ ] An exception
   - [ ] int.MaxValue
   > checked(...) throws OverflowException.
4. How does `==` compare two strings in C#?
   - [x] By content
   - [ ] By reference
   - [ ] By length
   > string overloads ==.
<!-- /quiz -->
