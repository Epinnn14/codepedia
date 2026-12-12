---
title: Ujian: Array sebagai list
---

<!-- quiz -->
1. Apa hasil `$a[5]` pada list berisi 2 elemen?
   - [x] Warning dan null
   - [ ] Exception
   - [ ] 0
   > $a[5] ?? default menghindari warning-nya.
2. Panggilan mana yang menghapus elemen di tempat dan bisa menyisipkan elemen lain?
   - [x] array_splice
   - [ ] array_slice
   - [ ] array_filter
   > array_slice mengembalikan salinan sebagian.
3. Apa yang dilakukan `usort($a, fn($x, $y) => $y <=> $x)`?
   - [x] Mengurutkan $a dari tinggi ke rendah
   - [ ] Mengurutkan dari rendah ke tinggi
   - [ ] Mengembalikan salinan terurut
   > Menukar operand membalik urutannya.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).

```php starter
<?php
$players = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $score] = explode(" ", trim($line));
    $players[] = [$name, (int) $score];
}
// tulis kodemu di sini
```

```php solution
<?php
$players = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $score] = explode(" ", trim($line));
    $players[] = [$name, (int) $score];
}
usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
$rank = 0;
foreach ($players as $i => [$name, $score]) {
    if ($i === 0 || $score !== $players[$i - 1][1]) {
        $rank = $i + 1;
    }
    echo "$rank. $name $score\n";
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** Array yang dibandingkan dengan `<=>` dibandingkan elemen demi elemen, jadi `[$b[1], $a[0]] <=> [$a[1], $b[0]]` mengurutkan berdasarkan skor (terbalik, karena `$b` didahulukan) lalu berdasarkan nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `$i + 1`, yang melewati tempat yang dipakai bersama. `usort` menomori ulang key-nya, jadi `$i` adalah posisinya.

**Praktik.** `foreach ($players as $i => [$name, $score])` membongkar setiap pasangan langsung di kepala loop.
<!-- /task -->

<!-- task -->
## Rotasi dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.

```php starter
<?php
$nums = array_map('intval', explode(" ", trim(readline())));
$k = (int) readline();
// tulis kodemu di sini
```

```php solution
<?php
$nums = array_map('intval', explode(" ", trim(readline())));
$k = (int) readline();
$n = count($nums);
$shift = $k % $n;
$rotated = array_merge(array_slice($nums, $shift), array_slice($nums, 0, $shift));
echo implode(" ", $rotated), "\n";
if ($n < 3) {
    echo "too short\n";
} else {
    $window = $nums[0] + $nums[1] + $nums[2];
    $best = $window;
    for ($i = 3; $i < $n; $i++) {
        $window += $nums[$i] - $nums[$i - 3];
        $best = max($best, $window);
    }
    echo "$best\n";
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Teori.** `$k % $n` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. `array_slice` mengembalikan salinan, jadi `array_merge` dari ekor dan kepala membangun list yang dirotasi tanpa mengubah `$nums`. Jendela geser menambahkan bilangan baru dan membuang yang keluar, jadi setiap langkah O(1).

**Praktik.** Memulai `$best` dari jendela pertama, bukan dari 0, menangani list yang isinya bilangan negatif semua.
<!-- /task -->
