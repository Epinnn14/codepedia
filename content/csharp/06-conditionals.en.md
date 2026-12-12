---
title: Conditions and decisions
level: beginner
minutes: 25
summary: if, else if and else, the ternary operator, switch statements, switch expressions with patterns, relational and logical patterns, and is with type patterns.
---

## if and else

`if (condition) { … } else if (…) { … } else { … }` runs the first branch whose condition is true. The condition must be a `bool`: C# does not treat numbers or `null` as true or false. The ternary `cond ? a : b` picks one of two values.

```csharp run
foreach (int score in new[] { 92, 70, 69, 12, 101 })
{
    string grade;
    if (score < 0 || score > 100)
        grade = "invalid";
    else if (score >= 85)
        grade = "A";
    else if (score >= 70)
        grade = "B";
    else if (score >= 55)
        grade = "C";
    else
        grade = "D";
    Console.WriteLine($"{score} -> {grade}");
}
int items = 3;
Console.WriteLine($"{items} item{(items == 1 ? "" : "s")}");
```
```output
92 -> A
70 -> B
69 -> C
12 -> D
101 -> invalid
3 items
```

The compiler checks that `grade` is assigned on every path before it is printed; removing the `else` would be a compile error.

## switch expressions and patterns

A **switch expression** `value switch { pattern => result, … }` returns a value and is often clearer than a chain of `if`s. Patterns can be constants (`"stop"`), **relational** (`>= 85`), combined with `and`, `or`, `not`, or test properties and types. `_` matches anything. The compiler warns when the patterns do not cover every possible value.

```csharp run
static string Grade(int score) => score switch
{
    < 0 or > 100 => "invalid",
    >= 85 => "A",
    >= 70 => "B",
    >= 55 => "C",
    _ => "D",
};

static decimal ShippingFee(string zone, double kg) => (zone, kg) switch
{
    ("local", <= 1) => 10000m,
    ("local", _) => 18000m,
    ("island", _) => 25000m * (decimal)Math.Ceiling(kg),
    _ => -1,
};

Console.WriteLine($"{Grade(92)} {Grade(55)} {Grade(-3)}");
Console.WriteLine($"{ShippingFee("local", 0.5)} {ShippingFee("island", 2.3)} {ShippingFee("moon", 1)}");

string command = "STOP";
switch (command.ToLower())
{
    case "start":
    case "go":
        Console.WriteLine("starting");
        break;
    case "stop":
        Console.WriteLine("stopping");
        break;
    default:
        Console.WriteLine("unknown");
        break;
}
```
```output
A C invalid
10000 75000 -1
stopping
```

A **tuple pattern** `(zone, kg)` switches on two values at once. The classic `switch` statement also works on strings in C#; every `case` must end with `break` (or `return`), and C# does not allow silent fall-through from one non-empty case into the next.

## Type patterns with is

`x is T t` tests the type and gives you a typed variable in one step. Combined with property patterns (`{ Length: > 3 }`), this replaces many casts and null checks.

```csharp run
object[] things = { 42, "hello", 3.5, null!, "hi", -7 };
foreach (object item in things)
{
    string description = item switch
    {
        int n when n < 0 => $"negative int {n}",
        int n => $"int {n}",
        string { Length: > 3 } s => $"long string \"{s}\"",
        string s => $"short string \"{s}\"",
        null => "nothing",
        _ => $"something else: {item}",
    };
    Console.WriteLine(description);
}
object maybe = "Bandung";
if (maybe is string city && city.StartsWith('B'))
    Console.WriteLine($"{city} starts with B");
```
```output
int 42
long string "hello"
something else: 3.5
nothing
short string "hi"
negative int -7
Bandung starts with B
```

<!-- quiz -->
1. Does `if (1) { … }` compile in C#?
   - [x] No, the condition must be a bool
   - [ ] Yes
   - [ ] Only in unsafe code
   > Write `if (n != 0)`.
2. What does `_` mean in a switch expression?
   - [x] Matches anything (the default)
   - [ ] An error
   - [ ] null only
   > Put it last.
3. What does `x is string s` do?
   - [x] Tests the type and declares s when it matches
   - [ ] Converts x to a string
   - [ ] Compares text
   > A type pattern.
4. Can one case in a switch statement fall into the next?
   - [x] Only empty cases can share a body; non-empty cases need break
   - [ ] Yes, like C
   - [ ] Never
   > Silent fall-through is a compile error.
<!-- /quiz -->
