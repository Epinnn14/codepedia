import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'java'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What Java is and where it runs, the shape of a Java program, System.out.println, comments, and reading compile errors and exceptions.',
   'Apa itu Java dan di mana ia berjalan, bentuk program Java, System.out.println, komentar, serta membaca error kompilasi dan exception.'),
  15, [
  M('''
  ## What Java is

  Java is a statically typed, object-oriented language that compiles to **bytecode** for the Java Virtual Machine (JVM). The same compiled program runs on any machine with a JVM, which is why Java runs bank systems, Android apps (through Kotlin's and Java's shared platform), big-data tools and countless web back ends. It has garbage collection, a huge standard library and a very mature ecosystem.

  On this page your code is compiled with `javac` and then turned into WebAssembly by **TeaVM**, so it runs in your browser without a JVM. Almost all of the language works; a few library parts do not (threads, files), and the lessons say so where it matters.
  ''', '''
  ## Apa itu Java

  Java adalah bahasa berorientasi objek dengan tipe statis yang dikompilasi menjadi **bytecode** untuk Java Virtual Machine (JVM). Program yang sama yang sudah dikompilasi berjalan di mesin mana pun yang punya JVM, itulah sebabnya Java menjalankan sistem bank, aplikasi Android (lewat platform yang sama dengan Kotlin), alat big data, dan banyak sekali back end web. Bahasa ini punya garbage collection, pustaka standar yang sangat besar, dan ekosistem yang sangat matang.

  Di halaman ini kodemu dikompilasi dengan `javac` lalu diubah menjadi WebAssembly oleh **TeaVM**, sehingga ia berjalan di browsermu tanpa JVM. Hampir seluruh bahasanya bekerja; beberapa bagian pustaka tidak (thread, file), dan pelajaran menyebutkannya di tempat yang penting.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  All Java code lives inside a **class**. A program starts in the method `public static void main(String[] args)`. `System.out.println` prints a value and ends the line; `System.out.print` does not end it. Statements end with a semicolon.
  ''', '''
  ## Program pertamamu

  Semua kode Java berada di dalam sebuah **class**. Program dimulai di method `public static void main(String[] args)`. `System.out.println` mencetak sebuah nilai lalu mengakhiri baris; `System.out.print` tidak mengakhirinya. Pernyataan diakhiri titik koma.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          System.out.println("hello what can we build now?");
          System.out.print("no newline, ");
          System.out.println("then one");
          System.out.println("2 + 3 = " + (2 + 3));
      }
  }
  '''),
  M('''
  - `public class Main` must match the file name `Main.java`.
  - `public` means visible everywhere, `static` means the method belongs to the class rather than an object, `void` means it returns nothing.
  - `+` joins text; the parentheses around `2 + 3` make the addition happen before joining, otherwise you would get `23`.

  ## Comments

  `//` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a class or method is **Javadoc**, from which documentation pages are generated.

  ## Compile errors

  `javac` checks the whole program before anything runs. A mistake such as assigning text to an `int` is reported with the file, the line and a description, and nothing runs.
  ''', '''
  - `public class Main` harus sama dengan nama file `Main.java`.
  - `public` berarti terlihat di mana saja, `static` berarti method itu milik class, bukan milik objek, `void` berarti ia tidak mengembalikan apa pun.
  - `+` menggabungkan teks; tanda kurung di sekitar `2 + 3` membuat penjumlahannya terjadi sebelum penggabungan, kalau tidak kamu akan mendapat `23`.

  ## Komentar

  Komentar `//` berlaku sampai akhir baris, `/* … */` bisa mencakup beberapa baris, dan `/** … */` di atas class atau method adalah **Javadoc**, sumber pembuatan halaman dokumentasi.

  ## Error kompilasi

  `javac` memeriksa seluruh program sebelum apa pun berjalan. Kesalahan seperti memberikan teks ke `int` dilaporkan bersama file, baris, dan deskripsinya, dan tidak ada yang dijalankan.
  '''),
  R('''
  public class Main {
      /** Prints a greeting. */
      public static void main(String[] args) {
          System.out.println("start");
          int year = "2026"; // text is not a number
          System.out.println(year);
      }
  }
  '''),
  M('''
  ## Exceptions at run time

  Some problems only appear while the program runs, such as calling a method on `null`. Java then throws an **exception**: the program stops and prints its type and the line (`Main.java:5`). Output printed before it stays.
  ''', '''
  ## Exception saat berjalan

  Beberapa masalah baru muncul ketika program berjalan, seperti memanggil method pada `null`. Java lalu melempar **exception**: program berhenti dan mencetak jenisnya serta barisnya (`Main.java:5`). Output yang tercetak sebelumnya tetap ada.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          System.out.println("start");
          String name = null;
          System.out.println(name.length());
      }
  }
  '''),
  M('''
  ## Running Java on your computer

  Install a JDK (for example Eclipse Temurin 21 or 25). A single file runs directly with `java Main.java`. For bigger programs, `javac Main.java` compiles to `Main.class` and `java Main` runs it; real projects use a build tool such as **Gradle** or **Maven** and an editor such as IntelliJ IDEA or VS Code with the Java extensions.
  ''', '''
  ## Menjalankan Java di komputermu

  Pasang JDK (misalnya Eclipse Temurin 21 atau 25). Satu file langsung berjalan dengan `java Main.java`. Untuk program yang lebih besar, `javac Main.java` mengompilasi menjadi `Main.class` dan `java Main` menjalankannya; proyek sungguhan memakai build tool seperti **Gradle** atau **Maven** dan editor seperti IntelliJ IDEA atau VS Code dengan ekstensi Java.
  '''),
], [
  Q(('Where does a Java program start?', 'Di mana program Java dimulai?'),
    [('At the first line of the file', 'Di baris pertama file'), ('In `public static void main(String[] args)`', 'Di `public static void main(String[] args)`'), ('In the constructor', 'Di constructor')], 1,
    ('The JVM calls `main` of the class you run.', 'JVM memanggil `main` dari class yang kamu jalankan.')),
  Q(('What does `System.out.println("1" + 2 + 3)` print?', 'Apa yang dicetak `System.out.println("1" + 2 + 3)`?'),
    [('`6`', '`6`'), ('`123`', '`123`'), ('`15`', '`15`')], 1,
    ('Once a string is involved, `+` joins from left to right.', 'Begitu ada string, `+` menggabungkan dari kiri ke kanan.')),
  Q(('What is a `/** … */` comment for?', 'Untuk apa komentar `/** … */`?'),
    [('Disabling code', 'Menonaktifkan kode'), ('Javadoc documentation', 'Dokumentasi Javadoc'), ('Compiler settings', 'Pengaturan compiler')], 1,
    ('Tools turn it into HTML documentation.', 'Alat mengubahnya menjadi dokumentasi HTML.')),
  Q(('When does a compile error appear?', 'Kapan error kompilasi muncul?'),
    [('Before anything runs', 'Sebelum apa pun berjalan'), ('Only when that line runs', 'Hanya ketika baris itu berjalan'), ('Never in Java', 'Tidak pernah di Java')], 0,
    ('javac checks the whole program first.', 'javac memeriksa seluruh program lebih dulu.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('Declaring variables, the eight primitive types, String and other reference types, var, final constants, casting, and parsing numbers from text.',
   'Mendeklarasikan variabel, delapan tipe primitif, String dan tipe referensi lain, var, konstanta final, casting, dan mengurai angka dari teks.'),
  20, [
  M('''
  ## Declaring variables

  A variable has a type, written before its name: `int count = 3;`. The type never changes. Local variables must be given a value before they are read; the compiler refuses to read an unassigned one. `var` lets the compiler infer the type from the value (the type is still fixed).
  ''', '''
  ## Mendeklarasikan variabel

  Variabel punya tipe, ditulis sebelum namanya: `int count = 3;`. Tipenya tidak pernah berubah. Variabel lokal harus diberi nilai sebelum dibaca; compiler menolak membaca variabel yang belum diisi. `var` membuat compiler menyimpulkan tipe dari nilainya (tipenya tetap tidak berubah).
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int count = 3;
          count = count + 1;
          String city = "Bandung";
          var price = 12_500.0; // inferred: double
          boolean open = true;
          char grade = 'A';
          System.out.println(count + " " + city + " " + price + " " + open + " " + grade);
      }
  }
  '''),
  M('''
  ## Primitive and reference types

  Java has eight **primitive** types that hold plain values:

  | Type | Holds |
  | --- | --- |
  | `int` | whole numbers, about ±2.1 billion |
  | `long` | bigger whole numbers (write `10_000_000_000L`) |
  | `double` | numbers with a fraction (64-bit) |
  | `float`, `short`, `byte` | smaller sizes, rarely needed |
  | `boolean` | `true` or `false` |
  | `char` | one UTF-16 character, in single quotes |

  Everything else is a **reference type**: `String`, arrays, lists, your own classes. A reference variable can be `null`, meaning it refers to nothing.
  ''', '''
  ## Tipe primitif dan tipe referensi

  Java punya delapan tipe **primitif** yang menyimpan nilai biasa:

  | Tipe | Isi |
  | --- | --- |
  | `int` | bilangan bulat, sekitar ±2,1 miliar |
  | `long` | bilangan bulat yang lebih besar (tulis `10_000_000_000L`) |
  | `double` | bilangan dengan pecahan (64 bit) |
  | `float`, `short`, `byte` | ukuran yang lebih kecil, jarang dibutuhkan |
  | `boolean` | `true` atau `false` |
  | `char` | satu karakter UTF-16, dalam tanda kutip tunggal |

  Selain itu semuanya **tipe referensi**: `String`, array, list, class buatanmu sendiri. Variabel referensi bisa bernilai `null`, artinya tidak merujuk ke apa pun.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int max = Integer.MAX_VALUE;
          System.out.println(max + " " + (max + 1));
          long big = 10_000_000_000L;
          System.out.println(big * 3);
          double d = 7.0 / 2;
          System.out.println(d + " " + (7 / 2));
          String nothing = null;
          System.out.println(nothing == null);
      }
  }
  '''),
  M('''
  `int` overflows silently: one past the maximum wraps to the minimum. Use `long` (or `Math.addExact`, which throws on overflow) when values can get large.

  ## Constants

  `final` makes a variable unchangeable after it is set. Class-level constants are written `static final` in `UPPER_CASE`.
  ''', '''
  `int` meluap secara diam-diam: satu lewat nilai maksimum berputar ke nilai minimum. Pakai `long` (atau `Math.addExact`, yang melempar error saat meluap) ketika nilainya bisa membesar.

  ## Konstanta

  `final` membuat variabel tidak bisa diubah setelah diisi. Konstanta tingkat class ditulis `static final` dengan `HURUF_BESAR`.
  '''),
  R('''
  public class Main {
      static final double TAX_RATE = 0.11;
      static final int MAX_ITEMS = 50;

      public static void main(String[] args) {
          final int price = 150_000;
          double tax = price * TAX_RATE;
          System.out.println(tax + " " + MAX_ITEMS);
          price = 200_000;
      }
  }
  '''),
  M('''
  ## Casting and parsing

  Java widens automatically when no information is lost (`int` to `long` or `double`). Narrowing needs a **cast**, `(int) 7.9`, which cuts off the fraction. Text is turned into numbers with `Integer.parseInt` and `Double.parseDouble`, which throw a `NumberFormatException` for bad input; `String.valueOf` and `+ ""` go the other way.
  ''', '''
  ## Casting dan mengurai

  Java melebarkan tipe secara otomatis ketika tidak ada informasi yang hilang (`int` ke `long` atau `double`). Menyempitkan butuh **cast**, `(int) 7.9`, yang memotong pecahannya. Teks diubah menjadi angka dengan `Integer.parseInt` dan `Double.parseDouble`, yang melempar `NumberFormatException` untuk input yang salah; `String.valueOf` dan `+ ""` mengubah ke arah sebaliknya.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int items = 3;
          double price = 12500;          // int widened to double
          double total = price * items;  // items widened too
          int whole = (int) 7.9;
          long rounded = Math.round(7.5);
          System.out.println(total + " " + whole + " " + rounded);

          int n = Integer.parseInt("42");
          double x = Double.parseDouble("3.5");
          String s = String.valueOf(99) + "!";
          System.out.println((n + 1) + " " + (x * 2) + " " + s);
          System.out.println(Integer.parseInt("4x2"));
      }
  }
  '''),
], [
  Q(('Which type holds a number with a fraction?', 'Tipe mana yang menyimpan bilangan berpecahan?'),
    [('`int`', '`int`'), ('`double`', '`double`'), ('`char`', '`char`')], 1,
    ('`int` holds whole numbers only.', '`int` hanya menyimpan bilangan bulat.')),
  Q(('What is `Integer.MAX_VALUE + 1`?', 'Berapa `Integer.MAX_VALUE + 1`?'),
    [('An error', 'Error'), ('`Integer.MIN_VALUE` (it wraps around)', '`Integer.MIN_VALUE` (berputar)'), ('A long', 'Sebuah long')], 1,
    ('int overflow is silent.', 'Overflow int terjadi diam-diam.')),
  Q(('What does `(int) 7.9` give?', 'Apa hasil `(int) 7.9`?'),
    [('`8`', '`8`'), ('`7`', '`7`'), ('A compile error', 'Error kompilasi')], 1,
    ('Casting to int drops the fraction.', 'Cast ke int membuang pecahan.')),
  Q(('What does `var x = 5;` declare?', 'Apa yang dideklarasikan `var x = 5;`?'),
    [('A variable of any type', 'Variabel bertipe apa saja'), ('An `int`, inferred from the value', 'Sebuah `int`, disimpulkan dari nilainya'), ('A constant', 'Sebuah konstanta')], 1,
    ('The type is still fixed at compile time.', 'Tipenya tetap ditetapkan saat kompilasi.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic and integer division, % and Math, comparison with == versus equals, logical operators, the ternary operator, and compound assignment.',
   'Aritmetika dan pembagian bilangan bulat, % dan Math, perbandingan dengan == versus equals, operator logika, operator ternary, dan penugasan gabungan.'),
  15, [
  M('''
  ## Arithmetic

  `+ - * / %` work as usual. When both sides are integers, `/` divides as integers (the fraction is dropped) and `%` gives the remainder, which keeps the sign of the left side; `Math.floorMod` always gives a non-negative remainder for a positive divisor. Make one side `double` to get a fraction. `Math` has `pow`, `sqrt`, `abs`, `max`, `round` and more.
  ''', '''
  ## Aritmetika

  `+ - * / %` bekerja seperti biasa. Ketika kedua sisi bilangan bulat, `/` membagi sebagai bilangan bulat (pecahannya dibuang) dan `%` menghasilkan sisa bagi, yang mengikuti tanda sisi kiri; `Math.floorMod` selalu menghasilkan sisa tidak negatif untuk pembagi positif. Jadikan salah satu sisi `double` untuk mendapat pecahan. `Math` punya `pow`, `sqrt`, `abs`, `max`, `round`, dan lainnya.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int a = 17, b = 5;
          System.out.println((a + b) + " " + (a - b) + " " + (a * b) + " " + (a / b) + " " + (a % b));
          System.out.println((double) a / b + " " + (-17 / 5) + " " + (-17 % 5) + " " + Math.floorMod(-17, 5));
          System.out.println(Math.pow(2, 10) + " " + Math.sqrt(2) + " " + Math.abs(-4) + " " + Math.max(3, 9));
          System.out.println(0.1 + 0.2);
      }
  }
  '''),
  M('''
  Floating-point numbers are binary approximations, so `0.1 + 0.2` is not exactly `0.3`. For money, use whole units (rupiah, cents) in a `long`, or `BigDecimal`.

  ## Comparison: == and equals

  `== != < <= > >=` compare primitives by value. For objects, `==` asks "is this the **same object**?", not "same content". Compare strings and other objects with `.equals(…)`. This is one of the most common Java bugs.
  ''', '''
  Bilangan floating-point adalah pendekatan biner, sehingga `0.1 + 0.2` tidak persis `0.3`. Untuk uang, pakai satuan utuh (rupiah, sen) dalam `long`, atau `BigDecimal`.

  ## Perbandingan: == dan equals

  `== != < <= > >=` membandingkan primitif berdasarkan nilainya. Untuk objek, `==` bertanya "apakah ini **objek yang sama**?", bukan "isinya sama". Bandingkan string dan objek lain dengan `.equals(…)`. Ini salah satu bug Java yang paling umum.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String a = "java";
          String b = new String("java");
          System.out.println(a == b);
          System.out.println(a.equals(b));
          System.out.println("Java".equalsIgnoreCase(a));
          System.out.println("apple".compareTo("banana") < 0);
          int score = 72;
          System.out.println(score >= 70 && score <= 100);
      }
  }
  '''),
  M('''
  `compareTo` returns a negative number, zero or a positive number, the same convention used for sorting.

  ## Logic and the ternary operator

  `&&` and `||` evaluate the right side only when needed (**short-circuit**), so `s != null && s.isEmpty()` is safe. `!` negates. `condition ? a : b` picks one of two values in an expression.
  ''', '''
  `compareTo` mengembalikan angka negatif, nol, atau positif, konvensi yang sama dengan yang dipakai untuk mengurutkan.

  ## Logika dan operator ternary

  `&&` dan `||` hanya menghitung sisi kanan jika perlu (**short-circuit**), sehingga `s != null && s.isEmpty()` aman. `!` adalah negasi. `kondisi ? a : b` memilih satu dari dua nilai dalam sebuah ekspresi.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String nickname = null;
          boolean hasNick = nickname != null && !nickname.isEmpty();
          System.out.println(hasNick);

          int items = 1;
          String label = items == 1 ? "item" : "items";
          System.out.println(items + " " + label);

          int age = 20;
          System.out.println(age >= 18 ? "adult" : "minor");
      }
  }
  '''),
  M('''
  ## Compound assignment and increments

  `+=`, `-=`, `*=`, `/=` and `%=` update a variable in place. `x++` increases `x` after using its value, `++x` before. Keep them on their own line to avoid confusion.
  ''', '''
  ## Penugasan gabungan dan increment

  `+=`, `-=`, `*=`, `/=`, dan `%=` memperbarui variabel di tempat. `x++` menaikkan `x` setelah nilainya dipakai, `++x` sebelumnya. Tulis di barisnya sendiri agar tidak membingungkan.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          int total = 10;
          total += 5;
          total *= 2;
          total -= 1;
          System.out.println(total);

          int i = 5;
          int a = i++; // a gets 5, then i becomes 6
          int b = ++i; // i becomes 7, then b gets 7
          System.out.println(a + " " + b + " " + i);
      }
  }
  '''),
], [
  Q(('What is `7 / 2` when both are `int`?', 'Berapa `7 / 2` jika keduanya `int`?'),
    [('`3.5`', '`3.5`'), ('`3`', '`3`'), ('`4`', '`4`')], 1,
    ('Integer division drops the fraction.', 'Pembagian bilangan bulat membuang pecahannya.')),
  Q(('How should you compare two strings’ contents?', 'Bagaimana membandingkan isi dua string?'),
    [('`a == b`', '`a == b`'), ('`a.equals(b)`', '`a.equals(b)`'), ('`a = b`', '`a = b`')], 1,
    ('`==` compares object identity.', '`==` membandingkan identitas objek.')),
  Q(('Why is `s != null && s.isEmpty()` safe when `s` is null?', 'Mengapa `s != null && s.isEmpty()` aman ketika `s` bernilai null?'),
    [('`&&` stops after a false left side', '`&&` berhenti setelah sisi kiri bernilai false'), ('isEmpty handles null', 'isEmpty menangani null'), ('It is not safe', 'Tidak aman')], 0,
    ('Short-circuit evaluation skips the right side.', 'Evaluasi short-circuit melewati sisi kanan.')),
  Q(('What is `Math.floorMod(-7, 3)`?', 'Berapa `Math.floorMod(-7, 3)`?'),
    [('`-1`', '`-1`'), ('`2`', '`2`'), ('`1`', '`1`')], 1,
    ('`-7 % 3` would give -1.', '`-7 % 3` akan menghasilkan -1.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Immutable strings, the most useful String methods, StringBuilder for building text, String.format and formatted, text blocks, and chars.',
   'String yang tidak bisa diubah, method String yang paling berguna, StringBuilder untuk membangun teks, String.format dan formatted, text block, dan char.'),
  20, [
  M('''
  ## Strings are immutable

  A `String` never changes: methods such as `toUpperCase` return a **new** string. Characters are indexed from 0 with `charAt`, and `length()` counts UTF-16 units (an emoji takes two).
  ''', '''
  ## String tidak bisa diubah

  `String` tidak pernah berubah: method seperti `toUpperCase` mengembalikan string **baru**. Karakter diindeks mulai 0 dengan `charAt`, dan `length()` menghitung unit UTF-16 (emoji memakai dua).
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String name = "Sari";
          String loud = name.toUpperCase();
          System.out.println(name + " " + loud + " " + name.length());
          System.out.println(name.charAt(0) + " " + name.charAt(name.length() - 1));
          System.out.println(name.indexOf('r') + " " + name.contains("ar") + " " + name.isEmpty());
      }
  }
  '''),
  M('''
  ## Useful methods

  | Method | What it does |
  | --- | --- |
  | `trim()`, `strip()` | removes surrounding spaces (`strip` also handles Unicode spaces) |
  | `toUpperCase()`, `toLowerCase()` | changes case |
  | `contains`, `startsWith`, `endsWith` | tests for text |
  | `indexOf(s)` | position, or -1 |
  | `substring(start, end)` | part of the string |
  | `split(regex)`, `String.join(sep, parts)` | text to array and back |
  | `replace(a, b)` | substitutes text |
  | `repeat(n)`, `isBlank()` | repeats text; tests for only spaces |
  ''', '''
  ## Method yang berguna

  | Method | Fungsinya |
  | --- | --- |
  | `trim()`, `strip()` | membuang spasi di sekeliling (`strip` juga menangani spasi Unicode) |
  | `toUpperCase()`, `toLowerCase()` | mengubah huruf besar kecil |
  | `contains`, `startsWith`, `endsWith` | menguji keberadaan teks |
  | `indexOf(s)` | posisi, atau -1 |
  | `substring(start, end)` | sebagian string |
  | `split(regex)`, `String.join(sep, bagian)` | teks menjadi array dan sebaliknya |
  | `replace(a, b)` | mengganti teks |
  | `repeat(n)`, `isBlank()` | mengulang teks; menguji apakah isinya hanya spasi |
  '''),
  R('''
  import java.util.Arrays;

  public class Main {
      public static void main(String[] args) {
          String raw = "  Nasi Goreng, Mie Ayam, Sate  ";
          String[] menu = raw.strip().split(", ");
          System.out.println(Arrays.toString(menu) + " " + menu.length);
          System.out.println(String.join(" | ", menu));
          System.out.println(raw.strip().substring(0, 4) + " " + menu[2].startsWith("Sa"));
          System.out.println("a-b-c".replace("-", "/") + " " + "ab".repeat(3) + " " + "   ".isBlank());
          System.out.println(Arrays.toString("a  b   c".split("\\\\s+")));
      }
  }
  '''),
  M('''
  `split` takes a **regular expression**: `"\\\\s+"` (written with two backslashes in Java source) means "one or more spaces", which avoids empty pieces between repeated spaces.

  ## Building strings: StringBuilder

  Joining with `+` in a loop creates a new string each time. `StringBuilder` collects pieces efficiently and turns them into a string at the end with `toString()`.
  ''', '''
  `split` menerima **regular expression**: `"\\\\s+"` (ditulis dengan dua backslash di kode Java) berarti "satu spasi atau lebih", sehingga tidak ada potongan kosong di antara spasi berulang.

  ## Membangun string: StringBuilder

  Menggabungkan dengan `+` di dalam loop membuat string baru setiap kali. `StringBuilder` mengumpulkan potongan dengan efisien lalu mengubahnya menjadi string di akhir dengan `toString()`.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          StringBuilder sb = new StringBuilder();
          for (int i = 1; i <= 3; i++) {
              sb.append("row ").append(i).append(';');
          }
          sb.append(" done");
          System.out.println(sb.toString());
          System.out.println(new StringBuilder("stressed").reverse());
      }
  }
  '''),
  M('''
  ## Formatting

  `String.format(pattern, values…)` (or `pattern.formatted(values…)`) builds text from **format specifiers**: `%s` any value, `%d` integers, `%.2f` two decimals, `%,d` thousands separators, `%-10s` left-aligned in 10 characters. `System.out.printf` prints formatted text directly; end it with `\\n`.
  ''', '''
  ## Memformat

  `String.format(pola, nilai…)` (atau `pola.formatted(nilai…)`) membangun teks dari **format specifier**: `%s` nilai apa pun, `%d` bilangan bulat, `%.2f` dua desimal, `%,d` pemisah ribuan, `%-10s` rata kiri dalam 10 karakter. `System.out.printf` langsung mencetak teks terformat; akhiri dengan `\\n`.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String line = String.format("%-8s|%10.2f|%,d", "tea", 4500.5, 1250000);
          System.out.println(line);
          System.out.println("%s scored %d%%".formatted("Ana", 92));
          System.out.printf("%05d %s%n", 42, true);

          String json = """
              {
                "name": "Sari",
                "age": 24
              }
              """;
          System.out.print(json);
      }
  }
  '''),
  M('''
  The triple-quoted **text block** keeps line breaks and removes the common indentation, handy for JSON, SQL and HTML inside code.

  ## Characters

  A `char` is one UTF-16 unit in single quotes. `Character` has helpers such as `isDigit`, `isLetter` and `toUpperCase`. `toCharArray()` and `chars()` let you walk through a string.
  ''', '''
  **Text block** bertanda kutip tiga mempertahankan baris baru dan membuang indentasi yang sama, berguna untuk JSON, SQL, dan HTML di dalam kode.

  ## Karakter

  `char` adalah satu unit UTF-16 dalam tanda kutip tunggal. `Character` punya helper seperti `isDigit`, `isLetter`, dan `toUpperCase`. `toCharArray()` dan `chars()` memungkinkanmu menelusuri sebuah string.
  '''),
  R('''
  public class Main {
      public static void main(String[] args) {
          String text = "Room 12B, floor 3";
          int digits = 0, letters = 0;
          for (char c : text.toCharArray()) {
              if (Character.isDigit(c)) digits++;
              else if (Character.isLetter(c)) letters++;
          }
          System.out.println(digits + " digits, " + letters + " letters");
          System.out.println(text.chars().filter(Character::isUpperCase).count() + " capitals");
          char next = (char) ('a' + 1);
          System.out.println(next + " " + (int) 'A');
      }
  }
  '''),
], [
  Q(('What does `"java".toUpperCase()` do to the original string?', 'Apa yang dilakukan `"java".toUpperCase()` terhadap string aslinya?'),
    [('Changes it', 'Mengubahnya'), ('Nothing; it returns a new string', 'Tidak ada; ia mengembalikan string baru'), ('Deletes it', 'Menghapusnya')], 1,
    ('Strings are immutable.', 'String tidak bisa diubah.')),
  Q(('Why use StringBuilder in a loop?', 'Mengapa memakai StringBuilder di dalam loop?'),
    [('`+` does not work in loops', '`+` tidak bekerja di loop'), ('It avoids creating a new string on every append', 'Ia menghindari pembuatan string baru di setiap penambahan'), ('It sorts text', 'Ia mengurutkan teks')], 1,
    ('Call `toString()` at the end.', 'Panggil `toString()` di akhir.')),
  Q(('What does `"%,d".formatted(1250000)` give?', 'Apa hasil `"%,d".formatted(1250000)`?'),
    [('`1250000`', '`1250000`'), ('`1,250,000`', '`1,250,000`'), ('`1.25M`', '`1.25M`')], 1,
    ('The comma flag groups thousands.', 'Flag koma mengelompokkan ribuan.')),
  Q(('What does `split` take as its argument?', 'Apa yang diterima `split` sebagai argumen?'),
    [('A single character only', 'Hanya satu karakter'), ('A regular expression', 'Regular expression'), ('A number', 'Sebuah angka')], 1,
    ('`"\\\\s+"` splits on runs of whitespace.', '`"\\\\s+"` memecah di rangkaian spasi.')),
])
