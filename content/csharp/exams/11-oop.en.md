---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. What does `public decimal Balance { get; private set; }` allow?
   - [x] Anyone can read it; only the class can change it
   - [ ] Anyone can change it
   - [ ] Nobody can read it
   > Encapsulation protects the invariants.
2. How do two `record` instances compare with `==`?
   - [x] By their values
   - [ ] By reference
   - [ ] They cannot be compared
   > Classes compare by reference by default.
3. Which keyword lets a subclass replace a base method?
   - [x] virtual in the base and override in the subclass
   - [ ] new in both
   - [ ] static
   > Methods are not virtual by default.
<!-- /quiz -->

<!-- task -->
## Bank account

Write `class Account` with a constructor taking the owner, read-only properties `Owner` and `Balance` (balance changes only inside the class), `void Deposit(long amount)` and `bool Withdraw(long amount)` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```csharp starter
var account = new Account(Console.ReadLine()!);
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long amount = long.Parse(p[1]);
}
Console.WriteLine($"{account.Owner}: {account.Balance}");

class Account
{
    // your code here
    public Account(string owner) => Owner = owner;
    public string Owner { get; }
    public long Balance { get; }
}
```

```csharp solution
var account = new Account(Console.ReadLine()!);
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long amount = long.Parse(p[1]);
    bool ok = true;
    if (p[0] == "deposit")
        account.Deposit(amount);
    else
        ok = account.Withdraw(amount);
    Console.WriteLine(ok ? $"ok {account.Balance}" : $"error: insufficient funds ({account.Balance})");
}
Console.WriteLine($"{account.Owner}: {account.Balance}");

class Account
{
    public Account(string owner) => Owner = owner;
    public string Owner { get; }
    public long Balance { get; private set; }

    public void Deposit(long amount) => Balance += amount;

    public bool Withdraw(long amount)
    {
        if (amount > Balance)
            return false;
        Balance -= amount;
        return true;
    }
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** `Owner { get; }` can only be set in the constructor, and `Balance { get; private set; }` can be read by anyone but changed only by the class's own methods. That is encapsulation: the only way to lower the balance is `Withdraw`, which refuses to go below zero, so no caller can break that rule.

**Practice.** Returning `bool` from `Withdraw` lets the caller decide what to print; the class does not write to the console itself.
<!-- /task -->

<!-- task -->
## Money type

Write `readonly record struct Money(long Amount) : IComparable<Money>` with `operator +`, `operator *` by an `int`, `CompareTo`, and a `ToString()` that returns `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.

```csharp starter
var lines = new List<Money>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    var price = new Money(long.Parse(p[0]));
    int qty = int.Parse(p[1]);
}

readonly record struct Money(long Amount)
{
    // your code here
}
```

```csharp solution
var lines = new List<Money>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    var price = new Money(long.Parse(p[0]));
    int qty = int.Parse(p[1]);
    Money total = price * qty;
    lines.Add(total);
    Console.WriteLine($"{qty} x {price} = {total}");
}
Money sum = new(0);
foreach (Money m in lines)
    sum += m;
Console.WriteLine($"total {sum}");
Console.WriteLine($"max {lines.Max()}");

readonly record struct Money(long Amount) : IComparable<Money>
{
    public static Money operator +(Money a, Money b) => new(a.Amount + b.Amount);
    public static Money operator *(Money a, int n) => new(a.Amount * n);
    public int CompareTo(Money other) => Amount.CompareTo(other.Amount);
    public override string ToString() => "Rp" + Amount.ToString("N0").Replace(',', '.');
}
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Theory.** A `record struct` is a value type with value equality and a generated constructor; `readonly` makes every field immutable, so `+` and `*` return new values. Operators are `public static` methods named `operator +`. Implementing `IComparable<Money>` is what lets `Max()` find the largest line, and overriding `ToString()` is what string interpolation calls.

**Practice.** `ToString("N0")` inserts group separators for the invariant culture (`1,250,000`); replacing `,` with `.` gives the Indonesian style.
<!-- /task -->
