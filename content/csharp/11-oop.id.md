---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Class dengan field, property, dan method, konstruktor dan primary constructor, access modifier, member static, record untuk data, struct, enum, dan meng-override ToString.
---

## Class dan property

`class` membungkus data dan perilaku. Data biasanya diekspos lewat **property** (`public decimal Balance { get; private set; }`), yang terlihat seperti field bagi pemanggil tetapi membuat class bisa mengendalikan penulisan. Tandai member `private` kecuali kode lain membutuhkannya. **Konstruktor** menyiapkan objek yang sah; C# 12 juga membolehkan **primary constructor** di baris class, `class Account(string owner)`, yang parameternya tersedia di seluruh class.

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

`Owner` hanya punya `get`, jadi bisa diatur di konstruktor dan tidak pernah lagi. Member `static` milik tipe itu, bukan milik satu objek. Meng-override `ToString` mengendalikan cara objek dicetak.

## Record, struct, dan enum

**Record** adalah class yang dirancang untuk data: satu baris mendeklarasikan property, konstruktor, kesetaraan berbasis nilai (`==` membandingkan isi), `ToString` yang mudah dibaca, dan dekonstruksi; `with` membuat salinan yang diubah. **Struct** adalah tipe nilai (disalin saat diberikan), cocok untuk nilai kecil seperti titik. `enum` menamai sekumpulan status yang tetap.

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

Record dibandingkan berdasarkan nilai, jadi dua pesanan yang dibuat terpisah dengan data sama dianggap sama. Karena `Point` adalah struct, mengubah `b` tidak memengaruhi `a`.

<!-- quiz -->
1. Mengapa memakai property dengan setter privat?
   - [x] Pemanggil bisa membacanya tetapi hanya class itu yang bisa mengubahnya
   - [ ] Lebih cepat
   - [ ] Diwajibkan
   > Enkapsulasi melindungi aturannya.
2. Bagaimana `==` membandingkan dua record?
   - [x] Berdasarkan nilai property-nya
   - [ ] Berdasarkan referensi
   - [ ] Berdasarkan nama
   > Class dibandingkan berdasarkan referensi secara bawaan.
3. Apa yang dilakukan `order with { Status = Status.Paid }`?
   - [x] Membuat salinan dengan Status yang diubah
   - [ ] Mengubah order
   - [ ] Membandingkan
   > Yang asli tetap sama.
4. Apa yang terjadi ketika kamu memberikan satu variabel struct ke variabel lain?
   - [x] Nilainya disalin
   - [ ] Keduanya merujuk ke objek yang sama
   - [ ] Error kompilasi
   > Struct adalah tipe nilai.
<!-- /quiz -->
