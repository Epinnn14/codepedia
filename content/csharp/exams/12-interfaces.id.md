---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Bisakah sebuah class mengimplementasikan beberapa interface?
   - [x] Ya, tetapi ia hanya bisa mewarisi satu class
   - [ ] Tidak, hanya satu
   - [ ] Hanya class abstrak yang bisa
   > class Food : Item, IPriced, IComparable<Food>
2. Apa yang dilakukan `where T : IComparable<T>`?
   - [x] Hanya mengizinkan tipe yang bisa membandingkan dirinya, sehingga CompareTo bisa dipanggil
   - [ ] Mengubah T menjadi int
   - [ ] Tidak ada saat kompilasi
   > Constraint diperiksa oleh compiler.
3. Apa itu extension method?
   - [x] Method statis dengan `this` pada parameter pertamanya, dipanggil seperti method instance
   - [ ] Method yang ditambahkan saat berjalan
   - [ ] Method virtual
   > LINQ dibangun dari extension method.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Tulis `interface IPriced` dengan property `long Price` dan `string Label`, serta extension method `string Line(this IPriced item)` yang mengembalikan `<label>: <harga>`. Implementasikan di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di `List<IPriced>`, cetak setiap `Line()`, lalu `total <jumlah>`.

```csharp starter
var items = new List<IPriced>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}

interface IPriced
{
    // tulis kodemu di sini
}
```

```csharp solution
var items = new List<IPriced>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    items.Add(p[0] == "food"
        ? new Food(p[1], long.Parse(p[2]))
        : new Ticket(p[1], int.Parse(p[2]), long.Parse(p[3])));
}
foreach (IPriced item in items)
    Console.WriteLine(item.Line());
Console.WriteLine($"total {items.Sum(i => i.Price)}");

interface IPriced
{
    long Price { get; }
    string Label { get; }
}

record Food(string Name, long Price) : IPriced
{
    public string Label => Name;
}

record Ticket(string Event, int Seats, long Each) : IPriced
{
    public long Price => Seats * Each;
    public string Label => $"{Event} x{Seats}";
}

static class PricedExtensions
{
    public static string Line(this IPriced item) => $"{item.Label}: {item.Price}";
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Interface mendaftar apa yang bisa dilakukan sebuah tipe tanpa menyebut caranya. `Food` mendapat `Price` dari parameter posisionalnya, sedangkan `Ticket` menghitungnya; kode yang memegang `List<IPriced>` memperlakukan keduanya sama. Extension method menambahkan `Line()` ke setiap `IPriced` di satu tempat, tanpa class induk.

**Praktik.** `items.Sum(i => i.Price)` bekerja pada interface, jadi jenis barang baru ikut dijumlahkan tanpa mengubah baris ini.
<!-- /task -->

<!-- task -->
## Terbesar generik

Tulis fungsi generik `static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>` yang mengisi `largest` dengan elemen terbesar (yang pertama jika seri) dan mengembalikan `false` untuk list kosong. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal (dengan `.`), lalu kata (setiap baris boleh kosong). Kata dibandingkan berdasarkan kode karakter. Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.

```csharp starter
using System.Globalization;

static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
{
    // tulis kodemu di sini
    largest = default!;
    return false;
}

static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();
```

```csharp solution
using System.Globalization;

static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
{
    largest = default!;
    if (items.Count == 0)
        return false;
    largest = items[0];
    foreach (T item in items)
        if (item.CompareTo(largest) > 0)
            largest = item;
    return true;
}

static void Show<T>(List<T> items) where T : IComparable<T> =>
    Console.WriteLine(TryLargest(items, out T best) ? $"largest: {best}" : "largest: none");

static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();

Show(Words().Select(int.Parse).ToList());
Show(Words().Select(w => double.Parse(w, CultureInfo.InvariantCulture)).ToList());
Show(Words().Select(w => new OrdinalString(w)).ToList());

readonly record struct OrdinalString(string Value) : IComparable<OrdinalString>
{
    public int CompareTo(OrdinalString other) => string.CompareOrdinal(Value, other.Value);
    public override string ToString() => Value;
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada Zed
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** Constraint `where T : IComparable<T>` itulah yang mengizinkan `item.CompareTo(largest)` di dalam method generik; `int`, `double`, dan `string` semuanya mengimplementasikannya. Memakai `> 0` mempertahankan elemen pertama jika seri. `string.CompareTo` mengikuti culture yang aktif, yang bisa menaruh `ada` sebelum `Ada`; membungkus kata dalam tipe kecil yang `CompareTo`-nya memanggil `string.CompareOrdinal` membuat urutannya sama di setiap mesin.

**Praktik.** Pola `TryX(..., out T value)` mengembalikan keberhasilan sebagai `bool` dan bekerja untuk tipe nilai, yang tidak punya `null`. `CultureInfo.InvariantCulture` membuat `2.75` di-parse sama di mesin yang culture-nya memakai `,` untuk desimal.
<!-- /task -->
