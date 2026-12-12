---
title: Percabangan
level: beginner
minutes: 20
summary: if, elseif, dan else, nilai truthy, membandingkan dengan ===, ekspresi match, switch klasik, dan guard clause.
---

## if, elseif, else

`if (kondisi) { … }` menjalankan sebuah blok ketika kondisinya truthy; `elseif` dan `else` menambahkan cabang lain, yang dicoba dari atas ke bawah. Ingat nilai falsy dari pelajaran 2 (`0`, `""`, `"0"`, `[]`, `null`): `if ($count)` bernilai false untuk 0, yang biasanya memang diinginkan, tetapi `if ($input)` juga false untuk string `"0"`. Ketika hal itu penting, bandingkan secara eksplisit dengan `===`.

```php run
<?php
function shippingFee(float $kg, bool $abroad): int
{
    if ($kg <= 0) {
        return 0;
    } elseif ($abroad) {
        return 50000 + (int) ceil($kg) * 80000;
    } elseif ($kg <= 1) {
        return 9000;
    } else {
        return 9000 + (int) ceil($kg - 1) * 4000;
    }
}

echo shippingFee(0.5, false), " ", shippingFee(2.3, false), " ", shippingFee(9.5, true), "\n";

$input = "0";
echo $input ? "has text" : "looks empty", " / ", $input !== "" ? "has text" : "empty", "\n";
```
```output
9000 17000 850000
looks empty / has text
```

Mengembalikan nilai dari setiap cabang menjaga fungsinya tetap datar: begitu sebuah kasus ditangani, tidak ada yang berjalan di bawahnya.

## match

`match` adalah ekspresi yang memilih sebuah nilai. Ia membandingkan dengan `===`, satu cabang boleh berisi beberapa nilai, tidak ada fall-through, dan ketika tidak ada yang cocok dan tidak ada `default`, ia melempar `UnhandledMatchError` alih-alih diam-diam mengembalikan `null`. `match (true)` mengubahnya menjadi rantai kondisi.

```php run
<?php
function dayType(string $day): string
{
    return match ($day) {
        'sat', 'sun' => 'weekend',
        'mon', 'tue', 'wed', 'thu', 'fri' => 'weekday',
    };
}

function grade(int $score): string
{
    return match (true) {
        $score < 0 || $score > 100 => 'invalid',
        $score >= 85 => 'A',
        $score >= 70 => 'B',
        $score >= 55 => 'C',
        default => 'D',
    };
}

echo dayType('sat'), " ", dayType('tue'), "\n";
foreach ([90, 70, 54, 101] as $s) {
    echo "$s:", grade($s), " ";
}
echo "\n";
echo match ("1") { 1 => "int one", "1" => "string one" }, "\n";
echo dayType('holiday'), "\n";
```
```output
weekend weekday
90:A 70:B 54:D 101:invalid 
string one
Fatal error:  Uncaught UnhandledMatchError: Unhandled match case 'holiday' in index.php:4
Stack trace:
#0 index.php(27): dayType('holiday')
#1 {main}
  thrown in index.php on line 4
```

`match ("1")` memilih cabang `"1"` karena perbandingannya ketat. Panggilan terakhir tidak punya cabang yang cocok, jadi ia melempar error, yang lebih baik daripada jawaban salah yang diam-diam.

## switch

Kode lama memakai `switch`. Ia membandingkan dengan `==` (longgar), dan setiap `case` butuh `break`, kalau tidak eksekusi **jatuh** ke case berikutnya. Fall-through itu kadang dipakai dengan sengaja untuk berbagi kode antar case, tetapi lupa `break` adalah bug klasik, jadi utamakan `match` untuk memilih nilai.

```php run
<?php
function describe(string $op): string
{
    $out = "";
    switch ($op) {
        case '+':
        case 'add':
            $out = "addition";
            break;
        case '-':
            $out = "subtraction"; // missing break: falls into the next case
        case '*':
            $out = trim("$out multiplication");
            break;
        default:
            $out = "unknown";
    }
    return $out;
}

foreach (['add', '-', '*', '/'] as $op) {
    echo "$op => ", describe($op), "\n";
}
```
```output
add => addition
- => subtraction multiplication
* => multiplication
/ => unknown
```

<!-- quiz -->
1. Bagaimana `match` membandingkan nilai?
   - [x] Dengan ===
   - [ ] Dengan ==
   - [ ] Hanya berdasarkan tipe
   > switch memakai ==.
2. Apa yang terjadi ketika tidak ada cabang `match` yang cocok dan tidak ada default?
   - [x] UnhandledMatchError dilempar
   - [ ] Mengembalikan null
   - [ ] Cabang pertama dipakai
   > Tambahkan default untuk nilai cadangan.
3. Apa yang terjadi di case `switch` tanpa `break`?
   - [x] Eksekusi berlanjut ke case berikutnya
   - [ ] Error kompilasi
   - [ ] switch-nya berakhir
   > Kadang disengaja, sering kali bug.
4. Apakah string `"0"` dianggap truthy?
   - [x] Tidak, ia falsy
   - [ ] Ya
   - [ ] Hanya di match
   > Bandingkan dengan !== "" ketika "0" adalah input yang valid.
<!-- /quiz -->
