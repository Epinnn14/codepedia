import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'php'

exam(L, 'errors', [
  Q(('Which type catches both `Error` and `Exception`?', 'Tipe mana yang menangkap `Error` maupun `Exception`?'),
    [('Throwable', 'Throwable'), ('Exception', 'Exception'), ('Error', 'Error')], 0,
    ('Catch narrower types when you can.', 'Tangkap tipe yang lebih sempit jika bisa.')),
  Q(('What does `intdiv(1, 0)` do?', 'Apa yang dilakukan `intdiv(1, 0)`?'),
    [('Throws DivisionByZeroError', 'Melempar DivisionByZeroError'), ('Returns INF', 'Mengembalikan INF'), ('Returns 0', 'Mengembalikan 0')], 0,
    ('fdiv(1, 0) returns INF.', 'fdiv(1, 0) mengembalikan INF.')),
  Q(('How do you catch two exception types in one block?', 'Bagaimana menangkap dua tipe exception dalam satu blok?'),
    [('`catch (A | B $e)`', '`catch (A | B $e)`'), ('`catch (A, B $e)`', '`catch (A, B $e)`'), ('`catch (A && B $e)`', '`catch (A && B $e)`')], 0,
    ('The variable name is shared.', 'Nama variabelnya dipakai bersama.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `function parseLine(string $line): array` returning `[$key, $value]` or throwing a custom `ConfigError` (extending `Exception`) with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the error per line and print `<key> = <value>` or `line <n>: <message>`.
    ''', '''
    Setiap baris berisi `key=value`. Tulis `function parseLine(string $line): array` yang mengembalikan `[$key, $value]` atau melempar `ConfigError` buatan sendiri (mewarisi `Exception`) dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap error-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.
    '''),
    '''
    <?php
    final class ConfigError extends Exception {}

    function parseLine(string $line): array
    {
        @TODO@
        return ["", 0];
    }

    $n = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n++;
    }
    ''',
    '''
    <?php
    final class ConfigError extends Exception {}

    function parseLine(string $line): array
    {
        if (!str_contains($line, "=")) {
            throw new ConfigError("missing '='");
        }
        [$key, $value] = array_map('trim', explode("=", $line, 2));
        if ($key === "") {
            throw new ConfigError("empty key");
        }
        $number = filter_var($value, FILTER_VALIDATE_INT, ['options' => ['min_range' => 0, 'max_range' => 65535]]);
        if ($number === false) {
            throw new ConfigError("bad number");
        }
        return [$key, $number];
    }

    $n = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n++;
        try {
            [$key, $value] = parseLine(rtrim($line, "\\n"));
            echo "$key = $value\\n";
        } catch (ConfigError $e) {
            echo "line $n: ", $e->getMessage(), "\\n";
        }
    }
    ''',
    ct('errors', 0),
    ('''
    **Theory.** A custom exception class lets the caller catch exactly the errors this parser reports, while other problems, which would be bugs, still surface. `explode("=", $line, 2)` splits at the first `=` only. `filter_var` with `min_range` and `max_range` validates the number and its range in one call and returns `false` otherwise. The `try` sits inside the loop, so one bad line does not stop the rest.

    **Practice.** `array_map('trim', …)` trims key and value together.
    ''', '''
    **Teori.** Class exception buatan sendiri membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara masalah lain, yang berarti bug, tetap muncul. `explode("=", $line, 2)` hanya memecah di `=` pertama. `filter_var` dengan `min_range` dan `max_range` memvalidasi bilangan dan rentangnya dalam satu panggilan dan mengembalikan `false` jika tidak valid. `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan sisanya.

    **Praktik.** `array_map('trim', …)` memangkas key dan value sekaligus.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with `intdiv`. Write `function chain(array $words): int` that throws `InvalidArgumentException` when a word is not an integer (checked for every word before dividing) and lets `intdiv` throw `DivisionByZeroError`. Print the result, `invalid` or `undefined`.
    ''', '''
    Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai `intdiv`. Tulis `function chain(array $words): int` yang melempar `InvalidArgumentException` ketika ada kata yang bukan bilangan bulat (diperiksa untuk setiap kata sebelum membagi) dan membiarkan `intdiv` melempar `DivisionByZeroError`. Cetak hasilnya, `invalid`, atau `undefined`.
    '''),
    '''
    <?php
    function chain(array $words): int
    {
        @TODO@
        return 0;
    }

    while (($line = fgets(STDIN)) !== false) {
        $words = preg_split('/\\s+/', trim($line));
    }
    ''',
    '''
    <?php
    function chain(array $words): int
    {
        $nums = [];
        foreach ($words as $w) {
            $n = filter_var($w, FILTER_VALIDATE_INT);
            if ($n === false) {
                throw new InvalidArgumentException("not a number: $w");
            }
            $nums[] = $n;
        }
        $value = array_shift($nums);
        foreach ($nums as $d) {
            $value = intdiv($value, $d);
        }
        return $value;
    }

    while (($line = fgets(STDIN)) !== false) {
        $words = preg_split('/\\s+/', trim($line));
        try {
            echo chain($words), "\\n";
        } catch (InvalidArgumentException) {
            echo "invalid\\n";
        } catch (DivisionByZeroError) {
            echo "undefined\\n";
        }
    }
    ''',
    ct('errors', 1),
    ('''
    **Theory.** Two kinds of failure travel through the same call: `InvalidArgumentException` (an `Exception`, bad input) and `DivisionByZeroError` (an `Error`, thrown by `intdiv`). Separate `catch` blocks after one `try` handle each differently. Validating every word first means a bad word is reported even when a zero comes earlier.

    **Practice.** Since PHP 8 a `catch` may leave out the variable when the exception object is not used.
    ''', '''
    **Teori.** Dua jenis kegagalan melewati panggilan yang sama: `InvalidArgumentException` (sebuah `Exception`, input buruk) dan `DivisionByZeroError` (sebuah `Error`, dilempar `intdiv`). Blok `catch` terpisah setelah satu `try` menangani masing-masing dengan berbeda. Memvalidasi setiap kata lebih dulu berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih awal.

    **Praktik.** Sejak PHP 8, `catch` boleh tidak menyebut variabel ketika objek exception-nya tidak dipakai.
    ''')),
])

exam(L, 'modules', [
  Q(('Why use `require_once` for a file of class definitions?', 'Mengapa memakai `require_once` untuk file berisi definisi class?'),
    [('Loading it twice would declare the class twice, a fatal error', 'Memuatnya dua kali akan mendeklarasikan class dua kali, sebuah fatal error'), ('It is faster', 'Lebih cepat'), ('It ignores errors', 'Ia mengabaikan error')], 0,
    ('Composer\'s autoloader removes the need for it.', 'Autoloader Composer membuatnya tidak perlu.')),
  Q(('What does `use App\\Billing\\Invoice;` do?', 'Apa yang dilakukan `use App\\Billing\\Invoice;`?'),
    [('Lets the file refer to the class as Invoice', 'Membuat file bisa merujuk class itu sebagai Invoice'), ('Loads the file', 'Memuat file-nya'), ('Creates an Invoice', 'Membuat Invoice')], 0,
    ('Loading is the autoloader\'s job.', 'Memuat adalah tugas autoloader.')),
  Q(('Which file records the exact installed package versions?', 'File mana yang mencatat versi paket yang terpasang secara tepat?'),
    [('composer.lock', 'composer.lock'), ('composer.json', 'composer.json'), ('vendor/autoload.php', 'vendor/autoload.php')], 0,
    ('Commit both files.', 'Commit kedua file itu.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    In a namespace `Units`, write `final class Temperature` with public static methods `cToF`, `fToC` and `cToK` (all `float -> float`) and a private static helper `round1` used by all three to round to one decimal. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.
    ''', '''
    Di dalam namespace `Units`, tulis `final class Temperature` dengan method statis publik `cToF`, `fToC`, dan `cToK` (semuanya `float -> float`) serta fungsi bantu statis privat `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.
    '''),
    '''
    <?php
    namespace Units {
        final class Temperature
        {
            @TODO@
        }
    }

    namespace {
        while (($line = fgets(STDIN)) !== false) {
            [$value, $conversion] = explode(" ", trim($line));
        }
    }
    ''',
    '''
    <?php
    namespace Units {
        final class Temperature
        {
            public static function cToF(float $c): float { return self::round1($c * 9 / 5 + 32); }
            public static function fToC(float $f): float { return self::round1(($f - 32) * 5 / 9); }
            public static function cToK(float $c): float { return self::round1($c + 273.15); }

            private static function round1(float $x): float
            {
                return round($x, 1);
            }
        }
    }

    namespace {
        use Units\\Temperature;

        while (($line = fgets(STDIN)) !== false) {
            [$value, $conversion] = explode(" ", trim($line));
            $result = match ($conversion) {
                "C>F" => Temperature::cToF((float) $value),
                "F>C" => Temperature::fToC((float) $value),
                "C>K" => Temperature::cToK((float) $value),
                default => null,
            };
            echo $result === null ? "unsupported" : sprintf("%.1f", $result), "\\n";
        }
    }
    ''',
    ct('modules', 0),
    ('''
    **Theory.** The namespace keeps `Temperature` from clashing with another library's class of the same name, and `use Units\\Temperature;` shortens it. `public` methods are the module's interface; `private static round1` is a detail no caller can depend on. PHP's `round` rounds halves away from zero, the school rule.

    **Practice.** One file with several namespaces needs the braced syntax; real projects put each namespace in its own file.
    ''', '''
    **Teori.** Namespace mencegah `Temperature` bentrok dengan class bernama sama milik pustaka lain, dan `use Units\\Temperature;` memendekkannya. Method `public` adalah antarmuka modul; `private static round1` adalah detail yang tidak bisa diandalkan pemanggil mana pun. `round` milik PHP membulatkan setengah menjauhi nol, aturan sekolah.

    **Praktik.** Satu file dengan beberapa namespace butuh sintaks berkurung; proyek sungguhan menaruh setiap namespace di file-nya sendiri.
    ''')),
  T(('Inventory class', 'Class inventaris'),
    ('''
    In a namespace `Store`, write `final class Inventory` with a private array of stock and public methods `add(string $item, int $qty): void`, `take(string $item, int $qty): bool` (false and no change if not enough) and `report(): string` (`item:qty` pairs joined by spaces, sorted by item, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.
    ''', '''
    Di dalam namespace `Store`, tulis `final class Inventory` dengan array stok privat dan method publik `add(string $item, int $qty): void`, `take(string $item, int $qty): bool` (false dan tidak berubah jika stok kurang), dan `report(): string` (pasangan `item:jumlah` digabung spasi, terurut menurut item, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.
    '''),
    '''
    <?php
    namespace Store {
        final class Inventory
        {
            @TODO@
        }
    }

    namespace {
        $inventory = new Store\\Inventory();
        while (($line = fgets(STDIN)) !== false) {
            [$command, $item, $qty] = explode(" ", trim($line));
        }
    }
    ''',
    '''
    <?php
    namespace Store {
        final class Inventory
        {
            /** @var array<string, int> */
            private array $stock = [];

            public function add(string $item, int $qty): void
            {
                $this->stock[$item] = ($this->stock[$item] ?? 0) + $qty;
            }

            public function take(string $item, int $qty): bool
            {
                if (($this->stock[$item] ?? 0) < $qty) {
                    return false;
                }
                $this->stock[$item] -= $qty;
                if ($this->stock[$item] === 0) {
                    unset($this->stock[$item]);
                }
                return true;
            }

            public function report(): string
            {
                if ($this->stock === []) {
                    return "empty";
                }
                $stock = $this->stock;
                ksort($stock, SORT_STRING);
                $pairs = [];
                foreach ($stock as $item => $qty) {
                    $pairs[] = "$item:$qty";
                }
                return implode(" ", $pairs);
            }
        }
    }

    namespace {
        $inventory = new Store\\Inventory();
        while (($line = fgets(STDIN)) !== false) {
            [$command, $item, $qty] = explode(" ", trim($line));
            if ($command === "add") {
                $inventory->add($item, (int) $qty);
            } elseif (!$inventory->take($item, (int) $qty)) {
                echo "no\\n";
            }
        }
        echo $inventory->report(), "\\n";
    }
    ''',
    ct('modules', 1),
    ('''
    **Theory.** The stock array is `private`, so the only way to change it is through `add` and `take`, which keep the rule "never below zero". Removing an item when it reaches zero means `report` never has to filter. `report` sorts a **copy** (arrays are values), so reading the report does not reorder the stored stock.

    **Practice.** `SORT_STRING` sorts keys as text even when an item name looks like a number.
    ''', '''
    **Teori.** Array stok bersifat `private`, jadi satu-satunya cara mengubahnya adalah lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `report` tidak perlu menyaring. `report` mengurutkan **salinan** (array adalah nilai), jadi membaca laporan tidak mengubah urutan stok yang tersimpan.

    **Praktik.** `SORT_STRING` mengurutkan key sebagai teks walaupun nama item tampak seperti bilangan.
    ''')),
])

exam(L, 'files', [
  Q(('What does mode `"w"` in `fopen($path, "w")` do to an existing file?', 'Apa yang dilakukan mode `"w"` pada `fopen($path, "w")` terhadap file yang sudah ada?'),
    [('Empties it before writing', 'Mengosongkannya sebelum menulis'), ('Appends to it', 'Menambah di akhirnya'), ('Refuses to open it', 'Menolak membukanya')], 0,
    ('Use "a" to append.', 'Pakai "a" untuk menambah.')),
  Q(('What does `file($path, FILE_IGNORE_NEW_LINES)` return?', 'Apa yang dikembalikan `file($path, FILE_IGNORE_NEW_LINES)`?'),
    [('An array of lines without newlines', 'Array berisi baris tanpa baris baru'), ('One string', 'Satu string'), ('A handle', 'Sebuah handle')], 0,
    ('Without the flag each line keeps its newline.', 'Tanpa flag itu setiap baris mempertahankan baris barunya.')),
  Q(('Why use `fgetcsv` instead of `explode(",", $line)`?', 'Mengapa memakai `fgetcsv` alih-alih `explode(",", $line)`?'),
    [('It handles quoted fields that contain commas', 'Ia menangani field berkutip yang berisi koma'), ('It is shorter', 'Lebih pendek'), ('explode cannot split', 'explode tidak bisa memecah')], 0,
    ('fputcsv writes them correctly too.', 'fputcsv juga menulisnya dengan benar.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.
    '''),
    '''
    <?php
    const PATH = "notes.txt";
    $notes = [];
    while (($line = fgets(STDIN)) !== false) {
    }
    @TODO@
    ''',
    '''
    <?php
    const PATH = "notes.txt";
    $notes = [];
    while (($line = fgets(STDIN)) !== false) {
        $text = trim($line);
        if ($text !== "") {
            $notes[] = sprintf("%d. %s\\n", count($notes) + 1, $text);
        }
    }
    file_put_contents(PATH, implode("", $notes));
    file_put_contents(PATH, "(" . count($notes) . " notes)\\n", FILE_APPEND);
    echo file_get_contents(PATH);
    ''',
    ct('files', 0),
    ('''
    **Theory.** `file_put_contents` creates or replaces the file; with `FILE_APPEND` it opens the existing file, adds to its end and closes it. Each call opens and closes the file itself, so nothing is left half-written. Reading it back with `file_get_contents` proves what was actually stored.

    **Practice.** Each note already ends with `\\n`, so `implode("", …)` joins them without adding separators.
    ''', '''
    **Teori.** `file_put_contents` membuat atau mengganti file; dengan `FILE_APPEND` ia membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Setiap panggilan membuka dan menutup file-nya sendiri, jadi tidak ada yang tertinggal setengah tertulis. Membacanya kembali dengan `file_get_contents` membuktikan apa yang benar-benar tersimpan.

    **Praktik.** Setiap catatan sudah diakhiri `\\n`, jadi `implode("", …)` menggabungkannya tanpa menambah pemisah.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with `fgetcsv`, skipping the header. A row must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan `fgetcsv`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    '''
    <?php
    file_put_contents("temps.csv", stream_get_contents(STDIN));
    $temps = [];
    $bad = 0;
    @TODO@
    echo "bad lines: $bad\\n";
    ''',
    '''
    <?php
    file_put_contents("temps.csv", stream_get_contents(STDIN));
    $temps = [];
    $bad = 0;
    $in = fopen("temps.csv", "r");
    try {
        fgetcsv($in, escape: "");
        while (($row = fgetcsv($in, escape: "")) !== false) {
            if (count($row) !== 2 || !is_numeric($row[1])) {
                $bad++;
                continue;
            }
            $temps[$row[0]][] = (float) $row[1];
        }
    } finally {
        fclose($in);
    }
    ksort($temps, SORT_STRING);
    foreach ($temps as $city => $values) {
        printf("%s avg %.1f\\n", $city, array_sum($values) / count($values));
    }
    echo "bad lines: $bad\\n";
    ''',
    ct('files', 1),
    ('''
    **Theory.** `fgetcsv` returns one row as an array, so `count($row) !== 2` catches rows with too few or too many fields; the first call simply skips the header. `$temps[$city][] = …` groups the readings per city, creating the inner array on first use. `fclose` in `finally` releases the handle even if processing fails.

    **Practice.** `ksort` sorts the cities while keeping each city with its readings.
    ''', '''
    **Teori.** `fgetcsv` mengembalikan satu baris sebagai array, jadi `count($row) !== 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak; panggilan pertama hanya melewati header. `$temps[$city][] = …` mengelompokkan bacaan per kota, membuat array di dalamnya pada pemakaian pertama. `fclose` di `finally` melepas handle bahkan jika pemrosesan gagal.

    **Praktik.** `ksort` mengurutkan kota sambil menjaga setiap kota bersama bacaannya.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `array_map(fn($x) => $x * 2, [1, 2])` return?', 'Apa yang dikembalikan `array_map(fn($x) => $x * 2, [1, 2])`?'),
    [('[2, 4]', '[2, 4]'), ('6', '6'), ('[1, 2, 1, 2]', '[1, 2, 1, 2]')], 0,
    ('array_reduce would fold to one value.', 'array_reduce akan melipat menjadi satu nilai.')),
  Q(('What does `array_column($rows, "name")` do?', 'Apa yang dilakukan `array_column($rows, "name")`?'),
    [('Collects the name field of every row', 'Mengumpulkan field name dari setiap baris'), ('Sorts by name', 'Mengurutkan berdasarkan name'), ('Removes the name field', 'Membuang field name')], 0,
    ('A shortcut for a map over records.', 'Jalan pintas untuk map atas record.')),
  Q(('What does a function return when it contains `yield`?', 'Apa yang dikembalikan fungsi yang berisi `yield`?'),
    [('A Generator object', 'Objek Generator'), ('An array', 'Sebuah array'), ('null', 'null')], 0,
    ('Values are produced on demand.', 'Nilai dihasilkan sesuai permintaan.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using `array_filter`, `array_map`, `array_reduce` and `array_column` (no hand-written loops over the orders after reading them), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan `array_filter`, `array_map`, `array_reduce`, dan `array_column` (tanpa loop tulisan tangan atas pesanan setelah dibaca), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.
    '''),
    '''
    <?php
    $lines = preg_split('/\\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    $orders = array_map(function (string $line): array {
        [$customer, $amount, $status] = explode(" ", $line);
        return ["customer" => $customer, "amount" => (int) $amount, "status" => $status];
    }, $lines);
    @TODO@
    ''',
    '''
    <?php
    $lines = preg_split('/\\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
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

    echo "paid total $total\\n";
    echo "cancelled $cancelled\\n";
    echo $largest === null ? "largest none" : "largest {$largest['customer']} {$largest['amount']}", "\\n";
    echo "customers ", $names === [] ? "none" : implode(",", $names), "\\n";
    ''',
    ct('functional', 0),
    ('''
    **Theory.** Each function names one step: `array_filter` selects, `array_column` extracts a field, `array_sum` and `array_reduce` fold to one value, `array_unique` removes duplicates. `array_reduce` without an initial value starts from `null`, so the callback treats `null` as "nothing yet"; the strict `>` keeps the first order on ties.

    **Practice.** `preg_split('/\\R/', …)` splits the whole input into lines in one call; `\\R` matches any kind of line break.
    ''', '''
    **Teori.** Setiap fungsi menamai satu langkah: `array_filter` memilih, `array_column` mengambil sebuah field, `array_sum` dan `array_reduce` melipat menjadi satu nilai, `array_unique` membuang duplikat. `array_reduce` tanpa nilai awal dimulai dari `null`, jadi callback memperlakukan `null` sebagai "belum ada"; `>` yang ketat mempertahankan pesanan pertama jika seri.

    **Praktik.** `preg_split('/\\R/', …)` memecah seluruh input menjadi baris dalam satu panggilan; `\\R` cocok dengan jenis pemisah baris apa pun.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build an array of `[name, closure]` pairs from the valid steps (closures capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the closures in order, printing `<step> -> <value>` after each, and finally `result <value>`.
    ''', '''
    Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun array berisi pasangan `[nama, closure]` dari langkah yang valid (closure yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan closure-nya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.
    '''),
    '''
    <?php
    $x = (int) readline();
    $steps = preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    $pipeline = [];
    @TODO@
    echo "result $x\\n";
    ''',
    '''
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
    $steps = preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    $pipeline = [];
    foreach ($steps as $step) {
        $fn = build($step);
        if ($fn === null) {
            echo "skip $step\\n";
        } else {
            $pipeline[] = [$step, $fn];
        }
    }
    foreach ($pipeline as [$name, $fn]) {
        $x = $fn($x);
        echo "$name -> $x\\n";
    }
    echo "result $x\\n";
    ''',
    ct('functional', 1),
    ('''
    **Theory.** An arrow function captures outer variables by value when it is created, so `fn(int $v) => $v + $n` remembers its own `$n` after `build` returns. Returning `null` for an invalid step keeps parsing in one place, and the `?Closure` return type documents that. Functions stored in an array are called like any other: `$fn($x)`.

    **Practice.** Keeping the step name next to the closure lets the second loop print what it applies.
    ''', '''
    **Teori.** Arrow function menangkap variabel luar berdasarkan nilai ketika dibuat, jadi `fn(int $v) => $v + $n` mengingat `$n` miliknya sendiri setelah `build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan tipe kembalian `?Closure` mendokumentasikannya. Fungsi yang disimpan dalam array dipanggil seperti fungsi lain: `$fn($x)`.

    **Praktik.** Menyimpan nama langkah di samping closure-nya membuat loop kedua bisa mencetak apa yang diterapkannya.
    ''')),
])
