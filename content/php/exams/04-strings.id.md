---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa yang dilakukan `"Total: {$order['total']}"`?
   - [x] Menyisipkan nilai $order['total']
   - [ ] Mencetak kurung kurawalnya
   - [ ] Error sintaks
   > Kurung kurawal menandai ekspresi di dalam kutip ganda.
2. Fungsi mana yang menghitung karakter di "Café" sebagai 4?
   - [x] mb_strlen
   - [ ] strlen
   - [ ] count
   > strlen menghitung byte: 5.
3. Apa yang dikembalikan `implode("-", ["a", "b", "c"])`?
   - [x] "a-b-c"
   - [ ] ["a-", "b-", "c-"]
   - [ ] "abc"
   > explode memecahnya kembali.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```php starter
<?php
$name = readline();
$words = preg_split('/ +/', trim($name));
// tulis kodemu di sini
```

```php solution
<?php
$name = readline();
$words = preg_split('/ +/', trim($name));
$titled = array_map(fn($w) => ucfirst(strtolower($w)), $words);
$initials = array_map(fn($w) => strtoupper($w[0]) . ".", $words);
echo implode(" ", $titled), "\n";
echo implode("", $initials), "\n";
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** `preg_split('/ +/', …)` memecah pada deretan spasi, jadi beberapa spasi tidak pernah menghasilkan kata kosong, dan `trim` membuang spasi di kedua ujung lebih dulu. `ucfirst(strtolower($w))` mengecilkan semuanya lalu membesarkan huruf pertama; `ucwords` saja akan membiarkan `NURHALIZA` tetap kapital.

**Praktik.** Dua panggilan `array_map` menggambarkan kedua output secara langsung, dan `implode` menggabungkan setiap list sekali.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    // tulis kodemu di sini
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $kept = strtolower(preg_replace('/[^a-z0-9]/i', '', $line));
    echo $kept === strrev($kept) ? "yes" : "no", "\n";
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** `preg_replace('/[^a-z0-9]/i', '', $line)` membuang setiap karakter yang bukan huruf atau angka (flag `i` mengabaikan huruf besar/kecil), termasuk baris baru dari `fgets`. Setelah `strtolower`, membandingkan teks dengan `strrev` dirinya menjawab pertanyaannya dalam satu ekspresi.

**Praktik.** Bandingkan string dengan `===`: dengan `==`, dua string numerik seperti `"12321"` dan `"012321"` akan dibandingkan sebagai bilangan.
<!-- /task -->
