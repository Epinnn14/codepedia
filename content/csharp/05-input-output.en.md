---
title: Input and output
level: beginner
minutes: 25
summary: Reading lines with Console.ReadLine until null, parsing with Split and TryParse, formatting with alignment and format strings, and writing errors to Console.Error.
---

## Reading input

`Console.ReadLine()` returns the next line without its newline, or `null` when the input has ended, so `while ((line = Console.ReadLine()) != null)` reads every line. A line is text: split it into words with `Split`, then convert each word with `int.TryParse` or `double.TryParse`, which return `false` for bad input instead of throwing.

```csharp run stdin="Sari 24\n1.5 2.25\n3 x\n"
string? first = Console.ReadLine();
string[] parts = (first ?? "").Split(' ');
string name = parts[0];
int age = int.Parse(parts[1]);
Console.WriteLine($"{name} will be {age + 1} next year");

double sum = 0;
int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    foreach (string word in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        if (double.TryParse(word, out double value))
        {
            sum += value;
            count++;
        }
    }
}
Console.WriteLine($"{count} numbers, sum {sum}");
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`string?` says the variable may be `null`; `first ?? ""` turns a missing line into an empty string. Number parsing uses the current culture: on a machine set to Indonesian, `"1.5"` would be read differently, so programs that read data files pass `CultureInfo.InvariantCulture` (the browser build here is always invariant).

## Validating each line

For line-oriented input, handle every line separately and report problems instead of crashing. `TryParse` gives you both the answer and whether it worked.

```csharp run stdin="21\n12abc\n\n-4\n"
int number = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    number++;
    if (line.Length == 0)
        Console.WriteLine($"{number}: empty");
    else if (long.TryParse(line, out long value))
        Console.WriteLine($"{number}: {value} doubled is {value * 2}");
    else
        Console.WriteLine($"{number}: \"{line}\" is not a number");
}
```
```output
1: 21 doubled is 42
2: "12abc" is not a number
3: empty
4: -4 doubled is -8
```

## Formatting output

Interpolation holes accept an **alignment** after a comma and a **format** after a colon: `{name,-12}` left-aligns in 12 columns, `{total,12:N2}` right-aligns with thousands separators and two decimals. Common formats: `N2` (number), `F1` (fixed decimals), `D3` (padded integer), `X` (hex), `P1` (percent), `E2` (scientific). `Console.Error.WriteLine` writes to standard error, which stays separate from the real output.

```csharp run
string[] items = { "tea", "fried rice", "cake" };
int[] qty = { 2, 1, 3 };
decimal[] price = { 5000m, 25000m, 18000.5m };

Console.WriteLine($"{"item",-12}{"qty",4}{"total",12}");
for (int i = 0; i < items.Length; i++)
{
    Console.WriteLine($"{items[i],-12}{qty[i],4}{qty[i] * price[i],12:N2}");
}
Console.WriteLine($"{42:D5}|{255:X}|{1234.5:E2}|{0.125:P1}|{2.0 / 3:F3}");
Console.Error.WriteLine("this line goes to stderr");
```
```output
item         qty       total
tea            2   10,000.00
fried rice     1   25,000.00
cake           3   54,001.50
00042|FF|1.23E+003|12.5 %|0.667
this line goes to stderr
```

On this page stderr is shown after the normal output.

<!-- quiz -->
1. What does Console.ReadLine() return at the end of input?
   - [x] null
   - [ ] An empty string
   - [ ] -1
   > An empty line is "", not null.
2. Why prefer TryParse over Parse for input?
   - [x] It returns false instead of throwing on bad text
   - [ ] It is faster
   - [ ] Parse does not exist
   > Bad input is expected, not exceptional.
3. What does `{x,-8}` do in an interpolated string?
   - [x] Left-aligns x in 8 columns
   - [ ] Right-aligns
   - [ ] Prints 8 decimals
   > A positive width right-aligns.
4. Which format prints 1234567.891 as 1,234,567.89?
   - [x] `N2`
   - [ ] `F2`
   - [ ] `D2`
   > F2 has no separators.
<!-- /quiz -->
