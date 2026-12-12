---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Classes with fields, properties and methods, constructors and primary constructors, access modifiers, static members, records for data, structs, enums, and overriding ToString.
---

## Classes and properties

A `class` bundles data and behaviour. Data is usually exposed through **properties** (`public decimal Balance { get; private set; }`), which look like fields to callers but let the class control writes. Mark members `private` unless other code needs them. A **constructor** sets up a valid object; C# 12 also allows a **primary constructor** on the class line, `class Account(string owner)`, whose parameter is available in the whole class.

<!-- diagram: class-instances -->

```csharp run
var nina = new Account("Nina");
nina.Deposit(75_000m);
Console.WriteLine(nina.Withdraw(100_000m) ? "ok" : $"refused, balance {nina.Balance}");
nina.Withdraw(25_000m);
Console.WriteLine(nina);
// nina.Balance = 1_000_000m; // error CS0272: the setter is private
Console.WriteLine($"accounts opened: {Account.Opened}");

class Account
{
    public static int Opened { get; private set; }
    public string Owner { get; }
    public decimal Balance { get; private set; }

    public Account(string owner)
    {
        Owner = owner;
        Opened++;
    }

    public void Deposit(decimal amount) => Balance += amount;

    public bool Withdraw(decimal amount)
    {
        if (amount > Balance) return false;
        Balance -= amount;
        return true;
    }

    public override string ToString() => $"{Owner}: {Balance:N0}";
}
```
```output
refused, balance 75000
Nina: 50,000
accounts opened: 1
```

`Owner` has only a `get`, so it can be set in the constructor and never again. `static` members belong to the type, not to one object. Overriding `ToString` controls how the object prints.

## Records, structs and enums

A **record** is a class designed for data: one line declares properties, a constructor, value-based equality (`==` compares contents), a readable `ToString` and deconstruction; `with` makes a changed copy. A **struct** is a value type (copied on assignment), good for small values like a point. An `enum` names a fixed set of states.

```csharp run
var order = new Order(7, "leave at the door", Status.Pending);
var paid = order with { Status = Status.Paid };
Console.WriteLine(order);
Console.WriteLine(paid);
Console.WriteLine($"{order == paid} {order == new Order(7, "leave at the door", Status.Pending)}");
var (id, note, status) = paid;
Console.WriteLine($"#{id} {status} ({(int)status})");

var a = new Point(1, 2);
var b = a;   // struct: a copy
b.X = 10;
Console.WriteLine($"{a.X} {b.X}");

enum Status { Pending, Paid, Shipped }
record Order(int Id, string Note, Status Status);
struct Point(int x, int y)
{
    public int X = x;
    public int Y = y;
}
```
```output
Order { Id = 7, Note = leave at the door, Status = Pending }
Order { Id = 7, Note = leave at the door, Status = Paid }
False True
#7 Paid (1)
1 10
```

Records compare by value, so two separately created orders with the same data are equal. Because `Point` is a struct, changing `b` does not affect `a`.

<!-- quiz -->
1. Why use a property with a private setter?
   - [x] Callers can read it but only the class can change it
   - [ ] It is faster
   - [ ] It is required
   > Encapsulation protects the rules.
2. How does `==` compare two records?
   - [x] By their property values
   - [ ] By reference
   - [ ] By name
   > Classes compare by reference by default.
3. What does `order with { Status = Status.Paid }` do?
   - [x] Creates a copy with Status changed
   - [ ] Changes order
   - [ ] Compares
   > The original stays the same.
4. What happens when you assign one struct variable to another?
   - [x] The value is copied
   - [ ] Both refer to the same object
   - [ ] Compile error
   > Structs are value types.
<!-- /quiz -->
