import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'php'

exam(L, 'intro', [
  Q(('Which line prints `Hi` and a newline in PHP?', 'Baris mana yang mencetak `Hi` dan baris baru di PHP?'),
    [('`echo "Hi\\n";`', '`echo "Hi\\n";`'), ('`echo \'Hi\\n\';`', '`echo \'Hi\\n\';`'), ('`console.log("Hi");`', '`console.log("Hi");`')], 0,
    ('Single quotes print \\n as two characters.', 'Kutip tunggal mencetak \\n sebagai dua karakter.')),
  Q(('What does every PHP code file start with?', 'Setiap file kode PHP diawali dengan apa?'),
    [('`<?php`', '`<?php`'), ('`#!php`', '`#!php`'), ('`<script>`', '`<script>`')], 0,
    ('Text outside the tag is output as it is.', 'Teks di luar tag dikeluarkan apa adanya.')),
  Q(('A script prints two lines, then throws an uncaught error. What do you see?', 'Sebuah skrip mencetak dua baris, lalu melempar error yang tidak ditangkap. Apa yang terlihat?'),
    [('The two lines, then "Fatal error: Uncaught …"', 'Dua baris itu, lalu "Fatal error: Uncaught …"'), ('Only the error', 'Hanya error-nya'), ('Nothing', 'Tidak ada')], 0,
    ('A parse error, by contrast, stops everything before it runs.', 'Sebaliknya, parse error menghentikan semuanya sebelum berjalan.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to PHP.` and `<name> has <n> characters.` where `n` is the name's length.
    ''', '''
    Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to PHP.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    '''
    <?php
    $name = readline();
    @TODO@
    echo $name, "\\n";
    ''',
    '''
    <?php
    $name = readline();
    echo "Hello, $name!\\n";
    echo "Welcome to PHP.\\n";
    echo "$name has " . strlen($name) . " characters.\\n";
    ''',
    ct('intro', 0, fix=lambda o: o.replace('C++', 'PHP')),
    ('''
    **Theory.** `readline()` returns the whole line without its newline, so names with spaces stay intact. Inside double quotes `$name` is replaced by its value, but a function call such as `strlen($name)` is not, so it is joined with `.`.

    **Practice.** Each `echo` ends with `\\n`, because PHP never adds a newline by itself.
    ''', '''
    **Teori.** `readline()` mengembalikan seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh. Di dalam kutip ganda `$name` diganti nilainya, tetapi panggilan fungsi seperti `strlen($name)` tidak, jadi ia digabung dengan `.`.

    **Praktik.** Setiap `echo` diakhiri `\\n`, karena PHP tidak pernah menambahkan baris baru sendiri.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    '''
    <?php
    $name = readline();
    @TODO@
    echo "| $name |\\n";
    ''',
    '''
    <?php
    $name = readline();
    $edge = "+" . str_repeat("-", strlen($name) + 2) . "+";
    echo "$edge\\n";
    echo "| $name |\\n";
    echo "$edge\\n";
    ''',
    ct('intro', 1),
    ('''
    **Theory.** `str_repeat("-", n)` builds a string of one repeated piece, and `.` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

    **Practice.** A variable named for what it holds (`$edge`) makes the three output lines easy to read.
    ''', '''
    **Teori.** `str_repeat("-", n)` membangun string berisi satu potongan yang diulang, dan `.` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

    **Praktik.** Variabel yang dinamai sesuai isinya (`$edge`) membuat tiga baris output mudah dibaca.
    ''')),
])

exam(L, 'variables', [
  Q(('What does `var_dump(7 / 2);` show?', 'Apa yang ditampilkan `var_dump(7 / 2);`?'),
    [('float(3.5)', 'float(3.5)'), ('int(3)', 'int(3)'), ('int(4)', 'int(4)')], 0,
    ('intdiv(7, 2) gives int(3).', 'intdiv(7, 2) memberi int(3).')),
  Q(('What happens when an int goes past PHP_INT_MAX?', 'Apa yang terjadi ketika int melewati PHP_INT_MAX?'),
    [('It becomes a float', 'Ia menjadi float'), ('It wraps around to negative', 'Ia berputar menjadi negatif'), ('PHP throws', 'PHP melempar error')], 0,
    ('The float loses precision.', 'Float-nya kehilangan presisi.')),
  Q(('With `declare(strict_types=1)`, what does passing `"3"` to an `int` parameter do?', 'Dengan `declare(strict_types=1)`, apa yang terjadi ketika mengirim `"3"` ke parameter `int`?'),
    [('Throws a TypeError', 'Melempar TypeError'), ('Converts it to 3', 'Mengubahnya menjadi 3'), ('Passes 0', 'Mengirim 0')], 0,
    ('Without strict_types it would be converted.', 'Tanpa strict_types ia akan diubah.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion. Keep every value an `int`.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar. Jaga setiap nilai tetap `int`.
    '''),
    '''
    <?php
    $price = (int) readline();
    $qty = (int) readline();
    @TODO@
    ''',
    '''
    <?php
    $price = (int) readline();
    $qty = (int) readline();
    $subtotal = $price * $qty;
    $tax = intdiv($subtotal * 11, 100);
    echo "subtotal $subtotal\\n";
    echo "tax $tax\\n";
    echo "total ", $subtotal + $tax, "\\n";
    ''',
    ct('variables', 0),
    ('''
    **Theory.** PHP's `int` is 64-bit, so 12 billion fits. `$subtotal * 0.11` would be a `float` and could print as `1320000000.0001` or in exponent form; `intdiv($subtotal * 11, 100)` stays an `int` and drops the fraction, which rounds down for positive numbers.

    **Practice.** `(int) readline()` converts the input once, at the edge of the program.
    ''', '''
    **Teori.** `int` di PHP berukuran 64-bit, jadi 12 miliar muat. `$subtotal * 0.11` akan menjadi `float` dan bisa tercetak sebagai `1320000000.0001` atau dalam bentuk eksponen; `intdiv($subtotal * 11, 100)` tetap `int` dan membuang pecahannya, yang berarti membulatkan ke bawah untuk bilangan positif.

    **Praktik.** `(int) readline()` mengubah input sekali saja, di tepi program.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative). Swap them with array destructuring and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan destructuring array lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.
    '''),
    '''
    <?php
    $a = (int) readline();
    $b = (int) readline();
    @TODO@
    echo "a=$a b=$b\\n";
    ''',
    '''
    <?php
    $a = (int) readline();
    $b = (int) readline();
    [$a, $b] = [$b, $a];
    echo "a=$a b=$b\\n";
    printf("sum=%d average=%.1f\\n", $a + $b, ($a + $b) / 2);
    ''',
    ct('variables', 1),
    ('''
    **Theory.** `[$a, $b] = [$b, $a];` builds an array of the old values and unpacks it, so no temporary variable is needed. `/` returns a `float` when the division is not whole, so `(a + b) / 2` keeps the `.5`.

    **Practice.** `%.1f` in `printf` prints exactly one digit after the point, so `3` becomes `3.0`.
    ''', '''
    **Teori.** `[$a, $b] = [$b, $a];` membangun array dari nilai lama lalu membongkarnya, jadi tidak butuh variabel sementara. `/` mengembalikan `float` ketika pembagiannya tidak bulat, jadi `(a + b) / 2` mempertahankan `.5`.

    **Praktik.** `%.1f` di `printf` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 % 3` in PHP?', 'Berapa `-7 % 3` di PHP?'),
    [('-1', '-1'), ('2', '2'), ('1', '1')], 0,
    ('% takes the sign of the left operand.', '% mengikuti tanda operand kiri.')),
  Q(('What is `"10" == "1e1"`?', 'Berapa `"10" == "1e1"`?'),
    [('true', 'true'), ('false', 'false'), ('An error', 'Error')], 0,
    ('Both are numeric strings, so they compare as numbers. === says false.', 'Keduanya string numerik, jadi dibandingkan sebagai bilangan. === bilang false.')),
  Q(('What does `$x ??= 5;` do?', 'Apa yang dilakukan `$x ??= 5;`?'),
    [('Sets $x to 5 only if it is null or unset', 'Mengisi $x dengan 5 hanya jika ia null atau belum diatur'), ('Always sets $x to 5', 'Selalu mengisi $x dengan 5'), ('Compares $x with 5', 'Membandingkan $x dengan 5')], 0,
    ('It is short for $x = $x ?? 5.', 'Itu singkatan $x = $x ?? 5.')),
], [
  T(('Time split', 'Memecah waktu'),
    ('''
    Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    '''
    <?php
    $total = (int) readline();
    @TODO@
    ''',
    '''
    <?php
    $total = (int) readline();
    $hours = intdiv($total, 3600);
    $minutes = intdiv($total % 3600, 60);
    $seconds = $total % 60;
    printf("%d:%02d:%02d\\n", $hours, $minutes, $seconds);
    ''',
    ct('operators', 0),
    ('''
    **Theory.** `/` would give a `float` (`1.0347…` hours), so whole units come from `intdiv`, and `%` gives what is left. `$total % 3600` is the part after whole hours, and dividing it by 60 gives the minutes.

    **Practice.** `%02d` pads an integer to two digits with a leading zero.
    ''', '''
    **Teori.** `/` akan memberi `float` (`1.0347…` jam), jadi satuan bulat didapat dari `intdiv`, dan `%` memberi sisanya. `$total % 3600` adalah bagian setelah jam penuh, dan membaginya dengan 60 memberi menit.

    **Praktik.** `%02d` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in one byte (at most 255), otherwise `a+b=overflow`.
    ''', '''
    Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di satu byte (paling banyak 255), selain itu `a+b=overflow`.
    '''),
    '''
    <?php
    const BYTE_MAX = 255;

    while (($line = fgets(STDIN)) !== false) {
        [$a, $b] = array_map('intval', explode(" ", trim($line)));
        @TODO@
    }
    ''',
    '''
    <?php
    const BYTE_MAX = 255;

    while (($line = fgets(STDIN)) !== false) {
        [$a, $b] = array_map('intval', explode(" ", trim($line)));
        $sum = $a + $b;
        if ($sum > BYTE_MAX) {
            echo "$a+$b=overflow\\n";
        } else {
            $parity = $sum % 2 === 0 ? "even" : "odd";
            echo "$a+$b=$sum $parity\\n";
        }
    }
    ''',
    ct('operators', 1),
    ('''
    **Theory.** PHP has no 8-bit integer type, so the limit is checked explicitly against a named constant. `$sum % 2 === 0` uses `===`, which compares the `int` result with the `int` 0 without any conversion.

    **Practice.** `array_map('intval', …)` converts every word, and `[$a, $b] = …` unpacks the two numbers in one line.
    ''', '''
    **Teori.** PHP tidak punya tipe bilangan bulat 8-bit, jadi batasnya diperiksa secara eksplisit terhadap konstanta bernama. `$sum % 2 === 0` memakai `===`, yang membandingkan hasil `int` dengan `int` 0 tanpa konversi apa pun.

    **Praktik.** `array_map('intval', …)` mengubah setiap kata, dan `[$a, $b] = …` membongkar kedua bilangan dalam satu baris.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `"Total: {$order[\'total\']}"` do?', 'Apa yang dilakukan `"Total: {$order[\'total\']}"`?'),
    [('Inserts the value of $order[\'total\']', 'Menyisipkan nilai $order[\'total\']'), ('Prints the braces', 'Mencetak kurung kurawalnya'), ('A syntax error', 'Error sintaks')], 0,
    ('Braces mark the expression in double quotes.', 'Kurung kurawal menandai ekspresi di dalam kutip ganda.')),
  Q(('Which function counts characters in "Café" as 4?', 'Fungsi mana yang menghitung karakter di "Café" sebagai 4?'),
    [('mb_strlen', 'mb_strlen'), ('strlen', 'strlen'), ('count', 'count')], 0,
    ('strlen counts bytes: 5.', 'strlen menghitung byte: 5.')),
  Q(('What does `implode("-", ["a", "b", "c"])` return?', 'Apa yang dikembalikan `implode("-", ["a", "b", "c"])`?'),
    [('"a-b-c"', '"a-b-c"'), ('["a-", "b-", "c-"]', '["a-", "b-", "c-"]'), ('"abc"', '"abc"')], 0,
    ('explode splits it back.', 'explode memecahnya kembali.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    '''
    <?php
    $name = readline();
    $words = preg_split('/ +/', trim($name));
    @TODO@
    ''',
    '''
    <?php
    $name = readline();
    $words = preg_split('/ +/', trim($name));
    $titled = array_map(fn($w) => ucfirst(strtolower($w)), $words);
    $initials = array_map(fn($w) => strtoupper($w[0]) . ".", $words);
    echo implode(" ", $titled), "\\n";
    echo implode("", $initials), "\\n";
    ''',
    ct('strings', 0),
    ('''
    **Theory.** `preg_split('/ +/', …)` splits on runs of spaces, so several spaces never produce empty words, and `trim` removes the spaces at both ends first. `ucfirst(strtolower($w))` lowers everything and then raises the first letter; `ucwords` alone would leave `NURHALIZA` in capitals.

    **Practice.** Two `array_map` calls describe the two outputs directly, and `implode` joins each list once.
    ''', '''
    **Teori.** `preg_split('/ +/', …)` memecah pada deretan spasi, jadi beberapa spasi tidak pernah menghasilkan kata kosong, dan `trim` membuang spasi di kedua ujung lebih dulu. `ucfirst(strtolower($w))` mengecilkan semuanya lalu membesarkan huruf pertama; `ucwords` saja akan membiarkan `NURHALIZA` tetap kapital.

    **Praktik.** Dua panggilan `array_map` menggambarkan kedua output secara langsung, dan `implode` menggabungkan setiap list sekali.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        @TODO@
    }
    ''',
    '''
    <?php
    while (($line = fgets(STDIN)) !== false) {
        $kept = strtolower(preg_replace('/[^a-z0-9]/i', '', $line));
        echo $kept === strrev($kept) ? "yes" : "no", "\\n";
    }
    ''',
    ct('strings', 1),
    ('''
    **Theory.** `preg_replace('/[^a-z0-9]/i', '', $line)` removes every character that is not a letter or digit (the `i` flag ignores case), including the newline from `fgets`. After `strtolower`, comparing the text with `strrev` of itself answers the question in one expression.

    **Practice.** Compare strings with `===`: with `==`, two numeric strings such as `"12321"` and `"012321"` would be compared as numbers.
    ''', '''
    **Teori.** `preg_replace('/[^a-z0-9]/i', '', $line)` membuang setiap karakter yang bukan huruf atau angka (flag `i` mengabaikan huruf besar/kecil), termasuk baris baru dari `fgets`. Setelah `strtolower`, membandingkan teks dengan `strrev` dirinya menjawab pertanyaannya dalam satu ekspresi.

    **Praktik.** Bandingkan string dengan `===`: dengan `==`, dua string numerik seperti `"12321"` dan `"012321"` akan dibandingkan sebagai bilangan.
    ''')),
])
