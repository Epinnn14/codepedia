import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'csharp'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading lines with Console.ReadLine until null, parsing with Split and TryParse, formatting with alignment and format strings, and writing errors to Console.Error.',
   'Membaca baris dengan Console.ReadLine sampai null, mem-parse dengan Split dan TryParse, memformat dengan alignment dan string format, serta menulis error ke Console.Error.'),
  25, [
  M('''
  ## Reading input

  `Console.ReadLine()` returns the next line without its newline, or `null` when the input has ended, so `while ((line = Console.ReadLine()) != null)` reads every line. A line is text: split it into words with `Split`, then convert each word with `int.TryParse` or `double.TryParse`, which return `false` for bad input instead of throwing.
  ''', '''
  ## Membaca input

  `Console.ReadLine()` mengembalikan baris berikutnya tanpa karakter baris baru, atau `null` ketika input sudah habis, sehingga `while ((line = Console.ReadLine()) != null)` membaca setiap baris. Sebuah baris adalah teks: pecah menjadi kata dengan `Split`, lalu ubah setiap kata dengan `int.TryParse` atau `double.TryParse`, yang mengembalikan `false` untuk input yang salah alih-alih melempar exception.
  '''),
  R('''
  string? first = Console.ReadLine();
  string[] parts = (first ?? "").Split(' ');
  string name = parts[0];
  int age = int.Parse(parts[1]);
  Console.WriteLine($"{name} will be {age + 1} next year");

  double sum = 0;
  int count = 0;
  string? line;
  while ((line = Console.ReadLine()) != null)
  {
      foreach (string word in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
      {
          if (double.TryParse(word, out double value))
          {
              sum += value;
              count++;
          }
      }
  }
  Console.WriteLine($"{count} numbers, sum {sum}");
  ''', 'Sari 24\n1.5 2.25\n3 x\n'),
  M('''
  `string?` says the variable may be `null`; `first ?? ""` turns a missing line into an empty string. Number parsing uses the current culture: on a machine set to Indonesian, `"1.5"` would be read differently, so programs that read data files pass `CultureInfo.InvariantCulture` (the browser build here is always invariant).

  ## Validating each line

  For line-oriented input, handle every line separately and report problems instead of crashing. `TryParse` gives you both the answer and whether it worked.
  ''', '''
  `string?` menyatakan variabel itu boleh `null`; `first ?? ""` mengubah baris yang tidak ada menjadi string kosong. Parsing angka memakai budaya (culture) saat ini: di mesin yang diatur ke bahasa Indonesia, `"1.5"` akan dibaca berbeda, jadi program yang membaca file data mengirim `CultureInfo.InvariantCulture` (build browser di sini selalu invariant).

  ## Memvalidasi setiap baris

  Untuk input per baris, tangani setiap baris secara terpisah dan laporkan masalahnya alih-alih crash. `TryParse` memberimu jawaban sekaligus apakah berhasil.
  '''),
  R('''
  int number = 0;
  string? line;
  while ((line = Console.ReadLine()) != null)
  {
      number++;
      if (line.Length == 0)
          Console.WriteLine($"{number}: empty");
      else if (long.TryParse(line, out long value))
          Console.WriteLine($"{number}: {value} doubled is {value * 2}");
      else
          Console.WriteLine($"{number}: \\"{line}\\" is not a number");
  }
  ''', '21\n12abc\n\n-4\n'),
  M('''
  ## Formatting output

  Interpolation holes accept an **alignment** after a comma and a **format** after a colon: `{name,-12}` left-aligns in 12 columns, `{total,12:N2}` right-aligns with thousands separators and two decimals. Common formats: `N2` (number), `F1` (fixed decimals), `D3` (padded integer), `X` (hex), `P1` (percent), `E2` (scientific). `Console.Error.WriteLine` writes to standard error, which stays separate from the real output.
  ''', '''
  ## Memformat output

  Lubang interpolasi menerima **alignment** setelah koma dan **format** setelah titik dua: `{name,-12}` rata kiri dalam 12 kolom, `{total,12:N2}` rata kanan dengan pemisah ribuan dan dua desimal. Format yang umum: `N2` (angka), `F1` (desimal tetap), `D3` (integer berisi nol di depan), `X` (heksadesimal), `P1` (persen), `E2` (notasi ilmiah). `Console.Error.WriteLine` menulis ke standard error, yang tetap terpisah dari output sebenarnya.
  '''),
  R('''
  string[] items = { "tea", "fried rice", "cake" };
  int[] qty = { 2, 1, 3 };
  decimal[] price = { 5000m, 25000m, 18000.5m };

  Console.WriteLine($"{"item",-12}{"qty",4}{"total",12}");
  for (int i = 0; i < items.Length; i++)
  {
      Console.WriteLine($"{items[i],-12}{qty[i],4}{qty[i] * price[i],12:N2}");
  }
  Console.WriteLine($"{42:D5}|{255:X}|{1234.5:E2}|{0.125:P1}|{2.0 / 3:F3}");
  Console.Error.WriteLine("this line goes to stderr");
  '''),
  M('''
  On this page stderr is shown after the normal output.
  ''', '''
  Di halaman ini stderr ditampilkan setelah output biasa.
  '''),
], [
  Q(('What does Console.ReadLine() return at the end of input?', 'Apa yang dikembalikan Console.ReadLine() di akhir input?'),
    [('null', 'null'), ('An empty string', 'String kosong'), ('-1', '-1')], 0,
    ('An empty line is "", not null.', 'Baris kosong adalah "", bukan null.')),
  Q(('Why prefer TryParse over Parse for input?', 'Mengapa lebih memilih TryParse daripada Parse untuk input?'),
    [('It returns false instead of throwing on bad text', 'Ia mengembalikan false alih-alih melempar exception untuk teks yang salah'), ('It is faster', 'Lebih cepat'), ('Parse does not exist', 'Parse tidak ada')], 0,
    ('Bad input is expected, not exceptional.', 'Input yang salah itu wajar, bukan luar biasa.')),
  Q(('What does `{x,-8}` do in an interpolated string?', 'Apa yang dilakukan `{x,-8}` di string terinterpolasi?'),
    [('Left-aligns x in 8 columns', 'Rata kiri x dalam 8 kolom'), ('Right-aligns', 'Rata kanan'), ('Prints 8 decimals', 'Mencetak 8 desimal')], 0,
    ('A positive width right-aligns.', 'Lebar positif berarti rata kanan.')),
  Q(('Which format prints 1234567.891 as 1,234,567.89?', 'Format mana yang mencetak 1234567.891 sebagai 1,234,567.89?'),
    [('`N2`', '`N2`'), ('`F2`', '`F2`'), ('`D2`', '`D2`')], 0,
    ('F2 has no separators.', 'F2 tidak memakai pemisah.')),
])

