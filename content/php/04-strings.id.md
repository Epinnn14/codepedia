---
title: String dan teks
level: beginner
minutes: 25
summary: Kutip tunggal dan ganda, interpolasi dengan kurung kurawal, heredoc, fungsi string, explode dan implode, sprintf, teks multibyte dengan fungsi mb_, dan str_contains.
---

## Menulis string

Kutip tunggal mengambil teks apa adanya (hanya `\'` dan `\\` yang istimewa). Kutip ganda memahami escape seperti `\n` dan `\t` dan menyisipkan variabel; kurung kurawal menandai akhir ekspresi, yang dibutuhkan untuk key array dan property objek: `"{$user['name']}"`. **Heredoc** (`<<<TXT … TXT;`) adalah string berkutip ganda banyak baris, dan **nowdoc** (`<<<'TXT'`) adalah versi apa adanya.

```php run
<?php
$user = ['name' => 'Sari', 'city' => 'Bandung'];
$items = 3;
echo 'literal: $items\n', "\n";
echo "{$user['name']} from {$user['city']} has $items items\n";
echo "tab:\tend\n";

$total = 37500;
echo <<<TXT
    Receipt for {$user['name']}
    Items: $items
    Total: Rp$total

    TXT;
echo <<<'RAW'
    nowdoc keeps $items as text
    RAW;
echo "\n";
```
```output
literal: $items\n
Sari from Bandung has 3 items
tab:	end
Receipt for Sari
Items: 3
Total: Rp37500
nowdoc keeps $items as text
```

Indentasi sebelum penutup `TXT;` dibuang dari setiap baris, jadi heredoc bisa diberi indentasi bersama kodenya.

## Mengolah teks

String adalah nilai: fungsi mengembalikan string baru dan membiarkan aslinya tidak berubah. `strlen` menghitung byte; `strtoupper`, `ucfirst`, dan `ucwords` mengubah huruf besar/kecil; `trim` membuang spasi di kedua ujung; `str_contains`, `str_starts_with`, dan `str_ends_with` menjawab pertanyaan ya/tidak; `strpos` mencari posisi (atau `false`); `substr` memotong; `str_replace` mengganti; dan `explode`/`implode` memecah dan menggabungkan.

```php run
<?php
$s = "  budi santoso  ";
$name = trim($s);
echo strlen($s), " ", strlen($name), "\n";
echo strtoupper($name), " | ", ucwords($name), " | ", ucfirst($name), "\n";
var_dump(str_contains($name, "san"), str_starts_with($name, "budi"), strpos($name, "x"));
echo substr($name, 0, 4), " ", substr($name, -7), " ", $name[0], $name[-1], "\n";
echo str_replace("budi", "Budi", $name), " ", str_repeat("-", 5), " ", strrev("abc"), "\n";

$csv = "rice,eggs,,tea";
$parts = explode(",", $csv);
echo count($parts), ": ", implode(" | ", $parts), "\n";
$clean = array_filter($parts, fn($p) => $p !== "");
echo implode(", ", $clean), "\n";
```
```output
16 12
BUDI SANTOSO | Budi Santoso | Budi santoso
bool(true)
bool(true)
bool(false)
budi santoso bo
Budi santoso ----- cba
4: rice | eggs |  | tea
rice, eggs, tea
```

`strpos` mengembalikan `false` ketika tidak ada yang ditemukan, dan `0` ketika kecocokannya di awal, jadi selalu bandingkan dengan `=== false`; `str_contains` menghindari jebakan itu. Posisi negatif dihitung dari belakang.

## Format dan teks multibyte

`sprintf` membangun string berformat (`printf` mencetaknya): `%d` bilangan bulat, `%.2f` float dengan dua desimal, `%5s` rata kanan dalam 5 kolom, `%-5s` rata kiri, `%05d` diisi nol. `number_format` menambahkan pemisah ribuan. String PHP adalah **byte**, jadi huruf seperti `é` memakan dua; fungsi `mb_` (`mb_strlen`, `mb_strtoupper`, `mb_substr`) menghitung dan mengubah karakter.

```php run
<?php
$item = "Kopi";
$price = 18500;
printf("[%-8s][%8s][%05d][%.2f]\n", $item, $item, 42, 3.14159);
$line = sprintf("%s x%d = Rp%s", $item, 3, number_format($price * 3, 0, ",", "."));
echo $line, "\n";

$city = "Café Medan";
echo strlen($city), " ", mb_strlen($city), "\n";
echo strtoupper($city), " | ", mb_strtoupper($city), "\n";
echo mb_substr($city, 0, 4), "\n";
```
```output
[Kopi    ][    Kopi][00042][3.14]
Kopi x3 = Rp55.500
11 10
CAFé MEDAN | CAFÉ MEDAN
Café
```

`strtoupper` hanya mengubah huruf ASCII, jadi `é` tetap kecil; `mb_strtoupper` menanganinya. Pakai versi `mb_` setiap kali teks bisa berisi huruf di luar A sampai Z, seperti nama dan alamat.

<!-- quiz -->
1. Apa yang dicetak `echo '$x';`?
   - [x] `$x` apa adanya
   - [ ] Nilai $x
   - [ ] Tidak ada
   > Kutip tunggal tidak menyisipkan.
2. Mengapa membandingkan `strpos($s, "a") === false` alih-alih `!strpos(...)`?
   - [x] Kecocokan di posisi 0 dianggap salah
   - [ ] Lebih cepat
   - [ ] strpos mengembalikan string
   > str_contains menghindarinya.
3. Apa yang dikembalikan `explode(",", "a,b")`?
   - [x] Array ["a", "b"]
   - [ ] String "a b"
   - [ ] 2
   > implode menggabungkan array kembali.
4. Berapa `strlen("é")`?
   - [x] 2
   - [ ] 1
   - [ ] 0
   > mb_strlen menghitung karakter: 1.
<!-- /quiz -->
