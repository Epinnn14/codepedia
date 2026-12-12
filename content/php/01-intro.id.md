---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa PHP dibuat, tag <?php, echo dan print, string bertanda kutip ganda yang berisi variabel, parse error, dan error yang menghentikan skrip yang sedang berjalan.
---

## Apa itu PHP

PHP adalah bahasa bertipe dinamis yang dibuat untuk web. Program PHP berjalan di server, menyusun halaman atau respons JSON, lalu mengirimkannya ke browser. PHP menggerakkan WordPress, aplikasi Laravel dan Symfony, serta sebagian besar situs web. PHP modern (versi 8) punya deklarasi tipe opsional, class, enum, `match`, dan eksekusi cepat lewat JIT-nya.

Di halaman ini kodemu berjalan di **PHP 8.4 yang dikompilasi ke WebAssembly**, interpreter yang sama dengan yang berjalan di server, jadi semua yang kamu tulis di sini berperilaku sama dengan `php main.php` di komputermu sendiri.

<!-- diagram: how-code-runs -->

## Program pertamamu

File PHP diawali tag `<?php`; semua setelahnya adalah kode. `echo` mencetak satu nilai atau lebih, dan `print` mencetak satu nilai. Pernyataan diakhiri `;`. Variabel diawali `$`, dan string bertanda kutip **ganda** menyisipkan nilainya; string bertanda kutip tunggal mencetaknya apa adanya. PHP tidak menambahkan baris baru untukmu, jadi `"\n"` mengakhiri setiap baris.

```php run
<?php
echo "hello what can we build now?\n";
$year = 2026;
echo "20 lessons in $year\n";
echo 'single quotes keep $year as text', "\n";
echo "joined " . "with a dot" . "\n";
print "print works too\n";
```
```output
hello what can we build now?
20 lessons in 2026
single quotes keep $year as text
joined with a dot
print works too
```

`.` menggabungkan string, dan `echo` juga menerima beberapa nilai yang dipisah koma. Di halaman web, teks di luar `<?php … ?>` dikirim ke browser apa adanya, begitulah PHP mencampur HTML dan kode; file yang isinya hanya kode biasanya tidak memakai penutup `?>`.

## Komentar dan parse error

Komentar `//` dan `#` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `/** … */` di atas fungsi adalah komentar dokumentasi yang dibaca editor. Sebelum berjalan, PHP **mem-parse** seluruh file. Kesalahan sintaks menghentikannya dengan *Parse error* yang menyebut file dan barisnya, dan tidak ada yang berjalan, bahkan baris-baris sebelum kesalahan itu.

```php run
<?php
/** Adds 11% tax to a price in rupiah. */
function withTax(int $price): int
{
    return $price + intdiv($price * 11, 100); // whole rupiah
}

echo "start\n";
echo withTax(12500) . "\n"
echo "done\n";
```
```output
Parse error:  syntax error, unexpected token "echo", expecting "," or ";" in index.php on line 10
```

`;` yang hilang setelah `echo` kedua baru disadari di baris berikutnya, jadi pesannya menunjuk ke baris 10. Baca baris yang disebut **dan baris sebelumnya**.

## Error saat berjalan

Kesalahan lain baru muncul ketika skrip berjalan: membagi dengan nol, memanggil fungsi yang tidak ada, mengirim string ke fungsi yang dideklarasikan menerima `int`. PHP melaporkannya dengan **melempar error**. Jika tidak ada yang menangkapnya (pelajaran 13), skrip berhenti dengan *Fatal error: Uncaught …*, tipe error, pesannya, file, dan barisnya. Output yang sudah tercetak sebelum titik itu tetap ada.

```php run
<?php
$prices = [12500, 5000, 0];
foreach ($prices as $p) {
    echo "per item: " . intdiv(100000, $p) . "\n";
}
echo "never printed\n";
```
```output
per item: 8
per item: 20
Fatal error:  Uncaught DivisionByZeroError: Division by zero in index.php:4
Stack trace:
#0 index.php(4): intdiv(100000, 0)
#1 {main}
  thrown in index.php on line 4
```

Dua baris pertama tercetak, lalu `intdiv(100000, 0)` melempar `DivisionByZeroError` dan skrip berhenti. Pesannya menyebut nama class error-nya, yang itulah yang akan kamu tangkap untuk menanganinya.

## Cara membaca kursus ini

Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.

<!-- quiz -->
1. Apa yang dicetak `echo "Total: $n\n";` ketika `$n` bernilai 5?
   - [x] `Total: 5` dan baris baru
   - [ ] `Total: $n`
   - [ ] Error
   > Kutip ganda menyisipkan variabel; kutip tunggal tidak.
2. Operator mana yang menggabungkan dua string?
   - [x] `.`
   - [ ] `+`
   - [ ] `&`
   > `+` menjumlahkan bilangan.
3. Sebuah file punya kesalahan sintaks di baris 20. Apakah baris 1 sampai 19 berjalan?
   - [x] Tidak, seluruh file di-parse lebih dulu
   - [ ] Ya
   - [ ] Hanya baris echo
   > Error yang ditemukan saat berjalan berbeda: output sebelumnya tetap ada.
4. Apa yang terjadi ketika error dilempar dan tidak ada yang menangkapnya?
   - [x] Skrip berhenti dengan "Fatal error: Uncaught …"
   - [ ] PHP melewati baris itu
   - [ ] Ia mencetak null
   > Pelajaran 13 menunjukkan try dan catch.
<!-- /quiz -->
