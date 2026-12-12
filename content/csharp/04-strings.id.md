---
title: String dan teks
level: beginner
minutes: 25
summary: String yang immutable, Length, Substring, IndexOf, Contains, Replace, Split dan Join, Trim dan besar kecil huruf, membandingkan dengan StringComparison, StringBuilder, dan string format.
---

## String bersifat immutable

`string` tidak pernah berubah setelah dibuat: method seperti `ToUpper`, `Replace`, dan `Trim` mengembalikan string **baru**. Member yang berguna: `Length`, `s[i]` (sebuah `char`), `Substring(start, length)`, `IndexOf` (−1 jika tidak ada), `Contains`, `StartsWith`, `EndsWith`, `Split`, `string.Join`. Indeks dimulai dari 0.

```csharp run
string email = "sari.dewi@example.com";
int at = email.IndexOf('@');
Console.WriteLine($"{email.Length} {at}");
Console.WriteLine($"{email.Substring(0, at)} | {email.Substring(at + 1)} | {email[^3..]}");
Console.WriteLine($"{email.EndsWith(".com")} {email.Contains("dewi")} {email.IndexOf("xyz")}");

string messy = "  Hello, World  ";
string clean = messy.Trim();
Console.WriteLine($"[{clean}] [{messy}] {clean.ToUpper()} {clean.Replace("World", "Dunia")}");
string[] parts = "nasi,mie,,sate".Split(',');
Console.WriteLine($"{parts.Length} {string.Join(" | ", parts)}");
Console.WriteLine(string.Join("-", "a  b   c".Split(' ', StringSplitOptions.RemoveEmptyEntries)));
```
```output
21 9
sari.dewi | example.com | com
True True -1
[Hello, World] [  Hello, World  ] HELLO, WORLD Hello, Dunia
4 nasi | mie |  | sate
a-b-c
```

`email[^3..]` memakai **range**: `^3` menghitung dari belakang, jadi mengambil tiga karakter terakhir. `StringSplitOptions.RemoveEmptyEntries` membuang potongan kosong di antara pemisah yang berulang. `Trim` tidak mengubah `messy` karena string bersifat immutable.

## Membandingkan dan mengubah besar kecil huruf

`==` membandingkan secara persis. Untuk perbandingan yang tidak membedakan besar kecil huruf, berikan `StringComparison.OrdinalIgnoreCase` ke `Equals`, `StartsWith`, atau `Contains`, alih-alih mengubah kedua sisi menjadi huruf kecil. `char` punya fungsi bantu seperti `char.IsDigit`, `char.IsLetter`, dan `char.ToUpper`.

```csharp run
string input = "YES";
Console.WriteLine($"{input == "yes"} {input.Equals("yes", StringComparison.OrdinalIgnoreCase)}");

string text = "Halo, Dunia 2026";
int digits = 0;
foreach (char c in text)
{
    if (char.IsDigit(c)) digits++;
}
char[] chars = text.ToCharArray();
Array.Reverse(chars);
Console.WriteLine($"{digits} digits, reversed: {new string(chars)}");
Console.WriteLine($"{"café".Length} chars, {new string('-', 10)}");
string title = string.Join(" ", "budi santoso".Split(' ').Select(w => char.ToUpper(w[0]) + w.Substring(1)));
Console.WriteLine(title);
```
```output
False True
4 digits, reversed: 6202 ainuD ,olaH
4 chars, ----------
Budi Santoso
```

`string` .NET adalah deretan karakter UTF-16, jadi `"café".Length` bernilai 4. `Select` (dari LINQ, pelajaran 16) mengubah setiap kata.

## Menyusun string dan memformat

Karena string bersifat immutable, `s += x` di dalam loop membuat string baru setiap kali. `StringBuilder` (di `System.Text`) menambahkan ke satu buffer yang membesar dan merupakan alat yang tepat untuk loop. Interpolasi dan `string.Format` menerima **alignment** dan **format**: `{name,-8}` rata kiri dalam 8 kolom, `{price,10:N2}` rata kanan dengan pemisah ribuan dan 2 desimal.

```csharp run
using System.Text;

var sb = new StringBuilder();
for (int i = 1; i <= 5; i++)
{
    sb.Append(i * i);
    if (i < 5) sb.Append(", ");
}
Console.WriteLine(sb.ToString());

Console.WriteLine($"{"item",-8}|{"price",10}|");
Console.WriteLine($"{"tea",-8}|{5000m,10:N2}|");
Console.WriteLine($"{"rice",-8}|{125000.5m,10:N2}|");
Console.WriteLine(string.Format("{0} has {1:F1}% of {2:N0}", "Sari", 12.345, 1234567));
Console.WriteLine($"{7:D3} {255:X} {0.256:P1}");
```
```output
1, 4, 9, 16, 25
item    |     price|
tea     |  5,000.00|
rice    |125,000.50|
Sari has 12.3% of 1,234,567
007 FF 25.6 %
```

<!-- quiz -->
1. Apa yang dilakukan `s.ToUpper()` terhadap s?
   - [x] Tidak ada; ia mengembalikan string baru
   - [ ] Mengubah s di tempat
   - [ ] Melempar exception
   > String bersifat immutable.
2. Apa yang dikembalikan `s.IndexOf("x")` ketika "x" tidak ada?
   - [x] -1
   - [ ] 0
   - [ ] null
   > Periksa sebelum memakainya sebagai indeks.
3. Mengapa memakai StringBuilder di dalam loop?
   - [x] Ia menambahkan ke satu buffer alih-alih membuat string baru setiap kali
   - [ ] Diwajibkan
   - [ ] Ia mengurutkan teks
   > Panggil ToString di akhir.
4. Apa yang dilakukan `{price,10:N2}`?
   - [x] Rata kanan dalam 10 kolom dengan pemisah dan 2 desimal
   - [ ] Mencetak 10 desimal
   - [ ] Rata kiri
   > Lebar negatif berarti rata kiri.
<!-- /quiz -->
