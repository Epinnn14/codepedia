---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Interface dan cara mengimplementasikannya, abstract class dan pewarisan dengan virtual dan override, polimorfisme lewat list berisi interface, method dan class generik, serta batasan dengan where.
---

## Interface

**Interface** mendaftar member yang dijanjikan sebuah tipe: `interface IPriced { decimal Price { get; } string Label(); }`. Class atau record mengimplementasikannya dengan `: IPriced`, dan kode yang bekerja dengan `IPriced` menerima yang mana pun. Menurut konvensi nama interface diawali `I`. Sebuah class boleh mengimplementasikan banyak interface tetapi hanya mewarisi satu class.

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

`Food` mendapat property `Price` dari daftar parameter record-nya, sedangkan `Ticket` menghitungnya. Loop-nya hanya tahu tentang `IPriced`.

## Abstract class dan pewarisan

**Abstract class** bisa menyimpan kode bersama dan menyisakan sebagian member `abstract` untuk diisi anak-anaknya. Member `virtual` punya implementasi bawaan yang boleh di-`override` oleh anak. Utamakan interface untuk "bisa melakukan", dan pewarisan hanya ketika anak-anaknya benar-benar berbagi kode dan state.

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

`Square` mewarisi `Area` dari `Rect` dan hanya meng-override `Name`. `Describe` tinggal sekali di `Shape` dan bekerja untuk setiap subclass.

## Generic dan batasan

Method atau class **generik** menerima parameter tipe `T`: `List<T>` dan `Dictionary<K, V>` adalah generik. Klausa `where` **membatasi** `T` agar badannya bisa memakai yang dibutuhkan: `where T : IComparable<T>` mengizinkan `CompareTo`, `where T : IPriced` mengizinkan `Price`.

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

`Stack<T>` buatan sendiri ini membayangi yang ada di `System.Collections.Generic` karena dideklarasikan di program itu sendiri. `default!` adalah nilai bawaan `T` (null atau nol) dengan catatan bagi compiler bahwa nilai itu akan diganti sebelum dipakai.

<!-- quiz -->
1. Berapa banyak class yang bisa diwarisi sebuah class C#?
   - [x] Satu, tetapi boleh mengimplementasikan banyak interface
   - [ ] Berapa saja
   - [ ] Tidak ada
   > Interface memberi keluwesan.
2. Apa yang disyaratkan `abstract` pada sebuah method?
   - [x] Setiap subclass yang tidak abstrak wajib meng-override-nya
   - [ ] Tidak ada
   - [ ] Harus static
   > virtual menyediakan implementasi bawaan sebagai gantinya.
3. Apa yang diizinkan `where T : IComparable<T>`?
   - [x] Memanggil CompareTo pada nilai T
   - [ ] T bernilai null
   - [ ] Tidak ada
   > Batasan membuka operasi.
4. Mengapa `List<IPriced>` bisa menyimpan Food dan Ticket bersamaan?
   - [x] Keduanya mengimplementasikan IPriced
   - [ ] Keduanya bertipe sama
   - [ ] List menerima apa saja
   > Kode bergantung pada interface, bukan class.
<!-- /quiz -->
