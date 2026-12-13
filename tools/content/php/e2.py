import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'php'

exam(L, 'input-output', [
  Q(('What does `fgets(STDIN)` include at the end of a line?', 'Apa yang disertakan `fgets(STDIN)` di akhir baris?'),
    [('The newline character', 'Karakter baris baru'), ('Nothing', 'Tidak ada'), ('A space', 'Spasi')], 0,
    ('rtrim($line, "\\n") or trim removes it.', 'rtrim($line, "\\n") atau trim membuangnya.')),
  Q(('What is `(int) "12abc"`?', 'Berapa `(int) "12abc"`?'),
    [('12, without any warning', '12, tanpa warning apa pun'), ('0', '0'), ('An error', 'Error')], 0,
    ('Validate before converting.', 'Validasi sebelum mengubah.')),
  Q(('Which format prints a number right-aligned in 8 columns?', 'Format mana yang mencetak bilangan rata kanan dalam 8 kolom?'),
    [('`%8d`', '`%8d`'), ('`%-8d`', '`%-8d`'), ('`%08s`', '`%08s`')], 0,
    ('A minus left-aligns.', 'Tanda minus meratakan ke kiri.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.
    '''),
    '''
    <?php
    $grand = 0;
    while (($line = fgets(STDIN)) !== false) {
        [$name, $qty, $price] = explode(" ", trim($line));
        @TODO@
    }
    echo str_repeat("-", 20), "\\n";
    ''',
    '''
    <?php
    $grand = 0;
    while (($line = fgets(STDIN)) !== false) {
        [$name, $qty, $price] = explode(" ", trim($line));
        $total = (int) $qty * (int) $price;
        $grand += $total;
        printf("%-8s%3d %8d\\n", $name, $qty, $total);
    }
    echo str_repeat("-", 20), "\\n";
    printf("%-12s%8d\\n", "TOTAL", $grand);
    ''',
    ct('input-output', 0),
    ('''
    **Theory.** In a `printf` format, the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` pads on the right (left-aligned). A longer value is printed in full, so widths never cut data.

    **Practice.** Keeping a running `$grand` total while printing each row avoids a second pass over the input.
    ''', '''
    **Teori.** Di format `printf`, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` menambah spasi di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh, jadi lebar tidak pernah memotong data.

    **Praktik.** Menyimpan total berjalan `$grand` sambil mencetak setiap baris menghindari pembacaan input kedua kalinya.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.
    '''),
    '''
    <?php
    $n = 0;
    $sum = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n++;
        $text = rtrim($line, "\\n");
        @TODO@
    }
    echo "sum $sum\\n";
    ''',
    '''
    <?php
    $n = 0;
    $sum = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n++;
        $text = rtrim($line, "\\n");
        if ($text === "") {
            echo "$n: empty\\n";
        } elseif (preg_match('/^-?\\d+$/', $text)) {
            $value = (int) $text;
            $sum += $value;
            echo "$n: ok $value\\n";
        } else {
            echo "$n: bad \\"$text\\"\\n";
        }
    }
    echo "sum $sum\\n";
    ''',
    ct('input-output', 1),
    ('''
    **Theory.** `rtrim($line, "\\n")` removes only the newline, so a line with a leading or trailing space keeps it and can be rejected. The pattern `/^-?\\d+$/` reads: start, an optional minus, one or more digits, end; `is_numeric` would accept `" 5"` and `filter_var` would accept `"+7"`, which this task forbids. After the check, `(int)` is safe.

    **Practice.** Inside double quotes, `\\"` writes a literal quote.
    ''', '''
    **Teori.** `rtrim($line, "\\n")` hanya membuang baris baru, jadi baris dengan spasi di depan atau belakang tetap memilikinya dan bisa ditolak. Pola `/^-?\\d+$/` dibaca: awal, minus opsional, satu angka atau lebih, akhir; `is_numeric` akan menerima `" 5"` dan `filter_var` akan menerima `"+7"`, yang dilarang soal ini. Setelah pemeriksaan, `(int)` aman dipakai.

    **Praktik.** Di dalam kutip ganda, `\\"` menulis tanda kutip apa adanya.
    ''')),
])

exam(L, 'conditionals', [
  Q(('How does `switch` compare its cases?', 'Bagaimana `switch` membandingkan case-nya?'),
    [('Loosely, with ==', 'Secara longgar, dengan =='), ('Strictly, with ===', 'Secara ketat, dengan ==='), ('By type only', 'Hanya berdasarkan tipe')], 0,
    ('match compares with ===.', 'match membandingkan dengan ===.')),
  Q(('What does `match (true) { $x > 10 => "big", default => "small" }` do?', 'Apa yang dilakukan `match (true) { $x > 10 => "big", default => "small" }`?'),
    [('Picks the first arm whose condition is true', 'Memilih cabang pertama yang kondisinya true'), ('Compares $x with true', 'Membandingkan $x dengan true'), ('A syntax error', 'Error sintaks')], 0,
    ('Arms are tried from top to bottom.', 'Cabang dicoba dari atas ke bawah.')),
  Q(('Which values are falsy in PHP?', 'Nilai mana yang falsy di PHP?'),
    [('0, "", "0", [] and null', '0, "", "0", [], dan null'), ('Only false and null', 'Hanya false dan null'), ('0 and "false"', '0 dan "false"')], 0,
    ('"false" is a non-empty string, so it is truthy.', '"false" adalah string tidak kosong, jadi truthy.')),
], [
  T(('Grade letters', 'Huruf nilai'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `match (true)`.
    ''', '''
    Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `match (true)`.
    '''),
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        $text = trim($line);
        $score = filter_var($text, FILTER_VALIDATE_INT);
        @TODO@
    }
    ''',
    '''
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
        echo "$text $grade\\n";
    }
    ''',
    ct('conditionals', 0),
    ('''
    **Theory.** `match (true)` compares `true` with each condition and takes the first arm that matches; one arm can list several conditions separated by commas. Because invalid values are handled first, the later arms only need lower bounds. `filter_var` returns `false` for text that is not an integer, and `=== false` tells it apart from a real `0`.

    **Practice.** `match` has no fall-through and must cover every case; here `default` catches the rest.
    ''', '''
    **Teori.** `match (true)` membandingkan `true` dengan setiap kondisi dan mengambil cabang pertama yang cocok; satu cabang bisa berisi beberapa kondisi yang dipisah koma. Karena nilai yang tidak valid ditangani lebih dulu, cabang berikutnya hanya butuh batas bawah. `filter_var` mengembalikan `false` untuk teks yang bukan bilangan bulat, dan `=== false` membedakannya dari `0` yang sungguhan.

    **Praktik.** `match` tidak punya fall-through dan harus mencakup setiap kasus; di sini `default` menangkap sisanya.
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `match` on the operator to print the result; `/` is integer division that truncates towards zero. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `match` pada operator untuk mencetak hasilnya; `/` adalah pembagian bilangan bulat yang memotong ke arah nol. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        [$a, $op, $b] = explode(" ", trim($line));
        $a = (int) $a;
        $b = (int) $b;
        @TODO@
    }
    ''',
    '''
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
        }, "\\n";
    }
    ''',
    ct('conditionals', 1),
    ('''
    **Theory.** Putting the zero check first means the `intdiv` and `%` arms never see a zero divisor; `match` only evaluates the arm it picks. `intdiv(-9, 2)` truncates towards zero (`-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`). Plain `/` would give `-4.5`.

    **Practice.** Because `match` is an expression, its result goes straight into `echo`.
    ''', '''
    **Teori.** Menaruh pemeriksaan nol di awal berarti cabang `intdiv` dan `%` tidak pernah menerima pembagi nol; `match` hanya mengevaluasi cabang yang dipilihnya. `intdiv(-9, 2)` memotong ke arah nol (`-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`). `/` biasa akan memberi `-4.5`.

    **Praktik.** Karena `match` adalah ekspresi, hasilnya langsung masuk ke `echo`.
    ''')),
])

exam(L, 'loops', [
  Q(('How many times does `for ($i = 0; $i < 5; $i += 2)` run?', 'Berapa kali `for ($i = 0; $i < 5; $i += 2)` berjalan?'),
    [('3', '3'), ('2', '2'), ('5', '5')], 0,
    ('$i is 0, 2 and 4.', '$i bernilai 0, 2, dan 4.')),
  Q(('What does `foreach ($a as $k => $v)` give you?', 'Apa yang diberikan `foreach ($a as $k => $v)`?'),
    [('Each key and a copy of its value', 'Setiap key dan salinan nilainya'), ('Only keys', 'Hanya key'), ('References to values', 'Referensi ke nilai')], 0,
    ('&$v gives references.', '&$v memberi referensi.')),
  Q(('What does `continue 2` do inside a nested loop?', 'Apa yang dilakukan `continue 2` di dalam loop bersarang?'),
    [('Skips to the next iteration of the outer loop', 'Melompat ke iterasi berikutnya dari loop luar'), ('Skips two iterations', 'Melewati dua iterasi'), ('Leaves both loops', 'Keluar dari kedua loop')], 0,
    ('break 2 leaves both loops.', 'break 2 keluar dari kedua loop.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.
    '''),
    '''
    <?php
    $n = (int) readline();
    @TODO@
    ''',
    '''
    <?php
    $n = (int) readline();
    for ($row = 1; $row <= $n; $row++) {
        for ($col = 1; $col <= $n; $col++) {
            printf("%4d", $row * $col);
        }
        echo "\\n";
    }
    ''',
    ct('loops', 0),
    ('''
    **Theory.** The outer loop picks the row and the inner loop runs completely for each row, so the body runs n × n times. `printf` without `\\n` stays on the same line; the `echo "\\n"` after the inner loop ends the row.

    **Practice.** `%4d` right-aligns each number so the columns line up for one-, two- and three-digit products.
    ''', '''
    **Teori.** Loop luar memilih baris dan loop dalam berjalan penuh untuk setiap baris, jadi isinya berjalan n × n kali. `printf` tanpa `\\n` tetap di baris yang sama; `echo "\\n"` setelah loop dalam mengakhiri baris.

    **Praktik.** `%4d` meratakan setiap bilangan ke kanan sehingga kolomnya sejajar untuk hasil kali satu, dua, dan tiga digit.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.
    '''),
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        $start = (int) $line;
        @TODO@
    }
    ''',
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        $start = (int) $line;
        $n = $peak = $start;
        $steps = 0;
        while ($n !== 1) {
            $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
            $peak = max($peak, $n);
            $steps++;
        }
        echo "$start: $steps steps, peak $peak\\n";
    }
    ''',
    ct('loops', 1),
    ('''
    **Theory.** A `while` loop fits when the number of iterations is not known in advance; the condition is checked before each pass, so a start of 1 runs zero steps. `intdiv` keeps `$n` an `int`: with `/`, `$n` would become a `float` and `$n !== 1` would never be true, because `1.0` is not identical to `1`.

    **Practice.** Updating `$peak` with `max` on every step tracks the largest value without storing the sequence.
    ''', '''
    **Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. `intdiv` menjaga `$n` tetap `int`: dengan `/`, `$n` akan menjadi `float` dan `$n !== 1` tidak akan pernah bernilai true, karena `1.0` tidak identik dengan `1`.

    **Praktik.** Memperbarui `$peak` dengan `max` di setiap langkah melacak nilai terbesar tanpa menyimpan deretnya.
    ''')),
])

