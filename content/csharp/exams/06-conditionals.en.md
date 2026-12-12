---
title: Exam: Conditions and decisions
---

<!-- quiz -->
1. What does a `switch` expression do when no arm matches and there is no `_` arm?
   - [x] Throws SwitchExpressionException
   - [ ] Returns null
   - [ ] Returns 0
   > The compiler also warns about it.
2. Can a C# `switch` statement fall through from one case to the next?
   - [x] No, each non-empty case must end with break, return or goto
   - [ ] Yes, like C
   - [ ] Only for strings
   > Empty cases can be stacked.
3. What does `score is >= 85 and <= 100` test?
   - [x] That score is in the range 85 to 100
   - [ ] That score equals 85
   - [ ] It does not compile
   > Relational patterns combine with and/or/not.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use a `switch` expression with relational patterns.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    // your code here
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    string grade = int.TryParse(line, out int score)
        ? score switch
        {
            > 100 or < 0 => "invalid",
            >= 85 => "A",
            >= 70 => "B",
            >= 55 => "C",
            _ => "D",
        }
        : "invalid";
    Console.WriteLine($"{line} {grade}");
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** Arms of a `switch` expression are tried from top to bottom, so after `> 100 or < 0` is ruled out, `>= 85` only needs the lower bound. The `_` arm catches everything left. Testing for invalid values first keeps the other arms simple.

**Practice.** `int.TryParse(line, out int score)` declares `score` inside the condition, and it is only used on the branch where parsing succeeded.
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator character `+ - * / %`, separated by spaces. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long a = long.Parse(p[0]);
    char op = p[1][0];
    long b = long.Parse(p[2]);
    // your code here
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long a = long.Parse(p[0]);
    char op = p[1][0];
    long b = long.Parse(p[2]);
    switch (op)
    {
        case '+':
            Console.WriteLine(a + b);
            break;
        case '-':
            Console.WriteLine(a - b);
            break;
        case '*':
            Console.WriteLine(a * b);
            break;
        case '/' or '%' when b == 0:
            Console.WriteLine("error: division by zero");
            break;
        case '/':
            Console.WriteLine(a / b);
            break;
        case '%':
            Console.WriteLine(a % b);
            break;
        default:
            Console.WriteLine($"error: unknown operator {op}");
            break;
    }
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Theory.** A `case` can combine patterns (`'/' or '%'`) and add a `when` guard, so the zero check sits next to the operators it protects. Integer division truncates towards zero (`-9 / 2` is `-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`).

**Practice.** Every non-empty case ends with `break`; C# does not let a case fall into the next one by accident.
<!-- /task -->
