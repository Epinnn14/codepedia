---
title: Array sebagai list
level: intermediate
minutes: 25
summary: Array PHP sebagai list berurutan, menambah dan menghapus dengan [] dan fungsi array, slicing dan splicing, mengurutkan dengan sort dan usort, array_map dan array_filter, serta jebakan list lawan map.
---

## Satu tipe untuk list dan map

PHP punya satu tipe `array` yang merupakan **map berurutan**: setiap elemen punya key dan urutan penyisipan dipertahankan. List hanyalah array yang key-nya 0, 1, 2…. `[]` membuat array, `$a[] = x` menambah di akhir, `$a[0]` membaca berdasarkan indeks, dan `count($a)` memberi panjangnya. Membaca indeks yang tidak ada memberi warning dan `null`, bukan exception.

<!-- diagram: list-index -->

```php run
<?php
$fruits = ["apple", "mango"];
$fruits[] = "salak";
array_unshift($fruits, "durian");
echo count($fruits), ": ", implode(", ", $fruits), "\n";
echo $fruits[0], " ", $fruits[count($fruits) - 1], " ", end($fruits), "\n";

$last = array_pop($fruits);
$first = array_shift($fruits);
echo "$first $last | ", implode(", ", $fruits), "\n";
var_dump(in_array("mango", $fruits), array_search("mango", $fruits), $fruits[9] ?? "none");
```
```output
4: durian, apple, mango, salak
durian salak salak
durian salak | apple, mango
bool(true)
int(1)
string(4) "none"
```

`array_push`/`array_pop` bekerja di akhir, `array_unshift`/`array_shift` di awal (dan menomori ulang key-nya). `in_array` menguji keanggotaan dan `array_search` mengembalikan key atau `false`. `??` membaca indeks yang tidak ada tanpa warning.

## Slicing, splicing, dan jebakan key

`array_slice($a, awal, panjang)` mengembalikan sebagian tanpa mengubah `$a`; `array_splice` menghapus atau menyisipkan **di tempat**. Menghapus elemen dengan `unset($a[1])` meninggalkan celah di key-nya, jadi array itu bukan lagi list berbasis 0; `array_values` menomorinya ulang. `array_is_list` memeriksanya.

```php run
<?php
$nums = [10, 20, 30, 40, 50];
echo implode(",", array_slice($nums, 1, 3)), " | ", implode(",", array_slice($nums, -2)), "\n";
$removed = array_splice($nums, 1, 2, [99]);
echo implode(",", $nums), " removed ", implode(",", $removed), "\n";

unset($nums[1]);
print_r($nums);
var_dump(array_is_list($nums));
$nums = array_values($nums);
var_dump(array_is_list($nums));
echo json_encode([1, 2]), " ", json_encode([0 => 1, 2 => 2]), "\n";
```
```output
20,30,40 | 40,50
10,99,40,50 removed 20,30
Array
(
    [0] => 10
    [2] => 40
    [3] => 50
)
bool(false)
bool(true)
[1,2] {"0":1,"2":2}
```

Celah itu muncul ketika array diubah menjadi JSON: list menjadi `[…]`, tetapi array dengan key 0 dan 2 menjadi objek `{"0":1,"2":2}`, bug API yang klasik.

## Mengurutkan dan mengubah

`sort` dan `rsort` mengurutkan list **di tempat** dan menomorinya ulang; `usort` menerima callback perbandingan, biasanya ditulis dengan `<=>`. Sejak PHP 8 pengurutannya stabil. `array_map` mengubah setiap elemen, `array_filter` menyimpan elemen yang diterima callback (dan mempertahankan key-nya), dan `array_sum`, `max`, serta `min` meringkas menjadi satu nilai.

```php run
<?php
$scores = [70, 95, 80, 60];
sort($scores);
echo implode(" ", $scores), " | max ", max($scores), " sum ", array_sum($scores), "\n";

$players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]];
usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
foreach ($players as $i => [$name, $score]) {
    echo $i + 1, ". $name $score\n";
}

$doubled = array_map(fn($n) => $n * 2, [1, 2, 3]);
$evens = array_filter([1, 2, 3, 4, 5, 6], fn($n) => $n % 2 === 0);
echo implode(",", $doubled), " | ", json_encode($evens), " | ", json_encode(array_values($evens)), "\n";
```
```output
60 70 80 95 | max 95 sum 305
1. budi 95
2. ana 80
3. cici 80
4. dedi 70
2,4,6 | {"1":2,"3":4,"5":6} | [2,4,6]
```

Membandingkan array dengan `<=>` dilakukan elemen demi elemen, jadi `[$b[1], $a[0]] <=> [$a[1], $b[0]]` mengurutkan berdasarkan skor menurun lalu nama menaik dalam satu baris. Perhatikan bahwa `array_filter` mempertahankan key 1, 3, dan 5, jadi bungkus dengan `array_values` sebelum memperlakukan hasilnya sebagai list.

<!-- quiz -->
1. Apa yang dilakukan `$a[] = 5;`?
   - [x] Menambahkan 5 di akhir array
   - [ ] Mengganti array
   - [ ] Mengatur indeks 0
   > Sama dengan array_push($a, 5).
2. Setelah `unset($a[1])` pada `[10, 20, 30]`, apa saja key-nya?
   - [x] 0 dan 2
   - [ ] 0 dan 1
   - [ ] 1 dan 2
   > array_values menomori ulang.
3. Apa yang dikembalikan `sort($a)`?
   - [x] true; ia mengurutkan $a di tempat
   - [ ] Salinan yang terurut
   - [ ] null
   > Jangan menulis $a = sort($a).
4. Apakah `array_filter` menomori ulang key-nya?
   - [x] Tidak, ia mempertahankan key aslinya
   - [ ] Ya
   - [ ] Hanya untuk list
   > Pakai array_values setelahnya untuk mendapatkan list.
<!-- /quiz -->
