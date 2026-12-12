---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Apakah dua permintaan PHP-FPM berbagi variabel PHP?
   - [x] Tidak, masing-masing berjalan di worker-nya sendiri dengan memorinya sendiri
   - [ ] Ya
   - [ ] Hanya variabel global
   > Bagikan state lewat database, cache, atau file.
2. Apa yang dikembalikan `$gen->current()` untuk generator yang baru dibuat?
   - [x] Nilai pertama yang di-yield (generator berjalan sampai yield pertamanya)
   - [ ] Selalu null
   - [ ] Error
   > next() berpindah ke yield berikutnya.
3. Apa yang dilakukan `flock($h, LOCK_EX)` ketika proses lain memegang lock-nya?
   - [x] Menunggu sampai lock-nya dilepas
   - [ ] Langsung gagal
   - [ ] Tetap mengambilnya
   > LOCK_NB membuatnya gagal alih-alih menunggu.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif dengan generator. Setiap baris input berisi `nama kerja`. Tulis `function job(string $name, int $work): Generator` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `[$ran, $left]`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.

```php starter
<?php
function job(string $name, int $work): Generator
{
    // tulis kodemu di sini
    yield [0, 0];
}

$jobs = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $work] = explode(" ", trim($line));
    $jobs[$name] = job($name, (int) $work);
}
$round = 0;
echo "rounds $round\n";
```

```php solution
<?php
function job(string $name, int $work): Generator
{
    while ($work > 0) {
        $slice = min(3, $work);
        $work -= $slice;
        yield [$slice, $work];
    }
}

$jobs = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $work] = explode(" ", trim($line));
    $jobs[$name] = job($name, (int) $work);
}
$round = 0;
while ($jobs !== []) {
    $round++;
    foreach ($jobs as $name => $job) {
        [$ran, $left] = $job->current();
        echo "$name ran $ran, $left left\n";
        $job->next();
        if ($left === 0) {
            echo "$name finished at round $round\n";
            unset($jobs[$name]);
        }
    }
}
echo "rounds $round\n";
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** Generator berjalan sampai `yield` berikutnya lalu berhenti sejenak dengan `$work` tetap diingat; `current()` membaca potongan yang di-yield dan `next()` melanjutkannya. Memajukan setiap job sekali per ronde adalah multitasking kooperatif: tanpa thread, dan setiap job menentukan di mana ia boleh berhenti. Meng-yield `[$ran, $left]` alih-alih teks membuat penjadwal bisa melihat bahwa sebuah job selesai di ronde yang sama.

**Praktik.** `foreach` atas `$jobs` bekerja pada salinan array, jadi `unset($jobs[$name])` di dalam loop aman dilakukan.
<!-- /task -->

<!-- task -->
## Penghitung kunjungan terkunci

Sebuah situs menghitung kunjungan untuk halaman `/home`, `/shop`, `/cart`, `/help` di `visits.json`, yang dipakai bersama banyak proses PHP. Tulis `function hit(string $path, string $page): int` yang membuka file dengan mode `"c+"`, mengambil `flock` eksklusif, membaca hitungan JSON (file kosong berarti belum ada hitungan), menambah hitungan halaman itu, menulis JSON kembali, melepas lock, dan mengembalikan hitungan baru. Setiap baris input berisi path: cetak `<path> #<n>` untuk halaman yang dikenal atau `<path> 404`. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.

```php starter
<?php
const PAGES = ["/home", "/shop", "/cart", "/help"];
const FILE = "visits.json";
file_put_contents(FILE, "");

function hit(string $path, string $page): int
{
    // tulis kodemu di sini
    return 0;
}

while (($line = fgets(STDIN)) !== false) {
    $page = trim($line);
}
```

```php solution
<?php
const PAGES = ["/home", "/shop", "/cart", "/help"];
const FILE = "visits.json";
file_put_contents(FILE, "");

function hit(string $path, string $page): int
{
    $h = fopen($path, "c+");
    try {
        flock($h, LOCK_EX);
        $text = stream_get_contents($h);
        $counts = $text === "" ? [] : json_decode($text, true, flags: JSON_THROW_ON_ERROR);
        $counts[$page] = ($counts[$page] ?? 0) + 1;
        ftruncate($h, 0);
        rewind($h);
        fwrite($h, json_encode($counts));
        fflush($h);
        return $counts[$page];
    } finally {
        flock($h, LOCK_UN);
        fclose($h);
    }
}

while (($line = fgets(STDIN)) !== false) {
    $page = trim($line);
    if (!in_array($page, PAGES, true)) {
        echo "$page 404\n";
        continue;
    }
    echo "$page #", hit(FILE, $page), "\n";
}
$counts = json_decode(file_get_contents(FILE) ?: "{}", true);
foreach (PAGES as $page) {
    if (($counts[$page] ?? 0) > 0) {
        echo "$page {$counts[$page]}\n";
    }
}
echo "total ", array_sum($counts), "\n";
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** Membaca, menambah, dan menulis adalah tiga langkah; tanpa lock, dua proses bisa sama-sama membaca 1 lalu sama-sama menulis 2, sehingga satu kunjungan hilang. `flock($h, LOCK_EX)` membuat seluruh baca-ubah-tulis terjadi untuk satu proses pada satu waktu. Mode `"c+"` membuka untuk membaca dan menulis, membuat file jika perlu, dan **tidak** mengosongkannya, jadi hitungan lama masih ada untuk dibaca; `ftruncate` dan `rewind` menggantinya setelah itu.

**Praktik.** Melepas lock dan menutup file di `finally` mencegah proses lain menunggu selamanya jika ada yang melempar exception.
<!-- /task -->
