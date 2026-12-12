---
title: Konkurensi
level: advanced
minutes: 25
summary: Cara PHP melayani banyak permintaan dengan proses, generator sebagai task kooperatif, Fiber dan event loop (ReactPHP, Amp), dan melindungi file bersama dengan flock.
---

## Proses, bukan thread

Aplikasi PHP klasik menjalankan setiap permintaan web di proses worker-nya sendiri (PHP-FPM atau modul web server). Tidak ada yang dibagi antar permintaan di memori: state bersama tinggal di database, cache seperti Redis, atau file. Banyak permintaan ditangani bersamaan hanya karena banyak worker berjalan berdampingan, jadi kode PHP biasa tidak pernah butuh lock untuk variabelnya. Pekerjaan panjang dikirim ke **antrean** yang diproses worker di latar belakang.

## Task kooperatif dengan generator

Di dalam satu proses, konkurensi berarti **menyelang-nyeling** pekerjaan sambil menunggu. Generator berhenti sejenak di setiap `yield` dan mempertahankan variabel lokalnya, jadi penjadwal sederhana bisa memajukan beberapa generator secara bergiliran. Inilah gagasan di balik event loop: setiap task berjalan sampai ia akan menunggu, lalu mengembalikan kendali.

<!-- diagram: event-loop -->

```php run
<?php
function job(string $name, int $steps): Generator
{
    for ($i = 1; $i <= $steps; $i++) {
        yield "$name step $i/$steps"; // pause here
    }
}

$jobs = [job("download", 3), job("resize", 2), job("email", 1)];
$tick = 0;
while ($jobs) {
    $tick++;
    foreach ($jobs as $k => $job) {
        if ($job->valid()) {
            echo "tick $tick: ", $job->current(), "\n";
            $job->next();
        } else {
            unset($jobs[$k]);
        }
    }
}
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

## Fiber dan event loop

PHP 8.1 menambahkan **Fiber**: fungsi yang bisa menghentikan dirinya di mana saja (tidak hanya di `yield`) dan dilanjutkan kemudian, beserta seluruh call stack-nya. Pustaka seperti ReactPHP, Amp, dan Revolt memakai Fiber dengan event loop untuk menjalankan banyak operasi jaringan sekaligus dalam satu proses, dan server seperti Swoole, RoadRunner, dan FrankenPHP menyimpan aplikasi di memori di antara permintaan. Fiber tidak berjalan di build PHP untuk browser ini, jadi contoh ini untuk dibaca.

```php
<?php
$fiber = new Fiber(function (string $url): string {
    $reply = Fiber::suspend("waiting for $url"); // pause, hand a value out
    return "got $reply";
});

echo $fiber->start("api/users"), "\n";   // waiting for api/users
$fiber->resume("200 OK");                // continue where it paused
echo $fiber->getReturn(), "\n";          // got 200 OK

// With Amp, two requests run at the same time in one process:
// [$a, $b] = Amp\Future\await([Amp\async(fn() => $http->request($r1)), Amp\async(fn() => $http->request($r2))]);
```

## File bersama dan lock

Ketika beberapa proses menulis ke file yang sama, tulisan mereka bisa saling menyelang atau menimpa. `flock($handle, LOCK_EX)` mengambil lock eksklusif: proses lain yang meminta lock yang sama menunggu sampai lock-nya dilepas. Baca nilai saat ini, ubah, lalu tulis kembali **selama memegang lock**, kemudian lepaskan dengan `LOCK_UN`. Database memecahkan masalah yang sama dengan transaksi dan lock baris.

```php run
<?php
function incrementCounter(string $path): int
{
    $h = fopen($path, "c+"); // create if missing, do not truncate
    try {
        flock($h, LOCK_EX);  // other processes wait here
        $value = (int) stream_get_contents($h) + 1;
        ftruncate($h, 0);
        rewind($h);
        fwrite($h, (string) $value);
        fflush($h);
        return $value;
    } finally {
        flock($h, LOCK_UN);
        fclose($h);
    }
}

foreach (["/home", "/shop", "/home"] as $page) {
    $total = incrementCounter("visits.txt");
    echo "$page counted, total visits $total\n";
}
```
```output
/home counted, total visits 4
/shop counted, total visits 5
/home counted, total visits 6
```

<!-- quiz -->
1. Bagaimana server PHP-FPM menangani banyak permintaan sekaligus?
   - [x] Banyak proses worker, masing-masing satu permintaan
   - [ ] Thread yang berbagi variabel
   - [ ] Satu permintaan pada satu waktu
   > State bersama tinggal di database atau cache.
2. Apa yang dilakukan `yield` di dalam fungsi?
   - [x] Menyerahkan nilai lalu berhenti sejenak sampai nilai berikutnya diminta
   - [ ] Mengakhiri fungsi
   - [ ] Memulai thread
   > Variabel lokal bertahan di antara nilai.
3. Apa yang bisa dilakukan Fiber tetapi tidak bisa dilakukan generator?
   - [x] Berhenti sejenak dari dalam panggilan fungsi yang bersarang
   - [ ] Berjalan di core CPU lain
   - [ ] Tidak ada
   > Keduanya kooperatif dan satu thread.
4. Mengapa membaca, mengubah, dan menulis file penghitung selama memegang `flock`?
   - [x] Agar proses lain tidak bisa memperbaruinya di tengah dan menghilangkan hitungan
   - [ ] Membuat penulisan lebih cepat
   - [ ] PHP mewajibkannya
   > Database memakai transaksi untuk ini.
<!-- /quiz -->
