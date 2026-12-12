---
title: Ujian: Pemrograman fungsional
---

<!-- quiz -->
1. Apa yang dikembalikan `array_map(fn($x) => $x * 2, [1, 2])`?
   - [x] [2, 4]
   - [ ] 6
   - [ ] [1, 2, 1, 2]
   > array_reduce akan melipat menjadi satu nilai.
2. Apa yang dilakukan `array_column($rows, "name")`?
   - [x] Mengumpulkan field name dari setiap baris
   - [ ] Mengurutkan berdasarkan name
   - [ ] Membuang field name
   > Jalan pintas untuk map atas record.
3. Apa yang dikembalikan fungsi yang berisi `yield`?
   - [x] Objek Generator
   - [ ] Sebuah array
   - [ ] null
   > Nilai dihasilkan sesuai permintaan.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan `array_filter`, `array_map`, `array_reduce`, dan `array_column` (tanpa loop tulisan tangan atas pesanan setelah dibaca), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.

```php starter
<?php
$lines = preg_split('/\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$orders = array_map(function (string $line): array {
    [$customer, $amount, $status] = explode(" ", $line);
    return ["customer" => $customer, "amount" => (int) $amount, "status" => $status];
}, $lines);
// tulis kodemu di sini
```

```php solution
<?php
$lines = preg_split('/\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$orders = array_map(function (string $line): array {
    [$customer, $amount, $status] = explode(" ", $line);
    return ["customer" => $customer, "amount" => (int) $amount, "status" => $status];
}, $lines);

$paid = array_values(array_filter($orders, fn($o) => $o["status"] === "paid"));
$cancelled = count(array_filter($orders, fn($o) => $o["status"] === "cancelled"));
$total = array_sum(array_column($paid, "amount"));
$largest = array_reduce($paid, fn($best, $o) => $best === null || $o["amount"] > $best["amount"] ? $o : $best);
$names = array_unique(array_column($paid, "customer"));
sort($names);

echo "paid total $total\n";
echo "cancelled $cancelled\n";
echo $largest === null ? "largest none" : "largest {$largest['customer']} {$largest['amount']}", "\n";
echo "customers ", $names === [] ? "none" : implode(",", $names), "\n";
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap fungsi menamai satu langkah: `array_filter` memilih, `array_column` mengambil sebuah field, `array_sum` dan `array_reduce` melipat menjadi satu nilai, `array_unique` membuang duplikat. `array_reduce` tanpa nilai awal dimulai dari `null`, jadi callback memperlakukan `null` sebagai "belum ada"; `>` yang ketat mempertahankan pesanan pertama jika seri.

**Praktik.** `preg_split('/\R/', …)` memecah seluruh input menjadi baris dalam satu panggilan; `\R` cocok dengan jenis pemisah baris apa pun.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun array berisi pasangan `[nama, closure]` dari langkah yang valid (closure yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan closure-nya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.

```php starter
<?php
$x = (int) readline();
$steps = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$pipeline = [];
// tulis kodemu di sini
echo "result $x\n";
```

```php solution
<?php
function build(string $step): ?Closure
{
    $parts = explode(":", $step);
    if (count($parts) === 1) {
        return match ($step) {
            "neg" => fn(int $v) => -$v,
            "sq" => fn(int $v) => $v * $v,
            default => null,
        };
    }
    $n = filter_var($parts[1], FILTER_VALIDATE_INT);
    if (count($parts) !== 2 || $n === false) {
        return null;
    }
    return match ($parts[0]) {
        "add" => fn(int $v) => $v + $n,
        "mul" => fn(int $v) => $v * $n,
        default => null,
    };
}

$x = (int) readline();
$steps = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$pipeline = [];
foreach ($steps as $step) {
    $fn = build($step);
    if ($fn === null) {
        echo "skip $step\n";
    } else {
        $pipeline[] = [$step, $fn];
    }
}
foreach ($pipeline as [$name, $fn]) {
    $x = $fn($x);
    echo "$name -> $x\n";
}
echo "result $x\n";
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** Arrow function menangkap variabel luar berdasarkan nilai ketika dibuat, jadi `fn(int $v) => $v + $n` mengingat `$n` miliknya sendiri setelah `build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan tipe kembalian `?Closure` mendokumentasikannya. Fungsi yang disimpan dalam array dipanggil seperti fungsi lain: `$fn($x)`.

**Praktik.** Menyimpan nama langkah di samping closure-nya membuat loop kedua bisa mencetak apa yang diterapkannya.
<!-- /task -->
