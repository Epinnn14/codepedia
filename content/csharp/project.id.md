---
title: Catatan Tugas dalam C#
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`TodoTask`** adalah class dengan property hanya-baca (hanya `Done` yang bisa berubah) dan dua method, `Line()` dan `Json()`, yang menampilkannya.
2. **`TaskList`** memiliki `SortedDictionary<int, TodoTask>` privat: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskException`.
3. **`Commands.Run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.
4. **Top-level statement** membaca baris dengan `Console.ReadLine`, mencetak setiap perintah setelah `>`, dan menangkap `TaskException` untuk mencetak baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `Console.WriteLine`, blok komentar `//` di bagian atas | [Pengenalan dan program pertama](#/csharp/intro) |
| field `readonly`, array `Help`, variabel lokal `var` dan `int` | [Variabel, nilai, dan tipe](#/csharp/variables) |
| persentase yang dibulatkan di `Stats()`, `\|\|` di filter find | [Operator dan ekspresi](#/csharp/operators) |
| perataan `{Id,3}`, `StartsWith`, range seperti `w[1..]`, `ToLowerInvariant` | [String dan teks](#/csharp/strings) |
| `Console.ReadLine` sampai `null`, `int.TryParse` untuk id | [Input dan output](#/csharp/input-output) |
| `switch` di `Run`, switch expression di `Line()`, `is "high" or "normal" or "low"` | [Kondisi dan keputusan](#/csharp/conditionals) |
| `foreach` atas kata, tag, dan baris output | [Loop dan perulangan](#/csharp/loops) |
| method statis `Run`, `Show`, dan `Quote`, member berbadan ekspresi | [Fungsi](#/csharp/functions) |
| `List<string>` berisi kata, collection expression seperti `[empty]` | [List, array, dan tuple](#/csharp/collections) |
| `SortedDictionary<int, TodoTask>` berisi tugas dan `SortedDictionary<string, int>` berisi hitungan tag | [Map, dictionary, dan set](#/csharp/maps-sets) |
| class `TodoTask` dan `TaskList` dengan primary constructor dan member privat | [Class, struct, dan objek](#/csharp/oop) |
| `IReadOnlyList<string>` untuk tag, `IEnumerable<string>` sebagai hasil `Run` | [Interface dan generic](#/csharp/interfaces) |
| `TaskException` buatan sendiri, ekspresi `throw` dengan `??`, satu `catch` di loop utama | [Error dan exception](#/csharp/errors) |
| `using System.Text`, class statis `Commands` dan `Text` yang mengelompokkan fungsi bantu | [Modul dan paket](#/csharp/modules) |
| JSON yang ditulis tangan dengan escaping di `Quote()` dan string interpolasi mentah `$$"""…"""` | [File dan format data](#/csharp/files) |
| LINQ: `OrderBy().ThenBy()`, `Where`, `Select`, `SelectMany`, `Count` | [Pemrograman fungsional](#/csharp/functional) |
| `Sorted()` mengembalikan referensi ke objek tugas yang sama, jadi `done` mengubah tugas yang tersimpan | [Memori, referensi, dan penyalinan](#/csharp/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi dan async](#/csharp/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji dengan xUnit | [Testing dan debugging](#/csharp/testing) |
| `enum Priority`, `string?` nullable, interpolasi string, tanpa bilangan ajaib | [Idiom dan gaya](#/csharp/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Sebuah tuple membawa ketiga hasilnya.

```csharp run
static (string Judul, List<string> Tag, string Prioritas) PisahAdd(string baris)
{
    var judul = new List<string>();
    var tag = new List<string>();
    string prioritas = "normal";
    foreach (string k in baris.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        string sisa = k[1..];
        if (k[0] == '#' && sisa.Length > 0)
            tag.Add(sisa);
        else if (k[0] == '!' && sisa is "high" or "normal" or "low")
            prioritas = sisa;
        else
            judul.Add(k);
    }
    return (string.Join(" ", judul), tag, prioritas);
}

foreach (string baris in new[] { "Beli beras #rumah !high", "Bayar 100! tagihan #" })
{
    var (judul, tag, prioritas) = PisahAdd(baris);
    Console.WriteLine($"\"{judul}\" tag={tag.Count} prioritas={prioritas}");
}
```
```output
"Beli beras" tag=1 prioritas=high
"Bayar 100! tagihan #" tag=0 prioritas=normal
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Dekonstruksi membongkar tuple yang dikembalikan dalam satu baris.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `OrderBy` yang diikuti `ThenBy` mengungkapkan ketiga aturan itu secara berurutan, dan `enum` diurutkan berdasarkan bilangan di baliknya, jadi `High` (0) muncul sebelum `Low` (2).

```csharp run
var tugas = new List<T> { new(1, true, Prioritas.High), new(2, false, Prioritas.Normal), new(4, false, Prioritas.Low), new(5, false, Prioritas.High) };
var urut = tugas.OrderBy(t => t.Selesai).ThenBy(t => t.Prioritas).ThenBy(t => t.Id);
Console.WriteLine(string.Join(" ", urut.Select(t => t.Id)));

enum Prioritas { High, Normal, Low }

record T(int Id, bool Selesai, Prioritas Prioritas);
```
```output
5 2 4 1
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `Get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskException`.
2. Ubah `TodoTask` menjadi `record` dengan property `init` lalu buat `done` mengembalikan salinan yang dibuat dengan `with` (pelajaran 11 dan 20).
3. Simpan tugas ke `tasks.json` dengan `System.Text.Json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `TodoTask` dan `TaskList` ke proyek class library lalu tulis tes xUnit untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