lesson(L, 'conditionals', ('Conditions and decisions', 'Kondisi dan keputusan'),
  ('if, else if and else, the ternary operator, switch statements, switch expressions with patterns, relational and logical patterns, and is with type patterns.',
   'if, else if, dan else, operator ternary, pernyataan switch, switch expression dengan pattern, pattern relasional dan logis, serta is dengan type pattern.'),
  25, [
  M('''
  ## if and else

  `if (condition) { … } else if (…) { … } else { … }` runs the first branch whose condition is true. The condition must be a `bool`: C# does not treat numbers or `null` as true or false. The ternary `cond ? a : b` picks one of two values.
  ''', '''
  ## if dan else

  `if (kondisi) { … } else if (…) { … } else { … }` menjalankan cabang pertama yang kondisinya benar. Kondisinya harus `bool`: C# tidak memperlakukan angka atau `null` sebagai benar atau salah. Ternary `kondisi ? a : b` memilih salah satu dari dua nilai.
  '''),
  R('''
  foreach (int score in new[] { 92, 70, 69, 12, 101 })
  {
      string grade;
      if (score < 0 || score > 100)
          grade = "invalid";
      else if (score >= 85)
          grade = "A";
      else if (score >= 70)
          grade = "B";
      else if (score >= 55)
          grade = "C";
      else
          grade = "D";
      Console.WriteLine($"{score} -> {grade}");
  }
  int items = 3;
  Console.WriteLine($"{items} item{(items == 1 ? "" : "s")}");
  '''),
  M('''
  The compiler checks that `grade` is assigned on every path before it is printed; removing the `else` would be a compile error.

  ## switch expressions and patterns

  A **switch expression** `value switch { pattern => result, … }` returns a value and is often clearer than a chain of `if`s. Patterns can be constants (`"stop"`), **relational** (`>= 85`), combined with `and`, `or`, `not`, or test properties and types. `_` matches anything. The compiler warns when the patterns do not cover every possible value.
  ''', '''
  Compiler memeriksa bahwa `grade` diberi nilai di setiap jalur sebelum dicetak; menghapus `else` akan menjadi error kompilasi.

  ## Switch expression dan pattern

  **Switch expression** `nilai switch { pattern => hasil, … }` mengembalikan nilai dan sering lebih jelas daripada rantai `if`. Pattern bisa berupa konstanta (`"stop"`), **relasional** (`>= 85`), digabung dengan `and`, `or`, `not`, atau menguji property dan tipe. `_` cocok dengan apa pun. Compiler memperingatkan ketika pattern-nya tidak mencakup semua nilai yang mungkin.
  '''),
  R('''
  static string Grade(int score) => score switch
  {
      < 0 or > 100 => "invalid",
      >= 85 => "A",
      >= 70 => "B",
      >= 55 => "C",
      _ => "D",
  };

  static decimal ShippingFee(string zone, double kg) => (zone, kg) switch
  {
      ("local", <= 1) => 10000m,
      ("local", _) => 18000m,
      ("island", _) => 25000m * (decimal)Math.Ceiling(kg),
      _ => -1,
  };

  Console.WriteLine($"{Grade(92)} {Grade(55)} {Grade(-3)}");
  Console.WriteLine($"{ShippingFee("local", 0.5)} {ShippingFee("island", 2.3)} {ShippingFee("moon", 1)}");

  string command = "STOP";
  switch (command.ToLower())
  {
      case "start":
      case "go":
          Console.WriteLine("starting");
          break;
      case "stop":
          Console.WriteLine("stopping");
          break;
      default:
          Console.WriteLine("unknown");
          break;
  }
  '''),
  M('''
  A **tuple pattern** `(zone, kg)` switches on two values at once. The classic `switch` statement also works on strings in C#; every `case` must end with `break` (or `return`), and C# does not allow silent fall-through from one non-empty case into the next.

  ## Type patterns with is

  `x is T t` tests the type and gives you a typed variable in one step. Combined with property patterns (`{ Length: > 3 }`), this replaces many casts and null checks.
  ''', '''
  **Tuple pattern** `(zone, kg)` melakukan switch atas dua nilai sekaligus. Pernyataan `switch` klasik juga bekerja pada string di C#; setiap `case` harus diakhiri `break` (atau `return`), dan C# tidak mengizinkan fall-through diam-diam dari satu case yang tidak kosong ke case berikutnya.

  ## Type pattern dengan is

  `x is T t` menguji tipenya dan memberimu variabel bertipe dalam satu langkah. Digabung dengan property pattern (`{ Length: > 3 }`), ini menggantikan banyak cast dan pemeriksaan null.
  '''),
  R('''
  object[] things = { 42, "hello", 3.5, null!, "hi", -7 };
  foreach (object item in things)
  {
      string description = item switch
      {
          int n when n < 0 => $"negative int {n}",
          int n => $"int {n}",
          string { Length: > 3 } s => $"long string \\"{s}\\"",
          string s => $"short string \\"{s}\\"",
          null => "nothing",
          _ => $"something else: {item}",
      };
      Console.WriteLine(description);
  }
  object maybe = "Bandung";
  if (maybe is string city && city.StartsWith('B'))
      Console.WriteLine($"{city} starts with B");
  '''),
], [
  Q(('Does `if (1) { … }` compile in C#?', 'Apakah `if (1) { … }` bisa dikompilasi di C#?'),
    [('No, the condition must be a bool', 'Tidak, kondisinya harus bool'), ('Yes', 'Ya'), ('Only in unsafe code', 'Hanya di kode unsafe')], 0,
    ('Write `if (n != 0)`.', 'Tulis `if (n != 0)`.')),
  Q(('What does `_` mean in a switch expression?', 'Apa arti `_` di switch expression?'),
    [('Matches anything (the default)', 'Cocok dengan apa pun (bawaan)'), ('An error', 'Sebuah error'), ('null only', 'Hanya null')], 0,
    ('Put it last.', 'Taruh di akhir.')),
  Q(('What does `x is string s` do?', 'Apa yang dilakukan `x is string s`?'),
    [('Tests the type and declares s when it matches', 'Menguji tipenya dan mendeklarasikan s ketika cocok'), ('Converts x to a string', 'Mengubah x menjadi string'), ('Compares text', 'Membandingkan teks')], 0,
    ('A type pattern.', 'Type pattern.')),
  Q(('Can one case in a switch statement fall into the next?', 'Bisakah satu case di pernyataan switch jatuh ke case berikutnya?'),
    [('Only empty cases can share a body; non-empty cases need break', 'Hanya case kosong yang bisa berbagi badan; case yang tidak kosong butuh break'), ('Yes, like C', 'Ya, seperti C'), ('Never', 'Tidak pernah')], 0,
    ('Silent fall-through is a compile error.', 'Fall-through diam-diam adalah error kompilasi.')),
])

