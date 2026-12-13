---
title: Proyek mini: struk belanja
---

Program kecil yang lengkap, memakai isi bab-bab Pemula: membaca input, teks, bilangan bulat, percabangan, loop, dan fungsi. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Struk belanja

Baca daftar belanja lalu cetak struknya.

**Input.** Baris pertama adalah nama toko. Setiap baris sesudahnya adalah satu barang dengan format `nama jumlah harga`, misalnya `rice 2 12500`. Baris kosong diabaikan.

**Aturan.**

- Cetak nama toko dalam huruf kapital lebih dulu.
- Sebuah baris sah jika berisi tepat tiga kata, jumlah dan harganya hanya berisi angka, dan jumlahnya minimal 1. Cetak baris lainnya sebagai `skipped: <barisnya>` dan jangan ikutkan dalam perhitungan apa pun.
- Untuk baris yang sah, cetak `<nama> x<jumlah> @ <harga> = <jumlah kali harga>`.
- Setelah baris terakhir, cetak satu baris berisi sepuluh tanda hubung, `----------`, lalu `items <banyak baris sah>, units <total jumlah>`, `subtotal <total semua baris>`, `discount <d>`, `total <subtotal dikurangi d>`, dan `biggest <nama> <total>` untuk baris dengan total terbesar (yang pertama jika ada yang sama), atau `biggest -` jika tidak ada baris yang sah.
- Diskonnya 10% dari subtotal, dibulatkan ke bawah, jika subtotal minimal 100000, dan 0 jika tidak.

Pakai dua fungsi pembantu, satu untuk memeriksa dan memecah baris dan satu untuk menghitung diskon (namanya mengikuti gaya bahasamu), supaya loop utamanya tetap pendek.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```php starter
<?php
declare(strict_types=1);

/** The parsed line as [item, qty, price], or null when it is not a valid item. */
function parseLine(string $line): ?array
{
    // tulis kodemu di sini
    return null;
}

function discount(int $subtotal): int
{
    // tulis kodemu di sini
    return 0;
}

echo strtoupper(trim((string) fgets(STDIN))), "\n";
while (($raw = fgets(STDIN)) !== false) {
    $line = trim($raw);
    // tulis kodemu di sini
}
echo "----------\n";
```

```php solution
<?php
declare(strict_types=1);

/** The parsed line as [item, qty, price], or null when it is not a valid item. */
function parseLine(string $line): ?array
{
    $parts = preg_split('/\s+/', $line);
    if (count($parts) !== 3 || !ctype_digit($parts[1]) || !ctype_digit($parts[2])) {
        return null;
    }
    $qty = (int) $parts[1];
    return $qty >= 1 ? [$parts[0], $qty, (int) $parts[2]] : null;
}

function discount(int $subtotal): int
{
    return $subtotal >= 100000 ? intdiv($subtotal, 10) : 0;
}

echo strtoupper(trim((string) fgets(STDIN))), "\n";
$items = $units = $subtotal = 0;
$biggest = null;
while (($raw = fgets(STDIN)) !== false) {
    $line = trim($raw);
    if ($line === '') {
        continue;
    }
    $parsed = parseLine($line);
    if ($parsed === null) {
        echo "skipped: $line\n";
        continue;
    }
    [$item, $qty, $price] = $parsed;
    $total = $qty * $price;
    echo "$item x$qty @ $price = $total\n";
    $items++;
    $units += $qty;
    $subtotal += $total;
    if ($biggest === null || $total > $biggest[1]) {
        $biggest = [$item, $total];
    }
}
$off = discount($subtotal);
echo "----------\n";
echo "items $items, units $units\n";
echo "subtotal $subtotal\n";
echo "discount $off\n";
echo "total " . ($subtotal - $off) . "\n";
echo $biggest === null ? "biggest -\n" : "biggest {$biggest[0]} {$biggest[1]}\n";
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Teori.** Program ini membaca input dalam satu putaran. Semua yang dibutuhkan ringkasan (berapa baris, berapa unit, subtotal, baris terbesar) disimpan di variabel yang dideklarasikan sebelum loop dan diperbarui sekali untuk setiap baris yang sah, jadi tidak ada yang perlu disimpan atau dibaca dua kali. Memeriksa baris di fungsi tersendiri menjaga aturannya di satu tempat: loop utama hanya bertanya "apakah baris ini sah?" lalu mencetaknya atau melewatinya. Diskon adalah fungsi murni dari subtotal, sehingga mudah diuji sendiri: 99999 menghasilkan 0, 100000 menghasilkan 10000.

**Praktik.** Pecah baris berdasarkan spasi dan periksa banyaknya kata sebelum melihat isinya, lalu pastikan jumlah dan harga hanya berisi angka sebelum diubah menjadi bilangan, supaya `two` atau `-1` tidak pernah sampai ke konversi. Untuk baris terbesar, bandingkan dengan `>`, bukan `>=`: dengan begitu baris berikutnya yang totalnya sama tidak menggantikan baris pertama. Cetak ringkasan hanya setelah loop selesai.
<!-- /task -->
