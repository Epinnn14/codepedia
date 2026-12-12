---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang dikembalikan `Console.ReadLine()` ketika input sudah habis?
   - [x] null
   - [ ] String kosong
   - [ ] Ia melempar exception
   > Baris kosong mengembalikan "".
2. Apa yang dilakukan `{x,-8}` di string interpolasi?
   - [x] Meratakan x ke kiri dalam 8 kolom
   - [ ] Meratakan x ke kanan dalam 8 kolom
   - [ ] Mengurangi 8
   > Lebar positif meratakan ke kanan.
3. Apakah `int.TryParse(" 5", out int n)` berhasil?
   - [x] Ya, spasi di sekitarnya dan tanda boleh ada
   - [ ] Tidak
   - [ ] Ia melempar exception
   > Periksa teksnya sendiri untuk aturan yang lebih ketat.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.

```csharp starter
long grand = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    // tulis kodemu di sini
}
Console.WriteLine(new string('-', 20));
```

```csharp solution
long grand = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    string name = p[0];
    int qty = int.Parse(p[1]);
    long total = qty * long.Parse(p[2]);
    grand += total;
    Console.WriteLine($"{name,-8}{qty,3} {total,8}");
}
Console.WriteLine(new string('-', 20));
Console.WriteLine($"{"TOTAL",-12}{grand,8}");
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Pada `{nilai,lebar}`, lebar positif menambah spasi di kiri (rata kanan) dan lebar negatif menambah spasi di kanan (rata kiri). Lebar adalah nilai minimum: nilai yang lebih panjang dicetak utuh.

**Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan input kedua kalinya.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.

```csharp starter
static bool IsCleanInt(string s, out int value)
{
    // tulis kodemu di sini
    value = 0;
    return false;
}

int n = 0;
long sum = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
}
Console.WriteLine($"sum {sum}");
```

```csharp solution
static bool IsCleanInt(string s, out int value)
{
    value = 0;
    string digits = s.StartsWith('-') ? s[1..] : s;
    if (digits.Length == 0 || !digits.All(char.IsDigit))
        return false;
    return int.TryParse(s, out value);
}

int n = 0;
long sum = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
    if (line.Length == 0)
    {
        Console.WriteLine($"{n}: empty");
    }
    else if (IsCleanInt(line, out int value))
    {
        sum += value;
        Console.WriteLine($"{n}: ok {value}");
    }
    else
    {
        Console.WriteLine($"{n}: bad \"{line}\"");
    }
}
Console.WriteLine($"sum {sum}");
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Teori.** `int.TryParse` mengembalikan `false` alih-alih melempar exception, tetapi ia longgar: ia menerima `" 5"` dan `"+7"`. Ketika aturannya lebih ketat, periksa karakternya dulu (`All(char.IsDigit)`), lalu biarkan `TryParse` menangani batas nilainya. Parameter `out` membuat satu method bisa mengembalikan tanda berhasil sekaligus nilainya.

**Praktik.** Di dalam string interpolasi, `\"` menulis tanda kutip apa adanya.
<!-- /task -->
