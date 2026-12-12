---
title: Strings and text
level: beginner
minutes: 25
summary: Immutable strings, Length, Substring, IndexOf, Contains, Replace, Split and Join, Trim and case, comparing with StringComparison, StringBuilder, and format strings.
---

## Strings are immutable

A `string` never changes after it is created: methods like `ToUpper`, `Replace` and `Trim` return a **new** string. Useful members: `Length`, `s[i]` (a `char`), `Substring(start, length)`, `IndexOf` (−1 when missing), `Contains`, `StartsWith`, `EndsWith`, `Split`, `string.Join`. Indexes start at 0.

```csharp run
string email = "sari.dewi@example.com";
int at = email.IndexOf('@');
Console.WriteLine($"{email.Length} {at}");
Console.WriteLine($"{email.Substring(0, at)} | {email.Substring(at + 1)} | {email[^3..]}");
Console.WriteLine($"{email.EndsWith(".com")} {email.Contains("dewi")} {email.IndexOf("xyz")}");

string messy = "  Hello, World  ";
string clean = messy.Trim();
Console.WriteLine($"[{clean}] [{messy}] {clean.ToUpper()} {clean.Replace("World", "Dunia")}");
string[] parts = "nasi,mie,,sate".Split(',');
Console.WriteLine($"{parts.Length} {string.Join(" | ", parts)}");
Console.WriteLine(string.Join("-", "a  b   c".Split(' ', StringSplitOptions.RemoveEmptyEntries)));
```
```output
21 9
sari.dewi | example.com | com
True True -1
[Hello, World] [  Hello, World  ] HELLO, WORLD Hello, Dunia
4 nasi | mie |  | sate
a-b-c
```

`email[^3..]` uses a **range**: `^3` counts from the end, so it takes the last three characters. `StringSplitOptions.RemoveEmptyEntries` drops the empty pieces between repeated separators. `Trim` left `messy` unchanged because strings are immutable.

## Comparing and changing case

`==` compares exactly. For case-insensitive comparisons pass `StringComparison.OrdinalIgnoreCase` to `Equals`, `StartsWith` or `Contains`, rather than lower-casing both sides. `char` has helpers such as `char.IsDigit`, `char.IsLetter` and `char.ToUpper`.

```csharp run
string input = "YES";
Console.WriteLine($"{input == "yes"} {input.Equals("yes", StringComparison.OrdinalIgnoreCase)}");

string text = "Halo, Dunia 2026";
int digits = 0;
foreach (char c in text)
{
    if (char.IsDigit(c)) digits++;
}
char[] chars = text.ToCharArray();
Array.Reverse(chars);
Console.WriteLine($"{digits} digits, reversed: {new string(chars)}");
Console.WriteLine($"{"café".Length} chars, {new string('-', 10)}");
string title = string.Join(" ", "budi santoso".Split(' ').Select(w => char.ToUpper(w[0]) + w.Substring(1)));
Console.WriteLine(title);
```
```output
False True
4 digits, reversed: 6202 ainuD ,olaH
4 chars, ----------
Budi Santoso
```

A .NET `string` is a sequence of UTF-16 characters, so `"café".Length` is 4. `Select` (from LINQ, lesson 16) transforms each word.

## Building strings and formatting

Because strings are immutable, `s += x` in a loop creates a new string every time. `StringBuilder` (in `System.Text`) appends into one growing buffer and is the right tool for loops. Interpolation and `string.Format` accept an **alignment** and a **format**: `{name,-8}` left-aligns in 8 columns, `{price,10:N2}` right-aligns with thousands separators and 2 decimals.

```csharp run
using System.Text;

var sb = new StringBuilder();
for (int i = 1; i <= 5; i++)
{
    sb.Append(i * i);
    if (i < 5) sb.Append(", ");
}
Console.WriteLine(sb.ToString());

Console.WriteLine($"{"item",-8}|{"price",10}|");
Console.WriteLine($"{"tea",-8}|{5000m,10:N2}|");
Console.WriteLine($"{"rice",-8}|{125000.5m,10:N2}|");
Console.WriteLine(string.Format("{0} has {1:F1}% of {2:N0}", "Sari", 12.345, 1234567));
Console.WriteLine($"{7:D3} {255:X} {0.256:P1}");
```
```output
1, 4, 9, 16, 25
item    |     price|
tea     |  5,000.00|
rice    |125,000.50|
Sari has 12.3% of 1,234,567
007 FF 25.6 %
```

<!-- quiz -->
1. What does `s.ToUpper()` do to s?
   - [x] Nothing; it returns a new string
   - [ ] Changes s in place
   - [ ] Throws
   > Strings are immutable.
2. What does `s.IndexOf("x")` return when "x" is missing?
   - [x] -1
   - [ ] 0
   - [ ] null
   > Check before using it as an index.
3. Why use StringBuilder in a loop?
   - [x] It appends into one buffer instead of creating a new string each time
   - [ ] It is required
   - [ ] It sorts text
   > Call ToString at the end.
4. What does `{price,10:N2}` do?
   - [x] Right-aligns in 10 columns with separators and 2 decimals
   - [ ] Prints 10 decimals
   - [ ] Left-aligns
   > A negative width left-aligns.
<!-- /quiz -->
