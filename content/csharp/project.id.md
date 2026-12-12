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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa C# ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList.Add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di C#:** `w[1..]` adalah range yang melewati karakter pertama, `rest is "high" or "normal" or "low"` adalah sebuah pola, dan prioritasnya berupa `enum` yang urutan deklarasinya menjadi urutan pengurutan.

### 2. Mencari tugas lewat id-nya: `TaskList.Get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di C#:** `digits.All(char.IsAsciiDigit) && int.TryParse(digits, out int id) && _tasks.TryGetValue(id, out var task)`: tiga pemeriksaan dalam satu kondisi, tanpa ada yang melempar exception.

### 3. Menampilkan tugas sebagai satu baris: `TodoTask.Line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di C#:** String interpolasi dengan perataan, `{Id,3}`, dan ekspresi `switch` untuk tandanya. Class-nya bernama `TodoTask` agar tidak bentrok dengan `System.Threading.Tasks.Task` milik .NET.

### 4. Urutan tampilan: `TaskList.Sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di C#:** LINQ: `OrderBy(t => t.Done).ThenBy(t => t.Priority).ThenBy(t => t.Id)`.

### 5. Mencari: `find in Commands.Run()`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di C#:** `Where(t => t.Title.ToLowerInvariant().Contains(word) || t.HasTag(word))`.

### 6. Statistik: `TaskList.Stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di C#:** `(100 * done + total / 2) / total` membulatkan dengan bilangan bulat, `SortedDictionary` dengan `StringComparer.Ordinal` menjaga tag dalam urutan tetap, dan `OrderByDescending` (pengurutan stabil) mengurutkannya berdasarkan jumlah.

### 7. Ekspor sebagai JSON: `TodoTask.Json() and Text.Quote()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di C#:** Raw string literal, `$$"""..."""`, membiarkan kurung kurawal JSON apa adanya sementara `{{Id}}` menyisipkan nilai.

### 8. Menjalankan satu perintah: `Commands.Run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di C#:** Pernyataan `switch` yang mengembalikan `IEnumerable<string>`, dengan collection expression seperti `["(no tasks)"]`.

### 9. Loop utama: `top-level statements`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di C#:** File dimulai dengan pernyataan biasa, bukan method `Main`. `Console.ReadLine()` mengembalikan `null` di akhir, dan `Split(..., StringSplitOptions.RemoveEmptyEntries)` membuang potongan kosong.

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
