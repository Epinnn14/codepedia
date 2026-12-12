---
title: Ujian: File dan path
---

<!-- quiz -->
1. Apa yang dilakukan mode `"w"` pada `fopen($path, "w")` terhadap file yang sudah ada?
   - [x] Mengosongkannya sebelum menulis
   - [ ] Menambah di akhirnya
   - [ ] Menolak membukanya
   > Pakai "a" untuk menambah.
2. Apa yang dikembalikan `file($path, FILE_IGNORE_NEW_LINES)`?
   - [x] Array berisi baris tanpa baris baru
   - [ ] Satu string
   - [ ] Sebuah handle
   > Tanpa flag itu setiap baris mempertahankan baris barunya.
3. Mengapa memakai `fgetcsv` alih-alih `explode(",", $line)`?
   - [x] Ia menangani field berkutip yang berisi koma
   - [ ] Lebih pendek
   - [ ] explode tidak bisa memecah
   > fputcsv juga menulisnya dengan benar.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.

```php starter
<?php
const PATH = "notes.txt";
$notes = [];
while (($line = fgets(STDIN)) !== false) {
}
// tulis kodemu di sini
```

```php solution
<?php
const PATH = "notes.txt";
$notes = [];
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    if ($text !== "") {
        $notes[] = sprintf("%d. %s\n", count($notes) + 1, $text);
    }
}
file_put_contents(PATH, implode("", $notes));
file_put_contents(PATH, "(" . count($notes) . " notes)\n", FILE_APPEND);
echo file_get_contents(PATH);
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** `file_put_contents` membuat atau mengganti file; dengan `FILE_APPEND` ia membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Setiap panggilan membuka dan menutup file-nya sendiri, jadi tidak ada yang tertinggal setengah tertulis. Membacanya kembali dengan `file_get_contents` membuktikan apa yang benar-benar tersimpan.

**Praktik.** Setiap catatan sudah diakhiri `\n`, jadi `implode("", …)` menggabungkannya tanpa menambah pemisah.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan `fgetcsv`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```php starter
<?php
file_put_contents("temps.csv", stream_get_contents(STDIN));
$temps = [];
$bad = 0;
// tulis kodemu di sini
echo "bad lines: $bad\n";
```

```php solution
<?php
file_put_contents("temps.csv", stream_get_contents(STDIN));
$temps = [];
$bad = 0;
$in = fopen("temps.csv", "r");
try {
    fgetcsv($in, escape: "");
    while (($row = fgetcsv($in, escape: "")) !== false) {
        if (count($row) !== 2 || !is_numeric($row[1])) {
            $bad++;
            continue;
        }
        $temps[$row[0]][] = (float) $row[1];
    }
} finally {
    fclose($in);
}
ksort($temps, SORT_STRING);
foreach ($temps as $city => $values) {
    printf("%s avg %.1f\n", $city, array_sum($values) / count($values));
}
echo "bad lines: $bad\n";
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `fgetcsv` mengembalikan satu baris sebagai array, jadi `count($row) !== 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak; panggilan pertama hanya melewati header. `$temps[$city][] = …` mengelompokkan bacaan per kota, membuat array di dalamnya pada pemakaian pertama. `fclose` di `finally` melepas handle bahkan jika pemrosesan gagal.

**Praktik.** `ksort` mengurutkan kota sambil menjaga setiap kota bersama bacaannya.
<!-- /task -->
