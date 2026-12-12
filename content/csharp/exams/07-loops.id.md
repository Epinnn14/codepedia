---
title: Ujian: Loop dan perulangan
---

<!-- quiz -->
1. Berapa kali `for (int i = 0; i < 5; i += 2)` berjalan?
   - [x] 3
   - [ ] 2
   - [ ] 5
   > i bernilai 0, 2, dan 4.
2. Bisakah menambah ke List di dalam `foreach` atas list itu?
   - [x] Tidak, ia melempar InvalidOperationException
   - [ ] Ya
   - [ ] Hanya di akhir
   > Loop atas salinannya atau pakai loop indeks.
3. Apa yang dilakukan `continue`?
   - [x] Melompat ke iterasi berikutnya
   - [ ] Keluar dari loop
   - [ ] Mengulang loop dari awal
   > break keluar dari loop.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.

```csharp starter
int n = int.Parse(Console.ReadLine()!);
// tulis kodemu di sini
```

```csharp solution
int n = int.Parse(Console.ReadLine()!);
for (int row = 1; row <= n; row++)
{
    for (int col = 1; col <= n; col++)
        Console.Write($"{row * col,4}");
    Console.WriteLine();
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop luar memilih baris dan loop dalam berjalan penuh untuk setiap baris, jadi isinya berjalan n × n kali. `Console.Write` tetap di baris yang sama; `Console.WriteLine()` mengakhiri baris.

**Praktik.** `{nilai,4}` meratakan setiap bilangan ke kanan sehingga kolomnya sejajar untuk hasil kali satu, dua, dan tiga digit.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    long start = long.Parse(line);
    // tulis kodemu di sini
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    long start = long.Parse(line);
    long n = start, peak = start;
    int steps = 0;
    while (n != 1)
    {
        n = n % 2 == 0 ? n / 2 : 3 * n + 1;
        peak = Math.Max(peak, n);
        steps++;
    }
    Console.WriteLine($"{start}: {steps} steps, peak {peak}");
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. `long` mencegah `3n + 1` meluap.

**Praktik.** Memperbarui `peak` dengan `Math.Max` di setiap langkah melacak nilai terbesar tanpa menyimpan seluruh deretnya.
<!-- /task -->
