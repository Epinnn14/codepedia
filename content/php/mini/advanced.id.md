---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```php starter
<?php

class LedgerException extends Exception {}

const COMMANDS = [
    'open' => ['open <name> <amount>', 2],
    'deposit' => ['deposit <name> <amount>', 2],
    'withdraw' => ['withdraw <name> <amount>', 2],
    'transfer' => ['transfer <from> <to> <amount>', 3],
    'undo' => ['undo', 0],
    'history' => ['history <name>', 1],
    'report' => ['report', 0],
];

/** A whole number from 1 to 999999, written with digits only. */
function amount(string $text): int
{
    // tulis kodemu di sini
    return 0;
}

class Ledger
{
    /** @var array<string, int[]> name -> signed changes */
    public array $accounts = [];
    /** @var array<int, array{string, array}> command line, accounts before it */
    public array $undo = [];

    /** A copy that shares nothing with the accounts. */
    public function snapshot(): array
    {
        // tulis kodemu di sini
        return [];
    }

    public function balance(string $name): int
    {
        // tulis kodemu di sini
        return 0;
    }

    /** @return string[] */
    public function ranking(): array
    {
        // tulis kodemu di sini
        return [];
    }
}

/** Carries out one command and returns the lines to print. */
function run(Ledger $ledger, array $words): array
{
    // tulis kodemu di sini
    return [];
}

$ledger = new Ledger();
foreach (explode("\n", stream_get_contents(STDIN)) as $raw) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if (!$words) {
        continue;
    }
    try {
        foreach (run($ledger, $words) as $line) {
            echo $line, "\n";
        }
    } catch (LedgerException $e) {
        echo "error: ", $e->getMessage(), "\n";
    }
}
echo "accounts ", count($ledger->accounts), "\n";
```

```php solution
<?php

class LedgerException extends Exception {}

const COMMANDS = [
    'open' => ['open <name> <amount>', 2],
    'deposit' => ['deposit <name> <amount>', 2],
    'withdraw' => ['withdraw <name> <amount>', 2],
    'transfer' => ['transfer <from> <to> <amount>', 3],
    'undo' => ['undo', 0],
    'history' => ['history <name>', 1],
    'report' => ['report', 0],
];

/** A whole number from 1 to 999999, written with digits only. */
function amount(string $text): int
{
    if (!preg_match('/^[0-9]{1,6}$/', $text) || (int) $text < 1) {
        throw new LedgerException("bad amount $text");
    }
    return (int) $text;
}

class Ledger
{
    /** @var array<string, int[]> name -> signed changes */
    public array $accounts = [];
    /** @var array<int, array{string, array}> command line, accounts before it */
    public array $undo = [];

    /** A copy that shares nothing with the accounts: PHP copies arrays when they are assigned. */
    public function snapshot(): array
    {
        return $this->accounts;
    }

    public function balance(string $name): int
    {
        return array_sum($this->accounts[$name]);
    }

    public function need(string $name): void
    {
        if (!array_key_exists($name, $this->accounts)) {
            throw new LedgerException("no account $name");
        }
    }

    /** @return string[] */
    public function ranking(): array
    {
        $names = array_map('strval', array_keys($this->accounts));
        usort($names, fn($x, $y) => [$this->balance($y), $x] <=> [$this->balance($x), $y]);
        return $names;
    }
}

/** Carries out one command and returns the lines to print. */
function run(Ledger $ledger, array $words): array
{
    [$command, $args] = [$words[0], array_slice($words, 1)];
    if (!isset(COMMANDS[$command])) {
        throw new LedgerException("unknown command $command");
    }
    [$usage, $size] = COMMANDS[$command];
    if (count($args) !== $size) {
        throw new LedgerException("usage: $usage");
    }
    if ($command === 'undo') {
        if (!$ledger->undo) {
            throw new LedgerException('nothing to undo');
        }
        [$line, $before] = array_pop($ledger->undo);
        $ledger->accounts = $before;
        return ["undone $line"];
    }
    if ($command === 'history') {
        $ledger->need($args[0]);
        $parts = array_map(fn($c) => $c > 0 ? "+$c" : "$c", $ledger->accounts[$args[0]]);
        return ["{$args[0]}: " . implode(', ', $parts)];
    }
    if ($command === 'report') {
        if (!$ledger->accounts) {
            return ['(no accounts)'];
        }
        $lines = array_map(fn($n) => "$n " . $ledger->balance($n), $ledger->ranking());
        $total = array_sum(array_map(fn($n) => $ledger->balance((string) $n), array_keys($ledger->accounts)));
        return [...$lines, "total $total"];
    }
    $a = amount($args[count($args) - 1]);
    $before = $ledger->snapshot();
    if ($command === 'open') {
        if (array_key_exists($args[0], $ledger->accounts)) {
            throw new LedgerException("account exists {$args[0]}");
        }
        $ledger->accounts[$args[0]] = [$a];
    } elseif ($command === 'deposit') {
        $ledger->need($args[0]);
        $ledger->accounts[$args[0]][] = $a;
    } elseif ($command === 'withdraw') {
        $ledger->need($args[0]);
        if ($ledger->balance($args[0]) < $a) {
            throw new LedgerException("insufficient funds {$args[0]}");
        }
        $ledger->accounts[$args[0]][] = -$a;
    } else {
        [$src, $dst] = $args;
        $ledger->need($src);
        $ledger->need($dst);
        if ($src === $dst) {
            throw new LedgerException('same account');
        }
        if ($ledger->balance($src) < $a) {
            throw new LedgerException("insufficient funds $src");
        }
        $ledger->accounts[$src][] = -$a;
        $ledger->accounts[$dst][] = $a;
    }
    $ledger->undo[] = [implode(' ', $words), $before];
    return [];
}

$ledger = new Ledger();
foreach (explode("\n", stream_get_contents(STDIN)) as $raw) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if (!$words) {
        continue;
    }
    try {
        foreach (run($ledger, $words) as $line) {
            echo $line, "\n";
        }
    } catch (LedgerException $e) {
        echo "error: ", $e->getMessage(), "\n";
    }
}
echo "accounts ", count($ledger->accounts), "\n";
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
