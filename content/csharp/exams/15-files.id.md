---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Apa yang dikembalikan `File.ReadAllLines(path)`?
   - [x] Array string, satu elemen per baris, tanpa karakter baris baru
   - [ ] Satu string
   - [ ] Sebuah stream
   > ReadAllText mengembalikan satu string.
2. Mengapa menulis `using var writer = new StreamWriter(path);`?
   - [x] File di-flush dan ditutup di akhir cakupan, bahkan setelah exception
   - [ ] Membuat penulisan lebih cepat
   - [ ] Wajib untuk membuka file
   > Data yang belum di-flush bisa tidak pernah sampai ke disk.
3. Exception mana yang dilempar ketika membuka file yang tidak ada untuk dibaca?
   - [x] FileNotFoundException
   - [ ] NullReferenceException
   - [ ] Tidak ada, ia mengembalikan null
   > File.Exists memeriksa lebih dulu.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.

```csharp starter
const string Path = "notes.txt";
var notes = new List<string>();
string? line;
while ((line = Console.ReadLine()) != null)
{
}
// tulis kodemu di sini
```

```csharp solution
const string Path = "notes.txt";
var notes = new List<string>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string text = line.Trim();
    if (text.Length > 0)
        notes.Add($"{notes.Count + 1}. {text}");
}
File.WriteAllLines(Path, notes);
File.AppendAllText(Path, $"({notes.Count} notes)\n");
Console.Write(File.ReadAllText(Path));
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** `File.WriteAllLines` membuat atau mengganti file dan menulis setiap string diikuti baris baru; `File.AppendAllText` membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Setiap method ini membuka dan menutup file-nya sendiri, jadi tidak ada yang tertinggal setengah tertulis.

**Praktik.** `Console.Write` (bukan `WriteLine`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali baris per baris, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan (dengan `.` untuk desimal); selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```csharp starter
using System.Globalization;

File.WriteAllText("temps.csv", Console.In.ReadToEnd());
var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
int bad = 0;
// tulis kodemu di sini
Console.WriteLine($"bad lines: {bad}");
```

```csharp solution
using System.Globalization;

File.WriteAllText("temps.csv", Console.In.ReadToEnd());
var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
int bad = 0;
foreach (string row in File.ReadLines("temps.csv").Skip(1))
{
    string[] f = row.Split(',');
    if (f.Length != 2 || !double.TryParse(f[1], NumberStyles.Float, CultureInfo.InvariantCulture, out double t))
    {
        bad++;
        continue;
    }
    if (!temps.TryGetValue(f[0], out var list))
        temps[f[0]] = list = new List<double>();
    list.Add(t);
}
foreach (var (city, list) in temps)
    Console.WriteLine($"{city} avg {list.Average():F1}");
Console.WriteLine($"bad lines: {bad}");
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `File.ReadLines` membaca file secara malas, satu baris setiap kali, jadi `Skip(1)` membuang header tanpa memuat semuanya dulu. `double.TryParse` dengan `CultureInfo.InvariantCulture` membaca `33.6` dengan cara yang sama di setiap mesin; tanpanya, komputer yang diatur ke bahasa Indonesia akan mengharapkan `33,6`.

**Praktik.** `TryGetValue` lalu menyisipkan sekali membangun list per kota dengan satu pencarian per baris.
<!-- /task -->
