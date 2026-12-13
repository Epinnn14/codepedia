from diff1 import d

d('logic', ('And, or, not', 'Dan, atau, tidak'),
  ['and  or  not', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !', '&&  ||  !'],
  ('Python spells the operators as words; everyone else uses symbols (Ruby, PHP and C++ also accept words, with subtle differences). The bigger split is truthiness. Python, JavaScript, PHP and Ruby let you test any value; empty text and 0 count as false, except in Ruby, where only `false` and `nil` are false. C and C++ treat any non-zero number as true. Go, Java, Rust, C# and Kotlin only accept a real boolean in an `if`.',
   'Python menulis operatornya dengan kata; bahasa lain memakai simbol (Ruby, PHP, dan C++ juga menerima kata, dengan perbedaan kecil). Perbedaan yang lebih besar adalah nilai "truthy". Python, JavaScript, PHP, dan Ruby mengizinkan nilai apa pun diuji; teks kosong dan 0 dianggap false, kecuali di Ruby, yang hanya menganggap `false` dan `nil` sebagai false. C dan C++ menganggap bilangan selain nol sebagai true. Go, Java, Rust, C#, dan Kotlin hanya menerima boolean sungguhan di `if`.'),
  ('In PHP the string `"0"` is false, but `"0.0"` and `" "` (a space) are true.',
   'Di PHP string `"0"` bernilai false, tetapi `"0.0"` dan `" "` (satu spasi) bernilai true.'))

d('format', ('Two decimals', 'Dua angka desimal'),
  ['f"{x:.2f}"', '`${x.toFixed(2)}`', '`${x.toFixed(2)}`', 'fmt.Sprintf("%.2f", x)', 'String.format("%.2f", x)', 'format!("{x:.2}")', 'printf("%.2f", x);', 'std::format("{:.2f}", x)', '$"{x:F2}"', '"%.2f".format(x)', 'sprintf("%.2f", $x)', 'format("%.2f", x)'],
  ('There are two traditions: `printf`-style `%d` and `%.2f` from C (Go, Java, Kotlin, PHP, Ruby) and `{}` placeholders (Python, Rust, C#, C++20 `std::format`). Putting a variable right inside the text, called interpolation, works in Python, JavaScript, C#, Kotlin, PHP, Ruby and Rust (for plain names), but not in Go, Java, C or C++.',
   'Ada dua tradisi: gaya `printf` dengan `%d` dan `%.2f` dari C (Go, Java, Kotlin, PHP, Ruby) dan penampung `{}` (Python, Rust, C#, `std::format` di C++20). Menaruh variabel langsung di dalam teks, yang disebut interpolasi, bisa di Python, JavaScript, C#, Kotlin, PHP, Ruby, dan Rust (untuk nama variabel biasa), tetapi tidak di Go, Java, C, atau C++.'),
  ('f-strings arrived in Python 3.6 (2016). Since Python 3.12 an f-string may even contain the same kind of quotes as the string around it.',
   'f-string hadir di Python 3.6 (2016). Sejak Python 3.12, f-string bahkan boleh berisi jenis tanda kutip yang sama dengan string di sekelilingnya.'))

d('string-ops', ('Length of a text', 'Panjang teks'),
  ['len(s)', 's.length', 's.length', 'len(s)  // bytes', 's.length()', 's.len()  // bytes', 'strlen(s)  /* bytes */', 's.size()  // bytes', 's.Length', 's.length', 'strlen($s)  // bytes', 's.length'],
  ('The same question gets different answers. Go\'s `len`, Rust\'s `len`, C\'s `strlen`, C++\'s `size` and PHP\'s `strlen` count bytes, so `"é"` has length 2. Python, Ruby and PHP\'s `mb_strlen` count characters. Java, JavaScript, C# and Kotlin count UTF-16 units, so a single emoji has length 2. Strings can be changed in place in C, C++, Rust and Ruby; in the others every change makes a new string.',
   'Pertanyaan yang sama menghasilkan jawaban berbeda. `len` di Go, `len` di Rust, `strlen` di C, `size` di C++, dan `strlen` di PHP menghitung byte, jadi `"é"` panjangnya 2. Python, Ruby, dan `mb_strlen` di PHP menghitung karakter. Java, JavaScript, C#, dan Kotlin menghitung unit UTF-16, jadi satu emoji panjangnya 2. String bisa diubah di tempat di C, C++, Rust, dan Ruby; di bahasa lain setiap perubahan membuat string baru.'),
  ('In C a string is just an array of characters ending with a zero byte. There is no stored length, so `strlen` walks the whole string every time it is called.',
   'Di C, string hanyalah array karakter yang diakhiri byte nol. Panjangnya tidak disimpan, jadi `strlen` menelusuri seluruh string setiap kali dipanggil.'))

d('read-line', ('Read one line', 'Membaca satu baris'),
  ['input()', 'prompt()  // browser', 'prompt()  // browser', 'scanner.Scan(); scanner.Text()', 'scanner.nextLine()', 'io::stdin().read_line(&mut s)', 'fgets(buf, sizeof buf, stdin)', 'std::getline(std::cin, line)', 'Console.ReadLine()', 'readln()', 'readline()', 'gets'],
  ('Some functions keep the line break and some drop it. Ruby\'s `gets`, C\'s `fgets` and Rust\'s `read_line` keep the `\\n`, so you trim it (`chomp`, `trim`). Python\'s `input`, Kotlin\'s `readln`, C#\'s `ReadLine`, Java\'s `nextLine` and C++\'s `getline` remove it. At the end of the input, Python raises `EOFError`, Kotlin\'s `readln` throws (`readlnOrNull` gives `null`), and C#, Ruby and C return a null value.',
   'Sebagian fungsi menyimpan karakter baris baru dan sebagian membuangnya. `gets` di Ruby, `fgets` di C, dan `read_line` di Rust menyimpan `\\n`, jadi kamu perlu membuangnya (`chomp`, `trim`). `input` di Python, `readln` di Kotlin, `ReadLine` di C#, `nextLine` di Java, dan `getline` di C++ membuangnya. Di akhir input, Python melempar `EOFError`, `readln` di Kotlin melempar exception (`readlnOrNull` memberi `null`), dan C#, Ruby, serta C mengembalikan nilai kosong (null).'),
  ('Python 2 had two functions: `raw_input()` returned the text, and `input()` ran what you typed as Python code. Python 3 kept only the safe one and renamed it `input()`.',
   'Python 2 punya dua fungsi: `raw_input()` mengembalikan teksnya, sedangkan `input()` menjalankan apa yang kamu ketik sebagai kode Python. Python 3 hanya menyimpan yang aman dan menamainya `input()`.'))

d('if', ('Else if', 'Else if'),
  ['elif', 'else if', 'else if', 'else if', 'else if', 'else if', 'else if', 'else if', 'else if', 'else if', 'elseif', 'elsif'],
  ('Python marks the block with indentation and Ruby closes it with `end`; the C family uses braces, and Go and Rust drop the parentheses around the condition but require the braces. In Rust, Kotlin and Ruby `if` is an expression that gives a value (`val y = if (ok) 1 else 2`). Python has `a if ok else b`, the C family has `ok ? a : b`.',
   'Python menandai blok dengan indentasi dan Ruby menutupnya dengan `end`; keluarga C memakai kurung kurawal, sedangkan Go dan Rust tidak memakai kurung di sekitar kondisi tetapi wajib memakai kurung kurawal. Di Rust, Kotlin, dan Ruby, `if` adalah ekspresi yang menghasilkan nilai (`val y = if (ok) 1 else 2`). Python punya `a if ok else b`, keluarga C punya `ok ? a : b`.'),
  ('Go has no `?:` operator on purpose. The Go FAQ says a plain if-else is clearer, even if it takes a few more lines.',
   'Go sengaja tidak punya operator `?:`. FAQ Go menyebut if-else biasa lebih jelas, walaupun butuh beberapa baris lebih banyak.'))

d('match', ('Many cases', 'Banyak kasus'),
  ['match x: case 1:', 'switch (x) { case 1: }', 'switch (x) { case 1: }', 'switch x { case 1: }', 'switch (x) { case 1 -> }', 'match x { 1 => }', 'switch (x) { case 1: }', 'switch (x) { case 1: }', 'x switch { 1 => }', 'when (x) { 1 -> }', 'match ($x) { 1 => }', 'case x when 1'],
  ('In C, C++, JavaScript and the old Java `switch`, a case falls through into the next one unless you write `break`. Go never falls through (unless you write `fallthrough`), and C# refuses to compile a non-empty case that falls through. Rust\'s `match` must cover every possible value. PHP\'s `match` compares with `===` and throws an error when nothing matches.',
   'Di C, C++, JavaScript, dan `switch` Java versi lama, sebuah case berlanjut ke case berikutnya kecuali kamu menulis `break`. Go tidak pernah berlanjut (kecuali kamu menulis `fallthrough`), dan C# menolak mengompilasi case berisi kode yang berlanjut. `match` di Rust harus mencakup semua nilai yang mungkin. `match` di PHP membandingkan dengan `===` dan melempar error jika tidak ada yang cocok.'),
  ('Python had no switch statement at all until `match` arrived in Python 3.10 (2021), and it does structural pattern matching, not just comparing values.',
   'Python sama sekali tidak punya switch sampai `match` hadir di Python 3.10 (2021), dan `match` melakukan pencocokan pola struktural, bukan hanya membandingkan nilai.'))

d('for-range', ('Count 0 to 4', 'Menghitung 0 sampai 4'),
  ['for i in range(5):', 'for (let i = 0; i < 5; i++)', 'for (let i = 0; i < 5; i++)', 'for i := range 5', 'for (int i = 0; i < 5; i++)', 'for i in 0..5', 'for (int i = 0; i < 5; i++)', 'for (int i = 0; i < 5; i++)', 'for (int i = 0; i < 5; i++)', 'for (i in 0 until 5)', 'for ($i = 0; $i < 5; $i++)', '5.times { |i| }'],
  ('Ranges are the trap: Python\'s `range(5)` and Rust\'s `0..5` stop before 5, Kotlin\'s `0..5` and Ruby\'s `0..5` include it (Kotlin uses `until`, Ruby `0...5` to leave it out), and Rust writes `0..=5` to include it. The C family keeps the three-part `for (start; test; step)` loop.',
   'Range adalah jebakannya: `range(5)` di Python dan `0..5` di Rust berhenti sebelum 5, sedangkan `0..5` di Kotlin dan `0..5` di Ruby menyertakan 5 (Kotlin memakai `until`, Ruby memakai `0...5` untuk tidak menyertakannya), dan Rust menulis `0..=5` untuk menyertakannya. Keluarga C tetap memakai loop tiga bagian `for (awal; syarat; langkah)`.'),
  ('Since Go 1.22 (2024) you can write `for i := range 5`, and each iteration gets its own copy of `i`, which fixed a classic bug where closures all saw the last value.',
   'Sejak Go 1.22 (2024) kamu bisa menulis `for i := range 5`, dan setiap putaran mendapat salinan `i` sendiri, yang memperbaiki bug klasik ketika semua closure melihat nilai terakhir.'))

d('for-each', ('Each item', 'Setiap item'),
  ['for x in xs:', 'for (const x of xs)', 'for (const x of xs)', 'for _, x := range xs', 'for (var x : xs)', 'for x in &xs', 'for (size_t i = 0; i < n; i++)', 'for (auto& x : xs)', 'foreach (var x in xs)', 'for (x in xs)', 'foreach ($xs as $x)', 'xs.each { |x| }'],
  ('JavaScript has two loops that look alike: `for...of` gives the values, `for...in` gives the keys (as text). Go\'s `range` gives the index first and the value second. In Rust, `for x in xs` moves the vector into the loop so it cannot be used afterwards; `for x in &xs` only borrows it. Ruby usually calls `each` with a block instead of a `for` loop.',
   'JavaScript punya dua loop yang mirip: `for...of` memberi nilai, `for...in` memberi key (sebagai teks). `range` di Go memberi indeks dulu, lalu nilainya. Di Rust, `for x in xs` memindahkan vektor ke dalam loop sehingga tidak bisa dipakai lagi setelahnya; `for x in &xs` hanya meminjamnya. Ruby biasanya memanggil `each` dengan blok, bukan loop `for`.'),
  ('C has no for-each loop at all. C++ only added the range-based `for (auto& x : xs)` in C++11.',
   'C sama sekali tidak punya loop for-each. C++ baru menambahkan `for (auto& x : xs)` berbasis range di C++11.'))

d('while', ('Loop while true', 'Loop selama benar'),
  ['while n > 0:', 'while (n > 0)', 'while (n > 0)', 'for n > 0', 'while (n > 0)', 'while n > 0', 'while (n > 0)', 'while (n > 0)', 'while (n > 0)', 'while (n > 0)', 'while ($n > 0)', 'while n > 0'],
  ('Go has a single loop keyword: `for` with only a condition is its while loop, and `for {}` loops forever. Rust has `loop` for endless loops, and `break value` can return a value from it. Ruby adds `until`, the opposite of `while`. The C family also has `do { } while (...)`, which always runs at least once.',
   'Go hanya punya satu kata kunci loop: `for` dengan kondisi saja adalah loop while-nya, dan `for {}` berulang selamanya. Rust punya `loop` untuk loop tanpa akhir, dan `break nilai` bisa mengembalikan nilai darinya. Ruby menambahkan `until`, kebalikan dari `while`. Keluarga C juga punya `do { } while (...)`, yang selalu berjalan setidaknya sekali.'),
  ('Python loops can have an `else` block. It runs only when the loop ends normally, not when it is left with `break`.',
   'Loop di Python boleh punya blok `else`. Blok itu hanya berjalan jika loop selesai dengan normal, bukan saat ditinggalkan dengan `break`.'))
