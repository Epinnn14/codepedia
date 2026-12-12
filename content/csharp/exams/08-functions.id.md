---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dilakukan `ref` pada parameter?
   - [x] Method bekerja pada variabel milik pemanggil
   - [ ] Ia menyalin nilainya
   - [ ] Ia membuat parameter opsional
   > Pemanggil juga menulis ref.
2. Apa yang dideklarasikan `int Square(int x) => x * x;`?
   - [x] Method berbadan ekspresi
   - [ ] Variabel lambda
   - [ ] Property
   > Sama dengan { return x * x; }.
3. Apa arti tipe kembalian `Stats?` (untuk record class)?
   - [x] Ia boleh mengembalikan null, dan pemanggil diperingatkan untuk memeriksa
   - [ ] Ia mengembalikan Task
   - [ ] Ia tidak pernah kembali
   > Dengan nullable reference type menyala.
<!-- /quiz -->

<!-- task -->
## Pemeriksa bilangan prima

Tulis `static bool IsPrime(long n)` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.

```csharp starter
static bool IsPrime(long n)
{
    // tulis kodemu di sini
    return false;
}

int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    long n = long.Parse(line);
}
Console.WriteLine($"primes: {count}");
```

```csharp solution
static bool IsPrime(long n)
{
    if (n < 2)
        return false;
    for (long d = 2; d * d <= n; d++)
        if (n % d == 0)
            return false;
    return true;
}

int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    long n = long.Parse(line);
    if (IsPrime(n))
    {
        count++;
        Console.WriteLine($"{n} prime");
    }
    else
    {
        Console.WriteLine($"{n} not prime");
    }
}
Console.WriteLine($"primes: {count}");
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return` di dalam loop berhenti begitu pembagi ditemukan. Fungsi lokal `static` tidak bisa menangkap variabel luar, sehingga ia tetap menjadi fungsi bantu yang murni.

**Praktik.** Membandingkan `d * d <= n` menghindari `Math.Sqrt` dan pembulatan floating point-nya.
<!-- /task -->

<!-- task -->
## Minimum, maksimum, dan rata-rata

Tulis `static Stats? GetStats(List<int> values)` dengan `record Stats(int Min, int Max, double Mean)`, yang mengembalikan `null` untuk list kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.

```csharp starter
static Stats? GetStats(List<int> values)
{
    // tulis kodemu di sini
    return null;
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
}

record Stats(int Min, int Max, double Mean);
```

```csharp solution
static Stats? GetStats(List<int> values)
{
    if (values.Count == 0)
        return null;
    int min = values[0], max = values[0];
    long sum = 0;
    foreach (int v in values)
    {
        min = Math.Min(min, v);
        max = Math.Max(max, v);
        sum += v;
    }
    return new Stats(min, max, (double)sum / values.Count);
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
    Stats? s = GetStats(values);
    Console.WriteLine(s is null ? "empty" : $"min={s.Min} max={s.Max} mean={s.Mean:F1}");
}

record Stats(int Min, int Max, double Mean);
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** Mengembalikan `null` untuk "tidak ada hasil" dan menandai tipe kembaliannya `Stats?` memberi tahu pemanggil, dan analisis nullable milik compiler, bahwa nilainya harus diperiksa. `record` posisional memberi tipe data kecil dengan constructor dan property dalam satu baris.

**Praktik.** Melakukan cast sebelum membagi (`(double)sum / values.Count`) mempertahankan pecahannya; `sum / values.Count` akan menjadi pembagian bilangan bulat.
<!-- /task -->
