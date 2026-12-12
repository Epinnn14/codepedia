---
title: Ujian: Pemrograman fungsional
---

<!-- quiz -->
1. Kapan `numbers.Where(n => n > 2)` menjalankan lambda-nya?
   - [x] Ketika hasilnya dienumerasi (eksekusi tertunda)
   - [ ] Langsung
   - [ ] Tidak pernah
   > ToList() memaksanya berjalan.
2. Apa itu `Func<int, int>`?
   - [x] Tipe delegate untuk fungsi yang menerima int dan mengembalikan int
   - [ ] List berisi int
   - [ ] Sebuah tuple
   > Action<T> tidak mengembalikan apa-apa.
3. Apa yang dilakukan `Select`?
   - [x] Mengubah setiap elemen
   - [ ] Menyaring elemen
   - [ ] Mengurutkan elemen
   > Where menyaring.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan LINQ (tanpa loop tulisan tangan atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.

```csharp starter
var orders = Console.In.ReadToEnd()
    .Split('\n', StringSplitOptions.RemoveEmptyEntries)
    .Select(l => l.Split(' '))
    .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
    .ToList();
// tulis kodemu di sini

record Order(string Customer, long Amount, string Status);
```

```csharp solution
var orders = Console.In.ReadToEnd()
    .Split('\n', StringSplitOptions.RemoveEmptyEntries)
    .Select(l => l.Split(' '))
    .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
    .ToList();
var paid = orders.Where(o => o.Status == "paid").ToList();
Console.WriteLine($"paid total {paid.Sum(o => o.Amount)}");
Console.WriteLine($"cancelled {orders.Count(o => o.Status == "cancelled")}");
Order? largest = paid.MaxBy(o => o.Amount);
Console.WriteLine(largest is null ? "largest none" : $"largest {largest.Customer} {largest.Amount}");
var names = paid.Select(o => o.Customer).Distinct().OrderBy(n => n, StringComparer.Ordinal).ToList();
Console.WriteLine($"customers {(names.Count == 0 ? "none" : string.Join(",", names))}");

record Order(string Customer, long Amount, string Status);
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap method LINQ menamai satu langkah: `Where` menyaring, `Select` mengubah, `Distinct` membuang duplikat, `OrderBy` mengurutkan, dan `Sum`, `Count`, serta `MaxBy` meringkas menjadi satu nilai. `MaxBy` mengembalikan elemen pertama dengan key terbesar, atau `null` untuk deret kosong bertipe referensi. `ToList()` pada `paid` menjalankan penyaringan sekali, bukan di setiap kueri berikutnya.

**Praktik.** Record posisional mengubah setiap baris menjadi objek bernama, sehingga kuerinya membaca `o.Amount` alih-alih `p[1]`.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `List<(string Name, Func<long, long> Fn)>` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan fungsinya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.

```csharp starter
long x = long.Parse(Console.ReadLine()!);
string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
var pipeline = new List<(string Name, Func<long, long> Fn)>();
// tulis kodemu di sini
Console.WriteLine($"result {x}");
```

```csharp solution
static Func<long, long>? Build(string step)
{
    string[] p = step.Split(':');
    if (p.Length == 1)
    {
        return p[0] switch
        {
            "neg" => v => -v,
            "sq" => v => v * v,
            _ => null,
        };
    }
    if (p.Length != 2 || !long.TryParse(p[1], out long n))
        return null;
    return p[0] switch
    {
        "add" => v => v + n,
        "mul" => v => v * n,
        _ => null,
    };
}

long x = long.Parse(Console.ReadLine()!);
string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
var pipeline = new List<(string Name, Func<long, long> Fn)>();
foreach (string step in steps)
{
    if (Build(step) is { } fn)
        pipeline.Add((step, fn));
    else
        Console.WriteLine($"skip {step}");
}
foreach (var (name, fn) in pipeline)
{
    x = fn(x);
    Console.WriteLine($"{name} -> {x}");
}
Console.WriteLine($"result {x}");
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** `Func<long, long>` adalah tipe delegate: nilai yang menyimpan sebuah fungsi. Lambda `v => v + n` **menangkap** `n`, jadi setiap langkah mengingat bilangannya sendiri setelah `Build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan `is { } fn` sekaligus memeriksa bukan-null dan menamai hasilnya.

**Praktik.** Menyimpan nama langkah di samping fungsinya dalam tuple membuat loop kedua bisa mencetak apa yang diterapkannya.
<!-- /task -->