lesson(L, 'loops', ('Loops and repetition', 'Loop dan perulangan'),
  ('for, foreach over arrays and collections, while and do-while, break and continue, nested loops, ranges with Enumerable.Range, and iterating with an index.',
   'for, foreach atas array dan koleksi, while dan do-while, break dan continue, loop bersarang, rentang dengan Enumerable.Range, dan menelusuri dengan indeks.'),
  20, [
  M('''
  ## for and foreach

  `for (int i = 0; i < n; i++)` counts. `foreach (var x in collection)` visits every element of an array, list, string, dictionary or any `IEnumerable`, and is the usual choice when you do not need the index. The loop variable of `foreach` is read-only; to change elements, loop with an index. Changing a `List` (adding or removing) while `foreach`-ing over it throws an exception.
  ''', '''
  ## for dan foreach

  `for (int i = 0; i < n; i++)` dipakai untuk menghitung. `foreach (var x in koleksi)` mengunjungi setiap elemen array, list, string, dictionary, atau `IEnumerable` apa pun, dan menjadi pilihan lazim ketika kamu tidak butuh indeksnya. Variabel loop `foreach` hanya-baca; untuk mengubah elemen, lakukan loop dengan indeks. Mengubah `List` (menambah atau menghapus) selama menelusurinya dengan `foreach` melempar exception.
  '''),
  R('''
  for (int i = 0; i < 5; i++)
      Console.Write($"{i} ");
  Console.WriteLine();
  for (int i = 10; i > 0; i -= 3)
      Console.Write($"{i} ");
  Console.WriteLine();

  int[] prices = { 12000, 5000, 18000, 7500 };
  int total = 0;
  foreach (int p in prices)
      total += p;
  for (int i = 0; i < prices.Length; i++)
      prices[i] += prices[i] / 10; // index loop to change elements
  Console.WriteLine($"total {total}, first price now {prices[0]}");

  foreach (var (name, i) in new[] { "Ana", "Budi", "Cici" }.Select((n, i) => (n, i)))
      Console.Write($"{i}:{name} ");
  Console.WriteLine();
  foreach (int n in Enumerable.Range(1, 5))
      Console.Write(n * n + " ");
  Console.WriteLine();
  '''),
  M('''
  `Select((n, i) => (n, i))` pairs each element with its index, and the tuple is unpacked in the `foreach`. `Enumerable.Range(start, count)` produces a sequence of integers.

  ## while and do-while

  `while` repeats while its condition holds and fits loops whose length is unknown. `do { … } while (…);` checks at the end, so the body runs at least once.
  ''', '''
  `Select((n, i) => (n, i))` memasangkan setiap elemen dengan indeksnya, dan tuple-nya dibongkar di `foreach`. `Enumerable.Range(start, count)` menghasilkan deret bilangan bulat.

  ## while dan do-while

  `while` mengulang selama kondisinya terpenuhi dan cocok untuk loop yang panjangnya tidak diketahui. `do { … } while (…);` memeriksa di akhir, jadi badannya berjalan setidaknya sekali.
  '''),
  R('''
  decimal balance = 1_000_000m;
  int years = 0;
  while (balance < 2_000_000m)
  {
      balance *= 1.07m;
      years++;
  }
  Console.WriteLine($"doubled after {years} years: {balance:N0}");

  int digits = 0, number = 90210;
  do
  {
      digits++;
      number /= 10;
  } while (number != 0);
  Console.WriteLine($"{digits} digits");
  '''),
  M('''
  ## break, continue and nested loops

  `break` leaves the innermost loop and `continue` skips to its next turn. To stop nested loops at once, move them into a method and `return`.
  ''', '''
  ## break, continue, dan loop bersarang

  `break` keluar dari loop terdalam dan `continue` melompat ke putaran berikutnya. Untuk menghentikan loop bersarang sekaligus, pindahkan ke sebuah method lalu `return`.
  '''),
  R('''
  for (int i = 1; i <= 10; i++)
  {
      if (i % 3 == 0) continue;
      if (i > 8) break;
      Console.Write($"{i} ");
  }
  Console.WriteLine();

  for (int row = 1; row <= 3; row++)
  {
      for (int col = 1; col <= 4; col++)
          Console.Write($"{row * col,4}");
      Console.WriteLine();
  }

  int[,] grid = { { 1, 2, 3 }, { 4, 0, 6 }, { 7, 8, 9 } };
  Console.WriteLine(FindZero(grid));

  static string FindZero(int[,] grid)
  {
      for (int r = 0; r < grid.GetLength(0); r++)
          for (int c = 0; c < grid.GetLength(1); c++)
              if (grid[r, c] == 0)
                  return $"zero at row {r} col {c}"; // leaves both loops
      return "no zero";
  }
  '''),
  M('''
  `int[,]` is a rectangular 2D array; `GetLength(0)` and `GetLength(1)` give its two sizes. A **local function** such as `FindZero` can be declared among top-level statements.
  ''', '''
  `int[,]` adalah array 2D berbentuk persegi panjang; `GetLength(0)` dan `GetLength(1)` memberi kedua ukurannya. **Fungsi lokal** seperti `FindZero` bisa dideklarasikan di antara top-level statement.
  '''),
], [
  Q(('Can you assign to the loop variable in `foreach (var x in list)`?', 'Bisakah kamu memberi nilai ke variabel loop di `foreach (var x in list)`?'),
    [('No, it is read-only', 'Tidak, ia hanya-baca'), ('Yes, it changes the list', 'Ya, ia mengubah list'), ('Only for arrays', 'Hanya untuk array')], 0,
    ('Use an index loop to change elements.', 'Pakai loop indeks untuk mengubah elemen.')),
  Q(('What does `Enumerable.Range(1, 5)` produce?', 'Apa yang dihasilkan `Enumerable.Range(1, 5)`?'),
    [('1, 2, 3, 4, 5', '1, 2, 3, 4, 5'), ('1, 2, 3, 4', '1, 2, 3, 4'), ('0 to 5', '0 sampai 5')], 0,
    ('Start and count, not start and end.', 'Awal dan jumlah, bukan awal dan akhir.')),
  Q(('What happens if you add to a List while foreach-ing over it?', 'Apa yang terjadi jika kamu menambah ke List selama menelusurinya dengan foreach?'),
    [('An InvalidOperationException', 'InvalidOperationException'), ('It works', 'Berjalan baik'), ('The new item is skipped', 'Item baru dilewati')], 0,
    ('Collect changes and apply them after the loop.', 'Kumpulkan perubahan lalu terapkan setelah loop.')),
  Q(('Which loop runs its body at least once?', 'Loop mana yang menjalankan badannya setidaknya sekali?'),
    [('do-while', 'do-while'), ('while', 'while'), ('foreach', 'foreach')], 0,
    ('The condition is checked at the end.', 'Kondisinya diperiksa di akhir.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Methods with parameters and return values, expression-bodied members, optional and named arguments, ref and out parameters, returning tuples, params arrays, overloading, recursion and the call stack.',
   'Method dengan parameter dan nilai kembalian, member berbadan ekspresi, argumen opsional dan bernama, parameter ref dan out, mengembalikan tuple, array params, overloading, rekursi, dan call stack.'),
  25, [
  M('''
  ## Methods

  In C# every function is a **method** that belongs to a type; with top-level statements you can also write **local functions** that the compiler places in the hidden `Program` class. A method has a return type (or `void`), a name and typed parameters. A one-line method can use an **expression body**: `static int Square(int x) => x * x;`.

  Parameters can have **default values**, and callers can pass arguments **by name** (`Line("tea", fill: '-')`), which keeps calls with several options readable.
  ''', '''
  ## Method

  Di C# setiap fungsi adalah **method** milik sebuah tipe; dengan top-level statement kamu juga bisa menulis **fungsi lokal** yang ditaruh compiler di class `Program` yang tersembunyi. Method punya tipe kembalian (atau `void`), nama, dan parameter bertipe. Method satu baris bisa memakai **badan ekspresi**: `static int Square(int x) => x * x;`.

  Parameter boleh punya **nilai bawaan**, dan pemanggil boleh mengirim argumen **berdasarkan nama** (`Line("tea", fill: '-')`), yang menjaga pemanggilan dengan banyak pilihan tetap mudah dibaca.
  '''),
  D('call-stack'),
  R('''
  static decimal WithTax(decimal price, decimal rate = 0.11m) => price * (1 + rate);

  static string Line(string label, int width = 10, char fill = '.')
  {
      return label.PadRight(width, fill) + "|";
  }

  Console.WriteLine($"{WithTax(5000m)} {WithTax(5000m, 0.05m)}");
  Console.WriteLine(Line("tea"));
  Console.WriteLine(Line("rice", 6));
  Console.WriteLine(Line("cake", fill: '-'));
  '''),
  M('''
  ## Passing arguments

  Arguments of value types are **copied**. `ref` passes the caller's variable itself, so the method can change it; `out` is a `ref` that the method must assign, used by `TryParse`. For several results, returning a **tuple** like `(int Min, int Max)` is usually cleaner than `out` parameters. `params int[] values` lets callers pass any number of arguments.
  ''', '''
  ## Mengirim argumen

  Argumen bertipe nilai **disalin**. `ref` mengirim variabel milik pemanggil itu sendiri, sehingga method bisa mengubahnya; `out` adalah `ref` yang wajib diberi nilai oleh method, dipakai oleh `TryParse`. Untuk beberapa hasil, mengembalikan **tuple** seperti `(int Min, int Max)` biasanya lebih bersih daripada parameter `out`. `params int[] values` membuat pemanggil bisa mengirim berapa pun argumen.
  '''),
  R('''
  static void TryReset(int n) => n = 0;   // changes the copy
  static void Reset(ref int n) => n = 0;  // changes the caller's variable

  static (int Min, int Max) MinMax(params int[] values)
  {
      int lo = values[0], hi = values[0];
      foreach (int v in values)
      {
          lo = Math.Min(lo, v);
          hi = Math.Max(hi, v);
      }
      return (lo, hi);
  }

  static bool TryHalve(int n, out int half)
  {
      half = n / 2;
      return n % 2 == 0;
  }

  int score = 42;
  TryReset(score);
  Console.Write($"{score} ");
  Reset(ref score);
  Console.WriteLine(score);

  var (lo, hi) = MinMax(7, 3, 9, 4);
  var range = MinMax(5, 1);
  Console.WriteLine($"{lo} {hi} {range.Min} {range.Max}");
  Console.WriteLine(TryHalve(10, out int h) ? $"half {h}" : "odd");
  Console.WriteLine(TryHalve(7, out _) ? "even" : "odd");
  '''),
  M('''
  `out _` discards a result you do not need. `range.Min` works because the tuple elements were named in the return type.

  ## Overloading and recursion

  Several methods of a class may share a name if their parameter lists differ (**overloading**); local functions cannot be overloaded, so the example puts them in a `static class`. A method may call itself (**recursion**); each call gets its own frame on the call stack, and a **base case** stops it. Very deep recursion throws a `StackOverflowException`, which cannot be caught, so prefer loops for long chains.
  ''', '''
  `out _` membuang hasil yang tidak kamu butuhkan. `range.Min` bisa dipakai karena elemen tuple-nya diberi nama di tipe kembalian.

  ## Overloading dan rekursi

  Beberapa method dalam sebuah class boleh berbagi nama jika daftar parameternya berbeda (**overloading**); fungsi lokal tidak bisa di-overload, jadi contohnya menaruh method-method itu di sebuah `static class`. Method boleh memanggil dirinya sendiri (**rekursi**); setiap pemanggilan mendapat frame sendiri di call stack, dan **kasus dasar** menghentikannya. Rekursi yang sangat dalam melempar `StackOverflowException`, yang tidak bisa ditangkap, jadi utamakan loop untuk rantai yang panjang.
  '''),
  R('''
  Console.WriteLine($"{Fmt.Show(3)}, {Fmt.Show(2.5)}, {Fmt.Show("hi")}");
  Console.WriteLine($"{Fmt.Factorial(5)} {Fmt.Factorial(20)} {Fmt.Gcd(84, 36)}");
  Fmt.Countdown(3);

  static class Fmt
  {
      // overloads: same name, different parameter types
      public static string Show(int n) => $"int {n}";
      public static string Show(double d) => $"double {d:F2}";
      public static string Show(string s) => $"string \\"{s}\\"";

      public static long Factorial(int n) => n <= 1 ? 1 : n * Factorial(n - 1);
      public static int Gcd(int a, int b) => b == 0 ? a : Gcd(b, a % b);

      public static void Countdown(int n, string indent = "")
      {
          if (n == 0)
          {
              Console.WriteLine(indent + "liftoff");
              return;
          }
          Console.WriteLine(indent + n);
          Countdown(n - 1, indent + "  ");
      }
  }
  '''),
], [
  Q(('What does `ref int n` let a method do?', 'Apa yang bisa dilakukan method dengan `ref int n`?'),
    [('Change the caller\'s variable', 'Mengubah variabel milik pemanggil'), ('Nothing special', 'Tidak ada yang istimewa'), ('Return two values', 'Mengembalikan dua nilai')], 0,
    ('Without ref, the int is copied.', 'Tanpa ref, int-nya disalin.')),
  Q(('What must a method do with an `out` parameter?', 'Apa yang harus dilakukan method dengan parameter `out`?'),
    [('Assign it before returning', 'Memberinya nilai sebelum kembali'), ('Read it first', 'Membacanya dulu'), ('Nothing', 'Tidak ada')], 0,
    ('TryParse uses out for the result.', 'TryParse memakai out untuk hasilnya.')),
  Q(('What is a clean way to return min and max together?', 'Apa cara yang bersih untuk mengembalikan min dan max bersamaan?'),
    [('Return a tuple like (int Min, int Max)', 'Kembalikan tuple seperti (int Min, int Max)'), ('Two return statements', 'Dua pernyataan return'), ('Global variables', 'Variabel global')], 0,
    ('Deconstruct with var (lo, hi) = ...', 'Bongkar dengan var (lo, hi) = ...')),
  Q(('What do named arguments like `fill: \'-\'` allow?', 'Apa yang diizinkan argumen bernama seperti `fill: \'-\'`?'),
    [('Passing an argument by name, skipping optional ones before it', 'Mengirim argumen berdasarkan nama, melewati argumen opsional sebelumnya'), ('Renaming the parameter', 'Mengganti nama parameter'), ('Nothing', 'Tidak ada')], 0,
    ('Calls stay readable.', 'Pemanggilan tetap mudah dibaca.')),
])
