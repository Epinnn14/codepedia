import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'java'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('try, catch and finally, checked and unchecked exceptions, throws, custom exception classes, causes, try-with-resources, and when to use Optional instead.',
   'try, catch, dan finally, checked dan unchecked exception, throws, class exception buatan sendiri, penyebab, try-with-resources, dan kapan memakai Optional.'),
  25, [
  M('''
  ## try, catch, finally

  When something goes wrong, Java **throws** an exception object. It travels up the call stack until a `catch` block for its type handles it; if nothing does, the program stops with a stack trace. `finally` runs whether or not an exception happened. One `catch` can list several types with `|`.
  ''', '''
  ## try, catch, finally

  Ketika ada yang salah, Java **melempar** sebuah objek exception. Ia naik melalui call stack sampai sebuah blok `catch` untuk tipenya menanganinya; jika tidak ada, program berhenti dengan stack trace. `finally` berjalan ada exception atau tidak. Satu `catch` bisa mendaftar beberapa tipe dengan `|`.
  '''),
  D('exception-flow'),
  R('''
  public class Main {
      static int parseAge(String text) {
          int age = Integer.parseInt(text.strip());
          if (age < 0 || age > 150) throw new IllegalArgumentException("age out of range: " + age);
          return age;
      }

      public static void main(String[] args) {
          for (String text : new String[] {"42", "abc", "200"}) {
              try {
                  System.out.println("age " + parseAge(text));
              } catch (NumberFormatException e) {
                  System.out.println("not a number: " + text);
              } catch (IllegalArgumentException e) {
                  System.out.println("error: " + e.getMessage());
              } finally {
                  System.out.println("checked " + text);
              }
          }
      }
  }
  '''),
  M('''
  The order of `catch` blocks matters: `NumberFormatException` is a subclass of `IllegalArgumentException`, so it must come first, or the compiler reports it as unreachable.

  ## Checked and unchecked

  Java has two families:

  - **Checked** exceptions (subclasses of `Exception`, such as `IOException`) describe problems outside your control. A method that can throw one must declare it with `throws`, and callers must catch it or declare it too.
  - **Unchecked** exceptions (subclasses of `RuntimeException`, such as `NullPointerException`, `IllegalArgumentException`) usually mean a programming mistake; declaring them is optional.
  ''', '''
  Urutan blok `catch` itu penting: `NumberFormatException` adalah subclass dari `IllegalArgumentException`, jadi ia harus lebih dulu, kalau tidak compiler melaporkannya sebagai tidak terjangkau.

  ## Checked dan unchecked

  Java punya dua keluarga:

  - Exception **checked** (subclass dari `Exception`, seperti `IOException`) menggambarkan masalah di luar kendalimu. Method yang bisa melemparnya wajib menyatakannya dengan `throws`, dan pemanggil wajib menangkapnya atau ikut menyatakannya.
  - Exception **unchecked** (subclass dari `RuntimeException`, seperti `NullPointerException`, `IllegalArgumentException`) biasanya berarti kesalahan pemrograman; menyatakannya tidak wajib.
  '''),
  R('''
  public class Main {
      static class InsufficientFundsException extends Exception {
          private final long missing;

          InsufficientFundsException(long missing) {
              super("missing " + missing);
              this.missing = missing;
          }

          long getMissing() { return missing; }
      }

      static long withdraw(long balance, long amount) throws InsufficientFundsException {
          if (amount > balance) throw new InsufficientFundsException(amount - balance);
          return balance - amount;
      }

      public static void main(String[] args) {
          try {
              System.out.println(withdraw(100, 30));
              System.out.println(withdraw(100, 250));
          } catch (InsufficientFundsException e) {
              System.out.println("refused, " + e.getMessage() + " (" + e.getMissing() + ")");
          }
      }
  }
  '''),
  M('''
  Remove the `try` and the compiler refuses: `unreported exception InsufficientFundsException; must be caught or declared to be thrown`. Checked exceptions make failure part of a method's signature.

  ## Causes

  When you catch a low-level exception and throw your own, pass the original as the **cause** so the details are not lost: `new ConfigException("bad config", e)`. `getCause()` retrieves it.
  ''', '''
  Hapus `try`-nya dan compiler menolak: `unreported exception InsufficientFundsException; must be caught or declared to be thrown`. Exception checked menjadikan kegagalan bagian dari signature method.

  ## Penyebab

  Ketika kamu menangkap exception tingkat rendah lalu melempar exception milikmu, oper yang asli sebagai **cause** agar detailnya tidak hilang: `new ConfigException("bad config", e)`. `getCause()` mengambilnya kembali.
  '''),
  R('''
  public class Main {
      static class ConfigException extends RuntimeException {
          ConfigException(String message, Throwable cause) { super(message, cause); }
      }

      static int port(String text) {
          try {
              return Integer.parseInt(text);
          } catch (NumberFormatException e) {
              throw new ConfigException("port must be a number, got '" + text + "'", e);
          }
      }

      public static void main(String[] args) {
          try {
              port("http");
          } catch (ConfigException e) {
              System.out.println(e.getMessage());
              System.out.println("caused by a NumberFormatException: " + (e.getCause() instanceof NumberFormatException));
          }
      }
  }
  '''),
  M('''
  ## try-with-resources

  Objects that hold resources (files, network connections, scanners) implement `AutoCloseable`. Declared in `try (…)`, they are closed automatically at the end, even when an exception is thrown, in reverse order of creation.
  ''', '''
  ## try-with-resources

  Objek yang memegang sumber daya (file, koneksi jaringan, scanner) mengimplementasikan `AutoCloseable`. Jika dideklarasikan di `try (…)`, objek itu ditutup otomatis di akhir, bahkan ketika exception dilempar, dalam urutan terbalik dari pembuatannya.
  '''),
  R('''
  public class Main {
      static class Resource implements AutoCloseable {
          private final String name;
          Resource(String name) { this.name = name; System.out.println("open " + name); }
          void use(boolean fail) {
              if (fail) throw new IllegalStateException(name + " failed");
              System.out.println("using " + name);
          }
          @Override public void close() { System.out.println("close " + name); }
      }

      public static void main(String[] args) {
          try (Resource a = new Resource("db"); Resource b = new Resource("file")) {
              a.use(false);
              b.use(true);
          } catch (IllegalStateException e) {
              System.out.println("handled: " + e.getMessage());
          }
      }
  }
  '''),
  M('''
  ## Exceptions or Optional?

  Throw exceptions for real problems. When "not found" is an ordinary answer (looking up a user who may not exist), return `Optional<T>` instead, so the caller sees the possibility in the type and handles it with `orElse`, `map` or `ifPresent`.
  ''', '''
  ## Exception atau Optional?

  Lempar exception untuk masalah sungguhan. Ketika "tidak ditemukan" adalah jawaban yang wajar (mencari pengguna yang mungkin tidak ada), kembalikan `Optional<T>`, sehingga pemanggil melihat kemungkinan itu di tipenya dan menanganinya dengan `orElse`, `map`, atau `ifPresent`.
  '''),
], [
  Q(('Which exceptions must be declared with `throws` or caught?', 'Exception mana yang wajib dinyatakan dengan `throws` atau ditangkap?'),
    [('Unchecked (RuntimeException)', 'Unchecked (RuntimeException)'), ('Checked (Exception but not RuntimeException)', 'Checked (Exception tetapi bukan RuntimeException)'), ('All', 'Semuanya')], 1,
    ('IOException is the classic checked exception.', 'IOException adalah exception checked yang klasik.')),
  Q(('When does `finally` run?', 'Kapan `finally` berjalan?'),
    [('Only after an exception', 'Hanya setelah exception'), ('Always', 'Selalu'), ('Only without exceptions', 'Hanya tanpa exception')], 1,
    ('Use it for clean-up, or better, try-with-resources.', 'Pakai untuk beres-beres, atau lebih baik, try-with-resources.')),
  Q(('Why pass `e` as the cause when wrapping an exception?', 'Mengapa mengoper `e` sebagai cause saat membungkus exception?'),
    [('To keep the original details', 'Untuk menyimpan detail aslinya'), ('It is required', 'Diwajibkan'), ('For speed', 'Agar cepat')], 0,
    ('Stack traces then show "Caused by".', 'Stack trace lalu menampilkan "Caused by".')),
  Q(('What does try-with-resources guarantee?', 'Apa yang dijamin try-with-resources?'),
    [('No exceptions', 'Tidak ada exception'), ('The resources are closed, even on exceptions', 'Sumber dayanya ditutup, bahkan saat exception'), ('Faster code', 'Kode lebih cepat')], 1,
    ('They are closed in reverse order.', 'Ditutup dalam urutan terbalik.')),
])

