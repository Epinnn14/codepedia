---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Bagaimana `switch` membandingkan case-nya?
   - [x] Secara longgar, dengan ==
   - [ ] Secara ketat, dengan ===
   - [ ] Hanya berdasarkan tipe
   > match membandingkan dengan ===.
2. Apa yang dilakukan `match (true) { $x > 10 => "big", default => "small" }`?
   - [x] Memilih cabang pertama yang kondisinya true
   - [ ] Membandingkan $x dengan true
   - [ ] Error sintaks
   > Cabang dicoba dari atas ke bawah.
3. Nilai mana yang falsy di PHP?
   - [x] 0, "", "0", [], dan null
   - [ ] Hanya false dan null
   - [ ] 0 dan "false"
   > "false" adalah string tidak kosong, jadi truthy.
<!-- /quiz -->

<!-- task -->
## Huruf nilai

Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `match (true)`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    $score = filter_var($text, FILTER_VALIDATE_INT);
    // tulis kodemu di sini
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    $score = filter_var($text, FILTER_VALIDATE_INT);
    $grade = match (true) {
        $score === false, $score < 0, $score > 100 => "invalid",
        $score >= 85 => "A",
        $score >= 70 => "B",
        $score >= 55 => "C",
        default => "D",
    };
    echo "$text $grade\n";
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** `match (true)` membandingkan `true` dengan setiap kondisi dan mengambil cabang pertama yang cocok; satu cabang bisa berisi beberapa kondisi yang dipisah koma. Karena nilai yang tidak valid ditangani lebih dulu, cabang berikutnya hanya butuh batas bawah. `filter_var` mengembalikan `false` untuk teks yang bukan bilangan bulat, dan `=== false` membedakannya dari `0` yang sungguhan.

**Praktik.** `match` tidak punya fall-through dan harus mencakup setiap kasus; di sini `default` menangkap sisanya.
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `match` pada operator untuk mencetak hasilnya; `/` adalah pembagian bilangan bulat yang memotong ke arah nol. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    [$a, $op, $b] = explode(" ", trim($line));
    $a = (int) $a;
    $b = (int) $b;
    // tulis kodemu di sini
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    [$a, $op, $b] = explode(" ", trim($line));
    $a = (int) $a;
    $b = (int) $b;
    echo match (true) {
        ($op === "/" || $op === "%") && $b === 0 => "error: division by zero",
        $op === "+" => $a + $b,
        $op === "-" => $a - $b,
        $op === "*" => $a * $b,
        $op === "/" => intdiv($a, $b),
        $op === "%" => $a % $b,
        default => "error: unknown operator $op",
    }, "\n";
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** Menaruh pemeriksaan nol di awal berarti cabang `intdiv` dan `%` tidak pernah menerima pembagi nol; `match` hanya mengevaluasi cabang yang dipilihnya. `intdiv(-9, 2)` memotong ke arah nol (`-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`). `/` biasa akan memberi `-4.5`.

**Praktik.** Karena `match` adalah ekspresi, hasilnya langsung masuk ke `echo`.
<!-- /task -->
