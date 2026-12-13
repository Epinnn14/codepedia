import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'php'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading lines with fgets(STDIN) and readline, splitting and converting input safely, filter_var and is_numeric, printf alignment, STDERR, and building output with implode.',
   'Membaca baris dengan fgets(STDIN) dan readline, memecah dan mengubah input dengan aman, filter_var dan is_numeric, perataan printf, STDERR, dan menyusun output dengan implode.'),
  20, [
  M('''
  ## Reading input

  A command-line PHP script reads standard input through the `STDIN` stream. `fgets(STDIN)` returns the next line **including** its newline, or `false` at the end of input, so `while (($line = fgets(STDIN)) !== false)` reads every line; `rtrim($line, "\\n")` or `trim` removes the newline. `readline()` returns one line without the newline. In a web request, input comes from `$_GET`, `$_POST` and the request body instead, but the parsing ideas are the same.
  ''', '''
  ## Membaca input

  Skrip PHP baris perintah membaca standard input lewat stream `STDIN`. `fgets(STDIN)` mengembalikan baris berikutnya **beserta** karakter baris barunya, atau `false` di akhir input, jadi `while (($line = fgets(STDIN)) !== false)` membaca setiap baris; `rtrim($line, "\\n")` atau `trim` membuang baris barunya. `readline()` mengembalikan satu baris tanpa baris baru. Di permintaan web, input datang dari `$_GET`, `$_POST`, dan body permintaan, tetapi gagasan parsing-nya sama.
  '''),
  R('''
  <?php
  $first = readline();
  [$name, $age] = explode(" ", $first);
  echo "$name will be ", (int) $age + 1, " next year\\n";

  while (($line = fgets(STDIN)) !== false) {
      $numbers = array_map('floatval', explode(" ", trim($line)));
      echo "sum ", array_sum($numbers), "\\n";
  }
  ''', stdin='Sari 24\n1.5 2.25\n3 x\n'),
  M('''
  `[$name, $age] = …` unpacks an array into variables. The last line shows the danger of converting blindly: `floatval("x")` is `0`, so `3 x` sums to `3` without any warning.

  ## Validating numbers

  `is_numeric` tells whether a string looks like a number (it accepts `" 5"`, `"1e3"` and `"-2.5"`). `filter_var($s, FILTER_VALIDATE_INT)` is stricter: it returns the integer or `false`. For full control, `ctype_digit` checks that every character is a digit. Check first, then convert, and report bad lines instead of guessing.
  ''', '''
  `[$name, $age] = …` membongkar array ke beberapa variabel. Baris terakhir menunjukkan bahayanya mengubah tanpa memeriksa: `floatval("x")` bernilai `0`, jadi `3 x` dijumlahkan menjadi `3` tanpa peringatan apa pun.

  ## Memvalidasi bilangan

  `is_numeric` memberi tahu apakah sebuah string tampak seperti bilangan (ia menerima `" 5"`, `"1e3"`, dan `"-2.5"`). `filter_var($s, FILTER_VALIDATE_INT)` lebih ketat: ia mengembalikan bilangan bulatnya atau `false`. Untuk kendali penuh, `ctype_digit` memeriksa bahwa setiap karakter adalah angka. Periksa dulu, baru ubah, dan laporkan baris yang buruk alih-alih menebak.
  '''),
  R('''
  <?php
  $n = 0;
  $sum = 0;
  while (($line = fgets(STDIN)) !== false) {
      $n++;
      $text = rtrim($line, "\\n");
      if ($text === "") {
          echo "$n: empty\\n";
          continue;
      }
      $value = filter_var($text, FILTER_VALIDATE_INT);
      if ($value === false) {
          echo "$n: bad \\"$text\\"\\n";
          continue;
      }
      $sum += $value;
      echo "$n: ok $value\\n";
  }
  echo "sum $sum\\n";
  var_dump(is_numeric(" 5"), is_numeric("1e3"), ctype_digit("12"), ctype_digit("-1"));
  ''', stdin='21\n12abc\n\n-4\n'),
  M('''
  ## Writing output

  `echo` and `print` write to standard output. `printf` formats while it prints: a number after `%` is the width, `-` left-aligns, and `.2f` fixes two decimals. Diagnostics belong on standard error, which `fwrite(STDERR, …)` writes to; when output is redirected to a file, error messages still reach the screen. For long output, collect the lines in an array and `implode` them once.
  ''', '''
  ## Menulis output

  `echo` dan `print` menulis ke standard output. `printf` memformat sambil mencetak: bilangan setelah `%` adalah lebarnya, `-` meratakan ke kiri, dan `.2f` menetapkan dua desimal. Pesan diagnosis tempatnya di standard error, yang ditulis oleh `fwrite(STDERR, …)`; ketika output dialihkan ke file, pesan error tetap muncul di layar. Untuk output panjang, kumpulkan baris dalam array lalu `implode` sekali.
  '''),
  R('''
  <?php
  $items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]];
  $grand = 0;
  $rows = [];
  foreach ($items as [$name, $qty, $price]) {
      $total = $qty * $price;
      $grand += $total;
      $rows[] = sprintf("%-8s%3d %8d", $name, $qty, $total);
  }
  echo implode("\\n", $rows), "\\n";
  echo str_repeat("-", 20), "\\n";
  printf("%-12s%8d\\n", "TOTAL", $grand);
  fwrite(STDERR, "report printed\\n");
  '''),
], [
  Q(('What does `fgets(STDIN)` return at the end of input?', 'Apa yang dikembalikan `fgets(STDIN)` di akhir input?'),
    [('false', 'false'), ('An empty string', 'String kosong'), ('null', 'null')], 0,
    ('An empty line returns "\\n".', 'Baris kosong mengembalikan "\\n".')),
  Q(('What is `filter_var("12abc", FILTER_VALIDATE_INT)`?', 'Berapa `filter_var("12abc", FILTER_VALIDATE_INT)`?'),
    [('false', 'false'), ('12', '12'), ('0', '0')], 0,
    ('(int) "12abc" would quietly give 12.', '(int) "12abc" akan diam-diam memberi 12.')),
  Q(('In `printf("%-8s", $x)`, what does `-` do?', 'Pada `printf("%-8s", $x)`, apa yang dilakukan `-`?'),
    [('Left-aligns in 8 columns', 'Meratakan ke kiri dalam 8 kolom'), ('Prints a minus sign', 'Mencetak tanda minus'), ('Trims 8 characters', 'Memangkas 8 karakter')], 0,
    ('Without it, values are right-aligned.', 'Tanpanya, nilai diratakan ke kanan.')),
  Q(('Where should error messages for the user go?', 'Ke mana pesan error untuk pengguna sebaiknya ditulis?'),
    [('STDERR', 'STDERR'), ('STDOUT', 'STDOUT'), ('A comment', 'Komentar')], 0,
    ('They stay visible when output is redirected.', 'Pesannya tetap terlihat ketika output dialihkan.')),
])

