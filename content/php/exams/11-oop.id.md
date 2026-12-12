---
title: Ujian: Class dan objek
---

<!-- quiz -->
1. Di mana property `private` bisa dibaca?
   - [x] Hanya di dalam class-nya sendiri
   - [ ] Juga di subclass
   - [ ] Di mana saja
   > protected juga mengizinkan subclass.
2. Apa yang dibandingkan `$a == $b` untuk dua objek?
   - [x] Class dan nilai property-nya
   - [ ] Apakah keduanya instance yang sama
   - [ ] Tidak ada
   > === memeriksa instance yang sama.
3. Apa yang dirujuk `self::$count`?
   - [x] Property static milik class saat ini
   - [ ] Property milik $this
   - [ ] Variabel global
   > Member static milik class.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Tulis `class Account` dengan property publik readonly `owner` yang diatur constructor, `balance` privat yang dimulai dari 0, `deposit(int $amount): void`, `withdraw(int $amount): bool` (mengembalikan false dan tidak mengubah apa pun jika dana kurang), dan `balance(): int`. Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```php starter
<?php
class Account
{
    // tulis kodemu di sini
    public function __construct(public readonly string $owner)
    {
    }
}

$account = new Account(readline());
while (($line = fgets(STDIN)) !== false) {
    [$command, $amount] = explode(" ", trim($line));
}
```

```php solution
<?php
class Account
{
    private int $balance = 0;

    public function __construct(public readonly string $owner)
    {
    }

    public function deposit(int $amount): void
    {
        $this->balance += $amount;
    }

    public function withdraw(int $amount): bool
    {
        if ($amount > $this->balance) {
            return false;
        }
        $this->balance -= $amount;
        return true;
    }

    public function balance(): int
    {
        return $this->balance;
    }
}

$account = new Account(readline());
while (($line = fgets(STDIN)) !== false) {
    [$command, $amount] = explode(" ", trim($line));
    $ok = true;
    if ($command === "deposit") {
        $account->deposit((int) $amount);
    } else {
        $ok = $account->withdraw((int) $amount);
    }
    echo $ok ? "ok {$account->balance()}" : "error: insufficient funds ({$account->balance()})", "\n";
}
echo "{$account->owner}: {$account->balance()}\n";
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Teori.** `private int $balance` hanya bisa diubah oleh method class itu sendiri, jadi satu-satunya cara menurunkannya adalah `withdraw`, yang menolak turun di bawah nol: tidak ada pemanggil yang bisa melanggar aturan itu. `public readonly string $owner` bisa dibaca siapa pun tetapi hanya diatur sekali, lewat constructor promotion.

**Praktik.** Mengembalikan `bool` dari `withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak meng-echo apa pun sendiri.
<!-- /task -->

<!-- task -->
## Tipe uang

Tulis `final class Money` yang menyimpan rupiah dalam `int $amount` readonly, dengan `plus(Money $o): Money`, `times(int $n): Money`, `compare(Money $o): int` (memakai `<=>`), dan `__toString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.

```php starter
<?php
final class Money
{
    public function __construct(public readonly int $amount)
    {
    }
    // tulis kodemu di sini
}

$lines = [];
while (($line = fgets(STDIN)) !== false) {
    [$price, $qty] = array_map('intval', explode(" ", trim($line)));
}
```

```php solution
<?php
final class Money
{
    public function __construct(public readonly int $amount)
    {
    }

    public function plus(Money $o): Money
    {
        return new Money($this->amount + $o->amount);
    }

    public function times(int $n): Money
    {
        return new Money($this->amount * $n);
    }

    public function compare(Money $o): int
    {
        return $this->amount <=> $o->amount;
    }

    public function __toString(): string
    {
        return "Rp" . number_format($this->amount, 0, ",", ".");
    }
}

$lines = [];
while (($line = fgets(STDIN)) !== false) {
    [$price, $qty] = array_map('intval', explode(" ", trim($line)));
    $unit = new Money($price);
    $total = $unit->times($qty);
    $lines[] = $total;
    echo "$qty x $unit = $total\n";
}
$sum = array_reduce($lines, fn(Money $carry, Money $m) => $carry->plus($m), new Money(0));
$max = array_reduce($lines, fn(?Money $best, Money $m) => $best === null || $m->compare($best) > 0 ? $m : $best);
echo "total $sum\n";
echo "max $max\n";
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Teori.** `Money` bersifat immutable: `plus` dan `times` mengembalikan objek baru, sehingga nilainya aman dibagikan. `__toString` itulah yang dipanggil interpolasi string, sebabnya `"$qty x $unit = $total"` mencetak uang yang sudah diformat. `number_format($amount, 0, ",", ".")` mengatur tanpa desimal, `,` sebagai titik desimal, dan `.` di antara ribuan.

**Praktik.** `array_reduce` dengan `plus` menjumlahkan baris-barisnya, dan reduce kedua dengan `compare` menemukan yang terbesar tanpa mengurutkan.
<!-- /task -->
