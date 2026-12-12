---
title: Ujian: Modul dan paket
---

<!-- quiz -->
1. Apa arti `internal` pada sebuah class?
   - [x] Hanya terlihat di dalam assembly (proyek) yang sama
   - [ ] Terlihat di mana saja
   - [ ] Hanya terlihat di file yang sama
   > file membatasi tipe ke satu file.
2. Apa yang dilakukan `namespace`?
   - [x] Mengelompokkan tipe di bawah sebuah nama untuk menghindari bentrok
   - [ ] Membuat proyek baru
   - [ ] Menyembunyikan kode dari file lain
   > using membawa namespace ke dalam cakupan.
3. Bagaimana menambahkan paket NuGet ke proyek?
   - [x] `dotnet add package <nama>`
   - [ ] `npm install <nama>`
   - [ ] Salin DLL-nya secara manual
   > Ia menambahkan PackageReference ke .csproj.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Di dalam namespace `Units`, tulis `public static class Temperature` dengan `CToF`, `FToC`, dan `CToK` (semuanya `double -> double`) serta fungsi bantu `private static` bernama `Round1` yang dipakai ketiganya untuk membulatkan ke satu desimal, dengan setengah dibulatkan menjauhi nol. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.

```csharp starter
using System.Globalization;

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    double value = double.Parse(p[0], CultureInfo.InvariantCulture);
}

namespace Units
{
    public static class Temperature
    {
        // tulis kodemu di sini
    }
}
```

```csharp solution
using System.Globalization;
using Units;

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    double value = double.Parse(p[0], CultureInfo.InvariantCulture);
    double? result = p[1] switch
    {
        "C>F" => Temperature.CToF(value),
        "F>C" => Temperature.FToC(value),
        "C>K" => Temperature.CToK(value),
        _ => null,
    };
    Console.WriteLine(result is double r ? r.ToString("F1", CultureInfo.InvariantCulture) : "unsupported");
}

namespace Units
{
    public static class Temperature
    {
        public static double CToF(double c) => Round1(c * 9 / 5 + 32);
        public static double FToC(double f) => Round1((f - 32) * 5 / 9);
        public static double CToK(double c) => Round1(c + 273.15);

        private static double Round1(double x) => Math.Round(x, 1, MidpointRounding.AwayFromZero);
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Namespace mengelompokkan tipe yang berkaitan, dan `using Units;` membuat kode bisa memanggil `Temperature.CToF` tanpa awalan. Member `public` membentuk antarmuka class; `Round1` yang `private` adalah detail implementasi yang tidak bisa dipanggil kode lain. `Math.Round` secara bawaan membulatkan setengah ke bilangan genap (pembulatan bankir), jadi `MidpointRounding.AwayFromZero` dikirim untuk mendapatkan aturan sekolah.

**Praktik.** Di file dengan top-level statement, deklarasi namespace dan tipe ditulis setelah pernyataan-pernyataannya.
<!-- /task -->

<!-- task -->
## Class inventaris

Di dalam namespace `Store`, tulis class `Inventory` dengan `SortedDictionary<string, int>` privat dan method publik `Add(item, qty)`, `bool Take(item, qty)` (false dan tidak berubah jika stok kurang), dan `string Report()` (pasangan `item:jumlah` digabung spasi, terurut, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.

```csharp starter
var inventory = new Store.Inventory();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}

namespace Store
{
    public class Inventory
    {
        // tulis kodemu di sini
    }
}
```

```csharp solution
var inventory = new Store.Inventory();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    int qty = int.Parse(p[2]);
    if (p[0] == "add")
        inventory.Add(p[1], qty);
    else if (!inventory.Take(p[1], qty))
        Console.WriteLine("no");
}
Console.WriteLine(inventory.Report());

namespace Store
{
    public class Inventory
    {
        private readonly SortedDictionary<string, int> _stock = new(StringComparer.Ordinal);

        public void Add(string item, int qty) => _stock[item] = _stock.GetValueOrDefault(item) + qty;

        public bool Take(string item, int qty)
        {
            if (_stock.GetValueOrDefault(item) < qty)
                return false;
            _stock[item] -= qty;
            if (_stock[item] == 0)
                _stock.Remove(item);
            return true;
        }

        public string Report() =>
            _stock.Count == 0 ? "empty" : string.Join(" ", _stock.Select(kv => $"{kv.Key}:{kv.Value}"));
    }
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** Dictionary-nya `private readonly`, jadi satu-satunya cara mengubah stok adalah lewat `Add` dan `Take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `Report` tidak perlu menyaring. `SortedDictionary` menjaga urutan key, jadi laporannya otomatis terurut.

**Praktik.** `new Store.Inventory()` memakai nama lengkap; `using Store;` di bagian atas file akan memendekkannya.
<!-- /task -->
