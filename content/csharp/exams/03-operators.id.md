---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `7 / 2` di C#?
   - [x] 3
   - [ ] 3.5
   - [ ] 4
   > Kedua operand int, jadi pecahannya dibuang.
2. Berapa `-7 % 3`?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > Sisa bagi mengikuti tanda operand kiri.
3. Apa yang dilakukan `checked(x + y)` ketika jumlahnya meluap?
   - [x] Melempar OverflowException
   - [ ] Berputar diam-diam
   - [ ] Mengembalikan 0
   > Secara bawaan aritmetika bilangan bulat berputar.
<!-- /quiz -->

<!-- task -->
## Memecah waktu

Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```csharp starter
int total = int.Parse(Console.ReadLine()!);
// tulis kodemu di sini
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
**Teori.** `/` pada bilangan bulat menghasilkan hasil bagi bulat dan `%` menghasilkan sisanya. `total % 3600` adalah sisa setelah jam penuh, dan membaginya dengan 60 menghasilkan menit. `%` dan `/` punya prioritas yang sama dan berjalan dari kiri ke kanan.

**Praktik.** `:D2` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di `byte`, selain itu `a+b=overflow`. Pakai konversi `checked` untuk mendeteksi luapan.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] parts = line.Split(' ');
    byte a = byte.Parse(parts[0]);
    byte b = byte.Parse(parts[1]);
    // tulis kodemu di sini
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
**Teori.** `a + b` pada dua byte dihitung sebagai `int`, jadi jumlahnya sendiri tidak pernah meluap. Mengubahnya kembali ke `byte` akan diam-diam hanya menyimpan 8 bit terbawah (`250 + 10` menjadi `4`); di dalam `checked(...)` konversi itu justru melempar `OverflowException`.

**Praktik.** Operator `?:` memilih di antara dua string dalam satu ekspresi.
<!-- /task -->