lesson(L, 'conditionals', ('Conditionals', 'Percabangan'),
  ('if, elseif and else, truthiness, comparing with ===, match expressions, the classic switch, and guard clauses.',
   'if, elseif, dan else, nilai truthy, membandingkan dengan ===, ekspresi match, switch klasik, dan guard clause.'),
  20, [
  M('''
  ## if, elseif, else

  `if (condition) { … }` runs a block when the condition is truthy; `elseif` and `else` add more branches, tried from top to bottom. Remember the falsy values from lesson 2 (`0`, `""`, `"0"`, `[]`, `null`): `if ($count)` is false for 0, which is usually what you want, but `if ($input)` is also false for the string `"0"`. When it matters, compare explicitly with `===`.
  ''', '''
  ## if, elseif, else

  `if (kondisi) { … }` menjalankan sebuah blok ketika kondisinya truthy; `elseif` dan `else` menambahkan cabang lain, yang dicoba dari atas ke bawah. Ingat nilai falsy dari pelajaran 2 (`0`, `""`, `"0"`, `[]`, `null`): `if ($count)` bernilai false untuk 0, yang biasanya memang diinginkan, tetapi `if ($input)` juga false untuk string `"0"`. Ketika hal itu penting, bandingkan secara eksplisit dengan `===`.
  '''),
  R('''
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

  echo shippingFee(0.5, false), " ", shippingFee(2.3, false), " ", shippingFee(9.5, true), "\\n";

  $input = "0";
  echo $input ? "has text" : "looks empty", " / ", $input !== "" ? "has text" : "empty", "\\n";
  '''),
  M('''
  Returning from each branch keeps the function flat: once a case is handled, nothing below runs.

  ## match

  `match` is an expression that picks a value. It compares with `===`, one arm can list several values, there is no fall-through, and when nothing matches and there is no `default`, it throws an `UnhandledMatchError` rather than quietly returning `null`. `match (true)` turns it into a chain of conditions.
  ''', '''
  Mengembalikan nilai dari setiap cabang menjaga fungsinya tetap datar: begitu sebuah kasus ditangani, tidak ada yang berjalan di bawahnya.

  ## match

  `match` adalah ekspresi yang memilih sebuah nilai. Ia membandingkan dengan `===`, satu cabang boleh berisi beberapa nilai, tidak ada fall-through, dan ketika tidak ada yang cocok dan tidak ada `default`, ia melempar `UnhandledMatchError` alih-alih diam-diam mengembalikan `null`. `match (true)` mengubahnya menjadi rantai kondisi.
  '''),
  R('''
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

  echo dayType('sat'), " ", dayType('tue'), "\\n";
  foreach ([90, 70, 54, 101] as $s) {
      echo "$s:", grade($s), " ";
  }
  echo "\\n";
  echo match ("1") { 1 => "int one", "1" => "string one" }, "\\n";
  echo dayType('holiday'), "\\n";
  '''),
  M('''
  `match ("1")` picks the `"1"` arm because it compares strictly. The last call has no matching arm, so it throws, which is better than a silent wrong answer.

  ## switch

  Older code uses `switch`. It compares with `==` (loose), and each `case` needs a `break`, otherwise execution **falls through** into the next case. That fall-through is sometimes used on purpose to share code between cases, but forgetting a `break` is a classic bug, so prefer `match` for picking values.
  ''', '''
  `match ("1")` memilih cabang `"1"` karena perbandingannya ketat. Panggilan terakhir tidak punya cabang yang cocok, jadi ia melempar error, yang lebih baik daripada jawaban salah yang diam-diam.

  ## switch

  Kode lama memakai `switch`. Ia membandingkan dengan `==` (longgar), dan setiap `case` butuh `break`, kalau tidak eksekusi **jatuh** ke case berikutnya. Fall-through itu kadang dipakai dengan sengaja untuk berbagi kode antar case, tetapi lupa `break` adalah bug klasik, jadi utamakan `match` untuk memilih nilai.
  '''),
  R('''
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
      echo "$op => ", describe($op), "\\n";
  }
  '''),
], [
  Q(('How does `match` compare values?', 'Bagaimana `match` membandingkan nilai?'),
    [('With ===', 'Dengan ==='), ('With ==', 'Dengan =='), ('By type only', 'Hanya berdasarkan tipe')], 0,
    ('switch uses ==.', 'switch memakai ==.')),
  Q(('What happens when no `match` arm fits and there is no default?', 'Apa yang terjadi ketika tidak ada cabang `match` yang cocok dan tidak ada default?'),
    [('UnhandledMatchError is thrown', 'UnhandledMatchError dilempar'), ('It returns null', 'Mengembalikan null'), ('The first arm is used', 'Cabang pertama dipakai')], 0,
    ('Add default for a fallback.', 'Tambahkan default untuk nilai cadangan.')),
  Q(('What happens in a `switch` case without `break`?', 'Apa yang terjadi di case `switch` tanpa `break`?'),
    [('Execution continues into the next case', 'Eksekusi berlanjut ke case berikutnya'), ('A compile error', 'Error kompilasi'), ('The switch ends', 'switch-nya berakhir')], 0,
    ('Sometimes intended, often a bug.', 'Kadang disengaja, sering kali bug.')),
  Q(('Is the string `"0"` truthy?', 'Apakah string `"0"` dianggap truthy?'),
    [('No, it is falsy', 'Tidak, ia falsy'), ('Yes', 'Ya'), ('Only in match', 'Hanya di match')], 0,
    ('Compare with !== "" when "0" is valid input.', 'Bandingkan dengan !== "" ketika "0" adalah input yang valid.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('for, while and do-while, foreach over arrays with keys and values, break and continue with levels, foreach by reference, and range.',
   'for, while, dan do-while, foreach atas array dengan key dan value, break dan continue dengan tingkat, foreach dengan referensi, dan range.'),
  20, [
  M('''
  ## for, while, do-while

  `for (init; condition; step)` is the counting loop. `while (condition)` repeats while the condition holds and may run zero times; `do { … } while (condition);` always runs at least once. `range(1, 5)` builds the array `[1, 2, 3, 4, 5]` and also takes a step.
  ''', '''
  ## for, while, do-while

  `for (init; kondisi; langkah)` adalah loop penghitung. `while (kondisi)` mengulang selama kondisinya terpenuhi dan bisa berjalan nol kali; `do { … } while (kondisi);` selalu berjalan setidaknya sekali. `range(1, 5)` membangun array `[1, 2, 3, 4, 5]` dan juga bisa menerima langkah.
  '''),
  R('''
  <?php
  for ($i = 1; $i <= 3; $i++) {
      for ($j = 1; $j <= 3; $j++) {
          printf("%4d", $i * $j);
      }
      echo "\\n";
  }

  $n = 27;
  $steps = 0;
  while ($n !== 1) {
      $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
      $steps++;
  }
  echo "collatz steps: $steps\\n";

  $tries = 0;
  do {
      $tries++;
  } while ($tries < 0);
  echo "do-while ran $tries time\\n";
  echo implode(" ", range(10, 0, 3)), "\\n";
  '''),
  M('''
  ## foreach

  `foreach ($array as $value)` visits every element; `foreach ($array as $key => $value)` also gives the key, which matters because PHP arrays are ordered maps (lesson 9). `foreach` works on a **copy** of each value: assigning to `$value` changes nothing. To change the array, loop by reference with `&$value`, and `unset` the reference afterwards, or update `$array[$key]` directly.
  ''', '''
  ## foreach

  `foreach ($array as $value)` mengunjungi setiap elemen; `foreach ($array as $key => $value)` juga memberi key-nya, yang penting karena array PHP adalah map berurutan (pelajaran 9). `foreach` bekerja pada **salinan** setiap nilai: memberi nilai ke `$value` tidak mengubah apa pun. Untuk mengubah array, lakukan loop dengan referensi `&$value`, lalu `unset` referensinya setelahnya, atau perbarui `$array[$key]` secara langsung.
  '''),
  R('''
  <?php
  $prices = ['tea' => 5000, 'cake' => 18000, 'rice' => 12500];
  foreach ($prices as $item => $price) {
      echo "$item costs $price\\n";
  }

  foreach ($prices as $price) {
      $price *= 2; // only the copy changes
  }
  echo implode(",", $prices), "\\n";

  foreach ($prices as &$price) {
      $price = intdiv($price * 110, 100);
  }
  unset($price); // break the reference before $price is reused
  echo implode(",", $prices), "\\n";

  foreach (['a', 'b', 'c'] as $i => $letter) {
      echo "$i:$letter ";
  }
  echo "\\n";
  '''),
  M('''
  Without `unset($price)`, the variable stays a reference to the last element, and a later `foreach ($prices as $price)` would overwrite that element on every pass, a well-known PHP surprise.

  ## break and continue

  `continue` skips to the next iteration and `break` leaves the loop. Both accept a number to act on outer loops: `break 2` leaves two levels at once, which replaces a "found" flag in nested searches.
  ''', '''
  Tanpa `unset($price)`, variabel itu tetap menjadi referensi ke elemen terakhir, dan `foreach ($prices as $price)` berikutnya akan menimpa elemen itu di setiap putaran, kejutan PHP yang terkenal.

  ## break dan continue

  `continue` melompat ke iterasi berikutnya dan `break` keluar dari loop. Keduanya menerima bilangan untuk bertindak pada loop luar: `break 2` keluar dari dua tingkat sekaligus, yang menggantikan penanda "ketemu" di pencarian bersarang.
  '''),
  R('''
  <?php
  $grid = [
      [3, 8, 1],
      [9, 4, 7],
      [2, 6, 5],
  ];
  $target = 4;
  foreach ($grid as $r => $row) {
      foreach ($row as $c => $value) {
          if ($value === $target) {
              echo "found $target at row $r, column $c\\n";
              break 2;
          }
      }
  }

  $odd = [];
  foreach (range(1, 10) as $n) {
      if ($n % 2 === 0) {
          continue;
      }
      if ($n > 7) {
          break;
      }
      $odd[] = $n;
  }
  echo implode(" ", $odd), "\\n";
  '''),
], [
  Q(('Does `$value = 0;` inside `foreach ($a as $value)` change the array?', 'Apakah `$value = 0;` di dalam `foreach ($a as $value)` mengubah array?'),
    [('No, $value is a copy', 'Tidak, $value adalah salinan'), ('Yes', 'Ya'), ('Only for strings', 'Hanya untuk string')], 0,
    ('Use &$value or $a[$key].', 'Pakai &$value atau $a[$key].')),
  Q(('Why `unset($value)` after `foreach ($a as &$value)`?', 'Mengapa `unset($value)` setelah `foreach ($a as &$value)`?'),
    [('It still refers to the last element', 'Ia masih merujuk ke elemen terakhir'), ('To free memory', 'Untuk membebaskan memori'), ('It is required syntax', 'Itu sintaks wajib')], 0,
    ('A later loop would overwrite that element.', 'Loop berikutnya akan menimpa elemen itu.')),
  Q(('What does `break 2` do?', 'Apa yang dilakukan `break 2`?'),
    [('Leaves two nested loops', 'Keluar dari dua loop bersarang'), ('Skips two iterations', 'Melewati dua iterasi'), ('Breaks after 2 seconds', 'Berhenti setelah 2 detik')], 0,
    ('continue 2 also exists.', 'continue 2 juga ada.')),
  Q(('How many times does `do { } while (false);` run its body?', 'Berapa kali `do { } while (false);` menjalankan isinya?'),
    [('Once', 'Sekali'), ('Zero times', 'Nol kali'), ('Forever', 'Selamanya')], 0,
    ('The condition is checked after the body.', 'Kondisinya diperiksa setelah isinya.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Declaring functions with types, default and named arguments, nullable and union types, variadics, passing by value and by reference, static variables, and recursion.',
   'Mendeklarasikan fungsi dengan tipe, argumen bawaan dan bernama, tipe nullable dan union, variadic, pengiriman berdasarkan nilai dan referensi, variabel static, dan rekursi.'),
  25, [
  M('''
  ## Declaring functions

  `function name(Type $param): ReturnType { … }` declares a function; types are optional but make mistakes visible early. Parameters can have defaults, and since PHP 8 callers can pass **named arguments** (`greet(name: "Sari")`), skipping optional ones. `?string` means "string or null", `int|float` is a union type, `void` means no return value, and `...$values` collects any number of arguments into an array.
  ''', '''
  ## Mendeklarasikan fungsi

  `function nama(Tipe $param): TipeKembalian { … }` mendeklarasikan fungsi; tipe bersifat opsional tetapi membuat kesalahan terlihat lebih awal. Parameter bisa punya nilai bawaan, dan sejak PHP 8 pemanggil bisa mengirim **argumen bernama** (`greet(name: "Sari")`), sambil melewati yang opsional. `?string` berarti "string atau null", `int|float` adalah tipe union, `void` berarti tidak ada nilai kembalian, dan `...$values` mengumpulkan berapa pun argumen ke dalam array.
  '''),
  R('''
  <?php
  declare(strict_types=1);

  function greet(string $name, string $greeting = "Hello", ?string $title = null): string
  {
      $who = $title === null ? $name : "$title $name";
      return "$greeting, $who!";
  }

  function average(int|float ...$values): float
  {
      return count($values) === 0 ? 0.0 : array_sum($values) / count($values);
  }

  echo greet("Sari"), "\\n";
  echo greet("Budi", title: "Pak"), "\\n";
  echo greet(greeting: "Hi", name: "Cici"), "\\n";
  echo average(3, 9, 4), " ", average(), " ", average(...[1, 2.5]), "\\n";
  '''),
  M('''
  `...` also works the other way round: `average(...$array)` spreads an array into separate arguments.

  ## By value and by reference

  Arguments are passed **by value**: the function gets a copy, and arrays are copied too (lazily, only when changed). An `&` before the parameter passes **by reference**, so the function changes the caller's variable. Objects behave differently because a variable holds a handle to the object (lesson 17). Prefer returning a new value; reach for `&` when a built-in function does (`sort`, `preg_match`).
  ''', '''
  `...` juga bekerja ke arah sebaliknya: `average(...$array)` menyebarkan array menjadi argumen-argumen terpisah.

  ## Berdasarkan nilai dan referensi

  Argumen dikirim **berdasarkan nilai**: fungsi mendapat salinan, dan array juga disalin (secara malas, hanya ketika diubah). `&` sebelum parameter mengirim **berdasarkan referensi**, jadi fungsi mengubah variabel milik pemanggil. Objek berperilaku berbeda karena variabel memegang handle ke objek itu (pelajaran 17). Utamakan mengembalikan nilai baru; pakai `&` ketika fungsi bawaan juga begitu (`sort`, `preg_match`).
  '''),
  D('call-stack'),
  R('''
  <?php
  function addItemCopy(array $cart, string $item): array
  {
      $cart[] = $item;
      return $cart;
  }

  function addItemInPlace(array &$cart, string $item): void
  {
      $cart[] = $item;
  }

  $cart = ["rice"];
  $newCart = addItemCopy($cart, "tea");
  echo count($cart), " ", count($newCart), "\\n";
  addItemInPlace($cart, "eggs");
  echo implode(",", $cart), "\\n";

  function nextTicket(): int
  {
      static $counter = 0; // keeps its value between calls
      return ++$counter;
  }
  echo nextTicket(), nextTicket(), nextTicket(), "\\n";
  '''),
  M('''
  ## Recursion

  A function can call itself; each call gets its own local variables on the call stack. Every recursive function needs a base case that stops it. PHP has no tail-call optimisation and a limited stack, so for long chains a loop is safer.
  ''', '''
  ## Rekursi

  Fungsi bisa memanggil dirinya sendiri; setiap panggilan mendapat variabel lokalnya sendiri di call stack. Setiap fungsi rekursif butuh kasus dasar yang menghentikannya. PHP tidak punya optimasi tail call dan stack-nya terbatas, jadi untuk rantai yang panjang loop lebih aman.
  '''),
  R('''
  <?php
  function factorial(int $n): int
  {
      return $n <= 1 ? 1 : $n * factorial($n - 1);
  }

  function countDown(int $n): string
  {
      if ($n === 0) {
          return "liftoff";
      }
      return "$n " . countDown($n - 1);
  }

  function sumDigits(int $n): int
  {
      return $n < 10 ? $n : $n % 10 + sumDigits(intdiv($n, 10));
  }

  echo factorial(5), " ", factorial(20), "\\n";
  echo countDown(3), "\\n";
  echo sumDigits(98765), "\\n";
  '''),
], [
  Q(('How do you call `greet(string $name, string $greeting = "Hi")` with only the greeting named?', 'Bagaimana memanggil `greet(string $name, string $greeting = "Hi")` dengan menyebut nama argumen greeting?'),
    [('`greet("Sari", greeting: "Halo")`', '`greet("Sari", greeting: "Halo")`'), ('`greet(greeting = "Halo", "Sari")`', '`greet(greeting = "Halo", "Sari")`'), ('`greet($greeting: "Halo")`', '`greet($greeting: "Halo")`')], 0,
    ('Named arguments use the parameter name without $.', 'Argumen bernama memakai nama parameter tanpa $.')),
  Q(('A function receives an array and appends to it. Does the caller see the change?', 'Sebuah fungsi menerima array lalu menambah isinya. Apakah pemanggil melihat perubahannya?'),
    [('No, unless the parameter is declared with &', 'Tidak, kecuali parameternya dideklarasikan dengan &'), ('Yes, always', 'Ya, selalu'), ('Only for associative arrays', 'Hanya untuk array asosiatif')], 0,
    ('Arrays are passed by value.', 'Array dikirim berdasarkan nilai.')),
  Q(('What does `?int` mean as a parameter type?', 'Apa arti `?int` sebagai tipe parameter?'),
    [('int or null', 'int atau null'), ('Any type', 'Tipe apa pun'), ('An optional parameter', 'Parameter opsional')], 0,
    ('A default value is what makes a parameter optional.', 'Nilai bawaan itulah yang membuat parameter opsional.')),
  Q(('What does a `static` variable inside a function do?', 'Apa yang dilakukan variabel `static` di dalam fungsi?'),
    [('Keeps its value between calls', 'Mempertahankan nilainya di antara panggilan'), ('Makes it a constant', 'Menjadikannya konstanta'), ('Shares it with all functions', 'Membagikannya ke semua fungsi')], 0,
    ('It is initialised once.', 'Ia diinisialisasi sekali.')),
])
