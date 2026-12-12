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
