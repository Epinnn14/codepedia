---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 30
summary: Tipe nilai dan tipe referensi, apa yang disalin saat assignment, salinan dangkal dan dalam, record dan with, garbage collector, IDisposable untuk sumber daya non-memori, dan Span<T>.
---

## Tipe nilai dan tipe referensi

**Tipe nilai** (`int`, `double`, `bool`, `struct`, `enum`) menyimpan datanya secara langsung; memberikannya berarti menyalin data. **Tipe referensi** (`class`, `record`, array, `string`, `List<T>`) tinggal di heap; variabel menyimpan **referensi** ke sana, dan memberikannya berarti menyalin referensi, sehingga kedua variabel menunjuk ke objek yang sama. `ReferenceEquals(a, b)` memberi tahu apakah dua variabel menunjuk ke objek yang sama.

<!-- diagram: names-objects -->

```csharp run
int a = 5;
int b = a;
b++;
Console.WriteLine($"{a} {b}");

var list = new List<int> { 1, 2, 3 };
var alias = list;           // same object
alias.Add(4);
Console.WriteLine($"{list.Count} {ReferenceEquals(list, alias)}");

var copy = new List<int>(list); // a new list with the same items
copy.Add(5);
Console.WriteLine($"{list.Count} {copy.Count} {ReferenceEquals(list, copy)}");

static void AddItem(List<int> items) => items.Add(99);   // the caller sees this
static void Replace(List<int> items) => items = new List<int>(); // only the local copy of the reference
AddItem(list);
Replace(list);
Console.WriteLine(string.Join(",", list));
```
```output
5 6
4 True
4 5 False
1,2,3,4,99
```

Method menerima **salinan referensi**: ia bisa mengubah objek yang dilihat pemanggil (`AddItem`), tetapi memberi nilai baru ke parameternya (`Replace`) hanya mengubah salinannya sendiri.

## Salinan dangkal dan dalam

Menyalin objek yang berisi referensi berarti menyalin referensinya, bukan objek di baliknya: **salinan dangkal**. Kedua salinan lalu berbagi list di dalamnya, dan perubahan lewat salah satu muncul di yang lain. **Salinan dalam** juga menyalin objek di dalamnya. Record dengan `with` juga membuat salinan dangkal, jadi beri record member yang immutable (atau salin koleksinya sendiri).

<!-- diagram: shallow-copy -->

```csharp run
var mine = new Playlist("road trip", new List<string> { "Bengawan Solo" });
var shallow = mine with { Name = "copy" };
shallow.Songs.Add("Kopi Dangdut");
Console.WriteLine($"{mine.Songs.Count} {shallow.Songs.Count} {ReferenceEquals(mine.Songs, shallow.Songs)}");

var deep = mine with { Name = "deep", Songs = new List<string>(mine.Songs) };
deep.Songs.Add("Rayuan Pulau Kelapa");
Console.WriteLine($"{mine.Songs.Count} {deep.Songs.Count}");

int[] numbers = { 1, 2, 3 };
int[] cloned = (int[])numbers.Clone();
cloned[0] = 100;
Console.WriteLine($"{numbers[0]} {cloned[0]}");

record Playlist(string Name, List<string> Songs);
```
```output
2 2 True
2 3
1 100
```

## Garbage collector dan IDisposable

.NET membebaskan memori secara otomatis: **garbage collector** mengambil kembali objek yang tidak dirujuk apa pun lagi. Kamu tidak pernah memanggil `free` atau `delete`. Sumber daya lain (file, koneksi jaringan, handle database) bukan memori, jadi tipe yang memegangnya mengimplementasikan `IDisposable`; `using` memanggil `Dispose` di akhir cakupan. `Span<T>` adalah tampilan atas sebagian array tanpa menyalinnya, dipakai di kode yang peka performa.

```csharp run
using (var a = new Resource("a"))
{
    using var b = new Resource("b");
    Console.WriteLine("using both");
} // b, then a, are disposed here

int[] data = { 10, 20, 30, 40 };
Span<int> middle = data.AsSpan(1, 2); // a view, not a copy
middle[0] = 99;
Console.WriteLine($"{string.Join(",", data)} {middle.Length}");

class Resource : IDisposable
{
    private readonly string _name;
    public Resource(string name)
    {
        _name = name;
        Console.WriteLine($"open {_name}");
    }
    public void Dispose() => Console.WriteLine($"dispose {_name}");
}
```
```output
open a
open b
using both
dispose b
dispose a
10,99,30,40 2
```

<!-- quiz -->
1. Apa yang disalin `var b = a;` ketika a adalah List?
   - [x] Referensinya; keduanya menunjuk ke satu list
   - [ ] Seluruh list
   - [ ] Tidak ada
   > new List<int>(a) membuat salinan.
2. Bisakah method mengganti list milik pemanggil dengan memberi nilai ke parameternya?
   - [x] Tidak, ia hanya mengubah salinan referensinya sendiri
   - [ ] Ya
   - [ ] Hanya untuk array
   > Pakai ref jika memang dibutuhkan.
3. Apa yang disalin `record with { … }`?
   - [x] Salinan dangkal: member referensi dipakai bersama
   - [ ] Salinan dalam
   - [ ] Tidak ada
   > Salin koleksi di dalamnya sendiri agar mandiri.
4. Untuk apa IDisposable ketika .NET punya garbage collector?
   - [x] Melepas sumber daya non-memori seperti file dengan segera
   - [ ] Membebaskan memori
   - [ ] Tidak ada
   > using memanggil Dispose.
<!-- /quiz -->
