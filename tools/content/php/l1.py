import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'php'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What PHP is for, the <?php tag, echo and print, double-quoted strings with variables, parse errors, and errors that stop a running script.',
   'Untuk apa PHP dibuat, tag <?php, echo dan print, string bertanda kutip ganda yang berisi variabel, parse error, dan error yang menghentikan skrip yang sedang berjalan.'),
  15, [
  M('''
  ## What PHP is

  PHP is a dynamically typed language built for the web. A PHP program runs on the server, builds a page or a JSON response, and sends it to the browser. It powers WordPress, Laravel and Symfony apps, and a large share of all websites. Modern PHP (version 8) has optional type declarations, classes, enums, `match`, and fast execution through its JIT.

  On this page your code runs on **PHP 8.4 compiled to WebAssembly**, the same interpreter that runs on servers, so everything you write here behaves the same with `php main.php` on your own computer.
  ''', '''
  ## Apa itu PHP

  PHP adalah bahasa bertipe dinamis yang dibuat untuk web. Program PHP berjalan di server, menyusun halaman atau respons JSON, lalu mengirimkannya ke browser. PHP menggerakkan WordPress, aplikasi Laravel dan Symfony, serta sebagian besar situs web. PHP modern (versi 8) punya deklarasi tipe opsional, class, enum, `match`, dan eksekusi cepat lewat JIT-nya.

  Di halaman ini kodemu berjalan di **PHP 8.4 yang dikompilasi ke WebAssembly**, interpreter yang sama dengan yang berjalan di server, jadi semua yang kamu tulis di sini berperilaku sama dengan `php main.php` di komputermu sendiri.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  A PHP file starts with the tag `<?php`; everything after it is code. `echo` prints one or more values, and `print` prints one. Statements end with `;`. Variables start with `$`, and a **double-quoted** string inserts their values; a single-quoted string prints them as written. PHP does not add a newline for you, so `"\\n"` ends each line.
  ''', '''
  ## Program pertamamu

  File PHP diawali tag `<?php`; semua setelahnya adalah kode. `echo` mencetak satu nilai atau lebih, dan `print` mencetak satu nilai. Pernyataan diakhiri `;`. Variabel diawali `$`, dan string bertanda kutip **ganda** menyisipkan nilainya; string bertanda kutip tunggal mencetaknya apa adanya. PHP tidak menambahkan baris baru untukmu, jadi `"\\n"` mengakhiri setiap baris.
  '''),
  R('''
  <?php
  echo "hello what can we build now?\\n";
  $year = 2026;
  echo "20 lessons in $year\\n";
  echo 'single quotes keep $year as text', "\\n";
  echo "joined " . "with a dot" . "\\n";
  print "print works too\\n";
  '''),
  M('''
  `.` joins strings, and `echo` also accepts several values separated by commas. In a web page, the text outside `<?php … ?>` is sent to the browser as it is, which is how PHP mixes HTML and code; a file that is only code usually leaves out the closing `?>`.

  ## Comments and parse errors

  `//` and `#` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a function is a doc comment that editors read. Before running, PHP **parses** the whole file. A syntax mistake stops it with a *Parse error* naming the file and line, and nothing runs, not even the lines before the mistake.
  ''', '''
  `.` menggabungkan string, dan `echo` juga menerima beberapa nilai yang dipisah koma. Di halaman web, teks di luar `<?php … ?>` dikirim ke browser apa adanya, begitulah PHP mencampur HTML dan kode; file yang isinya hanya kode biasanya tidak memakai penutup `?>`.

  ## Komentar dan parse error

  Komentar `//` dan `#` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `/** … */` di atas fungsi adalah komentar dokumentasi yang dibaca editor. Sebelum berjalan, PHP **mem-parse** seluruh file. Kesalahan sintaks menghentikannya dengan *Parse error* yang menyebut file dan barisnya, dan tidak ada yang berjalan, bahkan baris-baris sebelum kesalahan itu.
  '''),
  R('''
  <?php
  /** Adds 11% tax to a price in rupiah. */
  function withTax(int $price): int
  {
      return $price + intdiv($price * 11, 100); // whole rupiah
  }

  echo "start\\n";
  echo withTax(12500) . "\\n"
  echo "done\\n";
  '''),
  M('''
  The missing `;` after the second `echo` is only noticed at the next line, so the message points at line 10. Read the line it names **and the one before it**.

  ## Errors while running

  Other mistakes only show up while the script runs: dividing by zero, calling a function that does not exist, passing a string where a function declared `int`. PHP reports them by **throwing an error**. If nothing catches it (lesson 13), the script stops with *Fatal error: Uncaught …*, the error's type, message, file and line. Output printed before that point stays.
  ''', '''
  `;` yang hilang setelah `echo` kedua baru disadari di baris berikutnya, jadi pesannya menunjuk ke baris 10. Baca baris yang disebut **dan baris sebelumnya**.

  ## Error saat berjalan

  Kesalahan lain baru muncul ketika skrip berjalan: membagi dengan nol, memanggil fungsi yang tidak ada, mengirim string ke fungsi yang dideklarasikan menerima `int`. PHP melaporkannya dengan **melempar error**. Jika tidak ada yang menangkapnya (pelajaran 13), skrip berhenti dengan *Fatal error: Uncaught …*, tipe error, pesannya, file, dan barisnya. Output yang sudah tercetak sebelum titik itu tetap ada.
  '''),
  R('''
  <?php
  $prices = [12500, 5000, 0];
  foreach ($prices as $p) {
      echo "per item: " . intdiv(100000, $p) . "\\n";
  }
  echo "never printed\\n";
  '''),
  M('''
  The first two lines are printed, then `intdiv(100000, 0)` throws a `DivisionByZeroError` and the script stops. The message names the error class, which is what you would catch to handle it.

  ## How to read this course

  Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.
  ''', '''
  Dua baris pertama tercetak, lalu `intdiv(100000, 0)` melempar `DivisionByZeroError` dan skrip berhenti. Pesannya menyebut nama class error-nya, yang itulah yang akan kamu tangkap untuk menanganinya.

  ## Cara membaca kursus ini

  Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.
  '''),
], [
  Q(('What does `echo "Total: $n\\n";` print when `$n` is 5?', 'Apa yang dicetak `echo "Total: $n\\n";` ketika `$n` bernilai 5?'),
    [('`Total: 5` and a newline', '`Total: 5` dan baris baru'), ('`Total: $n`', '`Total: $n`'), ('An error', 'Error')], 0,
    ('Double quotes interpolate variables; single quotes do not.', 'Kutip ganda menyisipkan variabel; kutip tunggal tidak.')),
  Q(('Which operator joins two strings?', 'Operator mana yang menggabungkan dua string?'),
    [('`.`', '`.`'), ('`+`', '`+`'), ('`&`', '`&`')], 0,
    ('`+` adds numbers.', '`+` menjumlahkan bilangan.')),
  Q(('A file has a syntax error on line 20. Do lines 1 to 19 run?', 'Sebuah file punya kesalahan sintaks di baris 20. Apakah baris 1 sampai 19 berjalan?'),
    [('No, the whole file is parsed first', 'Tidak, seluruh file di-parse lebih dulu'), ('Yes', 'Ya'), ('Only the echo lines', 'Hanya baris echo')], 0,
    ('Errors found while running are different: earlier output stays.', 'Error yang ditemukan saat berjalan berbeda: output sebelumnya tetap ada.')),
  Q(('What happens when an error is thrown and nothing catches it?', 'Apa yang terjadi ketika error dilempar dan tidak ada yang menangkapnya?'),
    [('The script stops with "Fatal error: Uncaught …"', 'Skrip berhenti dengan "Fatal error: Uncaught …"'), ('PHP skips that line', 'PHP melewati baris itu'), ('It prints null', 'Ia mencetak null')], 0,
    ('Lesson 13 shows try and catch.', 'Pelajaran 13 menunjukkan try dan catch.')),
])

