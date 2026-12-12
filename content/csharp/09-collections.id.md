---
title: List, array, dan tuple
level: intermediate
minutes: 30
summary: Array, List<T> dengan Add, Insert, Remove, dan pengindeksan, mengurutkan dengan Sort dan pembanding, query LINQ yang berguna pada list, array jagged dan 2D, serta tuple dengan elemen bernama.
---

## Array dan List<T>

Array (`int[]`) punya panjang tetap yang ditentukan saat dibuat; indeksnya diperiksa, jadi melewati akhir melempar exception. `List<T>` adalah list yang bisa bertambah dan paling sering kamu pakai: `Add`, `Insert`, `Remove` (berdasarkan nilai), `RemoveAt` (berdasarkan indeks), `Contains`, `IndexOf`, `Count`, dan `[i]` untuk membaca atau menulis. Keduanya mendukung `^1` untuk "yang terakhir", dan array mendukung rentang seperti `arr[1..3]`.

<!-- diagram: list-index -->

```csharp run
int[] week = new int[7];        // seven zeros
week[2] = 5;
string[] names = { "Ana", "Budi", "Cici" };
Console.WriteLine($"{week.Length} {week[2]} {names[^1]} {string.Join(",", names[0..2])}");

var queue = new List<string> { "Ana", "Budi", "Cici" };
queue.Add("Dedi");
queue.Insert(0, "Eka");
queue.Remove("Budi");
queue.RemoveAt(queue.Count - 1);
Console.WriteLine($"{string.Join(" ", queue)} ({queue.Count})");
Console.WriteLine($"{queue.Contains("Ana")} {queue.IndexOf("Cici")} {queue[0]}");

int[][] jagged = { new[] { 1, 2 }, new[] { 3 } };
int[,] grid = new int[2, 3];
grid[1, 2] = 7;
Console.WriteLine($"{jagged[0].Length} {jagged[1][0]} {grid.GetLength(1)} {grid[1, 2]}");
```
```output
7 5 Cici Ana,Budi
Eka Ana Cici (3)
True 2 Eka
2 3 3 7
```

Array **jagged** `int[][]` adalah array berisi array yang barisnya boleh berbeda panjang; array **rectangular** `int[,]` adalah satu blok.

## Mengurutkan dan mencari

`list.Sort()` mengurutkan di tempat; berikan lambda pembanding `(a, b) => …` yang mengembalikan negatif, nol, atau positif untuk memilih urutannya. `CompareTo` melakukan perbandingannya untuk angka dan string. `OrderBy(x => kunci).ThenBy(…)` dari LINQ mengembalikan deret terurut yang baru dan membiarkan aslinya, serta bersifat **stabil**.

```csharp run
var nums = new List<int> { 10, 9, 1, 25, 9 };
nums.Sort();
Console.WriteLine(string.Join(" ", nums));
nums.Sort((a, b) => b.CompareTo(a)); // descending
Console.WriteLine(string.Join(" ", nums));
Console.WriteLine($"{nums.Max()} {nums.Sum()} {nums.Count(n => n > 9)} {nums.Find(n => n < 5)} {nums.Distinct().Count()}");

var products = new List<(string Name, int Price)>
{
    ("tea", 5000), ("cake", 18000), ("rice", 12000), ("milk", 12000),
};
var sorted = products.OrderByDescending(p => p.Price).ThenBy(p => p.Name);
Console.WriteLine(string.Join(" ", sorted.Select(p => $"{p.Name}:{p.Price}")));
Console.WriteLine($"first still {products[0].Name}");
```
```output
1 9 9 10 25
25 10 9 9 1
25 54 2 1 4
cake:18000 milk:12000 rice:12000 tea:5000
first still tea
```

List berisi tuple memakai **elemen tuple bernama** (`p.Name`, `p.Price`). `OrderByDescending(...).ThenBy(...)` mengurutkan berdasarkan harga menurun dan memutus seri dengan nama.

## Tuple dan dekonstruksi

Tuple `(string Name, int Age)` mengelompokkan beberapa nilai tanpa mendeklarasikan tipe. `var (name, age) = person;` **mendekonstruksi**-nya menjadi variabel. Untuk data yang berpindah jauh atau punya perilaku, `record` (pelajaran 11) lebih jelas.

```csharp run
(string Name, int Age) person = ("Sari", 24);
var (name, age) = person;
Console.WriteLine($"{name} {age} {person.Name}");

static (int Min, int Max, double Mean) Stats(List<int> values) =>
    (values.Min(), values.Max(), values.Average());

var s = Stats(new List<int> { 7, 3, 9, 4 });
Console.WriteLine($"{s.Min} {s.Max} {s.Mean:F2}");

var swap = (a: 1, b: 2);
(swap.a, swap.b) = (swap.b, swap.a);
Console.WriteLine($"{swap.a} {swap.b}");
```
```output
Sari 24 Sari
3 9 5.75
2 1
```

<!-- quiz -->
1. Apa yang dihapus `list.Remove("Budi")`?
   - [x] Elemen pertama yang sama dengan "Budi"
   - [ ] Elemen di indeks "Budi"
   - [ ] Semua elemen
   > RemoveAt menghapus berdasarkan indeks.
2. Apa arti `arr[^1]`?
   - [x] Elemen terakhir
   - [ ] Elemen pertama
   - [ ] Sebuah error
   > ^ menghitung dari belakang.
3. Apakah `OrderBy` mengubah list aslinya?
   - [x] Tidak, ia mengembalikan deret terurut yang baru
   - [ ] Ya
   - [ ] Hanya untuk array
   > list.Sort mengurutkan di tempat.
4. Apa yang dilakukan `var (a, b) = pair;`?
   - [x] Mendekonstruksi tuple menjadi dua variabel
   - [ ] Membuat array
   - [ ] Membandingkan a dan b
   > Record juga bisa didekonstruksi.
<!-- /quiz -->