lesson(L, 'modules', ('Modules and the standard library', 'Modul dan pustaka standar'),
  ('Packages and imports, access levels, building with Maven and Gradle, dependencies, the module system in brief, and a tour of the standard library.',
   'Package dan import, tingkat akses, membangun dengan Maven dan Gradle, dependensi, sekilas tentang sistem modul, dan tur pustaka standar.'),
  25, [
  M('''
  ## Packages

  Java code is organised in **packages**: a folder path such as `com/example/shop/cart` matches `package com.example.shop.cart;` at the top of each file in it. `import` brings names from other packages in, so you can write `List` instead of `java.util.List`. Everything in `java.lang` (String, Math, Integer…) is imported automatically.
  ''', '''
  ## Package

  Kode Java diorganisasi dalam **package**: path folder seperti `com/example/shop/cart` sesuai dengan `package com.example.shop.cart;` di awal setiap file di dalamnya. `import` membawa nama dari package lain, sehingga kamu bisa menulis `List` alih-alih `java.util.List`. Semua yang ada di `java.lang` (String, Math, Integer…) diimpor otomatis.
  '''),
  S('''
  src/main/java/com/example/shop/
  ├── App.java              package com.example.shop;
  └── cart/
      ├── Cart.java         package com.example.shop.cart;  (public class)
      └── TaxRules.java     package-private helper
  ''', 'text'),
  S('''
  // cart/Cart.java
  package com.example.shop.cart;

  import java.util.ArrayList;
  import java.util.List;

  public class Cart {
      private final List<Integer> prices = new ArrayList<>();

      public void add(int price) { prices.add(price); }

      public int total() {
          int sub = prices.stream().mapToInt(Integer::intValue).sum();
          return TaxRules.withTax(sub);
      }
  }

  // cart/TaxRules.java: no "public", so only code in this package can use it
  class TaxRules {
      static int withTax(int amount) { return (int) Math.round(amount * 1.11); }
  }
  '''),
  M('''
  ## Access levels

  | Modifier | Visible to |
  | --- | --- |
  | `public` | everyone |
  | `protected` | the package and subclasses |
  | (none, "package-private") | the same package only |
  | `private` | the same class only |

  Keep things as private as possible; make public only what other packages really need.

  ## Build tools and dependencies

  Real projects use **Maven** (`pom.xml`) or **Gradle** (`build.gradle.kts`) to compile, test and package code, and to download libraries from Maven Central. A dependency is one line naming its group, artifact and version.
  ''', '''
  ## Tingkat akses

  | Modifier | Terlihat oleh |
  | --- | --- |
  | `public` | semua orang |
  | `protected` | package itu dan subclass |
  | (tanpa modifier, "package-private") | hanya package yang sama |
  | `private` | hanya class yang sama |

  Jaga semuanya seprivat mungkin; jadikan publik hanya yang benar-benar dibutuhkan package lain.

  ## Build tool dan dependensi

  Proyek sungguhan memakai **Maven** (`pom.xml`) atau **Gradle** (`build.gradle.kts`) untuk mengompilasi, menguji, dan mengemas kode, serta mengunduh pustaka dari Maven Central. Sebuah dependensi ditulis satu baris berisi group, artifact, dan versinya.
  '''),
  S('''
  // build.gradle.kts
  plugins { application }

  repositories { mavenCentral() }

  dependencies {
      implementation("com.google.code.gson:gson:2.11.0")
      testImplementation("org.junit.jupiter:junit-jupiter:5.11.0")
  }

  application { mainClass = "com.example.shop.App" }
  ''', 'kotlin'),
  M('''
  `./gradlew run` builds and starts the app, `./gradlew test` runs the tests. With Maven: `mvn package`, `mvn test`.

  The **module system** (Java 9+) adds `module-info.java`, where a module states which packages it `exports` and which modules it `requires`. Libraries and large applications use it; small projects can ignore it.

  ## The standard library

  The JDK covers a lot without any dependency:

  | Package | For |
  | --- | --- |
  | `java.util` | collections, `Optional`, `Scanner`, `Random` |
  | `java.util.stream`, `java.util.function` | streams and functional interfaces |
  | `java.time` | dates, times, durations, time zones |
  | `java.math` | `BigDecimal`, `BigInteger` |
  | `java.io`, `java.nio.file` | streams and files |
  | `java.net.http` | an HTTP client |
  | `java.util.concurrent` | thread pools, futures, concurrent collections |
  ''', '''
  `./gradlew run` membangun dan menjalankan aplikasinya, `./gradlew test` menjalankan tes. Dengan Maven: `mvn package`, `mvn test`.

  **Sistem modul** (Java 9+) menambahkan `module-info.java`, tempat sebuah modul menyatakan package mana yang di-`exports` dan modul mana yang di-`requires`. Pustaka dan aplikasi besar memakainya; proyek kecil boleh mengabaikannya.

  ## Pustaka standar

  JDK sudah mencakup banyak hal tanpa dependensi apa pun:

  | Package | Untuk |
  | --- | --- |
  | `java.util` | koleksi, `Optional`, `Scanner`, `Random` |
  | `java.util.stream`, `java.util.function` | stream dan functional interface |
  | `java.time` | tanggal, waktu, durasi, zona waktu |
  | `java.math` | `BigDecimal`, `BigInteger` |
  | `java.io`, `java.nio.file` | stream dan file |
  | `java.net.http` | klien HTTP |
  | `java.util.concurrent` | thread pool, future, koleksi konkuren |
  '''),
  R('''
  import java.math.BigDecimal;
  import java.math.BigInteger;
  import java.math.RoundingMode;
  import java.time.DayOfWeek;
  import java.time.LocalDate;
  import java.time.Period;
  import java.util.Random;

  public class Main {
      public static void main(String[] args) {
          LocalDate day = LocalDate.of(2026, 8, 17);
          System.out.println(day + " " + day.getDayOfWeek() + " " + day.plusDays(30));
          System.out.println(Period.between(LocalDate.of(2000, 1, 15), day).getYears() + " years");
          System.out.println(day.getDayOfWeek() == DayOfWeek.MONDAY);

          BigDecimal price = new BigDecimal("19.99");
          BigDecimal total = price.multiply(new BigDecimal("3")).setScale(2, RoundingMode.HALF_UP);
          System.out.println(total + " " + new BigDecimal("0.1").add(new BigDecimal("0.2")));
          System.out.println(BigInteger.TWO.pow(100));

          Random a = new Random(42), b = new Random(42);
          System.out.println(a.nextInt(100) == b.nextInt(100) && a.nextInt(100) == b.nextInt(100));
      }
  }
  '''),
  M('''
  `java.time` replaced the old `Date` and `Calendar` classes: its types are immutable and named for what they mean (`LocalDate`, `LocalDateTime`, `ZonedDateTime`, `Duration`). `BigDecimal` does exact decimal arithmetic for money. A `Random` with a fixed seed repeats the same numbers, which is useful for tests.
  ''', '''
  `java.time` menggantikan class lama `Date` dan `Calendar`: tipenya tidak bisa diubah dan dinamai sesuai artinya (`LocalDate`, `LocalDateTime`, `ZonedDateTime`, `Duration`). `BigDecimal` melakukan aritmetika desimal yang tepat untuk uang. `Random` dengan seed tetap mengulang angka yang sama, berguna untuk tes.
  '''),
], [
  Q(('What does `import java.util.List;` do?', 'Apa yang dilakukan `import java.util.List;`?'),
    [('Copies the List source', 'Menyalin kode sumber List'), ('Lets you write `List` instead of `java.util.List`', 'Membuatmu bisa menulis `List` alih-alih `java.util.List`'), ('Downloads a library', 'Mengunduh pustaka')], 1,
    ('Imports are only about names.', 'Import hanya soal nama.')),
  Q(('Who can use a class declared without any access modifier?', 'Siapa yang bisa memakai class yang dideklarasikan tanpa modifier akses?'),
    [('Everyone', 'Semua orang'), ('Only code in the same package', 'Hanya kode di package yang sama'), ('Only subclasses', 'Hanya subclass')], 1,
    ('This is package-private.', 'Ini package-private.')),
  Q(('Where do Gradle and Maven get libraries from?', 'Dari mana Gradle dan Maven mendapatkan pustaka?'),
    [('Maven Central and other repositories', 'Maven Central dan repository lain'), ('The JDK', 'JDK'), ('GitHub only', 'Hanya GitHub')], 0,
    ('Each dependency names group, artifact and version.', 'Setiap dependensi menyebut group, artifact, dan versi.')),
  Q(('Which class is right for exact money arithmetic?', 'Class mana yang tepat untuk aritmetika uang yang persis?'),
    [('`double`', '`double`'), ('`BigDecimal`', '`BigDecimal`'), ('`float`', '`float`')], 1,
    ('Binary floating point cannot represent 0.1 exactly.', 'Floating point biner tidak bisa merepresentasikan 0.1 dengan tepat.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Reading and writing files with java.nio.file, handling IOException, processing text through Reader interfaces, CSV parsing, and JSON with libraries.',
   'Membaca dan menulis file dengan java.nio.file, menangani IOException, memproses teks lewat interface Reader, mengurai CSV, dan JSON dengan pustaka.'),
  25, [
  M('''
  ## Files with java.nio.file

  `Files` and `Path` are the modern file API. `Files.readString` and `Files.writeString` handle small text files in one call; `Files.readAllLines` returns a `List<String>`; `Files.lines` streams a big file lazily. All of them throw `IOException`. The browser build on this page has no file system, so this code is for reading; the rest of the lesson runs here.
  ''', '''
  ## File dengan java.nio.file

  `Files` dan `Path` adalah API file yang modern. `Files.readString` dan `Files.writeString` menangani file teks kecil dalam satu pemanggilan; `Files.readAllLines` mengembalikan `List<String>`; `Files.lines` mengalirkan file besar secara malas. Semuanya melempar `IOException`. Build browser di halaman ini tidak punya sistem file, jadi kode ini untuk dibaca; sisa pelajaran berjalan di sini.
  '''),
  S('''
  import java.io.IOException;
  import java.nio.file.*;
  import java.util.List;
  import java.util.stream.Stream;

  public class Main {
      public static void main(String[] args) throws IOException {
          Path notes = Path.of("notes.txt");
          Files.writeString(notes, "first line\\nsecond line\\n");
          Files.writeString(notes, "third line\\n", StandardOpenOption.APPEND);

          List<String> lines = Files.readAllLines(notes);
          System.out.println(lines.size() + " lines, first: " + lines.get(0));

          try (Stream<String> stream = Files.lines(notes)) {
              stream.filter(l -> l.contains("second")).forEach(System.out::println);
          }

          try {
              Files.readString(Path.of("missing.txt"));
          } catch (NoSuchFileException e) {
              System.out.println("no such file: " + e.getMessage());
          }
      }
  }
  '''),
  M('''
  `Files.lines` must be closed (here by try-with-resources) because it keeps the file open while the stream is used.

  ## Readers: one interface for every source

  `BufferedReader` reads lines from any `Reader`: a file (`Files.newBufferedReader`), standard input, a network stream, or a `StringReader` in a test. Write your processing code against `BufferedReader` or `Reader` and it works for all of them.
  ''', '''
  `Files.lines` wajib ditutup (di sini lewat try-with-resources) karena ia menjaga file tetap terbuka selama stream dipakai.

  ## Reader: satu interface untuk setiap sumber

  `BufferedReader` membaca baris dari `Reader` apa pun: file (`Files.newBufferedReader`), standard input, aliran jaringan, atau `StringReader` di tes. Tulis kode pengolahanmu terhadap `BufferedReader` atau `Reader` dan ia bekerja untuk semuanya.
  '''),
  R('''
  import java.io.*;

  public class Main {
      static int[] count(BufferedReader in) throws IOException {
          int lines = 0, words = 0;
          String line;
          while ((line = in.readLine()) != null) {
              lines++;
              if (!line.isBlank()) words += line.strip().split("\\\\s+").length;
          }
          return new int[] {lines, words};
      }

      public static void main(String[] args) throws IOException {
          int[] fromText = count(new BufferedReader(new StringReader("Java is simple\\nand Java is fast\\n")));
          int[] fromInput = count(new BufferedReader(new InputStreamReader(System.in)));
          System.out.println(fromText[0] + " lines, " + fromText[1] + " words");
          System.out.println(fromInput[0] + " lines, " + fromInput[1] + " words");
      }
  }
  ''', 'one two\nthree\n'),
  M('''
  ## CSV

  For simple CSV (no quoted commas) split each line and convert the fields, reporting bad rows with their line numbers. Quoted fields with commas inside need a real parser such as Apache Commons CSV or OpenCSV.
  ''', '''
  ## CSV

  Untuk CSV sederhana (tanpa koma di dalam tanda kutip), pecah setiap baris lalu konversi field-nya, sambil melaporkan baris yang salah beserta nomor barisnya. Field berkutip yang berisi koma butuh parser sungguhan seperti Apache Commons CSV atau OpenCSV.
  '''),
  R('''
  import java.util.ArrayList;
  import java.util.List;

  public class Main {
      record Sale(String date, String item, int qty, int price) {
          int total() { return qty * price; }
      }

      public static void main(String[] args) {
          String csv = """
              date,item,qty,price
              2026-08-01,tea,3,5000
              2026-08-01,cake,1,18000
              2026-08-02,tea,two,5000
              2026-08-02,rice,2,12000
              """;
          List<Sale> sales = new ArrayList<>();
          String[] lines = csv.strip().split("\\n");
          for (int i = 1; i < lines.length; i++) {
              String[] f = lines[i].split(",");
              try {
                  sales.add(new Sale(f[0], f[1], Integer.parseInt(f[2]), Integer.parseInt(f[3])));
              } catch (NumberFormatException e) {
                  System.out.println("line " + (i + 1) + ": bad number in " + lines[i]);
              }
          }
          int revenue = sales.stream().mapToInt(Sale::total).sum();
          System.out.printf("%d rows, revenue %,d%n", sales.size(), revenue);
      }
  }
  '''),
  M('''
  ## JSON

  The JDK has no JSON parser. The usual libraries are **Jackson** and **Gson**: they map JSON objects to your classes and records automatically. Here is how it looks with Jackson (it needs the `jackson-databind` dependency, so it cannot run on this page):
  ''', '''
  ## JSON

  JDK tidak punya parser JSON. Pustaka yang biasa dipakai adalah **Jackson** dan **Gson**: keduanya memetakan objek JSON ke class dan record milikmu secara otomatis. Begini tampilannya dengan Jackson (ia butuh dependensi `jackson-databind`, jadi tidak bisa berjalan di halaman ini):
  '''),
  S('''
  import com.fasterxml.jackson.databind.ObjectMapper;
  import java.util.List;

  public class Main {
      record Book(String title, int year, List<String> tags) {}

      public static void main(String[] args) throws Exception {
          ObjectMapper json = new ObjectMapper();
          String text = json.writeValueAsString(new Book("Laskar Pelangi", 2005, List.of("novel")));
          System.out.println(text); // {"title":"Laskar Pelangi","year":2005,"tags":["novel"]}

          Book back = json.readValue(text, Book.class);
          System.out.println(back.title());
      }
  }
  '''),
  M('''
  Producing simple JSON by hand is possible with `String.format` and escaping, which the exam practises; parsing it by hand is error-prone, so use a library for that.
  ''', '''
  Menghasilkan JSON sederhana dengan tangan bisa dilakukan dengan `String.format` dan escaping, yang dilatih di ujian; mengurainya dengan tangan rawan kesalahan, jadi pakai pustaka untuk itu.
  '''),
], [
  Q(('What do `Files.readString` and `Files.writeString` throw?', 'Apa yang dilempar `Files.readString` dan `Files.writeString`?'),
    [('Nothing', 'Tidak ada'), ('IOException (checked)', 'IOException (checked)'), ('NullPointerException', 'NullPointerException')], 1,
    ('Callers must catch it or declare it.', 'Pemanggil wajib menangkap atau menyatakannya.')),
  Q(('Why close the stream from `Files.lines`?', 'Mengapa menutup stream dari `Files.lines`?'),
    [('It keeps the file open while in use', 'Ia menjaga file tetap terbuka selama dipakai'), ('It deletes the file', 'Ia menghapus file'), ('It is optional', 'Opsional')], 0,
    ('Use try-with-resources.', 'Pakai try-with-resources.')),
  Q(('How do you test code that reads a BufferedReader without a file?', 'Bagaimana menguji kode yang membaca BufferedReader tanpa file?'),
    [('Impossible', 'Tidak mungkin'), ('Wrap a `StringReader`', 'Bungkus sebuah `StringReader`'), ('Use System.out', 'Pakai System.out')], 1,
    ('Readers make the source interchangeable.', 'Reader membuat sumbernya bisa ditukar.')),
  Q(('Does the JDK include a JSON parser?', 'Apakah JDK menyertakan parser JSON?'),
    [('Yes, java.json', 'Ya, java.json'), ('No; Jackson or Gson are the usual choices', 'Tidak; Jackson atau Gson yang biasa dipakai'), ('Only in Java 21', 'Hanya di Java 21')], 1,
    ('They map JSON to records and classes.', 'Keduanya memetakan JSON ke record dan class.')),
])

lesson(L, 'functional', ('Functional style and iterators', 'Gaya fungsional dan iterator'),
  ('Lambdas and method references, the Stream API with map, filter and reduce, collectors for grouping and joining, Optional, and custom Iterable classes.',
   'Lambda dan method reference, Stream API dengan map, filter, dan reduce, collector untuk mengelompokkan dan menggabungkan, Optional, serta class Iterable buatan sendiri.'),
  25, [
  M('''
  ## Streams

  A **stream** is a pipeline over a source (a collection, an array, a range): intermediate steps such as `filter`, `map`, `sorted` and `distinct` describe the work, and a terminal step such as `toList`, `sum`, `count` or `collect` runs it. Streams never change their source, and they are lazy: nothing happens until the terminal step.
  ''', '''
  ## Stream

  **Stream** adalah pipeline atas sebuah sumber (koleksi, array, rentang): langkah perantara seperti `filter`, `map`, `sorted`, dan `distinct` menggambarkan pekerjaannya, dan langkah akhir seperti `toList`, `sum`, `count`, atau `collect` menjalankannya. Stream tidak pernah mengubah sumbernya, dan bersifat malas: tidak ada yang terjadi sampai langkah akhir.
  '''),
  D('pipeline'),
  R('''
  import java.util.List;

  public class Main {
      record Order(String customer, int total, boolean paid) {}

      public static void main(String[] args) {
          List<Order> orders = List.of(
              new Order("Ana", 120_000, true),
              new Order("Budi", 45_000, false),
              new Order("Ana", 80_000, true),
              new Order("Cici", 200_000, true));

          List<Integer> paidTotals = orders.stream().filter(Order::paid).map(Order::total).toList();
          int revenue = orders.stream().filter(Order::paid).mapToInt(Order::total).sum();
          long bigOnes = orders.stream().filter(o -> o.total() >= 100_000).count();
          List<String> names = orders.stream().map(Order::customer).distinct().sorted().toList();
          System.out.println(paidTotals + " " + revenue + " " + bigOnes + " " + names);
          System.out.println(orders.stream().anyMatch(o -> !o.paid()) + " " + orders.stream().allMatch(o -> o.total() > 0));
      }
  }
  '''),
  M('''
  `mapToInt` produces an `IntStream` with numeric helpers (`sum`, `average`, `max`) and no boxing. `Order::paid` is a method reference for `o -> o.paid()`.

  ## Collectors

  `collect` with a `Collector` builds richer results: `Collectors.joining` makes a string, `groupingBy` makes a map of groups, `counting` and `summingInt` aggregate each group, `partitioningBy` splits into true and false.
  ''', '''
  `mapToInt` menghasilkan `IntStream` dengan helper angka (`sum`, `average`, `max`) dan tanpa boxing. `Order::paid` adalah method reference untuk `o -> o.paid()`.

  ## Collector

  `collect` dengan sebuah `Collector` membangun hasil yang lebih kaya: `Collectors.joining` membuat string, `groupingBy` membuat map berisi kelompok, `counting` dan `summingInt` mengagregasi setiap kelompok, `partitioningBy` membagi menjadi true dan false.
  '''),
  R('''
  import java.util.*;
  import java.util.stream.*;

  public class Main {
      record Sale(String city, String item, int amount) {}

      public static void main(String[] args) {
          List<Sale> sales = List.of(
              new Sale("Bandung", "tea", 120), new Sale("Medan", "cake", 80),
              new Sale("Bandung", "rice", 45), new Sale("Solo", "tea", 200));

          Map<String, Integer> byCity = sales.stream()
              .collect(Collectors.groupingBy(Sale::city, TreeMap::new, Collectors.summingInt(Sale::amount)));
          Map<String, Long> itemCounts = sales.stream()
              .collect(Collectors.groupingBy(Sale::item, TreeMap::new, Collectors.counting()));
          Map<Boolean, List<String>> big = sales.stream()
              .collect(Collectors.partitioningBy(s -> s.amount() >= 100, Collectors.mapping(Sale::item, Collectors.toList())));
          String cities = sales.stream().map(Sale::city).distinct().collect(Collectors.joining(", ", "[", "]"));
          System.out.println(byCity);
          System.out.println(itemCounts);
          System.out.println(big);
          System.out.println(cities);
      }
  }
  '''),
  M('''
  ## reduce and Optional

  `reduce` folds a stream into one value. Without a starting value it returns an `Optional`, because an empty stream has no answer; `max`, `min` and `findFirst` do the same.
  ''', '''
  ## reduce dan Optional

  `reduce` melipat stream menjadi satu nilai. Tanpa nilai awal ia mengembalikan `Optional`, karena stream kosong tidak punya jawaban; `max`, `min`, dan `findFirst` melakukan hal yang sama.
  '''),
  R('''
  import java.util.*;
  import java.util.stream.*;

  public class Main {
      public static void main(String[] args) {
          List<Integer> nums = List.of(4, 8, 15, 16, 23, 42);
          int product = nums.stream().limit(3).reduce(1, (a, b) -> a * b);
          Optional<Integer> largest = nums.stream().reduce(Integer::max);
          Optional<Integer> none = Stream.<Integer>empty().reduce(Integer::max);
          System.out.println(product + " " + largest.orElse(-1) + " " + none.orElse(-1) + " " + none.isPresent());

          Optional<String> firstLong = Stream.of("go", "java", "kotlin").filter(s -> s.length() > 4).findFirst();
          System.out.println(firstLong.map(String::toUpperCase).orElse("none"));
          System.out.println(IntStream.rangeClosed(1, 5).map(i -> i * i).boxed().toList());
      }
  }
  '''),
  M('''
  ## Iterators and lazy sequences

  Any class that implements `Iterable<T>` works in an enhanced `for`; it only needs an `iterator()` method returning an `Iterator` with `hasNext` and `next`. `Stream.iterate` and `Stream.generate` make **infinite** streams that `limit` or `takeWhile` cut short.
  ''', '''
  ## Iterator dan barisan yang malas

  Class apa pun yang mengimplementasikan `Iterable<T>` bisa dipakai di enhanced `for`; ia hanya butuh method `iterator()` yang mengembalikan `Iterator` dengan `hasNext` dan `next`. `Stream.iterate` dan `Stream.generate` membuat stream **tanpa akhir** yang dipotong oleh `limit` atau `takeWhile`.
  '''),
  R('''
  import java.util.Iterator;
  import java.util.stream.Stream;

  public class Main {
      record Range(int from, int to, int step) implements Iterable<Integer> {
          public Iterator<Integer> iterator() {
              return new Iterator<>() {
                  private int next = from;
                  public boolean hasNext() { return next < to; }
                  public void remove() { throw new UnsupportedOperationException(); } // needed in the browser build only
                  public Integer next() {
                      int v = next;
                      next += step;
                      return v;
                  }
              };
          }
      }

      public static void main(String[] args) {
          for (int n : new Range(0, 20, 5)) System.out.print(n + " ");
          System.out.println();
          System.out.println(Stream.iterate(new long[] {0, 1}, p -> new long[] {p[1], p[0] + p[1]})
              .map(p -> p[0]).limit(10).toList());
          System.out.println(Stream.iterate(1, n -> n * 2).takeWhile(n -> n < 100).toList());
      }
  }
  '''),
], [
  Q(('When does a stream pipeline actually run?', 'Kapan pipeline stream benar-benar berjalan?'),
    [('At each intermediate step', 'Di setiap langkah perantara'), ('When the terminal operation is called', 'Ketika operasi akhir dipanggil'), ('Never', 'Tidak pernah')], 1,
    ('Streams are lazy.', 'Stream bersifat malas.')),
  Q(('Does `list.stream().map(…)` change `list`?', 'Apakah `list.stream().map(…)` mengubah `list`?'),
    [('Yes', 'Ya'), ('No, it produces new values', 'Tidak, ia menghasilkan nilai baru'), ('Only for ArrayList', 'Hanya untuk ArrayList')], 1,
    ('Collect the result with toList().', 'Kumpulkan hasilnya dengan toList().')),
  Q(('Why does `reduce(Integer::max)` return an Optional?', 'Mengapa `reduce(Integer::max)` mengembalikan Optional?'),
    [('An empty stream has no maximum', 'Stream kosong tidak punya maksimum'), ('For speed', 'Agar cepat'), ('Integers can be null', 'Integer bisa null')], 0,
    ('Give a start value to get a plain result.', 'Berikan nilai awal untuk mendapat hasil biasa.')),
  Q(('What does a class need to work in an enhanced `for`?', 'Apa yang dibutuhkan sebuah class agar bisa dipakai di enhanced `for`?'),
    [('To extend ArrayList', 'Mewarisi ArrayList'), ('To implement Iterable', 'Mengimplementasikan Iterable'), ('A size() method', 'Method size()')], 1,
    ('Its iterator() supplies the values.', 'iterator()-nya menyediakan nilainya.')),
])
