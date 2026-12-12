---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika dan pembagian bilangan bulat, %, increment dan assignment gabungan, perbandingan dan logika dengan short-circuit, operator null ?? dan ?., operator bitwise, dan overflow yang diperiksa.
---

## Aritmetika

`+ - * /` mengikuti prioritas yang biasa. Membagi dua bilangan bulat memotong ke arah nol, dan `%` memberi sisa bagi dengan tanda operan kirinya. `x += 5` memperbarui di tempat dan `x++` menambah satu. `Math` menyediakan `Pow`, `Sqrt`, `Round`, `Abs`, `Max`, dan kawan-kawannya.

```csharp run
Console.WriteLine($"{17 + 5} {17 - 5} {17 * 5} {17 / 5} {17 % 5}");
Console.WriteLine($"{-7 / 2} {-7 % 2} {17 / 5.0}");
Console.WriteLine($"{Math.Pow(2, 10)} {Math.Sqrt(81)} {Math.Round(2.5)} {Math.Round(2.5, MidpointRounding.AwayFromZero)} {Math.Abs(-4)}");
int stock = 10;
stock -= 3;
stock *= 2;
stock++;
Console.WriteLine(stock);
int seconds = 3725;
Console.WriteLine($"{seconds / 3600}:{seconds % 3600 / 60:D2}:{seconds % 60:D2}");
```
```output
22 12 85 3 2
-3 -1 3.4
1024 9 2 3 4
15
1:02:05
```

`Math.Round(2.5)` menghasilkan 2: secara bawaan .NET membulatkan setengah ke bilangan genap terdekat. Berikan `MidpointRounding.AwayFromZero` untuk aturan seperti di sekolah. `{x:D2}` mengisi integer sampai dua digit.

## Perbandingan, logika, dan operator null

Perbandingan mengembalikan `bool`. `&&` dan `||` melakukan **short-circuit**: sisi kanan hanya berjalan bila perlu, sehingga `n != 0 && total / n > 10` aman. Dua operator membantu urusan `null`: `a ?? b` memberi `b` ketika `a` null, dan `a?.Length` memberi `null` alih-alih melempar exception ketika `a` null.

```csharp run
int age = 20, n = 0, total = 50;
Console.WriteLine($"{age >= 18} {age == 21} {age != 21}");
Console.WriteLine($"{age > 18 && age < 30} {age < 13 || age > 60} {!(age > 18)}");
Console.WriteLine(n != 0 && total / n > 10 ? "high average" : "no average");

string? nickname = null;
Console.WriteLine(nickname ?? "(no nickname)");
Console.WriteLine(nickname?.Length ?? 0);
nickname ??= "Sari"; // assign only if null
Console.WriteLine($"{nickname} {nickname.Length}");
Console.WriteLine($"{"apple" == "apple"} {string.Compare("apple", "banana") < 0}");
```
```output
True False True
True False False
no average
(no nickname)
0
Sari 4
True True
```

`==` pada string membandingkan isinya di C#. `string.Compare` mengurutkannya.

## Bit dan overflow

`& | ^ ~ << >>` bekerja pada bit; enum `[Flags]` memakainya untuk kumpulan pilihan. Secara bawaan aritmetika integer **berputar** diam-diam saat overflow. Bungkus perhitungan dengan `checked(…)` (atau aktifkan pemeriksaan untuk seluruh proyek) agar mendapat `OverflowException` sebagai gantinya.

```csharp run
var perms = Permission.Read | Permission.Write;
Console.WriteLine($"{perms} {perms.HasFlag(Permission.Write)} {(perms & Permission.Exec) != 0}");
perms &= ~Permission.Write;
Console.WriteLine($"{perms} {1 << 10} {0x2A ^ 0xFF}");

int big = int.MaxValue;
Console.WriteLine(unchecked(big + 1));
try
{
    int next = checked(big + 1);
    Console.WriteLine(next);
}
catch (OverflowException)
{
    Console.WriteLine("checked: overflow detected");
}

[Flags]
enum Permission { None = 0, Read = 1, Write = 2, Exec = 4 }
```
```output
Read, Write True False
Read 1024 213
-2147483648
checked: overflow detected
```

Enum `[Flags]` mencetak nama bit-bit yang menyala. Deklarasi tipe seperti `enum` ditaruh setelah top-level statement di file yang sama.

<!-- quiz -->
1. Berapa `Math.Round(2.5)` di .NET?
   - [x] 2
   - [ ] 3
   - [ ] 2.5
   > Setengah dibulatkan ke genap terdekat secara bawaan.
2. Apa hasil `name?.Length` ketika name bernilai null?
   - [x] null
   - [ ] 0
   - [ ] Exception
   > Gabungkan dengan ?? untuk nilai bawaan.
3. Apa hasil `int.MaxValue + 1` tanpa checked?
   - [x] int.MinValue (berputar)
   - [ ] Exception
   - [ ] int.MaxValue
   > checked(...) melempar OverflowException.
4. Bagaimana `==` membandingkan dua string di C#?
   - [x] Berdasarkan isi
   - [ ] Berdasarkan referensi
   - [ ] Berdasarkan panjang
   > string meng-overload ==.
<!-- /quiz -->
