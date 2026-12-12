---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Baris mana yang mencetak `Hi` dan baris baru di PHP?
   - [x] `echo "Hi\n";`
   - [ ] `echo 'Hi\n';`
   - [ ] `console.log("Hi");`
   > Kutip tunggal mencetak \n sebagai dua karakter.
2. Setiap file kode PHP diawali dengan apa?
   - [x] `<?php`
   - [ ] `#!php`
   - [ ] `<script>`
   > Teks di luar tag dikeluarkan apa adanya.
3. Sebuah skrip mencetak dua baris, lalu melempar error yang tidak ditangkap. Apa yang terlihat?
   - [x] Dua baris itu, lalu "Fatal error: Uncaught …"
   - [ ] Hanya error-nya
   - [ ] Tidak ada
   > Sebaliknya, parse error menghentikan semuanya sebelum berjalan.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to PHP.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```php starter
<?php
$name = readline();
// tulis kodemu di sini
echo $name, "\n";
```

```php solution
<?php
$name = readline();
echo "Hello, $name!\n";
echo "Welcome to PHP.\n";
echo "$name has " . strlen($name) . " characters.\n";
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to PHP.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to PHP.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to PHP.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `readline()` mengembalikan seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh. Di dalam kutip ganda `$name` diganti nilainya, tetapi panggilan fungsi seperti `strlen($name)` tidak, jadi ia digabung dengan `.`.

**Praktik.** Setiap `echo` diakhiri `\n`, karena PHP tidak pernah menambahkan baris baru sendiri.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```php starter
<?php
$name = readline();
// tulis kodemu di sini
echo "| $name |\n";
```

```php solution
<?php
$name = readline();
$edge = "+" . str_repeat("-", strlen($name) + 2) . "+";
echo "$edge\n";
echo "| $name |\n";
echo "$edge\n";
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `str_repeat("-", n)` membangun string berisi satu potongan yang diulang, dan `.` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

**Praktik.** Variabel yang dinamai sesuai isinya (`$edge`) membuat tiga baris output mudah dibaca.
<!-- /task -->
