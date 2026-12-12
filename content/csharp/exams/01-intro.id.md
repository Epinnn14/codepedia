---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Pernyataan mana yang mencetak satu baris di C#?
   - [x] `Console.WriteLine("hi");`
   - [ ] `print("hi")`
   - [ ] `System.out.println("hi");`
   > Console.Write mencetak tanpa baris baru.
2. Apa itu top-level statement?
   - [x] Kode yang ditulis langsung di Program.cs; compiler membungkusnya dalam Main
   - [ ] Komentar di bagian atas file
   - [ ] Pernyataan yang berjalan sebelum using
   > Hanya satu file per proyek yang boleh memilikinya.
3. Apa yang dilakukan `dotnet run`?
   - [x] Membangun proyek menjadi IL, lalu menjalankannya di runtime .NET
   - [ ] Menafsirkan sumbernya baris per baris
   - [ ] Hanya memeriksa sintaks
   > JIT mengubah IL menjadi kode mesin saat berjalan.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C#.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```csharp starter
string name = Console.ReadLine() ?? "";
// tulis kodemu di sini
Console.WriteLine(name);
```

```csharp solution
string name = Console.ReadLine() ?? "";
Console.WriteLine($"Hello, {name}!");
Console.WriteLine("Welcome to C#.");
Console.WriteLine($"{name} has {name.Length} characters.");
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C#.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C#.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C#.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `Console.ReadLine()` mengembalikan seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh. Ia mengembalikan `null` di akhir input, itulah sebabnya tipenya `string?`; `?? ""` mengubahnya menjadi string kosong. String interpolasi (`$"…{ekspresi}…"`) menaruh nilai langsung ke dalam teks.

**Praktik.** `name.Length` adalah property, bukan method, jadi tidak memakai tanda kurung.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```csharp starter
string name = Console.ReadLine() ?? "";
// tulis kodemu di sini
Console.WriteLine($"| {name} |");
```

```csharp solution
string name = Console.ReadLine() ?? "";
string edge = "+" + new string('-', name.Length + 2) + "+";
Console.WriteLine(edge);
Console.WriteLine($"| {name} |");
Console.WriteLine(edge);
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `new string(ch, jumlah)` membangun string berisi satu karakter yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

**Praktik.** Variabel yang dinamai sesuai isinya (`edge`) membuat tiga baris output mudah dibaca.
<!-- /task -->