exam(L, 'functions', [
  Q(('What does `function f(int ...$xs)` accept?', 'Apa yang diterima `function f(int ...$xs)`?'),
    [('Any number of ints, collected into an array', 'Berapa pun int, dikumpulkan ke dalam array'), ('Exactly one array', 'Tepat satu array'), ('Nothing', 'Tidak ada')], 0,
    ('f(...$array) spreads an array into it.', 'f(...$array) menyebarkan array ke dalamnya.')),
  Q(('What does `&` in `function add(array &$cart)` mean?', 'Apa arti `&` pada `function add(array &$cart)`?'),
    [('The caller\'s array is changed directly', 'Array milik pemanggil diubah secara langsung'), ('The array is copied', 'Array-nya disalin'), ('The parameter is optional', 'Parameternya opsional')], 0,
    ('Without &, arrays are passed by value.', 'Tanpa &, array dikirim berdasarkan nilai.')),
  Q(('What does a return type of `?array` allow?', 'Apa yang diizinkan tipe kembalian `?array`?'),
    [('An array or null', 'Array atau null'), ('Any type', 'Tipe apa pun'), ('Only empty arrays', 'Hanya array kosong')], 0,
    ('Callers must check for null.', 'Pemanggil harus memeriksa null.')),
], [
  T(('Prime checker', 'Pemeriksa bilangan prima'),
    ('''
    Write `function isPrime(int $n): bool` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.
    ''', '''
    Tulis `function isPrime(int $n): bool` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.
    '''),
    '''
    <?php
    declare(strict_types=1);

    function isPrime(int $n): bool
    {
        @TODO@
        return false;
    }

    $count = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n = (int) $line;
    }
    echo "primes: $count\\n";
    ''',
    '''
    <?php
    declare(strict_types=1);

    function isPrime(int $n): bool
    {
        if ($n < 2) {
            return false;
        }
        for ($d = 2; $d * $d <= $n; $d++) {
            if ($n % $d === 0) {
                return false;
            }
        }
        return true;
    }

    $count = 0;
    while (($line = fgets(STDIN)) !== false) {
        $n = (int) $line;
        if (isPrime($n)) {
            $count++;
            echo "$n prime\\n";
        } else {
            echo "$n not prime\\n";
        }
    }
    echo "primes: $count\\n";
    ''',
    ct('functions', 0),
    ('''
    **Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `$d * $d <= $n` is enough: about 31,623 steps for 1,000,000,007. `return` inside the loop stops as soon as a divisor is found. Typing the parameter and return value documents the function and, with `strict_types`, rejects a string argument.

    **Practice.** Comparing `$d * $d <= $n` avoids `sqrt` and its floating-point rounding.
    ''', '''
    **Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `$d * $d <= $n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return` di dalam loop berhenti begitu pembagi ditemukan. Memberi tipe pada parameter dan nilai kembalian mendokumentasikan fungsinya dan, dengan `strict_types`, menolak argumen string.

    **Praktik.** Membandingkan `$d * $d <= $n` menghindari `sqrt` dan pembulatan floating point-nya.
    ''')),
  T(('Min, max and mean', 'Minimum, maksimum, dan rata-rata'),
    ('''
    Write `function stats(array $values): ?array` returning `['min' => …, 'max' => …, 'mean' => …]`, or `null` for an empty array. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `function stats(array $values): ?array` yang mengembalikan `['min' => …, 'max' => …, 'mean' => …]`, atau `null` untuk array kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.
    '''),
    '''
    <?php
    function stats(array $values): ?array
    {
        @TODO@
        return null;
    }

    while (($line = fgets(STDIN)) !== false) {
        $values = array_map('intval', preg_split('/\\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
    }
    ''',
    '''
    <?php
    function stats(array $values): ?array
    {
        if ($values === []) {
            return null;
        }
        return ['min' => min($values), 'max' => max($values), 'mean' => array_sum($values) / count($values)];
    }

    while (($line = fgets(STDIN)) !== false) {
        $values = array_map('intval', preg_split('/\\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
        $s = stats($values);
        if ($s === null) {
            echo "empty\\n";
        } else {
            printf("min=%d max=%d mean=%.1f\\n", $s['min'], $s['max'], $s['mean']);
        }
    }
    ''',
    ct('functions', 1),
    ('''
    **Theory.** `?array` says the function returns an array or `null`, and `null` is the honest answer for "no statistics". `min` and `max` on an empty array throw a `ValueError`, so the empty check must come first. `PREG_SPLIT_NO_EMPTY` makes an empty line produce `[]` instead of `[""]`.

    **Practice.** Checking `=== null` before using the result keeps the two cases visible in the calling code.
    ''', '''
    **Teori.** `?array` menyatakan bahwa fungsi mengembalikan array atau `null`, dan `null` adalah jawaban jujur untuk "tidak ada statistik". `min` dan `max` pada array kosong melempar `ValueError`, jadi pemeriksaan kosong harus didahulukan. `PREG_SPLIT_NO_EMPTY` membuat baris kosong menghasilkan `[]` alih-alih `[""]`.

    **Praktik.** Memeriksa `=== null` sebelum memakai hasilnya menjaga kedua kasus tetap terlihat di kode pemanggil.
    ''')),
])
