---
title: Ujian: Kondisi dan keputusan
---

<!-- quiz -->
1. Apa yang dilakukan switch expression ketika tidak ada cabang yang cocok dan tidak ada cabang `_`?
   - [x] Melempar SwitchExpressionException
   - [ ] Mengembalikan null
   - [ ] Mengembalikan 0
   > Compiler juga memberi warning soal itu.
2. Bisakah pernyataan `switch` di C# jatuh dari satu case ke case berikutnya?
   - [x] Tidak, setiap case yang tidak kosong harus diakhiri break, return, atau goto
   - [ ] Ya, seperti C
   - [ ] Hanya untuk string
   > Case kosong boleh ditumpuk.
3. Apa yang diuji `score is >= 85 and <= 100`?
   - [x] Bahwa score berada di rentang 85 sampai 100
   - [ ] Bahwa score sama dengan 85
   - [ ] Tidak bisa dikompilasi
   > Pola relasional bisa digabung dengan and/or/not.
<!-- /quiz -->

<!-- task -->
## Huruf nilai

Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai switch expression dengan pola relasional.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    // tulis kodemu di sini
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    string grade = int.TryParse(line, out int score)
        ? score switch
        {
            > 100 or < 0 => "invalid",
            >= 85 => "A",
            >= 70 => "B",
            >= 55 => "C",
            _ => "D",
        }
        : "invalid";
    Console.WriteLine($"{line} {grade}");
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** Cabang switch expression dicoba dari atas ke bawah, jadi setelah `> 100 or < 0` disingkirkan, `>= 85` hanya butuh batas bawah. Cabang `_` menangkap semua sisanya. Menguji nilai yang tidak valid lebih dulu membuat cabang lain tetap sederhana.

**Praktik.** `int.TryParse(line, out int score)` mendeklarasikan `score` di dalam kondisi, dan ia hanya dipakai di cabang tempat parsing berhasil.
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`, dipisah spasi. Pakai `switch` pada operator untuk mencetak hasilnya. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long a = long.Parse(p[0]);
    char op = p[1][0];
    long b = long.Parse(p[2]);
    // tulis kodemu di sini
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    long a = long.Parse(p[0]);
    char op = p[1][0];
    long b = long.Parse(p[2]);
    switch (op)
    {
        case '+':
            Console.WriteLine(a + b);
            break;
        case '-':
            Console.WriteLine(a - b);
            break;
        case '*':
            Console.WriteLine(a * b);
            break;
        case '/' or '%' when b == 0:
            Console.WriteLine("error: division by zero");
            break;
        case '/':
            Console.WriteLine(a / b);
            break;
        case '%':
            Console.WriteLine(a % b);
            break;
        default:
            Console.WriteLine($"error: unknown operator {op}");
            break;
    }
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** Sebuah `case` bisa menggabungkan pola (`'/' or '%'`) dan menambahkan penjaga `when`, jadi pemeriksaan nol berada di samping operator yang dilindunginya. Pembagian bilangan bulat memotong ke arah nol (`-9 / 2` adalah `-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`).

**Praktik.** Setiap case yang tidak kosong diakhiri `break`; C# tidak membiarkan sebuah case jatuh ke case berikutnya secara tidak sengaja.
<!-- /task -->
