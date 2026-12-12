---
title: Perulangan
level: beginner
minutes: 20
summary: for, while, dan do-while, foreach atas array dengan key dan value, break dan continue dengan tingkat, foreach dengan referensi, dan range.
---

## for, while, do-while

`for (init; kondisi; langkah)` adalah loop penghitung. `while (kondisi)` mengulang selama kondisinya terpenuhi dan bisa berjalan nol kali; `do { … } while (kondisi);` selalu berjalan setidaknya sekali. `range(1, 5)` membangun array `[1, 2, 3, 4, 5]` dan juga bisa menerima langkah.

```php run
<?php
for ($i = 1; $i <= 3; $i++) {
    for ($j = 1; $j <= 3; $j++) {
        printf("%4d", $i * $j);
    }
    echo "\n";
}

$n = 27;
$steps = 0;
while ($n !== 1) {
    $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
    $steps++;
}
echo "collatz steps: $steps\n";

$tries = 0;
do {
    $tries++;
} while ($tries < 0);
echo "do-while ran $tries time\n";
echo implode(" ", range(10, 0, 3)), "\n";
```
```output
   1   2   3
   2   4   6
   3   6   9
collatz steps: 111
do-while ran 1 time
10 7 4 1
```

## foreach

`foreach ($array as $value)` mengunjungi setiap elemen; `foreach ($array as $key => $value)` juga memberi key-nya, yang penting karena array PHP adalah map berurutan (pelajaran 9). `foreach` bekerja pada **salinan** setiap nilai: memberi nilai ke `$value` tidak mengubah apa pun. Untuk mengubah array, lakukan loop dengan referensi `&$value`, lalu `unset` referensinya setelahnya, atau perbarui `$array[$key]` secara langsung.

```php run
<?php
$prices = ['tea' => 5000, 'cake' => 18000, 'rice' => 12500];
foreach ($prices as $item => $price) {
    echo "$item costs $price\n";
}

foreach ($prices as $price) {
    $price *= 2; // only the copy changes
}
echo implode(",", $prices), "\n";

foreach ($prices as &$price) {
    $price = intdiv($price * 110, 100);
}
unset($price); // break the reference before $price is reused
echo implode(",", $prices), "\n";

foreach (['a', 'b', 'c'] as $i => $letter) {
    echo "$i:$letter ";
}
echo "\n";
```
```output
tea costs 5000
cake costs 18000
rice costs 12500
5000,18000,12500
5500,19800,13750
0:a 1:b 2:c 
```

Tanpa `unset($price)`, variabel itu tetap menjadi referensi ke elemen terakhir, dan `foreach ($prices as $price)` berikutnya akan menimpa elemen itu di setiap putaran, kejutan PHP yang terkenal.

## break dan continue

`continue` melompat ke iterasi berikutnya dan `break` keluar dari loop. Keduanya menerima bilangan untuk bertindak pada loop luar: `break 2` keluar dari dua tingkat sekaligus, yang menggantikan penanda "ketemu" di pencarian bersarang.

```php run
<?php
$grid = [
    [3, 8, 1],
    [9, 4, 7],
    [2, 6, 5],
];
$target = 4;
foreach ($grid as $r => $row) {
    foreach ($row as $c => $value) {
        if ($value === $target) {
            echo "found $target at row $r, column $c\n";
            break 2;
        }
    }
}

$odd = [];
foreach (range(1, 10) as $n) {
    if ($n % 2 === 0) {
        continue;
    }
    if ($n > 7) {
        break;
    }
    $odd[] = $n;
}
echo implode(" ", $odd), "\n";
```
```output
found 4 at row 1, column 1
1 3 5 7
```

<!-- quiz -->
1. Apakah `$value = 0;` di dalam `foreach ($a as $value)` mengubah array?
   - [x] Tidak, $value adalah salinan
   - [ ] Ya
   - [ ] Hanya untuk string
   > Pakai &$value atau $a[$key].
2. Mengapa `unset($value)` setelah `foreach ($a as &$value)`?
   - [x] Ia masih merujuk ke elemen terakhir
   - [ ] Untuk membebaskan memori
   - [ ] Itu sintaks wajib
   > Loop berikutnya akan menimpa elemen itu.
3. Apa yang dilakukan `break 2`?
   - [x] Keluar dari dua loop bersarang
   - [ ] Melewati dua iterasi
   - [ ] Berhenti setelah 2 detik
   > continue 2 juga ada.
4. Berapa kali `do { } while (false);` menjalankan isinya?
   - [x] Sekali
   - [ ] Nol kali
   - [ ] Selamanya
   > Kondisinya diperiksa setelah isinya.
<!-- /quiz -->
