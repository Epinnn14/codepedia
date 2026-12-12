---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `7 / 2` in C#?
   - [x] 3
   - [ ] 3.5
   - [ ] 4
   > Both operands are int, so the fraction is dropped.
2. What is `-7 % 3`?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > The remainder takes the sign of the left operand.
3. What does `checked(x + y)` do when the sum overflows?
   - [x] Throws OverflowException
   - [ ] Wraps around silently
   - [ ] Returns 0
   > By default integer arithmetic wraps.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```csharp starter
int total = int.Parse(Console.ReadLine()!);
// your code here
```

```csharp solution
int total = int.Parse(Console.ReadLine()!);
int hours = total / 3600;
int minutes = total % 3600 / 60;
int seconds = total % 60;
Console.WriteLine($"{hours}:{minutes:D2}:{seconds:D2}");
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** `/` on integers gives the whole quotient and `%` gives the remainder. `total % 3600` is what is left after whole hours, and dividing that by 60 gives the minutes. `%` and `/` have the same precedence and run left to right.

**Practice.** `:D2` pads an integer to two digits with a leading zero.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `byte`, otherwise `a+b=overflow`. Use a `checked` conversion to detect the overflow.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] parts = line.Split(' ');
    byte a = byte.Parse(parts[0]);
    byte b = byte.Parse(parts[1]);
    // your code here
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] parts = line.Split(' ');
    byte a = byte.Parse(parts[0]);
    byte b = byte.Parse(parts[1]);
    try
    {
        byte sum = checked((byte)(a + b));
        string parity = sum % 2 == 0 ? "even" : "odd";
        Console.WriteLine($"{a}+{b}={sum} {parity}");
    }
    catch (OverflowException)
    {
        Console.WriteLine($"{a}+{b}=overflow");
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** `a + b` on two bytes is computed as `int`, so the sum itself never overflows. Converting it back to `byte` would silently keep only the low 8 bits (`250 + 10` becomes `4`); inside `checked(...)` the conversion throws `OverflowException` instead.

**Practice.** The `?:` operator picks between two strings in one expression.
<!-- /task -->
