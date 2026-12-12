---
title: Ujian: Interface, class abstrak, dan trait
---

<!-- quiz -->
1. Apa yang harus dilakukan class ketika meng-`implements` interface?
   - [x] Mendefinisikan setiap method yang dideklarasikan interface
   - [ ] Tidak ada
   - [ ] Mewarisi class lain
   > Method yang hilang adalah fatal error.
2. Untuk apa trait?
   - [x] Berbagi method antar class yang tidak punya induk yang sama
   - [ ] Mendeklarasikan tipe
   - [ ] Membuat objek
   > use NamaTrait; menyalinnya ke dalam class.
3. Bagaimana PHP membandingkan string "Ada" dan "ada" dengan `<=>`?
   - [x] Berdasarkan nilai byte, jadi "ada" lebih besar
   - [ ] Tanpa membedakan huruf, jadi keduanya sama
   - [ ] Berdasarkan panjang
   > Huruf kecil punya kode yang lebih besar.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Tulis `interface Priced` dengan `price(): int` dan `label(): string`, serta trait `PricedLine` dengan `line(): string` yang mengembalikan `<label>: <harga>`. Implementasikan di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di array, cetak setiap `line()`, lalu `total <jumlah>`.

```php starter
<?php
interface Priced
{
    // tulis kodemu di sini
}

$items = [];
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
}
```

```php solution
<?php
interface Priced
{
    public function price(): int;
    public function label(): string;
}

trait PricedLine
{
    public function line(): string
    {
        return $this->label() . ": " . $this->price();
    }
}

final class Food implements Priced
{
    use PricedLine;

    public function __construct(private string $name, private int $cost) {}
    public function price(): int { return $this->cost; }
    public function label(): string { return $this->name; }
}

final class Ticket implements Priced
{
    use PricedLine;

    public function __construct(private string $event, private int $seats, private int $each) {}
    public function price(): int { return $this->seats * $this->each; }
    public function label(): string { return "{$this->event} x{$this->seats}"; }
}

$items = [];
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
    $items[] = $p[0] === "food"
        ? new Food($p[1], (int) $p[2])
        : new Ticket($p[1], (int) $p[2], (int) $p[3]);
}
foreach ($items as $item) {
    echo $item->line(), "\n";
}
echo "total ", array_sum(array_map(fn(Priced $i) => $i->price(), $items)), "\n";
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Interface menyatakan apa yang bisa dilakukan setiap barang; `Food` dan `Ticket` yang menentukan caranya. Trait menyediakan `line()` sekali, yang hanya ditulis dengan `label()` dan `price()`, sehingga kedua class mendapat format yang sama tanpa class induk bersama. Kode yang menerima `Priced` bekerja untuk jenis barang baru apa pun.

**Praktik.** Total memetakan setiap barang ke harganya lewat interface, sehingga tidak pernah memeriksa class apa sebuah barang.
<!-- /task -->

<!-- task -->
## Terbesar dari tipe apa pun

Tulis `function largest(array $items): mixed` yang mengembalikan elemen terbesar yang dibandingkan dengan `<=>` (yang pertama jika seri), atau `null` untuk array kosong. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Ubah baris pertama dengan `intval` dan baris kedua dengan `floatval`, biarkan kata tetap string, lalu cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.

```php starter
<?php
/**
 * @template T
 * @param list<T> $items
 * @return T|null
 */
function largest(array $items): mixed
{
    // tulis kodemu di sini
    return null;
}

function words(): array
{
    return preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
}
```

```php solution
<?php
/**
 * @template T
 * @param list<T> $items
 * @return T|null
 */
function largest(array $items): mixed
{
    $best = null;
    foreach ($items as $item) {
        if ($best === null || ($item <=> $best) > 0) {
            $best = $item;
        }
    }
    return $best;
}

function words(): array
{
    return preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
}

$lines = [array_map('intval', words()), array_map('floatval', words()), words()];
foreach ($lines as $items) {
    $best = largest($items);
    echo "largest: ", $best ?? "none", "\n";
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** PHP tidak punya generik, jadi `largest` menerima `mixed` dan mengandalkan `<=>`, yang bekerja untuk int, float, dan string: dua string non-numerik dibandingkan byte demi byte, jadi `ada` lebih besar daripada `Ada`. Komentar dokumentasi `@template T` memberi tahu PHPStan atau Psalm bahwa hasilnya bertipe sama dengan elemennya. Memakai `> 0` mempertahankan elemen pertama jika seri.

**Praktik.** `$best ?? "none"` mencetak nilai cadangan hanya untuk `null`, jadi `0` atau `0.0` yang sungguhan tetap tercetak.
<!-- /task -->
