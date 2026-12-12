---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Interfaces and implementing them, abstract classes and inheritance with virtual and override, polymorphism through a list of interfaces, generic methods and classes, and constraints with where.
---

## Interfaces

An **interface** lists members a type promises to provide: `interface IPriced { decimal Price { get; } string Label(); }`. A class or record implements it with `: IPriced`, and code that works with `IPriced` accepts any of them. By convention interface names start with `I`. A class can implement many interfaces but inherit from only one class.

```csharp run
var cart = new List<IPriced>
{
    new Food("nasi", 15_000m),
    new Ticket("concert", 2, 250_000m),
};
decimal total = 0;
foreach (IPriced item in cart)
{
    Console.WriteLine($"{item.Label()}: {item.Price:N0}");
    total += item.Price;
}
Console.WriteLine($"total {total:N0}");

interface IPriced
{
    decimal Price { get; }
    string Label();
}

record Food(string Name, decimal Price) : IPriced
{
    public string Label() => Name;
}

record Ticket(string Event, int Seats, decimal Each) : IPriced
{
    public decimal Price => Seats * Each;
    public string Label() => $"{Event} x{Seats}";
}
```
```output
nasi: 15,000
concert x2: 500,000
total 515,000
```

`Food` gets its `Price` property from the record's parameter list, while `Ticket` computes it. The loop only knows about `IPriced`.

## Abstract classes and inheritance

An **abstract class** can hold shared code and leave some members `abstract` for children to fill in. `virtual` members have a default that children may `override`. Prefer interfaces for "can do", and inheritance only when children really share code and state.

```csharp run
Shape[] shapes = { new Circle(1), new Rect(2, 3), new Square(2) };
foreach (Shape s in shapes)
    Console.WriteLine(s.Describe());

abstract class Shape
{
    public abstract double Area();
    public virtual string Name => GetType().Name.ToLower();
    public string Describe() => $"{Name} with area {Area():F2}";
}

class Circle(double r) : Shape
{
    public override double Area() => Math.PI * r * r;
}

class Rect(double w, double h) : Shape
{
    public override double Area() => w * h;
}

class Square(double side) : Rect(side, side)
{
    public override string Name => "square (a special rect)";
}
```
```output
circle with area 3.14
rect with area 6.00
square (a special rect) with area 4.00
```

`Square` inherits `Area` from `Rect` and overrides only `Name`. `Describe` lives once in `Shape` and works for every subclass.

## Generics and constraints

A **generic** method or class takes a type parameter `T`: `List<T>` and `Dictionary<K, V>` are generic. A `where` clause **constrains** `T` so the body can use what it needs: `where T : IComparable<T>` allows `CompareTo`, `where T : IPriced` allows `Price`.

```csharp run
Console.WriteLine($"{Largest(new[] { 3, 9, 4 })} {Largest(new[] { "kiwi", "apple" })}");
var stack = new Stack<string>();
stack.Push("a");
stack.Push("b");
Console.WriteLine($"{stack.Pop()} {stack.Count} {stack.Pop()} {stack.TryPop(out _)}");

static T Largest<T>(IEnumerable<T> items) where T : IComparable<T>
{
    T best = default!;
    bool first = true;
    foreach (T item in items)
    {
        if (first || item.CompareTo(best) > 0) best = item;
        first = false;
    }
    return best;
}

class Stack<T>
{
    private readonly List<T> _items = new();
    public int Count => _items.Count;
    public void Push(T item) => _items.Add(item);
    public T Pop()
    {
        T top = _items[^1];
        _items.RemoveAt(_items.Count - 1);
        return top;
    }
    public bool TryPop(out T item)
    {
        item = default!;
        if (_items.Count == 0) return false;
        item = Pop();
        return true;
    }
}
```
```output
9 kiwi
b 1 a False
```

This hand-written `Stack<T>` shadows the one in `System.Collections.Generic` because it is declared in the program itself. `default!` is the default value of `T` (null or zero) with a note to the compiler that it will be replaced before use.

<!-- quiz -->
1. How many classes can a C# class inherit from?
   - [x] One, but it can implement many interfaces
   - [ ] Any number
   - [ ] None
   > Interfaces give flexibility.
2. What does `abstract` on a method require?
   - [x] Every non-abstract subclass must override it
   - [ ] Nothing
   - [ ] It must be static
   > virtual provides a default instead.
3. What does `where T : IComparable<T>` allow?
   - [x] Calling CompareTo on T values
   - [ ] T to be null
   - [ ] Nothing
   > Constraints unlock operations.
4. Why can a `List<IPriced>` hold Food and Ticket together?
   - [x] Both implement IPriced
   - [ ] They are the same type
   - [ ] Lists accept anything
   > Code depends on the interface, not the class.
<!-- /quiz -->
