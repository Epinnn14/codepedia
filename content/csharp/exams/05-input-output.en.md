---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `Console.ReadLine()` return when the input has ended?
   - [x] null
   - [ ] An empty string
   - [ ] It throws
   > An empty line returns "".
2. What does `{x,-8}` do in an interpolated string?
   - [x] Left-aligns x in 8 columns
   - [ ] Right-aligns x in 8 columns
   - [ ] Subtracts 8
   > A positive width right-aligns.
3. Does `int.TryParse(" 5", out int n)` succeed?
   - [x] Yes, surrounding spaces and a sign are allowed
   - [ ] No
   - [ ] It throws
   > Check the text yourself for a stricter rule.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```csharp starter
long grand = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    // your code here
}
Console.WriteLine(new string('-', 20));
```

```csharp solution
long grand = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    string name = p[0];
    int qty = int.Parse(p[1]);
    long total = qty * long.Parse(p[2]);
    grand += total;
    Console.WriteLine($"{name,-8}{qty,3} {total,8}");
}
Console.WriteLine(new string('-', 20));
Console.WriteLine($"{"TOTAL",-12}{grand,8}");
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In `{value,width}` a positive width pads on the left (right-aligned) and a negative width pads on the right (left-aligned). Widths are minimums: a longer value is printed in full.

**Practice.** Keeping a running `grand` total while printing each row avoids a second pass over the input.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.

```csharp starter
static bool IsCleanInt(string s, out int value)
{
    // your code here
    value = 0;
    return false;
}

int n = 0;
long sum = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
}
Console.WriteLine($"sum {sum}");
```

```csharp solution
static bool IsCleanInt(string s, out int value)
{
    value = 0;
    string digits = s.StartsWith('-') ? s[1..] : s;
    if (digits.Length == 0 || !digits.All(char.IsDigit))
        return false;
    return int.TryParse(s, out value);
}

int n = 0;
long sum = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
    if (line.Length == 0)
    {
        Console.WriteLine($"{n}: empty");
    }
    else if (IsCleanInt(line, out int value))
    {
        sum += value;
        Console.WriteLine($"{n}: ok {value}");
    }
    else
    {
        Console.WriteLine($"{n}: bad \"{line}\"");
    }
}
Console.WriteLine($"sum {sum}");
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Theory.** `int.TryParse` returns `false` instead of throwing, but it is lenient: it accepts `" 5"` and `"+7"`. When the rule is stricter, check the characters first (`All(char.IsDigit)`), then let `TryParse` handle the range. An `out` parameter lets one method return both a success flag and a value.

**Practice.** Inside an interpolated string, `\"` writes a literal quote.
<!-- /task -->