lesson(L, 'variables', ('Variables and types', 'Variabel dan tipe'),
  ('Variables with $, the scalar types int, float, string and bool, null, var_dump and get_debug_type, constants, type juggling, and strict_types.',
   'Variabel dengan $, tipe skalar int, float, string, dan bool, null, var_dump dan get_debug_type, konstanta, type juggling, dan strict_types.'),
  20, [
  M('''
  ## Variables

  A variable is created by assigning to it: `$count = 3;`. Names start with `$` and are case-sensitive (`$name` and `$Name` are different). PHP is **dynamically typed**: the value has a type, the variable does not, so the same variable can hold a number now and a string later. `var_dump` shows a value with its type, which is the quickest way to see what you really have.
  ''', '''
  ## Variabel

  Variabel dibuat dengan memberinya nilai: `$count = 3;`. Nama diawali `$` dan membedakan huruf besar/kecil (`$name` dan `$Name` berbeda). PHP **bertipe dinamis**: nilainya punya tipe, variabelnya tidak, jadi variabel yang sama bisa menyimpan bilangan sekarang dan string nanti. `var_dump` menampilkan nilai beserta tipenya, cara tercepat untuk melihat apa yang sebenarnya kamu pegang.
  '''),
  R('''
  <?php
  $count = 3;
  $price = 12500.50;
  $name = "Sari";
  $active = true;
  $nothing = null;
  var_dump($count, $price, $name, $active, $nothing);
  echo get_debug_type($count), " ", get_debug_type($price), "\\n";

  $count = "three"; // allowed: the variable now holds a string
  echo get_debug_type($count), "\\n";
  $big = PHP_INT_MAX;
  var_dump($big, $big + 1); // past the largest int, PHP switches to float
  '''),
  M('''
  PHP has four scalar types: `int` (64-bit on modern systems), `float` (a double-precision number), `string` and `bool`, plus `null` for "no value". Arrays and objects come in later lessons. When an `int` would overflow, PHP silently turns it into a `float`, which loses precision for very large numbers.

  ## Constants

  `const NAME = value;` declares a constant at the top level or inside a class; `define('NAME', value)` does the same at run time. Constants have no `$` and cannot be reassigned. PHP also ships many, such as `PHP_INT_MAX`, `PHP_EOL` and `M_PI`.
  ''', '''
  PHP punya empat tipe skalar: `int` (64-bit di sistem modern), `float` (bilangan presisi ganda), `string`, dan `bool`, ditambah `null` untuk "tidak ada nilai". Array dan objek dibahas di pelajaran berikutnya. Ketika `int` akan meluap, PHP diam-diam mengubahnya menjadi `float`, yang kehilangan presisi untuk bilangan yang sangat besar.

  ## Konstanta

  `const NAMA = nilai;` mendeklarasikan konstanta di tingkat atas atau di dalam class; `define('NAMA', nilai)` melakukan hal yang sama saat berjalan. Konstanta tidak memakai `$` dan tidak bisa diberi nilai baru. PHP juga menyediakan banyak konstanta, seperti `PHP_INT_MAX`, `PHP_EOL`, dan `M_PI`.
  '''),
  R('''
  <?php
  const TAX_RATE = 0.11;
  const SHOP = "Warung Sari";
  define('MAX_ITEMS', 50);

  $subtotal = 40000;
  $tax = $subtotal * TAX_RATE;
  echo SHOP, ": tax ", $tax, ", limit ", MAX_ITEMS, PHP_EOL;
  echo "pi is about ", round(M_PI, 4), PHP_EOL;
  '''),
  M('''
  ## Type juggling and strict types

  PHP converts values automatically when an operation needs another type: `"5" + 3` is `8`, `"5" . 3` is `"53"`, and in a condition `0`, `""`, `"0"`, `[]` and `null` count as `false`. Explicit casts such as `(int)` and `(string)` make the conversion visible. Functions can declare parameter and return types; by default PHP converts arguments to fit them, but `declare(strict_types=1);` as the first statement of a file makes a wrong type an error instead.
  ''', '''
  ## Type juggling dan strict types

  PHP mengubah nilai secara otomatis ketika sebuah operasi butuh tipe lain: `"5" + 3` hasilnya `8`, `"5" . 3` hasilnya `"53"`, dan di dalam kondisi `0`, `""`, `"0"`, `[]`, serta `null` dianggap `false`. Cast eksplisit seperti `(int)` dan `(string)` membuat konversinya terlihat. Fungsi bisa mendeklarasikan tipe parameter dan tipe kembalian; secara bawaan PHP mengubah argumen agar cocok, tetapi `declare(strict_types=1);` sebagai pernyataan pertama file membuat tipe yang salah menjadi error.
  '''),
  R('''
  <?php
  var_dump("5" + 3, "5" . 3, (int) "42abc", (int) 7.9, (string) 3.0, (bool) "0", (bool) "false");
  $qty = "3";
  if ($qty) {
      echo "a non-empty string is truthy\\n";
  }
  echo intdiv(7, 2), " ", 7 / 2, "\\n";
  '''),
  R('''
  <?php
  declare(strict_types=1);

  function total(int $price, int $qty): int
  {
      return $price * $qty;
  }

  echo total(12500, 3), "\\n";
  echo total(12500, "3"), "\\n"; // a string is refused under strict_types
  '''),
  M('''
  Without `strict_types`, the second call would quietly convert `"3"` to `3`. With it, mistakes surface at the call that made them. Most modern PHP projects put `declare(strict_types=1);` at the top of every file.
  ''', '''
  Tanpa `strict_types`, panggilan kedua akan diam-diam mengubah `"3"` menjadi `3`. Dengan itu, kesalahan muncul di panggilan yang membuatnya. Kebanyakan proyek PHP modern menaruh `declare(strict_types=1);` di awal setiap file.
  '''),
], [
  Q(('What does `var_dump("5" + 3);` show?', 'Apa yang ditampilkan `var_dump("5" + 3);`?'),
    [('int(8)', 'int(8)'), ('string(2) "53"', 'string(2) "53"'), ('An error', 'Error')], 0,
    ('`+` converts the numeric string to a number; `.` would join.', '`+` mengubah string numerik menjadi bilangan; `.` akan menggabungkan.')),
  Q(('Which value is truthy?', 'Nilai mana yang dianggap benar (truthy)?'),
    [('`"false"`', '`"false"`'), ('`"0"`', '`"0"`'), ('`0.0`', '`0.0`')], 0,
    ('Only "" and "0" are falsy strings.', 'Hanya "" dan "0" string yang dianggap salah.')),
  Q(('How do you declare a constant?', 'Bagaimana mendeklarasikan konstanta?'),
    [('`const TAX = 0.11;`', '`const TAX = 0.11;`'), ('`$TAX = 0.11;`', '`$TAX = 0.11;`'), ('`final $TAX = 0.11;`', '`final $TAX = 0.11;`')], 0,
    ('define() also works.', 'define() juga bisa.')),
  Q(('What does `declare(strict_types=1);` change?', 'Apa yang diubah `declare(strict_types=1);`?'),
    [('Wrong argument types throw a TypeError instead of being converted', 'Tipe argumen yang salah melempar TypeError alih-alih diubah'), ('All variables need types', 'Semua variabel butuh tipe'), ('Nothing at run time', 'Tidak ada saat berjalan')], 0,
    ('It applies to calls made from that file.', 'Ia berlaku untuk panggilan yang dibuat dari file itu.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic with /, intdiv, % and **, == versus ===, the spaceship operator, logical operators, the null coalescing ??, ternaries, and assignment shortcuts.',
   'Aritmetika dengan /, intdiv, %, dan **, == dibanding ===, operator spaceship, operator logika, null coalescing ??, ternary, dan singkatan assignment.'),
  20, [
  M('''
  ## Arithmetic

  `+ - *` work as usual. `/` always gives an exact result, which is a `float` when the division is not whole; `intdiv` gives the whole quotient and `%` the remainder, which takes the sign of the left side. `**` is power. `fdiv` divides floats and returns `INF` instead of failing on zero.
  ''', '''
  ## Aritmetika

  `+ - *` bekerja seperti biasa. `/` selalu memberi hasil yang tepat, yang berupa `float` ketika pembagiannya tidak bulat; `intdiv` memberi hasil bagi bulat dan `%` sisanya, yang mengikuti tanda sisi kiri. `**` adalah pangkat. `fdiv` membagi float dan mengembalikan `INF` alih-alih gagal pada nol.
  '''),
  R('''
  <?php
  echo 7 + 2, " ", 7 - 2, " ", 7 * 2, "\\n";
  echo 6 / 3, " ", 7 / 2, " ", intdiv(7, 2), " ", 7 % 2, " ", -7 % 2, "\\n";
  echo 2 ** 10, " ", 2 ** -1, " ", fdiv(1, 0), "\\n";
  var_dump(6 / 3, 0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-9);
  $seconds = 3725;
  printf("%d:%02d:%02d\\n", intdiv($seconds, 3600), intdiv($seconds % 3600, 60), $seconds % 60);
  '''),
  M('''
  `6 / 3` is the `int` `2`, but `7 / 2` is the `float` `3.5`. Floats cannot store most decimal fractions exactly, so compare them with a tolerance, and keep money in whole rupiah (`int`) when you can.

  ## Comparison: == and ===

  `==` compares **after converting** types; `===` is true only when type **and** value match. PHP 8 made `==` safer (a number and a non-numeric string are compared as strings), but `===` is still the default choice. `<=>`, the spaceship operator, returns -1, 0 or 1 and is what sorting callbacks need.
  ''', '''
  `6 / 3` adalah `int` `2`, tetapi `7 / 2` adalah `float` `3.5`. Float tidak bisa menyimpan sebagian besar pecahan desimal secara tepat, jadi bandingkan dengan toleransi, dan simpan uang dalam rupiah bulat (`int`) jika bisa.

  ## Perbandingan: == dan ===

  `==` membandingkan **setelah mengubah** tipe; `===` bernilai true hanya jika tipe **dan** nilainya sama. PHP 8 membuat `==` lebih aman (bilangan dan string non-numerik dibandingkan sebagai string), tetapi `===` tetap menjadi pilihan utama. `<=>`, operator spaceship, mengembalikan -1, 0, atau 1 dan itulah yang dibutuhkan callback pengurutan.
  '''),
  R('''
  <?php
  var_dump(5 == "5", 5 === "5", 0 == "", null == false, "abc" == 0, "1e3" == "1000");
  echo 1 <=> 2, " ", 2 <=> 2, " ", "b" <=> "a", "\\n";
  $age = 20;
  $member = false;
  var_dump($age >= 18 && !$member, $age < 13 || $member);
  '''),
  M('''
  `"1e3" == "1000"` is `true` because both strings look numeric and are compared as numbers; `===` would say `false`. Use `&&`, `||` and `!` for logic. PHP also has `and` and `or`, but they bind more loosely than `=`, so `$ok = true and false;` sets `$ok` to `true`. Stick to the symbols.

  ## Null coalescing, ternary and shortcuts

  `$a ?? $b` gives `$a` unless it is `null` or not set, without a warning. `$cond ? $x : $y` picks a value, and `$a ?: $b` gives `$a` if it is truthy. `+=`, `-=`, `*=`, `.=` (append text) and `??=` (assign only if null) update a variable in place.
  ''', '''
  `"1e3" == "1000"` bernilai `true` karena kedua string tampak numerik dan dibandingkan sebagai bilangan; `===` akan bilang `false`. Pakai `&&`, `||`, dan `!` untuk logika. PHP juga punya `and` dan `or`, tetapi keduanya mengikat lebih longgar daripada `=`, jadi `$ok = true and false;` membuat `$ok` bernilai `true`. Tetaplah memakai simbolnya.

  ## Null coalescing, ternary, dan singkatan

  `$a ?? $b` memberi `$a` kecuali nilainya `null` atau belum diatur, tanpa warning. `$kondisi ? $x : $y` memilih sebuah nilai, dan `$a ?: $b` memberi `$a` jika nilainya truthy. `+=`, `-=`, `*=`, `.=` (menambah teks), dan `??=` (memberi nilai hanya jika null) memperbarui variabel di tempat.
  '''),
  R('''
  <?php
  $settings = ['theme' => 'dark'];
  $theme = $settings['theme'] ?? 'light';
  $lang = $settings['lang'] ?? 'id';
  echo "$theme $lang\\n";

  $stock = 0;
  echo $stock > 0 ? "in stock" : "sold out", "\\n";
  $nickname = "";
  echo $nickname ?: "guest", "\\n";

  $total = 10000;
  $total += 2500;
  $total *= 2;
  $log = "start";
  $log .= ", paid";
  $settings['lang'] ??= 'en';
  echo "$total $log {$settings['lang']}\\n";
  $i = 5;
  echo $i++, " ", $i, " ", ++$i, "\\n";
  '''),
], [
  Q(('What is `7 / 2` in PHP?', 'Berapa `7 / 2` di PHP?'),
    [('3.5', '3.5'), ('3', '3'), ('4', '4')], 0,
    ('intdiv(7, 2) gives 3.', 'intdiv(7, 2) memberi 3.')),
  Q(('What is `5 === "5"`?', 'Berapa `5 === "5"`?'),
    [('false', 'false'), ('true', 'true'), ('An error', 'Error')], 0,
    ('=== also compares types; == would say true.', '=== juga membandingkan tipe; == akan bilang true.')),
  Q(('What does `$x ?? "none"` give when `$x` was never set?', 'Apa hasil `$x ?? "none"` ketika `$x` belum pernah diatur?'),
    [('"none", without a warning', '"none", tanpa warning'), ('null', 'null'), ('A warning and ""', 'Warning dan ""')], 0,
    ('?? checks for null or unset.', '?? memeriksa null atau belum diatur.')),
  Q(('What does `1 <=> 2` return?', 'Apa yang dikembalikan `1 <=> 2`?'),
    [('-1', '-1'), ('1', '1'), ('false', 'false')], 0,
    ('It returns -1, 0 or 1.', 'Ia mengembalikan -1, 0, atau 1.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Single and double quotes, interpolation with braces, heredoc, string functions, explode and implode, sprintf, multibyte text with mb_ functions, and str_contains.',
   'Kutip tunggal dan ganda, interpolasi dengan kurung kurawal, heredoc, fungsi string, explode dan implode, sprintf, teks multibyte dengan fungsi mb_, dan str_contains.'),
  25, [
  M('''
  ## Writing strings

  Single quotes take text literally (only `\\'` and `\\\\` are special). Double quotes understand escapes such as `\\n` and `\\t` and insert variables; braces mark the end of the expression, which is needed for array keys and object properties: `"{$user['name']}"`. A **heredoc** (`<<<TXT … TXT;`) is a multi-line double-quoted string, and a **nowdoc** (`<<<'TXT'`) is its literal version.
  ''', '''
  ## Menulis string

  Kutip tunggal mengambil teks apa adanya (hanya `\\'` dan `\\\\` yang istimewa). Kutip ganda memahami escape seperti `\\n` dan `\\t` dan menyisipkan variabel; kurung kurawal menandai akhir ekspresi, yang dibutuhkan untuk key array dan property objek: `"{$user['name']}"`. **Heredoc** (`<<<TXT … TXT;`) adalah string berkutip ganda banyak baris, dan **nowdoc** (`<<<'TXT'`) adalah versi apa adanya.
  '''),
  R('''
  <?php
  $user = ['name' => 'Sari', 'city' => 'Bandung'];
  $items = 3;
  echo 'literal: $items\\n', "\\n";
  echo "{$user['name']} from {$user['city']} has $items items\\n";
  echo "tab:\\tend\\n";

  $total = 37500;
  echo <<<TXT
      Receipt for {$user['name']}
      Items: $items
      Total: Rp$total

      TXT;
  echo <<<'RAW'
      nowdoc keeps $items as text
      RAW;
  echo "\\n";
  '''),
  M('''
  The indentation before the closing `TXT;` is removed from every line, so heredocs can be indented with the code.

  ## Working with text

  Strings are values: functions return new strings and leave the original unchanged. `strlen` counts bytes; `strtoupper`, `ucfirst` and `ucwords` change case; `trim` removes spaces at both ends; `str_contains`, `str_starts_with` and `str_ends_with` answer yes/no questions; `strpos` finds a position (or `false`); `substr` cuts; `str_replace` replaces; and `explode`/`implode` split and join.
  ''', '''
  Indentasi sebelum penutup `TXT;` dibuang dari setiap baris, jadi heredoc bisa diberi indentasi bersama kodenya.

  ## Mengolah teks

  String adalah nilai: fungsi mengembalikan string baru dan membiarkan aslinya tidak berubah. `strlen` menghitung byte; `strtoupper`, `ucfirst`, dan `ucwords` mengubah huruf besar/kecil; `trim` membuang spasi di kedua ujung; `str_contains`, `str_starts_with`, dan `str_ends_with` menjawab pertanyaan ya/tidak; `strpos` mencari posisi (atau `false`); `substr` memotong; `str_replace` mengganti; dan `explode`/`implode` memecah dan menggabungkan.
  '''),
  R('''
  <?php
  $s = "  budi santoso  ";
  $name = trim($s);
  echo strlen($s), " ", strlen($name), "\\n";
  echo strtoupper($name), " | ", ucwords($name), " | ", ucfirst($name), "\\n";
  var_dump(str_contains($name, "san"), str_starts_with($name, "budi"), strpos($name, "x"));
  echo substr($name, 0, 4), " ", substr($name, -7), " ", $name[0], $name[-1], "\\n";
  echo str_replace("budi", "Budi", $name), " ", str_repeat("-", 5), " ", strrev("abc"), "\\n";

  $csv = "rice,eggs,,tea";
  $parts = explode(",", $csv);
  echo count($parts), ": ", implode(" | ", $parts), "\\n";
  $clean = array_filter($parts, fn($p) => $p !== "");
  echo implode(", ", $clean), "\\n";
  '''),
  M('''
  `strpos` returns `false` when nothing is found, and `0` when the match is at the start, so always compare it with `=== false`; `str_contains` avoids the trap. Negative positions count from the end.

  ## Formatting and multibyte text

  `sprintf` builds a formatted string (`printf` prints it): `%d` integers, `%.2f` floats with two decimals, `%5s` right-aligned in 5 columns, `%-5s` left-aligned, `%05d` zero-padded. `number_format` adds thousands separators. PHP strings are **bytes**, so a letter like `é` takes two; the `mb_` functions (`mb_strlen`, `mb_strtoupper`, `mb_substr`) count and change characters instead.
  ''', '''
  `strpos` mengembalikan `false` ketika tidak ada yang ditemukan, dan `0` ketika kecocokannya di awal, jadi selalu bandingkan dengan `=== false`; `str_contains` menghindari jebakan itu. Posisi negatif dihitung dari belakang.

  ## Format dan teks multibyte

  `sprintf` membangun string berformat (`printf` mencetaknya): `%d` bilangan bulat, `%.2f` float dengan dua desimal, `%5s` rata kanan dalam 5 kolom, `%-5s` rata kiri, `%05d` diisi nol. `number_format` menambahkan pemisah ribuan. String PHP adalah **byte**, jadi huruf seperti `é` memakan dua; fungsi `mb_` (`mb_strlen`, `mb_strtoupper`, `mb_substr`) menghitung dan mengubah karakter.
  '''),
  R('''
  <?php
  $item = "Kopi";
  $price = 18500;
  printf("[%-8s][%8s][%05d][%.2f]\\n", $item, $item, 42, 3.14159);
  $line = sprintf("%s x%d = Rp%s", $item, 3, number_format($price * 3, 0, ",", "."));
  echo $line, "\\n";

  $city = "Café Medan";
  echo strlen($city), " ", mb_strlen($city), "\\n";
  echo strtoupper($city), " | ", mb_strtoupper($city), "\\n";
  echo mb_substr($city, 0, 4), "\\n";
  '''),
  M('''
  `strtoupper` only changes ASCII letters, so `é` stays lower case; `mb_strtoupper` handles it. Use the `mb_` versions whenever text can contain letters beyond A to Z, such as names and addresses.
  ''', '''
  `strtoupper` hanya mengubah huruf ASCII, jadi `é` tetap kecil; `mb_strtoupper` menanganinya. Pakai versi `mb_` setiap kali teks bisa berisi huruf di luar A sampai Z, seperti nama dan alamat.
  '''),
], [
  Q(('What does `echo \'$x\';` print?', 'Apa yang dicetak `echo \'$x\';`?'),
    [('`$x` literally', '`$x` apa adanya'), ('The value of $x', 'Nilai $x'), ('Nothing', 'Tidak ada')], 0,
    ('Single quotes do not interpolate.', 'Kutip tunggal tidak menyisipkan.')),
  Q(('Why compare `strpos($s, "a") === false` instead of `!strpos(...)`?', 'Mengapa membandingkan `strpos($s, "a") === false` alih-alih `!strpos(...)`?'),
    [('A match at position 0 is falsy', 'Kecocokan di posisi 0 dianggap salah'), ('It is faster', 'Lebih cepat'), ('strpos returns a string', 'strpos mengembalikan string')], 0,
    ('str_contains avoids it.', 'str_contains menghindarinya.')),
  Q(('What does `explode(",", "a,b")` return?', 'Apa yang dikembalikan `explode(",", "a,b")`?'),
    [('The array ["a", "b"]', 'Array ["a", "b"]'), ('The string "a b"', 'String "a b"'), ('2', '2')], 0,
    ('implode joins an array back.', 'implode menggabungkan array kembali.')),
  Q(('What is `strlen("é")`?', 'Berapa `strlen("é")`?'),
    [('2', '2'), ('1', '1'), ('0', '0')], 0,
    ('mb_strlen counts characters: 1.', 'mb_strlen menghitung karakter: 1.')),
])
