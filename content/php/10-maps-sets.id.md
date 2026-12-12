---
title: Array asosiatif dan himpunan
level: intermediate
minutes: 25
summary: Array asosiatif sebagai map, menambah, membaca dengan aman, dan menghapus key, loop dengan key, menghitung dengan array_count_values, mengurutkan berdasarkan key atau nilai, dan himpunan yang dibangun dari key array.
---

## Array dengan key string

Tipe `array` yang sama adalah map milik PHP: `['tea' => 5000]`. Key berupa string atau int (key string numerik seperti `"7"` menjadi int `7`). `$m[$key] = $v` menambah atau mengganti, `isset($m[$key])` bernilai true ketika key-nya ada dan nilainya bukan `null`, `array_key_exists` bernilai true bahkan untuk `null`, dan `unset` menghapus. Urutan penyisipan dipertahankan, sehingga output mudah ditebak.

<!-- diagram: hash-buckets -->

```php run
<?php
$ages = ['Sari' => 21, 'Budi' => 25];
$ages['Cici'] = 19;
$ages['Sari']++;
$ages['Dedi'] = null;
var_dump(isset($ages['Dedi']), array_key_exists('Dedi', $ages), $ages['Eka'] ?? -1);
unset($ages['Dedi']);
foreach ($ages as $name => $age) {
    echo "$name is $age\n";
}
echo implode(",", array_keys($ages)), " | ", array_sum($ages), "\n";
var_dump(array_keys(["7" => 'a', "07" => 'b']));
```
```output
bool(false)
bool(true)
int(-1)
Sari is 22
Budi is 25
Cici is 19
Sari,Budi,Cici | 66
array(2) {
  [0]=>
  int(7)
  [1]=>
  string(2) "07"
}
```

Baris terakhir menunjukkan aturan key-nya: `"7"` menjadi int `7`, sedangkan `"07"` bukan bilangan kanonik dan tetap menjadi string.

## Menghitung dan mengelompokkan

Menghitung dengan map adalah pola dua langkah: baca hitungan sekarang dengan `?? 0`, tambah satu, simpan. `array_count_values` melakukannya dalam satu panggilan untuk list berisi string atau int. Untuk mengelompokkan, tambahkan ke `$groups[$key][]`, yang membuat array di dalamnya pada kali pertama.

```php run
<?php
$text = "the cat and the hat the end";
$counts = [];
foreach (explode(" ", $text) as $word) {
    $counts[$word] = ($counts[$word] ?? 0) + 1;
}
arsort($counts);
print_r(array_slice($counts, 0, 2, true));
print_r(array_count_values(["a", "b", "a"]));

$orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]];
$byStatus = [];
foreach ($orders as [$customer, $status]) {
    $byStatus[$status][] = $customer;
}
ksort($byStatus);
echo json_encode($byStatus), "\n";
```
```output
Array
(
    [the] => 3
    [cat] => 1
)
Array
(
    [a] => 2
    [b] => 1
)
{"cancelled":["budi"],"paid":["ana","cici"]}
```

`asort`/`arsort` mengurutkan berdasarkan nilai dan `ksort`/`krsort` berdasarkan key, semuanya **mempertahankan** pasangan key-nilai (`sort` biasa akan membuang key-nya). `uasort` dan `uksort` menerima callback.

## Himpunan

PHP tidak punya tipe himpunan tersendiri. Himpunan yang biasa dipakai adalah array yang **key**-nya adalah anggotanya: menambah dengan `$set[$x] = true`, memeriksa keanggotaan dengan `isset($set[$x])` (cepat, tidak seperti `in_array` yang memindai). Untuk list berisi nilai, `array_unique`, `array_intersect`, `array_diff`, dan `array_merge` memberi operasi himpunan.

```php run
<?php
$seen = [];
foreach (["ana", "budi", "ana", "cici", "budi"] as $name) {
    if (isset($seen[$name])) {
        echo "repeat: $name\n";
        continue;
    }
    $seen[$name] = true;
}
echo implode(",", array_keys($seen)), "\n";

$a = ["ana", "budi", "cici"];
$b = ["cici", "dedi", "ana"];
$both = array_values(array_intersect($a, $b));
$onlyA = array_values(array_diff($a, $b));
$all = array_values(array_unique(array_merge($a, $b)));
sort($both);
sort($all);
echo implode(",", $both), " | ", implode(",", $onlyA), " | ", implode(",", $all), "\n";
```
```output
repeat: ana
repeat: budi
ana,budi,cici
ana,cici | budi | ana,budi,cici,dedi
```

<!-- quiz -->
1. Apa yang dikembalikan `isset($m["k"])` ketika `$m["k"]` bernilai null?
   - [x] false
   - [ ] true
   - [ ] null
   > array_key_exists mengembalikan true.
2. Fungsi mana yang mengurutkan berdasarkan nilai dan mempertahankan key-nya?
   - [x] asort
   - [ ] sort
   - [ ] ksort
   > ksort mengurutkan berdasarkan key.
3. Apa yang dilakukan `$counts[$w] = ($counts[$w] ?? 0) + 1;` untuk kata baru?
   - [x] Menyimpan 1 tanpa warning
   - [ ] Melempar error
   - [ ] Menyimpan null
   > ?? memberi 0 untuk key yang tidak ada.
4. Mengapa memakai key array untuk himpunan alih-alih `in_array`?
   - [x] Pencarian key cepat; in_array memindai setiap elemen
   - [ ] in_array tidak ada
   - [ ] Key bisa berulang
   > Key bersifat unik, jadi duplikat juga hilang.
<!-- /quiz -->
