---
title: Map, dictionary, dan set
level: intermediate
minutes: 25
summary: Dictionary<K,V> dengan indexer, TryGetValue dan ContainsKey, menghitung dan mengelompokkan, SortedDictionary untuk kunci terurut, HashSet<T> dan operasi himpunan, serta kunci yang dibuat dari record.
---

## Dictionary<TKey, TValue>

`Dictionary<K, V>` adalah hash table: pencarian cepat berdasarkan kunci, tanpa urutan yang dijamin. `d[key] = value` menambah atau mengganti; **membaca** `d[key]` untuk kunci yang tidak ada melempar `KeyNotFoundException`, jadi pakai `TryGetValue` atau `ContainsKey` ketika kuncinya mungkin tidak ada. `SortedDictionary<K, V>` menjaga kunci tetap terurut.

<!-- diagram: hash-buckets -->

```csharp run
var stock = new Dictionary<string, int> { ["rice"] = 25, ["salt"] = 4 };
stock["coffee"] = 7;
stock["salt"] -= 1;
Console.WriteLine($"{stock.Count} {stock.ContainsKey("tea")}");
if (stock.TryGetValue("rice", out int rice))
    Console.WriteLine($"rice: {rice}");
Console.WriteLine($"tea: {stock.GetValueOrDefault("tea", 0)}");
stock.Remove("coffee");
foreach (var (item, qty) in stock)
    Console.WriteLine($"{item}={qty}");
try
{
    Console.WriteLine(stock["tea"]);
}
catch (KeyNotFoundException)
{
    Console.WriteLine("tea is not in the dictionary");
}
```
```output
3 False
rice: 25
tea: 0
rice=25
salt=3
tea is not in the dictionary
```

`foreach (var (item, qty) in stock)` mendekonstruksi setiap pasangan kunci/nilai. Dalam praktiknya `Dictionary` biasanya mengembalikan entri sesuai urutan penyisipan, tetapi dokumentasinya tidak menjanjikan hal itu; pakai `SortedDictionary` atau urutkan ketika urutan penting.

## Menghitung dan mengelompokkan

Menghitung butuh langkah "ambil atau bawaan, lalu simpan": `counts[w] = counts.GetValueOrDefault(w) + 1;`. `GroupBy` dari LINQ mengelompokkan item berdasarkan kunci dalam satu pemanggilan, dan `ToDictionary` membangun dictionary dari sebuah deret.

```csharp run
string text = "the cat and the hat and the bat";
var counts = new SortedDictionary<string, int>();
foreach (string w in text.Split(' '))
    counts[w] = counts.GetValueOrDefault(w) + 1;
Console.WriteLine(string.Join(" ", counts.Select(kv => $"{kv.Key}:{kv.Value}")));

var byLetter = text.Split(' ').GroupBy(w => w[0]).OrderBy(g => g.Key);
foreach (var group in byLetter)
    Console.Write($"{group.Key}={group.Count()} ");
Console.WriteLine();

var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key).Take(2);
Console.WriteLine(string.Join(", ", top.Select(kv => kv.Key)));
var lengths = text.Split(' ').Distinct().ToDictionary(w => w, w => w.Length);
Console.WriteLine($"{lengths.Count} distinct words, 'and' has {lengths["and"]} letters");
```
```output
and:2 bat:1 cat:1 hat:1 the:3
a=2 b=1 c=1 h=1 t=3 
the, and
5 distinct words, 'and' has 3 letters
```

`GetValueOrDefault` di sini adalah method dictionary di .NET modern (build browser mendapatkannya dari fungsi bantu situs ini).

## Set dan kunci buatan sendiri

`HashSet<T>` menyimpan nilai unik; `Add` mengembalikan `false` ketika nilainya sudah ada. `UnionWith`, `IntersectWith`, dan `ExceptWith` mengubah set di tempat, sedangkan `Union`, `Intersect`, dan `Except` dari LINQ mengembalikan deret baru. `SortedSet<T>` menjaga nilai tetap terurut. **Record** menjadi kunci yang baik: record dibandingkan berdasarkan nilai dan membuat hash code yang sesuai.

```csharp run
var morning = new SortedSet<string> { "Ana", "Budi", "Cici" };
var evening = new SortedSet<string> { "Cici", "Dedi" };
var seen = new HashSet<string>();
Console.WriteLine($"{seen.Add("Ana")} {seen.Add("Ana")} {seen.Count}");

Console.WriteLine(string.Join(",", morning.Intersect(evening)));
Console.WriteLine(string.Join(",", morning.Union(evening)));
Console.WriteLine(string.Join(",", morning.Except(evening)));

var board = new Dictionary<Cell, char> { [new Cell(0, 0)] = 'X', [new Cell(1, 1)] = 'O' };
Console.WriteLine($"{board[new Cell(1, 1)]} {board.ContainsKey(new Cell(2, 2))} {board.Count}");

record Cell(int Row, int Col);
```
```output
True False 1
Cici
Ana,Budi,Cici,Dedi
Ana,Budi
O False 2
```

<!-- quiz -->
1. Apa yang terjadi ketika kamu membaca `d["x"]` untuk kunci yang tidak ada?
   - [x] KeyNotFoundException dilempar
   - [ ] Mengembalikan null
   - [ ] Menyisipkan "x"
   > Pakai TryGetValue ketika kuncinya mungkin tidak ada.
2. Dictionary mana yang menjaga kunci tetap terurut?
   - [x] `SortedDictionary`
   - [ ] `Dictionary`
   - [ ] `HashSet`
   > Dictionary tidak menjanjikan urutan.
3. Apa yang dikembalikan `set.Add(x)` ketika x sudah ada?
   - [x] false
   - [ ] true
   - [ ] Melempar exception
   > Berguna untuk menemukan duplikat.
4. Mengapa record menjadi kunci dictionary yang baik?
   - [x] Dibandingkan berdasarkan nilai dan menyediakan hash code yang sesuai
   - [ ] Lebih cepat daripada string
   - [ ] Mereka terurut
   > Dua nilai Cell(1, 1) dianggap sama.
<!-- /quiz -->
