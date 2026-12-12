---
title: Catatan Tugas dalam PHP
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

1. **`Task`** adalah class dengan property readonly (hanya `done` yang bisa berubah) dan dua method, `line()` dan `json()`, yang menampilkannya. **`Priority`** adalah enum ber-backing yang tahu tanda dan urutan sortirnya.
2. **`TaskList`** memiliki array tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskError`.
3. **`run()`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.
4. **Loop utama** di bagian bawah membaca baris dengan `fgets(STDIN)`, mencetak setiap perintah setelah `>`, dan menangkap `TaskError` untuk mencetak baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa PHP ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList::add(array $words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di PHP:** `Priority::tryFrom($rest)` mengubah string menjadi backed enum atau `null`, `$tags[] = ...` menambahkan item, dan `new Task(...)` memakai constructor property promotion dengan field `readonly`.

### 2. Mencari tugas lewat id-nya: `TaskList::get(string $text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di PHP:** `ctype_digit($digits)` hanya menerima angka (jadi `"1.5"` dan `""` gagal) dan `isset($this->tasks[(int) $digits])` memeriksa apakah id-nya ada.

### 3. Menampilkan tugas sebagai satu baris: `Task::line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di PHP:** `sprintf("%3d %s %s %s", ...)` menyusun barisnya; tandanya berasal dari method `mark()` milik enum itu sendiri.

### 4. Urutan tampilan: `TaskList::sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di PHP:** `usort` dengan operator spaceship pada array: `[$a->done, $a->priority->rank(), $a->id] <=> [...]` membandingkan item demi item.

### 5. Mencari: `find in run()`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di PHP:** `array_filter` dengan `str_contains(strtolower($t->title), $word) || $t->hasTag($word)`, lalu `array_values` untuk menomori ulang key-nya.

### 6. Statistik: `TaskList::stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di PHP:** `intdiv(100 * $done + intdiv($total, 2), $total)` membulatkan dengan bilangan bulat, dan `uksort` dengan `[$counts[$b], $a] <=> [$counts[$a], $b]` mengurutkan berdasarkan jumlah menurun, lalu nama menaik.

### 7. Ekspor sebagai JSON: `Task::json()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di PHP:** `json_encode([...], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)` menulis array sebagai JSON dan meng-escape teksnya.

### 8. Menjalankan satu perintah: `run(TaskList $tasks, string $command, array $args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di PHP:** `switch` pada perintahnya; `$first = $args[0] ?? null` memberi `null` saat tidak ada argumen.

### 9. Loop utama: `the loop at the bottom`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di PHP:** `fgets(STDIN)` mengembalikan `false` di akhir, `preg_split('/\s+/', $line)` memecah berdasarkan spasi, dan `declare(strict_types=1)` di bagian atas mencegah PHP diam-diam mengubah tipe argumen.

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `echo`, blok komentar `//` di bagian atas, `declare(strict_types=1)` | [Pengenalan dan program pertama](#/php/intro) |
| konstanta `HELP`, property bertipe, `$nextId` | [Variabel dan tipe](#/php/variables) |
| `intdiv` untuk persentase yang dibulatkan, `===`, `<=>`, `??`, dan `||` | [Operator dan ekspresi](#/php/operators) |
| `sprintf("%3d …")`, `substr`, `strtolower`, `str_contains`, `str_starts_with` | [String dan teks](#/php/strings) |
| `fgets(STDIN)` sampai `false`, `preg_split` menjadi kata, `ctype_digit` untuk id | [Input dan output](#/php/input-output) |
| `switch` di `run()`, `match` di method enum | [Percabangan](#/php/conditionals) |
| `foreach` atas kata, tag, dan baris output | [Perulangan](#/php/loops) |
| fungsi bertipe `run` dan `show`, `throw` sebagai ekspresi dengan `??` | [Fungsi](#/php/functions) |
| list berisi kata dan tag, `array_values`, `array_shift`, `array_map` | [Array sebagai list](#/php/collections) |
| array tugas yang key-nya id dan map `$counts` berisi tag | [Array asosiatif dan himpunan](#/php/maps-sets) |
| class `Task` dan `TaskList` dengan constructor promotion dan member privat | [Class dan objek](#/php/oop) |
| enum `Priority` dengan method, `Priority::tryFrom` | [Interface, class abstrak, dan trait](#/php/interfaces) |
| `TaskError` buatan sendiri, satu `try`/`catch` di loop utama | [Error dan exception](#/php/errors) |
| satu file berisi class, enum, dan fungsi; tipe PHPDoc seperti `list<Task>` | [Namespace, file, dan Composer](#/php/modules) |
| `json_encode` untuk baris export | [File dan path](#/php/files) |
| `array_filter`, `array_map`, `usort` dengan `<=>` pada array, `uksort` | [Pemrograman fungsional](#/php/functional) |
| `sorted()` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan | [Memori, referensi, dan penyalinan](#/php/memory) |
| satu proses, satu perintah pada satu waktu; versi web akan menyimpan tugas di database | [Konkurensi](#/php/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji dengan PHPUnit | [Testing dan debugging](#/php/testing) |
| class `final`, property `readonly`, enum alih-alih string ajaib | [Idiom dan gaya](#/php/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. `Priority::tryFrom` mengembalikan `null` untuk prioritas yang tidak dikenal, jadi `!soon` tetap di judul.

```php run
<?php
enum Prioritas: string
{
    case High = 'high';
    case Normal = 'normal';
    case Low = 'low';
}

function pisahAdd(string $baris): array
{
    $judul = [];
    $tag = [];
    $prioritas = Prioritas::Normal;
    foreach (preg_split('/\s+/', trim($baris)) as $k) {
        $sisa = substr($k, 1);
        if ($k[0] === '#' && $sisa !== '') {
            $tag[] = $sisa;
        } elseif ($k[0] === '!' && ($p = Prioritas::tryFrom($sisa)) !== null) {
            $prioritas = $p;
        } else {
            $judul[] = $k;
        }
    }
    return [implode(' ', $judul), $tag, $prioritas];
}

foreach (["Beli beras #rumah !high", "Bayar 100! tagihan # !segera"] as $baris) {
    [$judul, $tag, $prioritas] = pisahAdd($baris);
    echo "\"$judul\" tag=", count($tag), " prioritas={$prioritas->value}\n";
}
```
```output
"Beli beras" tag=1 prioritas=high
"Bayar 100! tagihan # !segera" tag=0 prioritas=normal
```

Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul. Destructuring array membongkar ketiga hasil dalam satu baris.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Membandingkan dua array dengan `<=>` dilakukan elemen demi elemen, jadi `[done, rank, id]` mengungkapkan ketiga aturan itu dalam satu callback `usort`.

```php run
<?php
$tugas = [
    ['id' => 1, 'selesai' => true, 'urutan' => 0],
    ['id' => 2, 'selesai' => false, 'urutan' => 1],
    ['id' => 4, 'selesai' => false, 'urutan' => 2],
    ['id' => 5, 'selesai' => false, 'urutan' => 0],
];
usort($tugas, fn($a, $b) => [$a['selesai'], $a['urutan'], $a['id']] <=> [$b['selesai'], $b['urutan'], $b['id']]);
echo implode(' ', array_column($tugas, 'id')), "\n";
```
```output
5 2 4 1
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskError`.
2. Jadikan `Task` sebuah `readonly class` lalu buat `done` mengembalikan tugas baru yang dibangun dengan state barunya (pelajaran 11 dan 20).
3. Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai, memakai `flock` agar dua terminal tidak saling menimpa; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15 dan 18).
4. Pindahkan class-class itu ke `src/` dengan namespace `App\Tasks`, siapkan autoloading Composer, lalu tulis tes PHPUnit untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
