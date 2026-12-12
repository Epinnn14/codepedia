---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa C# dan .NET dibuat, top-level statement dan Console.WriteLine, interpolasi string, error kompilasi, dan exception yang menghentikan program.
---

## Apa itu C#

C# adalah bahasa bertipe statis dengan garbage collector buatan Microsoft yang berjalan di .NET. C# dipakai untuk back end web (ASP.NET Core), aplikasi desktop dan mobile, layanan cloud, dan game (skrip Unity ditulis dalam C#). Bentuknya mirip Java dan C++, dengan banyak kemudahan tambahan: property, record, query LINQ, pattern matching, dan `async`/`await`.

Di halaman ini programmu dikompilasi oleh **Roslyn**, compiler C# sungguhan, lalu dijalankan di .NET yang dibangun untuk WebAssembly. Sebagian kecil .NET tidak tersedia di browser (thread, `async`/`await`, dan sebagian file system); pelajaran-pelajaran ini menunjukkannya ketika relevan.

<!-- diagram: how-code-runs -->

## Program pertamamu

C# modern membolehkan program dimulai dengan **top-level statement**: pernyataan di file langsung berjalan dari atas ke bawah, dan compiler membungkusnya dalam method `Main` untukmu. `Console.WriteLine` mencetak satu baris, `Console.Write` mencetak tanpa baris baru. String yang diawali `$` adalah string **terinterpolasi**: ekspresi di dalam `{ }` dievaluasi lalu disisipkan.

```csharp run
Console.WriteLine("hello what can we build now?");
int year = 2026;
Console.WriteLine($"{20} lessons in {year}");
Console.WriteLine("plain " + "concatenation also works");
Console.Write("no newline, ");
Console.WriteLine("then one");
```
```output
hello what can we build now?
20 lessons in 2026
plain concatenation also works
no newline, then one
```

Pernyataan diakhiri `;`. Program yang sama yang ditulis dengan cara klasik punya `class Program` dengan method `static void Main()`; kamu akan melihat kedua gaya itu, dan keduanya dikompilasi dengan cara yang sama.

## Komentar dan error kompilasi

Komentar `//` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `///` di atas tipe atau method adalah komentar dokumentasi XML yang ditampilkan editor sebagai bantuan. C# dikompilasi sebelum berjalan: Roslyn memeriksa setiap tipe, dan ketika menolak ia mencetak file, baris, dan kolom, kode error seperti `CS1503`, serta masalahnya.

```csharp run
using System;

class Program
{
    /// <summary>Adds 11% tax to a price in rupiah.</summary>
    static int WithTax(int price)
    {
        return price + price * 11 / 100;
    }

    static void Main()
    {
        Console.WriteLine("start");
        int total = WithTax("12500");
        Console.WriteLine(total);
    }
}
```
```output
Program.cs(14,29): error CS1503: Argument 1: cannot convert from 'string' to 'int'
```

Kode error-nya (`CS1503`) bisa dicari di internet untuk penjelasan lengkap. Tidak ada yang berjalan sampai program berhasil dikompilasi, jadi `start` tidak tercetak.

## Exception

Sebagian kesalahan baru bisa ditemukan saat program berjalan: membagi dengan nol, membaca melewati akhir array, mengubah `"abc"` menjadi angka. C# melaporkannya dengan **melempar exception**. Jika tidak ada yang menangkapnya (pelajaran 13), program berhenti dan mencetak tipe exception beserta tempat terjadinya. Output yang sudah tercetak sebelumnya tetap ada.

```csharp run
int[] scores = { 90, 75 };
Console.WriteLine($"first {scores[0]}, length {scores.Length}");
Console.WriteLine("before");
Console.WriteLine(scores[2]);
Console.WriteLine("never printed");
```
```output
first 90, length 2
before
Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
   at Program.<Main>$(String[] args)
```

`IndexOutOfRangeException` menyebut masalahnya. Berbeda dengan C dan C++, .NET memeriksa setiap indeks array, sehingga bug semacam ini selalu tertangkap alih-alih diam-diam membaca memori lain.

<!-- quiz -->
1. Apa itu top-level statement?
   - [x] Pernyataan yang ditulis langsung di file dan dibungkus compiler dalam Main
   - [ ] Komentar
   - [ ] Sejenis class
   > Hanya satu file dalam sebuah program yang boleh memakainya.
2. Apa hasil `$"{a} + {b}"` untuk a = 2, b = 3?
   - [x] "2 + 3"
   - [ ] "5"
   - [ ] "{a} + {b}"
   > Setiap {…} diganti dengan nilainya.
3. Apa yang terjadi ketika kode membaca `arr[5]` dari array berisi 2 elemen?
   - [x] IndexOutOfRangeException dilempar
   - [ ] Mengembalikan 0
   - [ ] Membaca memori acak
   > .NET memeriksa setiap indeks.
4. Apa yang diberitahukan kode error seperti CS1503?
   - [x] Error compiler tertentu yang bisa kamu cari
   - [ ] Nomor baris
   - [ ] Sebuah warning
   > Baris dan kolom ditulis sebelumnya.
<!-- /quiz -->
