---
title: File dan format data
level: intermediate
minutes: 25
summary: Menulis dan membaca file utuh dengan File, menambahkan di akhir, membaca baris demi baris dengan StreamReader, using untuk membuang sumber daya, menangani FileNotFoundException, mem-parse CSV, dan JSON dengan System.Text.Json.
---

## Class File

`File.WriteAllText(path, teks)` membuat atau mengganti file, `File.AppendAllText` menambahkan ke akhirnya, `File.ReadAllText` dan `File.ReadAllLines` membacanya kembali, dan `File.Exists` memeriksa keberadaannya. Semuanya membuka dan menutup file untukmu. File yang tidak ada melempar `FileNotFoundException`, jadi periksa dulu atau tangkap exception-nya.

```csharp run
File.WriteAllText("notes.txt", "buy rice\ncall Budi\n");
File.AppendAllText("notes.txt", "pay electricity bill\n");
string[] lines = File.ReadAllLines("notes.txt");
for (int i = 0; i < lines.Length; i++)
    Console.WriteLine($"{i + 1}: {lines[i]}");
Console.WriteLine($"{File.Exists("notes.txt")} {File.Exists("missing.txt")}");

try
{
    File.ReadAllText("missing.txt");
}
catch (FileNotFoundException)
{
    Console.WriteLine("missing.txt was not found, using defaults");
}
File.Delete("notes.txt");
Console.WriteLine(File.Exists("notes.txt"));
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
True False
missing.txt was not found, using defaults
False
```

## Stream dan using

Untuk file besar, baca satu baris sekaligus dengan `StreamReader` (`File.OpenText`) dan tulis dengan `StreamWriter` (`File.CreateText` atau `File.AppendText`). Stream memegang file yang terbuka, jadi deklarasikan dengan `using`: file dikirim isinya dan ditutup ketika variabelnya keluar dari cakupan, bahkan jika terjadi exception.

```csharp run
using (StreamWriter writer = File.CreateText("log.txt"))
{
    for (int i = 1; i <= 3; i++)
        writer.WriteLine($"event {i}");
} // closed here

using (StreamWriter more = File.AppendText("log.txt"))
    more.WriteLine("event 4");

using StreamReader reader = File.OpenText("log.txt");
string? line;
int count = 0;
while ((line = reader.ReadLine()) != null)
{
    count++;
    Console.WriteLine($"[{count}] {line}");
}
```
```output
[1] event 1
[2] event 2
[3] event 3
[4] event 4
```

`using StreamReader reader = …;` (tanpa kurung kurawal) membuang sumber dayanya di akhir cakupan yang melingkupinya.

## Mem-parse CSV dan JSON

CSV sederhana bisa di-parse dengan `Split(',')` dan `TryParse`, sambil menghitung baris yang tidak cocok. CSV sungguhan dengan field bertanda kutip butuh pustaka seperti CsvHelper. Untuk JSON, .NET menyertakan `System.Text.Json`: `JsonSerializer.Serialize(obj)` dan `JsonSerializer.Deserialize<T>(teks)` mengubah antara objek dan teks JSON (ia bergantung pada reflection, yang tidak disediakan build browser ini, jadi ditampilkan sebagai kode untuk dibaca).

```csharp run
File.WriteAllText("sales.csv", "item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n");

var sales = new List<Sale>();
string[] rows = File.ReadAllLines("sales.csv");
for (int i = 1; i < rows.Length; i++) // skip the header
{
    string[] f = rows[i].Split(',');
    if (f.Length == 3 && int.TryParse(f[1], out int qty) && decimal.TryParse(f[2], out decimal price))
        sales.Add(new Sale(f[0], qty, price));
    else
        Console.WriteLine($"line {i + 1} skipped");
}
foreach (var s in sales)
    Console.WriteLine($"{s.Item,-5}{s.Qty,3} x {s.Price,6}");
Console.WriteLine($"total {sales.Sum(s => s.Qty * s.Price)}");

record Sale(string Item, int Qty, decimal Price);
```
```output
line 4 skipped
tea    2 x   5000
cake   1 x  18000
rice   3 x  12000
total 64000
```

```csharp
using System.Text.Json;

var profile = new Profile("Sari", new[] { "a", "b" }, true);
string json = JsonSerializer.Serialize(profile);
Console.WriteLine(json); // {"Name":"Sari","Tags":["a","b"],"Active":true}
Profile back = JsonSerializer.Deserialize<Profile>(json)!;
Console.WriteLine(back.Tags[1]); // b

record Profile(string Name, string[] Tags, bool Active);
```

<!-- quiz -->
1. Apa yang dilakukan `File.WriteAllText` pada file yang sudah ada?
   - [x] Mengganti isinya
   - [ ] Menambahkan di akhir
   - [ ] Melempar exception
   > Pakai AppendAllText untuk menambahkan.
2. Mengapa StreamWriter dideklarasikan dengan `using`?
   - [x] Ia dikirim isinya dan ditutup otomatis, bahkan saat ada exception
   - [ ] Lebih cepat
   - [ ] Diwajibkan agar bisa dikompilasi
   > IDisposable ditambah using.
3. Apa yang dilempar ketika membaca file yang tidak ada dengan File.ReadAllText?
   - [x] FileNotFoundException
   - [ ] NullReferenceException
   - [ ] Tidak ada
   > Periksa File.Exists atau tangkap exception-nya.
4. Namespace mana yang mengubah objek ke dan dari JSON di .NET?
   - [x] `System.Text.Json`
   - [ ] `System.IO`
   - [ ] `System.Linq`
   > JsonSerializer.Serialize dan Deserialize.
<!-- /quiz -->
