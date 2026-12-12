---
title: Ujian: Array asosiatif dan himpunan
---

<!-- quiz -->
1. Apa yang dikembalikan `isset($m["k"])` untuk key yang tidak ada?
   - [x] false, tanpa warning
   - [ ] Warning
   - [ ] null
   > Ia juga false ketika nilainya null.
2. Apa yang terjadi pada key `"5"` di `["5" => "x"]`?
   - [x] Ia menjadi int 5
   - [ ] Ia tetap string
   - [ ] Itu error
   > String numerik kanonik menjadi int.
3. Apa yang dilakukan `ksort($m)`?
   - [x] Mengurutkan berdasarkan key, menjaga setiap key bersama nilainya
   - [ ] Mengurutkan nilai dan membuang key
   - [ ] Mengembalikan salinan terurut
   > asort mengurutkan berdasarkan nilai.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.

```php starter
<?php
$text = stream_get_contents(STDIN);
$counts = [];
// tulis kodemu di sini
```

```php solution
<?php
$text = stream_get_contents(STDIN);
$counts = [];
preg_match_all('/[a-z]+/', strtolower($text), $matches);
foreach ($matches[0] as $word) {
    $counts[$word] = ($counts[$word] ?? 0) + 1;
}
uksort($counts, fn($a, $b) => [$counts[$b], $a] <=> [$counts[$a], $b]);
foreach (array_slice($counts, 0, 3, true) as $word => $n) {
    echo "$word $n\n";
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `preg_match_all('/[a-z]+/', …)` menemukan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `($counts[$word] ?? 0) + 1` menghitung tanpa warning key yang tidak ada. `uksort` mengurutkan key dengan callback yang bisa melihat hitungannya, berdasarkan jumlah (terbalik) lalu berdasarkan kata, dan menjaga setiap key bersama hitungannya.

**Praktik.** `array_slice(…, 0, 3, true)` mempertahankan key string sambil mengambil tiga yang pertama.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai array yang key-nya nama sebagai himpunan.

```php starter
<?php
function readSet(): array
{
    $names = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    return array_fill_keys($names, true);
}

$a = readSet();
$b = readSet();
// tulis kodemu di sini
```

```php solution
<?php
function readSet(): array
{
    $names = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    return array_fill_keys($names, true);
}

function show(array $set): string
{
    $names = array_map('strval', array_keys($set));
    sort($names);
    return $names === [] ? "-" : implode(", ", $names);
}

$a = readSet();
$b = readSet();
echo "both: ", show(array_intersect_key($a, $b)), "\n";
echo "only A: ", show(array_diff_key($a, $b)), "\n";
echo "only B: ", show(array_diff_key($b, $a)), "\n";
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** `array_fill_keys($names, true)` mengubah list menjadi himpunan: key bersifat unik, jadi nama yang berulang menyatu. `array_intersect_key` menyimpan key yang ada di kedua array dan `array_diff_key` menyimpan key yang tidak ada di array kedua, jadi operasi himpunan bekerja langsung pada key. `(string) fgets(STDIN)` mengubah baris yang tidak ada (`false`) menjadi string kosong.

**Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-` untuk ketiga baris.
<!-- /task -->
