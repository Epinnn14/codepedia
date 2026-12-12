---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Apa yang diizinkan `public decimal Balance { get; private set; }`?
   - [x] Siapa pun bisa membacanya; hanya class itu yang bisa mengubahnya
   - [ ] Siapa pun bisa mengubahnya
   - [ ] Tidak ada yang bisa membacanya
   > Enkapsulasi melindungi invariannya.
2. Bagaimana dua instance `record` dibandingkan dengan `==`?
   - [x] Berdasarkan nilainya
   - [ ] Berdasarkan referensi
   - [ ] Tidak bisa dibandingkan
   > Class dibandingkan berdasarkan referensi secara bawaan.
3. Kata kunci mana yang membuat subclass bisa mengganti method induk?
   - [x] virtual di induk dan override di subclass
   - [ ] new di keduanya
   - [ ] static
   > Method tidak virtual secara bawaan.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Tulis `class Account` dengan constructor yang menerima pemilik, property hanya-baca `Owner` dan `Balance` (saldo hanya berubah di dalam class), `void Deposit(long amount)`, dan `bool Withdraw(long amount)` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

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
    // tulis kodemu di sini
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
**Teori.** `Owner { get; }` hanya bisa diatur di constructor, dan `Balance { get; private set; }` bisa dibaca siapa pun tetapi hanya bisa diubah oleh method class itu sendiri. Itulah enkapsulasi: satu-satunya cara menurunkan saldo adalah `Withdraw`, yang menolak turun di bawah nol, jadi tidak ada pemanggil yang bisa melanggar aturan itu.

**Praktik.** Mengembalikan `bool` dari `Withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak menulis ke konsol sendiri.
<!-- /task -->

<!-- task -->
## Tipe uang

Tulis `readonly record struct Money(long Amount) : IComparable<Money>` dengan `operator +`, `operator *` dengan `int`, `CompareTo`, dan `ToString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.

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
    // tulis kodemu di sini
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
**Teori.** `record struct` adalah tipe nilai dengan kesetaraan berdasarkan nilai dan constructor yang dibuatkan; `readonly` membuat setiap field immutable, jadi `+` dan `*` mengembalikan nilai baru. Operator adalah method `public static` bernama `operator +`. Mengimplementasikan `IComparable<Money>` itulah yang membuat `Max()` bisa menemukan baris terbesar, dan meng-override `ToString()` itulah yang dipanggil string interpolasi.

**Praktik.** `ToString("N0")` menyisipkan pemisah ribuan untuk invariant culture (`1,250,000`); mengganti `,` dengan `.` memberi gaya Indonesia.
<!-- /task -->
