---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Apa yang dilakukan `dict["x"]` ketika key-nya tidak ada?
   - [x] Melempar KeyNotFoundException
   - [ ] Mengembalikan nilai bawaan
   - [ ] Menambahkan key-nya
   > Pakai TryGetValue atau GetValueOrDefault.
2. Apa yang dikembalikan `set.Add(x)` ketika x sudah ada di HashSet?
   - [x] false
   - [ ] true
   - [ ] Ia melempar exception
   > Dictionary.Add akan melempar untuk key ganda.
3. Koleksi mana yang menjaga key-nya tetap terurut?
   - [x] SortedDictionary
   - [ ] Dictionary
   - [ ] HashSet
   > Urutan Dictionary tidak dijamin.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.

```csharp starter
string text = Console.In.ReadToEnd();
var counts = new Dictionary<string, int>();
// tulis kodemu di sini
```

```csharp solution
string text = Console.In.ReadToEnd();
var counts = new Dictionary<string, int>();
var word = new StringBuilder();
foreach (char c in text + " ")
{
    if (char.IsAsciiLetter(c))
    {
        word.Append(char.ToLowerInvariant(c));
    }
    else if (word.Length > 0)
    {
        string w = word.ToString();
        counts[w] = counts.GetValueOrDefault(w) + 1;
        word.Clear();
    }
}
var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Take(3);
foreach (var (w, n) in top)
    Console.WriteLine($"{w} {n}");
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `counts[w] = counts.GetValueOrDefault(w) + 1` membaca 0 untuk kata baru lalu menyimpan hasil tambahannya, tanpa `ContainsKey` terpisah. `OrderByDescending(...).ThenBy(...)` mengurutkan berdasarkan jumlah, lalu berdasarkan kata; `Take(3)` berhenti setelah tiga. Menambahkan spasi di akhir teks membuat kata terakhir berakhir seperti kata lainnya.

**Praktik.** `StringComparer.Ordinal` membandingkan berdasarkan kode karakter, yang memberi urutan abjad biasa untuk huruf kecil ASCII di setiap mesin, dan `KeyValuePair` bisa diurai menjadi `(w, n)` di `foreach`.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai `HashSet<string>` dan operasi himpunannya.

```csharp starter
static HashSet<string> ReadSet() =>
    new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

HashSet<string> a = ReadSet();
HashSet<string> b = ReadSet();
// tulis kodemu di sini
```

```csharp solution
static HashSet<string> ReadSet() =>
    new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

static string Show(IEnumerable<string> names)
{
    var sorted = names.OrderBy(n => n, StringComparer.Ordinal).ToList();
    return sorted.Count == 0 ? "-" : string.Join(", ", sorted);
}

HashSet<string> a = ReadSet();
HashSet<string> b = ReadSet();
var both = new HashSet<string>(a);
both.IntersectWith(b);
var onlyA = new HashSet<string>(a);
onlyA.ExceptWith(b);
var onlyB = new HashSet<string>(b);
onlyB.ExceptWith(a);
Console.WriteLine($"both: {Show(both)}");
Console.WriteLine($"only A: {Show(onlyA)}");
Console.WriteLine($"only B: {Show(onlyB)}");
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** `HashSet` membuang duplikat saat dibangun, jadi `x x y` menjadi `{x, y}`. `IntersectWith` dan `ExceptWith` mengubah himpunan tempat ia dipanggil, jadi setiap hasil dimulai dari salinan (`new HashSet<string>(a)`) agar `a` dan `b` tetap utuh. Hash set tidak punya urutan, jadi nama diurutkan hanya saat dicetak.

**Praktik.** Satu fungsi bantu `Show` menangani pengurutan, penggabungan, dan kasus `-` untuk ketiga baris.
<!-- /task -->
