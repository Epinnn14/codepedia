---
title: Loop dan perulangan
level: beginner
minutes: 20
summary: for, foreach atas array dan koleksi, while dan do-while, break dan continue, loop bersarang, rentang dengan Enumerable.Range, dan menelusuri dengan indeks.
---

## for dan foreach

`for (int i = 0; i < n; i++)` dipakai untuk menghitung. `foreach (var x in koleksi)` mengunjungi setiap elemen array, list, string, dictionary, atau `IEnumerable` apa pun, dan menjadi pilihan lazim ketika kamu tidak butuh indeksnya. Variabel loop `foreach` hanya-baca; untuk mengubah elemen, lakukan loop dengan indeks. Mengubah `List` (menambah atau menghapus) selama menelusurinya dengan `foreach` melempar exception.

```csharp run
for (int i = 0; i < 5; i++)
    Console.Write($"{i} ");
Console.WriteLine();
for (int i = 10; i > 0; i -= 3)
    Console.Write($"{i} ");
Console.WriteLine();

int[] prices = { 12000, 5000, 18000, 7500 };
int total = 0;
foreach (int p in prices)
    total += p;
for (int i = 0; i < prices.Length; i++)
    prices[i] += prices[i] / 10; // index loop to change elements
Console.WriteLine($"total {total}, first price now {prices[0]}");

foreach (var (name, i) in new[] { "Ana", "Budi", "Cici" }.Select((n, i) => (n, i)))
    Console.Write($"{i}:{name} ");
Console.WriteLine();
foreach (int n in Enumerable.Range(1, 5))
    Console.Write(n * n + " ");
Console.WriteLine();
```
```output
0 1 2 3 4 
10 7 4 1 
total 42500, first price now 13200
0:Ana 1:Budi 2:Cici 
1 4 9 16 25 
```

`Select((n, i) => (n, i))` memasangkan setiap elemen dengan indeksnya, dan tuple-nya dibongkar di `foreach`. `Enumerable.Range(start, count)` menghasilkan deret bilangan bulat.

## while dan do-while

`while` mengulang selama kondisinya terpenuhi dan cocok untuk loop yang panjangnya tidak diketahui. `do { … } while (…);` memeriksa di akhir, jadi badannya berjalan setidaknya sekali.

```csharp run
decimal balance = 1_000_000m;
int years = 0;
while (balance < 2_000_000m)
{
    balance *= 1.07m;
    years++;
}
Console.WriteLine($"doubled after {years} years: {balance:N0}");

int digits = 0, number = 90210;
do
{
    digits++;
    number /= 10;
} while (number != 0);
Console.WriteLine($"{digits} digits");
```
```output
doubled after 11 years: 2,104,852
5 digits
```

## break, continue, dan loop bersarang

`break` keluar dari loop terdalam dan `continue` melompat ke putaran berikutnya. Untuk menghentikan loop bersarang sekaligus, pindahkan ke sebuah method lalu `return`.

```csharp run
for (int i = 1; i <= 10; i++)
{
    if (i % 3 == 0) continue;
    if (i > 8) break;
    Console.Write($"{i} ");
}
Console.WriteLine();

for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= 4; col++)
        Console.Write($"{row * col,4}");
    Console.WriteLine();
}

int[,] grid = { { 1, 2, 3 }, { 4, 0, 6 }, { 7, 8, 9 } };
Console.WriteLine(FindZero(grid));

static string FindZero(int[,] grid)
{
    for (int r = 0; r < grid.GetLength(0); r++)
        for (int c = 0; c < grid.GetLength(1); c++)
            if (grid[r, c] == 0)
                return $"zero at row {r} col {c}"; // leaves both loops
    return "no zero";
}
```
```output
1 2 4 5 7 8 
   1   2   3   4
   2   4   6   8
   3   6   9  12
zero at row 1 col 1
```

`int[,]` adalah array 2D berbentuk persegi panjang; `GetLength(0)` dan `GetLength(1)` memberi kedua ukurannya. **Fungsi lokal** seperti `FindZero` bisa dideklarasikan di antara top-level statement.

<!-- quiz -->
1. Bisakah kamu memberi nilai ke variabel loop di `foreach (var x in list)`?
   - [x] Tidak, ia hanya-baca
   - [ ] Ya, ia mengubah list
   - [ ] Hanya untuk array
   > Pakai loop indeks untuk mengubah elemen.
2. Apa yang dihasilkan `Enumerable.Range(1, 5)`?
   - [x] 1, 2, 3, 4, 5
   - [ ] 1, 2, 3, 4
   - [ ] 0 sampai 5
   > Awal dan jumlah, bukan awal dan akhir.
3. Apa yang terjadi jika kamu menambah ke List selama menelusurinya dengan foreach?
   - [x] InvalidOperationException
   - [ ] Berjalan baik
   - [ ] Item baru dilewati
   > Kumpulkan perubahan lalu terapkan setelah loop.
4. Loop mana yang menjalankan badannya setidaknya sekali?
   - [x] do-while
   - [ ] while
   - [ ] foreach
   > Kondisinya diperiksa di akhir.
<!-- /quiz -->
