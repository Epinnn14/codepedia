---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Berapa kali `for ($i = 0; $i < 5; $i += 2)` berjalan?
   - [x] 3
   - [ ] 2
   - [ ] 5
   > $i bernilai 0, 2, dan 4.
2. Apa yang diberikan `foreach ($a as $k => $v)`?
   - [x] Setiap key dan salinan nilainya
   - [ ] Hanya key
   - [ ] Referensi ke nilai
   > &$v memberi referensi.
3. Apa yang dilakukan `continue 2` di dalam loop bersarang?
   - [x] Melompat ke iterasi berikutnya dari loop luar
   - [ ] Melewati dua iterasi
   - [ ] Keluar dari kedua loop
   > break 2 keluar dari kedua loop.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.

```php starter
<?php
$n = (int) readline();
// tulis kodemu di sini
```

```php solution
<?php
$n = (int) readline();
for ($row = 1; $row <= $n; $row++) {
    for ($col = 1; $col <= $n; $col++) {
        printf("%4d", $row * $col);
    }
    echo "\n";
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop luar memilih baris dan loop dalam berjalan penuh untuk setiap baris, jadi isinya berjalan n × n kali. `printf` tanpa `\n` tetap di baris yang sama; `echo "\n"` setelah loop dalam mengakhiri baris.

**Praktik.** `%4d` meratakan setiap bilangan ke kanan sehingga kolomnya sejajar untuk hasil kali satu, dua, dan tiga digit.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    $start = (int) $line;
    // tulis kodemu di sini
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $start = (int) $line;
    $n = $peak = $start;
    $steps = 0;
    while ($n !== 1) {
        $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
        $peak = max($peak, $n);
        $steps++;
    }
    echo "$start: $steps steps, peak $peak\n";
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. `intdiv` menjaga `$n` tetap `int`: dengan `/`, `$n` akan menjadi `float` dan `$n !== 1` tidak akan pernah bernilai true, karena `1.0` tidak identik dengan `1`.

**Praktik.** Memperbarui `$peak` dengan `max` di setiap langkah melacak nilai terbesar tanpa menyimpan deretnya.
<!-- /task -->
