import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'csharp'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What C# and .NET are for, top-level statements and Console.WriteLine, string interpolation, compile errors, and exceptions that stop a program.',
   'Untuk apa C# dan .NET dibuat, top-level statement dan Console.WriteLine, interpolasi string, error kompilasi, dan exception yang menghentikan program.'),
  15, [
  M('''
  ## What C# is

  C# is a statically typed, garbage-collected language from Microsoft that runs on .NET. It is used for web back ends (ASP.NET Core), desktop and mobile apps, cloud services, and games (Unity scripts are written in C#). It looks like Java and C++, and adds many conveniences: properties, records, LINQ queries, pattern matching and `async`/`await`.

  On this page your program is compiled by **Roslyn**, the real C# compiler, and run on .NET built for WebAssembly. A few parts of .NET are not available in the browser (threads, `async`/`await` and parts of the file system); the lessons point them out where they matter.
  ''', '''
  ## Apa itu C#

  C# adalah bahasa bertipe statis dengan garbage collector buatan Microsoft yang berjalan di .NET. C# dipakai untuk back end web (ASP.NET Core), aplikasi desktop dan mobile, layanan cloud, dan game (skrip Unity ditulis dalam C#). Bentuknya mirip Java dan C++, dengan banyak kemudahan tambahan: property, record, query LINQ, pattern matching, dan `async`/`await`.

  Di halaman ini programmu dikompilasi oleh **Roslyn**, compiler C# sungguhan, lalu dijalankan di .NET yang dibangun untuk WebAssembly. Sebagian kecil .NET tidak tersedia di browser (thread, `async`/`await`, dan sebagian file system); pelajaran-pelajaran ini menunjukkannya ketika relevan.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  Modern C# lets a program start with **top-level statements**: the file's statements simply run from top to bottom, and the compiler wraps them in a `Main` method for you. `Console.WriteLine` prints a line, `Console.Write` prints without a newline. A string starting with `$` is **interpolated**: expressions in `{ }` are evaluated and inserted.
  ''', '''
  ## Program pertamamu

  C# modern membolehkan program dimulai dengan **top-level statement**: pernyataan di file langsung berjalan dari atas ke bawah, dan compiler membungkusnya dalam method `Main` untukmu. `Console.WriteLine` mencetak satu baris, `Console.Write` mencetak tanpa baris baru. String yang diawali `$` adalah string **terinterpolasi**: ekspresi di dalam `{ }` dievaluasi lalu disisipkan.
  '''),
  R('''
  Console.WriteLine("hello what can we build now?");
  int year = 2026;
  Console.WriteLine($"{20} lessons in {year}");
  Console.WriteLine("plain " + "concatenation also works");
  Console.Write("no newline, ");
  Console.WriteLine("then one");
  '''),
  M('''
  Statements end with `;`. The same program written the classic way has a `class Program` with a `static void Main()` method; you will see both styles, and both are compiled the same way.

  ## Comments and compile errors

  `//` comments run to the end of the line, `/* … */` can span lines, and `///` above a type or method is an XML documentation comment that editors show as help. C# is compiled before it runs: Roslyn checks every type, and when it refuses it prints the file, line and column, an error code such as `CS1503`, and the problem.
  ''', '''
  Pernyataan diakhiri `;`. Program yang sama yang ditulis dengan cara klasik punya `class Program` dengan method `static void Main()`; kamu akan melihat kedua gaya itu, dan keduanya dikompilasi dengan cara yang sama.

  ## Komentar dan error kompilasi

  Komentar `//` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `///` di atas tipe atau method adalah komentar dokumentasi XML yang ditampilkan editor sebagai bantuan. C# dikompilasi sebelum berjalan: Roslyn memeriksa setiap tipe, dan ketika menolak ia mencetak file, baris, dan kolom, kode error seperti `CS1503`, serta masalahnya.
  '''),
  R('''
  using System;

  class Program
  {
      /// <summary>Adds 11% tax to a price in rupiah.</summary>
      static int WithTax(int price)
      {
          return price + price * 11 / 100;
      }

      static void Main()
      {
          Console.WriteLine("start");
          int total = WithTax("12500");
          Console.WriteLine(total);
      }
  }
  '''),
  M('''
  The error code (`CS1503`) can be searched online for a full explanation. Nothing runs until the program compiles, so `start` is not printed.

  ## Exceptions

  Some mistakes can only be found while the program runs: dividing by zero, reading past the end of an array, converting `"abc"` to a number. C# reports them by **throwing an exception**. If nothing catches it (lesson 13), the program stops and prints the exception's type and where it happened. Output printed before that point stays.
  ''', '''
  Kode error-nya (`CS1503`) bisa dicari di internet untuk penjelasan lengkap. Tidak ada yang berjalan sampai program berhasil dikompilasi, jadi `start` tidak tercetak.

  ## Exception

  Sebagian kesalahan baru bisa ditemukan saat program berjalan: membagi dengan nol, membaca melewati akhir array, mengubah `"abc"` menjadi angka. C# melaporkannya dengan **melempar exception**. Jika tidak ada yang menangkapnya (pelajaran 13), program berhenti dan mencetak tipe exception beserta tempat terjadinya. Output yang sudah tercetak sebelumnya tetap ada.
  '''),
  R('''
  int[] scores = { 90, 75 };
  Console.WriteLine($"first {scores[0]}, length {scores.Length}");
  Console.WriteLine("before");
  Console.WriteLine(scores[2]);
  Console.WriteLine("never printed");
  '''),
  M('''
  `IndexOutOfRangeException` names the problem. Unlike C and C++, .NET checks every array index, so this kind of bug is always caught instead of silently reading other memory.
  ''', '''
  `IndexOutOfRangeException` menyebut masalahnya. Berbeda dengan C dan C++, .NET memeriksa setiap indeks array, sehingga bug semacam ini selalu tertangkap alih-alih diam-diam membaca memori lain.
  '''),
], [
  Q(('What are top-level statements?', 'Apa itu top-level statement?'),
    [('Statements written directly in the file that the compiler wraps in Main', 'Pernyataan yang ditulis langsung di file dan dibungkus compiler dalam Main'), ('Comments', 'Komentar'), ('A kind of class', 'Sejenis class')], 0,
    ('Only one file in a program may use them.', 'Hanya satu file dalam sebuah program yang boleh memakainya.')),
  Q(('What does `$"{a} + {b}"` produce for a = 2, b = 3?', 'Apa hasil `$"{a} + {b}"` untuk a = 2, b = 3?'),
    [('"2 + 3"', '"2 + 3"'), ('"5"', '"5"'), ('"{a} + {b}"', '"{a} + {b}"')], 0,
    ('Each {…} is replaced by the value.', 'Setiap {…} diganti dengan nilainya.')),
  Q(('What happens when code reads `arr[5]` from a 2-element array?', 'Apa yang terjadi ketika kode membaca `arr[5]` dari array berisi 2 elemen?'),
    [('An IndexOutOfRangeException is thrown', 'IndexOutOfRangeException dilempar'), ('It returns 0', 'Mengembalikan 0'), ('It reads random memory', 'Membaca memori acak')], 0,
    ('.NET checks every index.', '.NET memeriksa setiap indeks.')),
  Q(('What does an error code like CS1503 tell you?', 'Apa yang diberitahukan kode error seperti CS1503?'),
    [('A specific compiler error you can look up', 'Error compiler tertentu yang bisa kamu cari'), ('The line number', 'Nomor baris'), ('A warning', 'Sebuah warning')], 0,
    ('The line and column come before it.', 'Baris dan kolom ditulis sebelumnya.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('Declaring variables, int, long, double, decimal, bool, char and string, var, const, value and reference types, nullable types, and converting with Parse, TryParse and casts.',
   'Mendeklarasikan variabel, int, long, double, decimal, bool, char, dan string, var, const, tipe nilai dan tipe referensi, tipe nullable, serta konversi dengan Parse, TryParse, dan cast.'),
  20, [
  M('''
  ## Declaring variables

  A variable has a type and a name: `int count = 3;`. `var` lets the compiler infer the type from the value (`var city = "Bandung";` is a `string`); the type is still fixed. Common types:

  - `int` (32-bit) and `long` (64-bit) for whole numbers.
  - `double` for measurements, and `decimal` for **money**, because it stores decimal fractions exactly.
  - `bool`, `char` (one UTF-16 character, in single quotes) and `string`.

  C# requires a local variable to be assigned before it is read; the compiler rejects code that might read an unassigned variable.
  ''', '''
  ## Mendeklarasikan variabel

  Variabel punya tipe dan nama: `int count = 3;`. `var` membiarkan compiler menyimpulkan tipe dari nilainya (`var city = "Bandung";` bertipe `string`); tipenya tetap tidak berubah. Tipe yang umum:

  - `int` (32-bit) dan `long` (64-bit) untuk bilangan bulat.
  - `double` untuk ukuran, dan `decimal` untuk **uang**, karena menyimpan pecahan desimal dengan tepat.
  - `bool`, `char` (satu karakter UTF-16, dalam tanda kutip tunggal), dan `string`.

  C# mewajibkan variabel lokal diberi nilai sebelum dibaca; compiler menolak kode yang mungkin membaca variabel yang belum diberi nilai.
  '''),
  R('''
  int count = 3;
  count += 1;
  long population = 8_100_000_000; // _ separates digits
  double distance = 12.5;
  decimal price = 12500.50m;        // m marks a decimal literal
  bool paid = true;
  char grade = 'A';
  string name = "Sari";
  var city = "Bandung";             // inferred: string
  Console.WriteLine($"{count} {population} {distance} {price} {paid} {grade} {name} {city}");
  Console.WriteLine($"{0.1 + 0.2} vs {0.1m + 0.2m}");
  Console.WriteLine($"{int.MaxValue} {long.MaxValue}");
  '''),
  M('''
  `0.1 + 0.2` in `double` is not exactly `0.3`, because binary floating point cannot store 0.1 exactly; `decimal` can, which is why it is used for prices and balances.

  ## Constants, value types and null

  `const` declares a value fixed at compile time. Types like `int`, `double`, `bool` and structs are **value types**: assigning copies the value. Classes, arrays and `string` are **reference types**: a variable holds a reference to an object (lesson 17). Value types cannot be `null` unless you mark them nullable with `?`: `int? age = null;`.
  ''', '''
  `0.1 + 0.2` dalam `double` tidak tepat `0.3`, karena floating point biner tidak bisa menyimpan 0,1 dengan tepat; `decimal` bisa, itulah sebabnya ia dipakai untuk harga dan saldo.

  ## Konstanta, tipe nilai, dan null

  `const` mendeklarasikan nilai yang tetap sejak kompilasi. Tipe seperti `int`, `double`, `bool`, dan struct adalah **tipe nilai**: memberikannya berarti menyalin nilai. Class, array, dan `string` adalah **tipe referensi**: variabel menyimpan referensi ke sebuah objek (pelajaran 17). Tipe nilai tidak bisa `null` kecuali kamu menandainya nullable dengan `?`: `int? age = null;`.
  '''),
  R('''
  const decimal TaxRate = 0.11m;
  const int MaxUsers = 100;
  Console.WriteLine($"{MaxUsers} {TaxRate} {20000m * (1 + TaxRate)}");

  int a = 5;
  int b = a; // a copy
  b++;
  Console.WriteLine($"{a} {b}");

  int? age = null;
  Console.WriteLine($"{age.HasValue} {age ?? -1}");
  age = 30;
  Console.WriteLine($"{age.HasValue} {age.Value}");
  '''),
  M('''
  `??` gives a fallback when the left side is `null`.

  ## Converting values

  C# converts silently only when no information can be lost (`int` to `long` or `double`). The other direction needs a **cast**, `(int)9.99`, which drops the fraction. Text becomes a number with `int.Parse("42")`, which throws on bad input, or `int.TryParse(text, out int n)`, which returns `false` instead and is the right choice for user input. `Convert.ToInt32(3.5)` rounds rather than truncates.
  ''', '''
  `??` memberi nilai cadangan ketika sisi kirinya `null`.

  ## Mengonversi nilai

  C# mengonversi diam-diam hanya ketika tidak ada informasi yang bisa hilang (`int` ke `long` atau `double`). Arah sebaliknya butuh **cast**, `(int)9.99`, yang membuang pecahan. Teks menjadi angka dengan `int.Parse("42")`, yang melempar exception untuk input yang salah, atau `int.TryParse(teks, out int n)`, yang mengembalikan `false` sebagai gantinya dan merupakan pilihan tepat untuk input pengguna. `Convert.ToInt32(3.5)` membulatkan, bukan memotong.
  '''),
  R('''
  int whole = 7 / 2;            // 3: integer division
  double exact = 7 / 2.0;       // 3.5
  double ratio = (double)1 / 3;
  int truncated = (int)9.99;    // 9
  long big = whole;             // widening: no cast needed
  Console.WriteLine($"{whole} {exact} {ratio:F4} {truncated} {big}");

  int n = int.Parse("42");
  Console.WriteLine(n + 1);
  foreach (string text in new[] { "17", "abc", "3.5" })
  {
      if (int.TryParse(text, out int value))
          Console.WriteLine($"{text} -> {value}");
      else
          Console.WriteLine($"{text} is not a whole number");
  }
  Console.WriteLine($"{double.Parse("3.5") * 2} {Convert.ToInt32(3.5)} {Convert.ToInt32(2.5)}");
  '''),
  M('''
  `Convert.ToInt32` rounds halves to the nearest **even** number ("banker's rounding"), so both 3.5 and 4.5 become 4 and 2.5 becomes 2. `{ratio:F4}` formats with four decimals.
  ''', '''
  `Convert.ToInt32` membulatkan setengah ke bilangan **genap** terdekat ("banker's rounding"), sehingga 3,5 dan 4,5 sama-sama menjadi 4 dan 2,5 menjadi 2. `{ratio:F4}` memformat dengan empat desimal.
  '''),
], [
  Q(('Which type should hold money amounts?', 'Tipe mana yang sebaiknya menyimpan jumlah uang?'),
    [('`decimal`', '`decimal`'), ('`double`', '`double`'), ('`float`', '`float`')], 0,
    ('It stores decimal fractions exactly.', 'Ia menyimpan pecahan desimal dengan tepat.')),
  Q(('What does `var x = 4;` make x?', 'Menjadi apa x pada `var x = 4;`?'),
    [('An int', 'Sebuah int'), ('Any type', 'Tipe apa saja'), ('A string', 'Sebuah string')], 0,
    ('The type is inferred once and fixed.', 'Tipenya disimpulkan sekali dan tetap.')),
  Q(('Why use `int.TryParse` for user input?', 'Mengapa memakai `int.TryParse` untuk input pengguna?'),
    [('It returns false instead of throwing on bad text', 'Ia mengembalikan false alih-alih melempar exception untuk teks yang salah'), ('It is the only parser', 'Itu satu-satunya parser'), ('It rounds', 'Ia membulatkan')], 0,
    ('int.Parse throws FormatException.', 'int.Parse melempar FormatException.')),
  Q(('Can a plain `int` be null?', 'Bisakah `int` biasa bernilai null?'),
    [('No, use `int?`', 'Tidak, pakai `int?`'), ('Yes', 'Ya'), ('Only in classes', 'Hanya di class')], 0,
    ('Value types need ? to be nullable.', 'Tipe nilai butuh ? agar bisa null.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic and integer division, %, increment and compound assignment, comparisons and logic with short-circuiting, the null operators ?? and ?., bitwise operators, and checked overflow.',
   'Aritmetika dan pembagian bilangan bulat, %, increment dan assignment gabungan, perbandingan dan logika dengan short-circuit, operator null ?? dan ?., operator bitwise, dan overflow yang diperiksa.'),
  20, [
  M('''
  ## Arithmetic

  `+ - * /` follow the usual precedence. Dividing two integers truncates toward zero, and `%` gives the remainder with the sign of the left operand. `x += 5` updates in place and `x++` adds one. `Math` provides `Pow`, `Sqrt`, `Round`, `Abs`, `Max` and friends.
  ''', '''
  ## Aritmetika

  `+ - * /` mengikuti prioritas yang biasa. Membagi dua bilangan bulat memotong ke arah nol, dan `%` memberi sisa bagi dengan tanda operan kirinya. `x += 5` memperbarui di tempat dan `x++` menambah satu. `Math` menyediakan `Pow`, `Sqrt`, `Round`, `Abs`, `Max`, dan kawan-kawannya.
  '''),
  R('''
  Console.WriteLine($"{17 + 5} {17 - 5} {17 * 5} {17 / 5} {17 % 5}");
  Console.WriteLine($"{-7 / 2} {-7 % 2} {17 / 5.0}");
  Console.WriteLine($"{Math.Pow(2, 10)} {Math.Sqrt(81)} {Math.Round(2.5)} {Math.Round(2.5, MidpointRounding.AwayFromZero)} {Math.Abs(-4)}");
  int stock = 10;
  stock -= 3;
  stock *= 2;
  stock++;
  Console.WriteLine(stock);
  int seconds = 3725;
  Console.WriteLine($"{seconds / 3600}:{seconds % 3600 / 60:D2}:{seconds % 60:D2}");
  '''),
  M('''
  `Math.Round(2.5)` gives 2: by default .NET rounds halves to the nearest even number. Pass `MidpointRounding.AwayFromZero` for the school rule. `{x:D2}` pads an integer to two digits.

  ## Comparison, logic and null operators

  Comparisons return `bool`. `&&` and `||` **short-circuit**: the right side runs only when needed, so `n != 0 && total / n > 10` is safe. Two operators help with `null`: `a ?? b` gives `b` when `a` is null, and `a?.Length` gives `null` instead of throwing when `a` is null.
  ''', '''
  `Math.Round(2.5)` menghasilkan 2: secara bawaan .NET membulatkan setengah ke bilangan genap terdekat. Berikan `MidpointRounding.AwayFromZero` untuk aturan seperti di sekolah. `{x:D2}` mengisi integer sampai dua digit.

  ## Perbandingan, logika, dan operator null

  Perbandingan mengembalikan `bool`. `&&` dan `||` melakukan **short-circuit**: sisi kanan hanya berjalan bila perlu, sehingga `n != 0 && total / n > 10` aman. Dua operator membantu urusan `null`: `a ?? b` memberi `b` ketika `a` null, dan `a?.Length` memberi `null` alih-alih melempar exception ketika `a` null.
  '''),
  R('''
  int age = 20, n = 0, total = 50;
  Console.WriteLine($"{age >= 18} {age == 21} {age != 21}");
  Console.WriteLine($"{age > 18 && age < 30} {age < 13 || age > 60} {!(age > 18)}");
  Console.WriteLine(n != 0 && total / n > 10 ? "high average" : "no average");

  string? nickname = null;
  Console.WriteLine(nickname ?? "(no nickname)");
  Console.WriteLine(nickname?.Length ?? 0);
  nickname ??= "Sari"; // assign only if null
  Console.WriteLine($"{nickname} {nickname.Length}");
  Console.WriteLine($"{"apple" == "apple"} {string.Compare("apple", "banana") < 0}");
  '''),
  M('''
  `==` on strings compares their contents in C#. `string.Compare` orders them.

  ## Bits and overflow

  `& | ^ ~ << >>` work on bits; `[Flags]` enums use them for sets of options. By default integer arithmetic **wraps around** silently on overflow. Wrap a calculation in `checked(…)` (or enable checking for the whole project) to get an `OverflowException` instead.
  ''', '''
  `==` pada string membandingkan isinya di C#. `string.Compare` mengurutkannya.

  ## Bit dan overflow

  `& | ^ ~ << >>` bekerja pada bit; enum `[Flags]` memakainya untuk kumpulan pilihan. Secara bawaan aritmetika integer **berputar** diam-diam saat overflow. Bungkus perhitungan dengan `checked(…)` (atau aktifkan pemeriksaan untuk seluruh proyek) agar mendapat `OverflowException` sebagai gantinya.
  '''),
  R('''
  var perms = Permission.Read | Permission.Write;
  Console.WriteLine($"{perms} {perms.HasFlag(Permission.Write)} {(perms & Permission.Exec) != 0}");
  perms &= ~Permission.Write;
  Console.WriteLine($"{perms} {1 << 10} {0x2A ^ 0xFF}");

  int big = int.MaxValue;
  Console.WriteLine(unchecked(big + 1));
  try
  {
      int next = checked(big + 1);
      Console.WriteLine(next);
  }
  catch (OverflowException)
  {
      Console.WriteLine("checked: overflow detected");
  }

  [Flags]
  enum Permission { None = 0, Read = 1, Write = 2, Exec = 4 }
  '''),
  M('''
  A `[Flags]` enum prints the names of the set bits. Type declarations such as the `enum` go after the top-level statements in the same file.
  ''', '''
  Enum `[Flags]` mencetak nama bit-bit yang menyala. Deklarasi tipe seperti `enum` ditaruh setelah top-level statement di file yang sama.
  '''),
], [
  Q(('What is `Math.Round(2.5)` in .NET?', 'Berapa `Math.Round(2.5)` di .NET?'),
    [('2', '2'), ('3', '3'), ('2.5', '2.5')], 0,
    ('Halves go to the nearest even number by default.', 'Setengah dibulatkan ke genap terdekat secara bawaan.')),
  Q(('What does `name?.Length` give when name is null?', 'Apa hasil `name?.Length` ketika name bernilai null?'),
    [('null', 'null'), ('0', '0'), ('An exception', 'Exception')], 0,
    ('Combine with ?? for a default.', 'Gabungkan dengan ?? untuk nilai bawaan.')),
  Q(('What does `int.MaxValue + 1` give without checked?', 'Apa hasil `int.MaxValue + 1` tanpa checked?'),
    [('int.MinValue (it wraps)', 'int.MinValue (berputar)'), ('An exception', 'Exception'), ('int.MaxValue', 'int.MaxValue')], 0,
    ('checked(...) throws OverflowException.', 'checked(...) melempar OverflowException.')),
  Q(('How does `==` compare two strings in C#?', 'Bagaimana `==` membandingkan dua string di C#?'),
    [('By content', 'Berdasarkan isi'), ('By reference', 'Berdasarkan referensi'), ('By length', 'Berdasarkan panjang')], 0,
    ('string overloads ==.', 'string meng-overload ==.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Immutable strings, Length, Substring, IndexOf, Contains, Replace, Split and Join, Trim and case, comparing with StringComparison, StringBuilder, and format strings.',
   'String yang immutable, Length, Substring, IndexOf, Contains, Replace, Split dan Join, Trim dan besar kecil huruf, membandingkan dengan StringComparison, StringBuilder, dan string format.'),
  25, [
  M('''
  ## Strings are immutable

  A `string` never changes after it is created: methods like `ToUpper`, `Replace` and `Trim` return a **new** string. Useful members: `Length`, `s[i]` (a `char`), `Substring(start, length)`, `IndexOf` (−1 when missing), `Contains`, `StartsWith`, `EndsWith`, `Split`, `string.Join`. Indexes start at 0.
  ''', '''
  ## String bersifat immutable

  `string` tidak pernah berubah setelah dibuat: method seperti `ToUpper`, `Replace`, dan `Trim` mengembalikan string **baru**. Member yang berguna: `Length`, `s[i]` (sebuah `char`), `Substring(start, length)`, `IndexOf` (−1 jika tidak ada), `Contains`, `StartsWith`, `EndsWith`, `Split`, `string.Join`. Indeks dimulai dari 0.
  '''),
  R('''
  string email = "sari.dewi@example.com";
  int at = email.IndexOf('@');
  Console.WriteLine($"{email.Length} {at}");
  Console.WriteLine($"{email.Substring(0, at)} | {email.Substring(at + 1)} | {email[^3..]}");
  Console.WriteLine($"{email.EndsWith(".com")} {email.Contains("dewi")} {email.IndexOf("xyz")}");

  string messy = "  Hello, World  ";
  string clean = messy.Trim();
  Console.WriteLine($"[{clean}] [{messy}] {clean.ToUpper()} {clean.Replace("World", "Dunia")}");
  string[] parts = "nasi,mie,,sate".Split(',');
  Console.WriteLine($"{parts.Length} {string.Join(" | ", parts)}");
  Console.WriteLine(string.Join("-", "a  b   c".Split(' ', StringSplitOptions.RemoveEmptyEntries)));
  '''),
  M('''
  `email[^3..]` uses a **range**: `^3` counts from the end, so it takes the last three characters. `StringSplitOptions.RemoveEmptyEntries` drops the empty pieces between repeated separators. `Trim` left `messy` unchanged because strings are immutable.

  ## Comparing and changing case

  `==` compares exactly. For case-insensitive comparisons pass `StringComparison.OrdinalIgnoreCase` to `Equals`, `StartsWith` or `Contains`, rather than lower-casing both sides. `char` has helpers such as `char.IsDigit`, `char.IsLetter` and `char.ToUpper`.
  ''', '''
  `email[^3..]` memakai **range**: `^3` menghitung dari belakang, jadi mengambil tiga karakter terakhir. `StringSplitOptions.RemoveEmptyEntries` membuang potongan kosong di antara pemisah yang berulang. `Trim` tidak mengubah `messy` karena string bersifat immutable.

  ## Membandingkan dan mengubah besar kecil huruf

  `==` membandingkan secara persis. Untuk perbandingan yang tidak membedakan besar kecil huruf, berikan `StringComparison.OrdinalIgnoreCase` ke `Equals`, `StartsWith`, atau `Contains`, alih-alih mengubah kedua sisi menjadi huruf kecil. `char` punya fungsi bantu seperti `char.IsDigit`, `char.IsLetter`, dan `char.ToUpper`.
  '''),
  R('''
  string input = "YES";
  Console.WriteLine($"{input == "yes"} {input.Equals("yes", StringComparison.OrdinalIgnoreCase)}");

  string text = "Halo, Dunia 2026";
  int digits = 0;
  foreach (char c in text)
  {
      if (char.IsDigit(c)) digits++;
  }
  char[] chars = text.ToCharArray();
  Array.Reverse(chars);
  Console.WriteLine($"{digits} digits, reversed: {new string(chars)}");
  Console.WriteLine($"{"café".Length} chars, {new string('-', 10)}");
  string title = string.Join(" ", "budi santoso".Split(' ').Select(w => char.ToUpper(w[0]) + w.Substring(1)));
  Console.WriteLine(title);
  '''),
  M('''
  A .NET `string` is a sequence of UTF-16 characters, so `"café".Length` is 4. `Select` (from LINQ, lesson 16) transforms each word.

  ## Building strings and formatting

  Because strings are immutable, `s += x` in a loop creates a new string every time. `StringBuilder` (in `System.Text`) appends into one growing buffer and is the right tool for loops. Interpolation and `string.Format` accept an **alignment** and a **format**: `{name,-8}` left-aligns in 8 columns, `{price,10:N2}` right-aligns with thousands separators and 2 decimals.
  ''', '''
  `string` .NET adalah deretan karakter UTF-16, jadi `"café".Length` bernilai 4. `Select` (dari LINQ, pelajaran 16) mengubah setiap kata.

  ## Menyusun string dan memformat

  Karena string bersifat immutable, `s += x` di dalam loop membuat string baru setiap kali. `StringBuilder` (di `System.Text`) menambahkan ke satu buffer yang membesar dan merupakan alat yang tepat untuk loop. Interpolasi dan `string.Format` menerima **alignment** dan **format**: `{name,-8}` rata kiri dalam 8 kolom, `{price,10:N2}` rata kanan dengan pemisah ribuan dan 2 desimal.
  '''),
  R('''
  using System.Text;

  var sb = new StringBuilder();
  for (int i = 1; i <= 5; i++)
  {
      sb.Append(i * i);
      if (i < 5) sb.Append(", ");
  }
  Console.WriteLine(sb.ToString());

  Console.WriteLine($"{"item",-8}|{"price",10}|");
  Console.WriteLine($"{"tea",-8}|{5000m,10:N2}|");
  Console.WriteLine($"{"rice",-8}|{125000.5m,10:N2}|");
  Console.WriteLine(string.Format("{0} has {1:F1}% of {2:N0}", "Sari", 12.345, 1234567));
  Console.WriteLine($"{7:D3} {255:X} {0.256:P1}");
  '''),
], [
  Q(('What does `s.ToUpper()` do to s?', 'Apa yang dilakukan `s.ToUpper()` terhadap s?'),
    [('Nothing; it returns a new string', 'Tidak ada; ia mengembalikan string baru'), ('Changes s in place', 'Mengubah s di tempat'), ('Throws', 'Melempar exception')], 0,
    ('Strings are immutable.', 'String bersifat immutable.')),
  Q(('What does `s.IndexOf("x")` return when "x" is missing?', 'Apa yang dikembalikan `s.IndexOf("x")` ketika "x" tidak ada?'),
    [('-1', '-1'), ('0', '0'), ('null', 'null')], 0,
    ('Check before using it as an index.', 'Periksa sebelum memakainya sebagai indeks.')),
  Q(('Why use StringBuilder in a loop?', 'Mengapa memakai StringBuilder di dalam loop?'),
    [('It appends into one buffer instead of creating a new string each time', 'Ia menambahkan ke satu buffer alih-alih membuat string baru setiap kali'), ('It is required', 'Diwajibkan'), ('It sorts text', 'Ia mengurutkan teks')], 0,
    ('Call ToString at the end.', 'Panggil ToString di akhir.')),
  Q(('What does `{price,10:N2}` do?', 'Apa yang dilakukan `{price,10:N2}`?'),
    [('Right-aligns in 10 columns with separators and 2 decimals', 'Rata kanan dalam 10 kolom dengan pemisah dan 2 desimal'), ('Prints 10 decimals', 'Mencetak 10 desimal'), ('Left-aligns', 'Rata kiri')], 0,
    ('A negative width left-aligns.', 'Lebar negatif berarti rata kiri.')),
])
