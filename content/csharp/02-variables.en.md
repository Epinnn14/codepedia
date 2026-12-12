---
title: Variables, values and types
level: beginner
minutes: 20
summary: Declaring variables, int, long, double, decimal, bool, char and string, var, const, value and reference types, nullable types, and converting with Parse, TryParse and casts.
---

## Declaring variables

A variable has a type and a name: `int count = 3;`. `var` lets the compiler infer the type from the value (`var city = "Bandung";` is a `string`); the type is still fixed. Common types:

- `int` (32-bit) and `long` (64-bit) for whole numbers.
- `double` for measurements, and `decimal` for **money**, because it stores decimal fractions exactly.
- `bool`, `char` (one UTF-16 character, in single quotes) and `string`.

C# requires a local variable to be assigned before it is read; the compiler rejects code that might read an unassigned variable.

```csharp run
int count = 3;
count += 1;
long population = 8_100_000_000; // _ separates digits
double distance = 12.5;
decimal price = 12500.50m;        // m marks a decimal literal
bool paid = true;
char grade = 'A';
string name = "Sari";
var city = "Bandung";             // inferred: string
Console.WriteLine($"{count} {population} {distance} {price} {paid} {grade} {name} {city}");
Console.WriteLine($"{0.1 + 0.2} vs {0.1m + 0.2m}");
Console.WriteLine($"{int.MaxValue} {long.MaxValue}");
```
```output
4 8100000000 12.5 12500.50 True A Sari Bandung
0.30000000000000004 vs 0.3
2147483647 9223372036854775807
```

`0.1 + 0.2` in `double` is not exactly `0.3`, because binary floating point cannot store 0.1 exactly; `decimal` can, which is why it is used for prices and balances.

## Constants, value types and null

`const` declares a value fixed at compile time. Types like `int`, `double`, `bool` and structs are **value types**: assigning copies the value. Classes, arrays and `string` are **reference types**: a variable holds a reference to an object (lesson 17). Value types cannot be `null` unless you mark them nullable with `?`: `int? age = null;`.

```csharp run
const decimal TaxRate = 0.11m;
const int MaxUsers = 100;
Console.WriteLine($"{MaxUsers} {TaxRate} {20000m * (1 + TaxRate)}");

int a = 5;
int b = a; // a copy
b++;
Console.WriteLine($"{a} {b}");

int? age = null;
Console.WriteLine($"{age.HasValue} {age ?? -1}");
age = 30;
Console.WriteLine($"{age.HasValue} {age.Value}");
```
```output
100 0.11 22200.00
5 6
False -1
True 30
```

`??` gives a fallback when the left side is `null`.

## Converting values

C# converts silently only when no information can be lost (`int` to `long` or `double`). The other direction needs a **cast**, `(int)9.99`, which drops the fraction. Text becomes a number with `int.Parse("42")`, which throws on bad input, or `int.TryParse(text, out int n)`, which returns `false` instead and is the right choice for user input. `Convert.ToInt32(3.5)` rounds rather than truncates.

```csharp run
int whole = 7 / 2;            // 3: integer division
double exact = 7 / 2.0;       // 3.5
double ratio = (double)1 / 3;
int truncated = (int)9.99;    // 9
long big = whole;             // widening: no cast needed
Console.WriteLine($"{whole} {exact} {ratio:F4} {truncated} {big}");

int n = int.Parse("42");
Console.WriteLine(n + 1);
foreach (string text in new[] { "17", "abc", "3.5" })
{
    if (int.TryParse(text, out int value))
        Console.WriteLine($"{text} -> {value}");
    else
        Console.WriteLine($"{text} is not a whole number");
}
Console.WriteLine($"{double.Parse("3.5") * 2} {Convert.ToInt32(3.5)} {Convert.ToInt32(2.5)}");
```
```output
3 3.5 0.3333 9 3
43
17 -> 17
abc is not a whole number
3.5 is not a whole number
7 4 2
```

`Convert.ToInt32` rounds halves to the nearest **even** number ("banker's rounding"), so both 3.5 and 4.5 become 4 and 2.5 becomes 2. `{ratio:F4}` formats with four decimals.

<!-- quiz -->
1. Which type should hold money amounts?
   - [x] `decimal`
   - [ ] `double`
   - [ ] `float`
   > It stores decimal fractions exactly.
2. What does `var x = 4;` make x?
   - [x] An int
   - [ ] Any type
   - [ ] A string
   > The type is inferred once and fixed.
3. Why use `int.TryParse` for user input?
   - [x] It returns false instead of throwing on bad text
   - [ ] It is the only parser
   - [ ] It rounds
   > int.Parse throws FormatException.
4. Can a plain `int` be null?
   - [x] No, use `int?`
   - [ ] Yes
   - [ ] Only in classes
   > Value types need ? to be nullable.
<!-- /quiz -->
