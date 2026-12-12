---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: Mendeklarasikan variabel, int, long, double, decimal, bool, char, dan string, var, const, tipe nilai dan tipe referensi, tipe nullable, serta konversi dengan Parse, TryParse, dan cast.
---

## Mendeklarasikan variabel

Variabel punya tipe dan nama: `int count = 3;`. `var` membiarkan compiler menyimpulkan tipe dari nilainya (`var city = "Bandung";` bertipe `string`); tipenya tetap tidak berubah. Tipe yang umum:

- `int` (32-bit) dan `long` (64-bit) untuk bilangan bulat.
- `double` untuk ukuran, dan `decimal` untuk **uang**, karena menyimpan pecahan desimal dengan tepat.
- `bool`, `char` (satu karakter UTF-16, dalam tanda kutip tunggal), dan `string`.

C# mewajibkan variabel lokal diberi nilai sebelum dibaca; compiler menolak kode yang mungkin membaca variabel yang belum diberi nilai.

```csharp run
int count = 3;
count += 1;
long population = 8_100_000_000; // _ separates digits
double distance = 12.5;
decimal price = 12500.50m;        // m marks a decimal literal
bool paid = true;
char grade = 'A';
string name = "Sari";
var city = "Bandung";             // inferred: string
Console.WriteLine($"{count} {population} {distance} {price} {paid} {grade} {name} {city}");
Console.WriteLine($"{0.1 + 0.2} vs {0.1m + 0.2m}");
Console.WriteLine($"{int.MaxValue} {long.MaxValue}");
```
```output
4 8100000000 12.5 12500.50 True A Sari Bandung
0.30000000000000004 vs 0.3
2147483647 9223372036854775807
```

`0.1 + 0.2` dalam `double` tidak tepat `0.3`, karena floating point biner tidak bisa menyimpan 0,1 dengan tepat; `decimal` bisa, itulah sebabnya ia dipakai untuk harga dan saldo.

## Konstanta, tipe nilai, dan null

`const` mendeklarasikan nilai yang tetap sejak kompilasi. Tipe seperti `int`, `double`, `bool`, dan struct adalah **tipe nilai**: memberikannya berarti menyalin nilai. Class, array, dan `string` adalah **tipe referensi**: variabel menyimpan referensi ke sebuah objek (pelajaran 17). Tipe nilai tidak bisa `null` kecuali kamu menandainya nullable dengan `?`: `int? age = null;`.

```csharp run
const decimal TaxRate = 0.11m;
const int MaxUsers = 100;
Console.WriteLine($"{MaxUsers} {TaxRate} {20000m * (1 + TaxRate)}");

int a = 5;
int b = a; // a copy
b++;
Console.WriteLine($"{a} {b}");

int? age = null;
Console.WriteLine($"{age.HasValue} {age ?? -1}");
age = 30;
Console.WriteLine($"{age.HasValue} {age.Value}");
```
```output
100 0.11 22200.00
5 6
False -1
True 30
```

`??` memberi nilai cadangan ketika sisi kirinya `null`.

## Mengonversi nilai

C# mengonversi diam-diam hanya ketika tidak ada informasi yang bisa hilang (`int` ke `long` atau `double`). Arah sebaliknya butuh **cast**, `(int)9.99`, yang membuang pecahan. Teks menjadi angka dengan `int.Parse("42")`, yang melempar exception untuk input yang salah, atau `int.TryParse(teks, out int n)`, yang mengembalikan `false` sebagai gantinya dan merupakan pilihan tepat untuk input pengguna. `Convert.ToInt32(3.5)` membulatkan, bukan memotong.

```csharp run
int whole = 7 / 2;            // 3: integer division
double exact = 7 / 2.0;       // 3.5
double ratio = (double)1 / 3;
int truncated = (int)9.99;    // 9
long big = whole;             // widening: no cast needed
Console.WriteLine($"{whole} {exact} {ratio:F4} {truncated} {big}");

int n = int.Parse("42");
Console.WriteLine(n + 1);
foreach (string text in new[] { "17", "abc", "3.5" })
{
    if (int.TryParse(text, out int value))
        Console.WriteLine($"{text} -> {value}");
    else
        Console.WriteLine($"{text} is not a whole number");
}
Console.WriteLine($"{double.Parse("3.5") * 2} {Convert.ToInt32(3.5)} {Convert.ToInt32(2.5)}");
```
```output
3 3.5 0.3333 9 3
43
17 -> 17
abc is not a whole number
3.5 is not a whole number
7 4 2
```

`Convert.ToInt32` membulatkan setengah ke bilangan **genap** terdekat ("banker's rounding"), sehingga 3,5 dan 4,5 sama-sama menjadi 4 dan 2,5 menjadi 2. `{ratio:F4}` memformat dengan empat desimal.

<!-- quiz -->
1. Tipe mana yang sebaiknya menyimpan jumlah uang?
   - [x] `decimal`
   - [ ] `double`
   - [ ] `float`
   > Ia menyimpan pecahan desimal dengan tepat.
2. Menjadi apa x pada `var x = 4;`?
   - [x] Sebuah int
   - [ ] Tipe apa saja
   - [ ] Sebuah string
   > Tipenya disimpulkan sekali dan tetap.
3. Mengapa memakai `int.TryParse` untuk input pengguna?
   - [x] Ia mengembalikan false alih-alih melempar exception untuk teks yang salah
   - [ ] Itu satu-satunya parser
   - [ ] Ia membulatkan
   > int.Parse melempar FormatException.
4. Bisakah `int` biasa bernilai null?
   - [x] Tidak, pakai `int?`
   - [ ] Ya
   - [ ] Hanya di class
   > Tipe nilai butuh ? agar bisa null.
<!-- /quiz -->
