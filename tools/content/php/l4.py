import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'php'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('try, catch and finally, the Throwable hierarchy of Error and Exception, throwing your own exception classes, catching several types, warnings versus exceptions, and rethrowing with a previous exception.',
   'try, catch, dan finally, hierarki Throwable berisi Error dan Exception, melempar class exception buatan sendiri, menangkap beberapa tipe, warning dibanding exception, dan melempar ulang dengan exception sebelumnya.'),
  25, [
  M('''
  ## try, catch, finally

  Code that may fail goes in `try`. When something is **thrown**, PHP jumps to the first `catch` whose type matches, and `finally` runs in every case, which is the place to release resources. Everything that can be thrown implements `Throwable`, which has two branches: **`Error`** for problems in the code itself (`TypeError`, `DivisionByZeroError`, calling an undefined function) and **`Exception`** for conditions a program is expected to handle (`InvalidArgumentException`, `RuntimeException`, `JsonException`).
  ''', '''
  ## try, catch, finally

  Kode yang mungkin gagal ditaruh di `try`. Ketika sesuatu **dilempar**, PHP melompat ke `catch` pertama yang tipenya cocok, dan `finally` berjalan dalam setiap keadaan, tempat untuk melepas sumber daya. Semua yang bisa dilempar mengimplementasikan `Throwable`, yang punya dua cabang: **`Error`** untuk masalah di kode itu sendiri (`TypeError`, `DivisionByZeroError`, memanggil fungsi yang tidak ada) dan **`Exception`** untuk kondisi yang memang diharapkan ditangani program (`InvalidArgumentException`, `RuntimeException`, `JsonException`).
  '''),
  D('exception-flow'),
  R('''
  <?php
  function perItem(int $total, int $count): int
  {
      return intdiv($total, $count);
  }

  foreach ([[100000, 4], [5000, 0]] as [$total, $count]) {
      try {
          $share = perItem($total, $count);
          echo "share: $share\\n";
      } catch (DivisionByZeroError $e) {
          echo "cannot split: ", $e->getMessage(), "\\n";
      } finally {
          echo "checked $total/$count\\n";
      }
  }

  try {
      $data = json_decode("{bad json", flags: JSON_THROW_ON_ERROR);
  } catch (JsonException $e) {
      echo get_class($e), ": ", $e->getMessage(), "\\n";
  }
  '''),
  M('''
  `JSON_THROW_ON_ERROR` makes `json_decode` throw instead of quietly returning `null`, a good habit with any function that offers it.

  ## Throwing your own exceptions

  `throw new SomeException("message")` stops the current function and unwinds the call stack until a matching `catch`. Define your own classes by extending `Exception` (or `DomainException`, `InvalidArgumentException`…) so that callers can catch exactly your errors. One `catch (A | B $e)` handles several types, and the exception's `getMessage`, `getCode`, `getLine` and `getPrevious` give details.
  ''', '''
  `JSON_THROW_ON_ERROR` membuat `json_decode` melempar exception alih-alih diam-diam mengembalikan `null`, kebiasaan baik untuk setiap fungsi yang menyediakannya.

  ## Melempar exception sendiri

  `throw new SomeException("pesan")` menghentikan fungsi saat ini dan membongkar call stack sampai ada `catch` yang cocok. Definisikan class sendiri dengan mewarisi `Exception` (atau `DomainException`, `InvalidArgumentException`…) agar pemanggil bisa menangkap tepat error milikmu. Satu `catch (A | B $e)` menangani beberapa tipe, dan `getMessage`, `getCode`, `getLine`, serta `getPrevious` milik exception memberi detailnya.
  '''),
  R('''
  <?php
  declare(strict_types=1);

  final class InsufficientFunds extends DomainException
  {
      public function __construct(public readonly int $balance, public readonly int $wanted)
      {
          parent::__construct("insufficient funds: balance $balance, wanted $wanted");
      }
  }

  function withdraw(int $balance, int $amount): int
  {
      if ($amount <= 0) {
          throw new InvalidArgumentException("amount must be positive, got $amount");
      }
      if ($amount > $balance) {
          throw new InsufficientFunds($balance, $amount);
      }
      return $balance - $amount;
  }

  foreach ([30, 80, -5] as $amount) {
      try {
          $left = withdraw(50, $amount);
          echo "left $left\\n";
      } catch (InsufficientFunds $e) {
          echo $e->getMessage(), " (short by ", $e->wanted - $e->balance, ")\\n";
      } catch (InvalidArgumentException | TypeError $e) {
          echo "bad input: ", $e->getMessage(), "\\n";
      }
  }
  '''),
  M('''
  ## Warnings, rethrowing and the last resort

  Some old functions report problems as **warnings** instead of exceptions: `file_get_contents` on a missing file prints a warning and returns `false`. Check the return value (or wrap it and throw). When you catch an exception only to add context, throw a new one with the original as `previous`, so the real cause is not lost. Avoid `catch (Throwable $e)` around everything: it hides bugs. Catch the specific types you can handle, and let the rest reach a single handler at the top.
  ''', '''
  ## Warning, melempar ulang, dan jalan terakhir

  Beberapa fungsi lama melaporkan masalah sebagai **warning** alih-alih exception: `file_get_contents` pada file yang tidak ada mencetak warning dan mengembalikan `false`. Periksa nilai kembaliannya (atau bungkus dan lempar exception). Ketika kamu menangkap exception hanya untuk menambah konteks, lempar exception baru dengan yang asli sebagai `previous`, agar penyebab sebenarnya tidak hilang. Hindari `catch (Throwable $e)` di sekitar segalanya: itu menyembunyikan bug. Tangkap tipe spesifik yang bisa kamu tangani, dan biarkan sisanya mencapai satu penangan di tingkat atas.
  '''),
  R('''
  <?php
  final class ConfigError extends RuntimeException {}

  function loadConfig(string $path): array
  {
      $text = @file_get_contents($path); // @ hides the warning; the false is checked instead
      if ($text === false) {
          throw new ConfigError("cannot read $path");
      }
      try {
          return json_decode($text, true, flags: JSON_THROW_ON_ERROR);
      } catch (JsonException $e) {
          throw new ConfigError("invalid JSON in $path", previous: $e);
      }
  }

  file_put_contents("app.json", '{"port": 8080');
  foreach (["missing.json", "app.json"] as $path) {
      try {
          loadConfig($path);
      } catch (ConfigError $e) {
          $cause = $e->getPrevious();
          echo $e->getMessage(), $cause ? " (cause: {$cause->getMessage()})" : "", "\\n";
      }
  }
  '''),
], [
  Q(('Which branch of Throwable is meant for conditions a program should handle?', 'Cabang Throwable mana yang ditujukan untuk kondisi yang seharusnya ditangani program?'),
    [('Exception', 'Exception'), ('Error', 'Error'), ('Warning', 'Warning')], 0,
    ('Error is for bugs such as TypeError.', 'Error untuk bug seperti TypeError.')),
  Q(('When does `finally` run?', 'Kapan `finally` berjalan?'),
    [('Always, whether or not something was thrown', 'Selalu, baik ada yang dilempar maupun tidak'), ('Only after an exception', 'Hanya setelah exception'), ('Only when nothing failed', 'Hanya ketika tidak ada yang gagal')], 0,
    ('Use it to release resources.', 'Pakai untuk melepas sumber daya.')),
  Q(('How do you keep the original cause when throwing a new exception?', 'Bagaimana mempertahankan penyebab asli ketika melempar exception baru?'),
    [('Pass it as the previous argument', 'Kirim sebagai argumen previous'), ('Echo it first', 'Cetak dulu'), ('You cannot', 'Tidak bisa')], 0,
    ('getPrevious() reads it back.', 'getPrevious() membacanya kembali.')),
  Q(('What does `file_get_contents("missing.txt")` do?', 'Apa yang dilakukan `file_get_contents("missing.txt")`?'),
    [('Emits a warning and returns false', 'Memunculkan warning dan mengembalikan false'), ('Throws an Exception', 'Melempar Exception'), ('Returns ""', 'Mengembalikan ""')], 0,
    ('Check for === false.', 'Periksa dengan === false.')),
])

lesson(L, 'modules', ('Namespaces, files and Composer', 'Namespace, file, dan Composer'),
  ('Splitting code into files with require_once, namespaces and use, PSR-4 autoloading, Composer for dependencies, and closures with use for private helpers.',
   'Memecah kode ke beberapa file dengan require_once, namespace dan use, autoloading PSR-4, Composer untuk dependensi, dan closure dengan use untuk fungsi bantu privat.'),
  25, [
  M('''
  ## Files and require

  A PHP project is split into files. `require 'file.php';` runs another file at that point (and stops with a fatal error if it is missing); `require_once` skips files already loaded, which is what you want for function and class definitions; `include` only warns when the file is missing. A file can also `return` a value, which is a common way to write configuration.
  ''', '''
  ## File dan require

  Proyek PHP dipecah menjadi beberapa file. `require 'file.php';` menjalankan file lain di titik itu (dan berhenti dengan fatal error jika file-nya tidak ada); `require_once` melewati file yang sudah dimuat, itulah yang kamu inginkan untuk definisi fungsi dan class; `include` hanya memberi warning ketika file-nya tidak ada. Sebuah file juga bisa melakukan `return` sebuah nilai, cara yang umum untuk menulis konfigurasi.
  '''),
  R('''
  <?php
  file_put_contents("config.php", "<?php return ['shop' => 'Warung Sari', 'tax' => 0.11];");
  file_put_contents("money.php", <<<'PHP'
      <?php
      function rupiah(int $amount): string
      {
          return "Rp" . number_format($amount, 0, ",", ".");
      }
      PHP);

  $config = require "config.php";
  require_once "money.php";
  require_once "money.php"; // skipped: already loaded
  echo $config['shop'], " ", rupiah(1250000), " tax ", $config['tax'], "\\n";
  '''),
  M('''
  This example writes the two files first so that it can run on its own; in a real project they already sit next to `index.php`.

  ## Namespaces and use

  A **namespace** groups classes, functions and constants under a name such as `App\\Billing`, so two libraries can both have a class called `Invoice`. `use App\\Billing\\Invoice;` imports a name, `use … as Alias` renames it, and a leading `\\` (`\\strlen`) means the global namespace. By convention the namespace mirrors the folder: `App\\Billing\\Invoice` lives in `src/Billing/Invoice.php`.
  ''', '''
  Contoh ini menulis kedua file itu lebih dulu agar bisa berjalan sendiri; di proyek sungguhan file-file itu sudah ada di samping `index.php`.

  ## Namespace dan use

  **Namespace** mengelompokkan class, fungsi, dan konstanta di bawah sebuah nama seperti `App\\Billing`, sehingga dua pustaka sama-sama bisa punya class bernama `Invoice`. `use App\\Billing\\Invoice;` mengimpor sebuah nama, `use … as Alias` menggantinya, dan `\\` di depan (`\\strlen`) berarti namespace global. Menurut konvensi namespace mencerminkan folder: `App\\Billing\\Invoice` berada di `src/Billing/Invoice.php`.
  '''),
  R('''
  <?php
  namespace App\\Billing {
      final class Invoice
      {
          public function __construct(public readonly int $total) {}
      }

      function vat(int $amount): int
      {
          return intdiv($amount * 11, 100);
      }
  }

  namespace App\\Shipping {
      final class Invoice // same short name, different namespace
      {
          public function __construct(public readonly string $courier) {}
      }
  }

  namespace {
      use App\\Billing\\Invoice;
      use App\\Shipping\\Invoice as ShippingInvoice;
      use function App\\Billing\\vat;

      $bill = new Invoice(100000);
      $ship = new ShippingInvoice("JNE");
      echo Invoice::class, " ", $bill->total, " vat ", vat($bill->total), "\\n";
      echo ShippingInvoice::class, " ", $ship->courier, "\\n";
  }
  '''),
  M('''
  Several namespaces in one file need the braced form shown here; in a real project each file starts with one `namespace App\\Billing;` line. `Invoice::class` gives the fully qualified name as a string.

  ## Composer and autoloading

  **Composer** is PHP's package manager. `composer require guzzlehttp/guzzle` downloads a library into `vendor/` and records it in `composer.json` and `composer.lock`. Composer also writes an **autoloader**: with a PSR-4 rule such as `"App\\\\": "src/"`, PHP loads `src/Billing/Invoice.php` the first time `App\\Billing\\Invoice` is used, so you never write `require` for classes. Packages come from packagist.org.
  ''', '''
  Beberapa namespace dalam satu file butuh bentuk berkurung seperti di sini; di proyek sungguhan setiap file diawali satu baris `namespace App\\Billing;`. `Invoice::class` memberi nama lengkapnya sebagai string.

  ## Composer dan autoloading

  **Composer** adalah package manager PHP. `composer require guzzlehttp/guzzle` mengunduh pustaka ke `vendor/` lalu mencatatnya di `composer.json` dan `composer.lock`. Composer juga menulis **autoloader**: dengan aturan PSR-4 seperti `"App\\\\": "src/"`, PHP memuat `src/Billing/Invoice.php` saat `App\\Billing\\Invoice` pertama kali dipakai, jadi kamu tidak pernah menulis `require` untuk class. Paket berasal dari packagist.org.
  '''),
  S('''
  {
      "require": {
          "php": "^8.3",
          "guzzlehttp/guzzle": "^7.9"
      },
      "autoload": {
          "psr-4": { "App\\\\": "src/" }
      }
  }
  ''', 'json'),
  S('''
  <?php
  require __DIR__ . '/vendor/autoload.php';

  use App\\Billing\\Invoice;      // loaded from src/Billing/Invoice.php on first use
  use GuzzleHttp\\Client;

  $client = new Client(['timeout' => 5]);
  $invoice = new Invoice(100000);
  '''),
  M('''
  ## Keeping helpers private

  PHP has no `private` for functions in a file. Two common ways to keep a helper out of the public API are a `private static` method on a class, or a closure stored in a variable. A closure captures outer variables with `use ($x)` (by value) or `use (&$x)` (by reference); an arrow function `fn` captures automatically.
  ''', '''
  ## Menjaga fungsi bantu tetap privat

  PHP tidak punya `private` untuk fungsi di dalam file. Dua cara umum untuk menjauhkan fungsi bantu dari API publik adalah method `private static` di sebuah class, atau closure yang disimpan dalam variabel. Closure menangkap variabel luar dengan `use ($x)` (berdasarkan nilai) atau `use (&$x)` (berdasarkan referensi); arrow function `fn` menangkap secara otomatis.
  '''),
  R('''
  <?php
  final class Temperature
  {
      public static function cToF(float $c): float { return self::round1($c * 9 / 5 + 32); }
      public static function fToC(float $f): float { return self::round1(($f - 32) * 5 / 9); }

      private static function round1(float $x): float
      {
          return round($x, 1); // PHP rounds halves away from zero
      }
  }

  echo Temperature::cToF(36.6), " ", Temperature::fToC(98.6), "\\n";

  $count = 0;
  $increment = function () use (&$count): int {
      return ++$count;
  };
  $increment();
  $increment();
  $rate = 0.11;
  $withTax = fn(int $p) => $p + $p * $rate; // captures $rate by value
  echo $count, " ", $withTax(10000), "\\n";
  '''),
], [
  Q(('What is the difference between `require` and `include`?', 'Apa beda `require` dan `include`?'),
    [('require stops with a fatal error when the file is missing; include only warns', 'require berhenti dengan fatal error ketika file-nya tidak ada; include hanya memberi warning'), ('None', 'Tidak ada'), ('include is faster', 'include lebih cepat')], 0,
    ('_once variants skip files already loaded.', 'Varian _once melewati file yang sudah dimuat.')),
  Q(('What does PSR-4 autoloading do?', 'Apa yang dilakukan autoloading PSR-4?'),
    [('Loads a class file from a path derived from its namespace on first use', 'Memuat file class dari path yang diturunkan dari namespace-nya saat pertama dipakai'), ('Compiles PHP', 'Mengompilasi PHP'), ('Downloads packages', 'Mengunduh paket')], 0,
    ('Composer writes the autoloader.', 'Composer menulis autoloader-nya.')),
  Q(('What does `Invoice::class` give?', 'Apa yang diberikan `Invoice::class`?'),
    [('The fully qualified class name as a string', 'Nama class lengkap sebagai string'), ('A new Invoice', 'Invoice baru'), ('The file path', 'Path file-nya')], 0,
    ('Useful for logs and factories.', 'Berguna untuk log dan factory.')),
  Q(('How does a closure capture `$count` so it can change it?', 'Bagaimana closure menangkap `$count` agar bisa mengubahnya?'),
    [('`use (&$count)`', '`use (&$count)`'), ('`use ($count)`', '`use ($count)`'), ('`global $count`', '`global $count`')], 0,
    ('use ($count) copies the value.', 'use ($count) menyalin nilainya.')),
])

lesson(L, 'files', ('Files and paths', 'File dan path'),
  ('Reading and writing whole files, reading line by line with fopen and fgets, appending, CSV with fgetcsv and fputcsv, JSON files, checking paths, and closing handles in finally.',
   'Membaca dan menulis file utuh, membaca baris per baris dengan fopen dan fgets, menambah isi, CSV dengan fgetcsv dan fputcsv, file JSON, memeriksa path, dan menutup handle di finally.'),
  25, [
  M('''
  ## Whole files

  `file_put_contents($path, $text)` creates or replaces a file and returns the number of bytes written; with the `FILE_APPEND` flag it adds to the end. `file_get_contents($path)` reads it all into a string, and `file($path, FILE_IGNORE_NEW_LINES)` returns an array of lines. These are the simplest choice for small files. `file_exists`, `is_file`, `filesize` and `unlink` check, measure and delete.
  ''', '''
  ## File utuh

  `file_put_contents($path, $teks)` membuat atau mengganti file dan mengembalikan jumlah byte yang ditulis; dengan flag `FILE_APPEND` ia menambah di akhir. `file_get_contents($path)` membaca semuanya ke dalam string, dan `file($path, FILE_IGNORE_NEW_LINES)` mengembalikan array berisi baris. Ini pilihan paling sederhana untuk file kecil. `file_exists`, `is_file`, `filesize`, dan `unlink` memeriksa, mengukur, dan menghapus.
  '''),
  R('''
  <?php
  $path = "notes.txt";
  $bytes = file_put_contents($path, "buy rice\\ncall Budi\\n");
  file_put_contents($path, "pay bill\\n", FILE_APPEND);
  echo "wrote $bytes bytes, now ", filesize($path), "\\n";
  echo file_get_contents($path);
  $lines = file($path, FILE_IGNORE_NEW_LINES);
  echo count($lines), " lines, last: ", end($lines), "\\n";
  var_dump(file_exists($path), file_exists("nothing.txt"));
  unlink($path);
  var_dump(file_exists($path));
  '''),
  M('''
  ## Line by line with handles

  For large files, open a **handle** with `fopen($path, $mode)` (`"r"` read, `"w"` write and truncate, `"a"` append) and read one line at a time with `fgets`, so memory use stays small. A handle must be closed with `fclose`; putting it in `finally` makes sure it happens even when processing throws. `fopen` returns `false` (with a warning) when it fails.
  ''', '''
  ## Baris per baris dengan handle

  Untuk file besar, buka sebuah **handle** dengan `fopen($path, $mode)` (`"r"` membaca, `"w"` menulis dan mengosongkan, `"a"` menambah) lalu baca satu baris setiap kali dengan `fgets`, sehingga pemakaian memori tetap kecil. Handle harus ditutup dengan `fclose`; menaruhnya di `finally` memastikan hal itu terjadi bahkan ketika pemrosesan melempar exception. `fopen` mengembalikan `false` (dengan warning) ketika gagal.
  '''),
  R('''
  <?php
  file_put_contents("log.txt", "INFO start\\nERROR disk full\\nINFO retry\\nERROR timeout\\n");

  function countErrors(string $path): int
  {
      $handle = fopen($path, "r");
      if ($handle === false) {
          throw new RuntimeException("cannot open $path");
      }
      try {
          $errors = 0;
          while (($line = fgets($handle)) !== false) {
              if (str_starts_with($line, "ERROR")) {
                  $errors++;
              }
          }
          return $errors;
      } finally {
          fclose($handle);
      }
  }

  echo countErrors("log.txt"), " errors\\n";
  $out = fopen("summary.txt", "w");
  fwrite($out, "checked log.txt\\n");
  fprintf($out, "%d errors\\n", countErrors("log.txt"));
  fclose($out);
  echo file_get_contents("summary.txt");
  '''),
  M('''
  ## CSV and JSON files

  `fgetcsv` reads one CSV row into an array, handling quoted fields with commas inside; `fputcsv` writes a row with the quoting done for you. For structured data, `json_encode($data, JSON_PRETTY_PRINT)` and `json_decode($text, true)` turn arrays into JSON text and back. Never build CSV or JSON by joining strings by hand when the data can contain commas or quotes.
  ''', '''
  ## File CSV dan JSON

  `fgetcsv` membaca satu baris CSV ke dalam array, termasuk field berkutip yang berisi koma; `fputcsv` menulis satu baris dengan kutipan diurus untukmu. Untuk data terstruktur, `json_encode($data, JSON_PRETTY_PRINT)` dan `json_decode($teks, true)` mengubah array menjadi teks JSON dan sebaliknya. Jangan pernah membangun CSV atau JSON dengan menggabungkan string secara manual ketika datanya bisa berisi koma atau tanda kutip.
  '''),
  R('''
  <?php
  $rows = [["city", "note"], ["Jakarta", "hot, humid"], ["Bandung", 'says "cool"']];
  $out = fopen("cities.csv", "w");
  foreach ($rows as $row) {
      fputcsv($out, $row, escape: "");
  }
  fclose($out);
  echo file_get_contents("cities.csv");

  $in = fopen("cities.csv", "r");
  $header = fgetcsv($in, escape: "");
  while (($row = fgetcsv($in, escape: "")) !== false) {
      $record = array_combine($header, $row);
      echo "{$record['city']} -> {$record['note']}\\n";
  }
  fclose($in);

  file_put_contents("tasks.json", json_encode([["id" => 1, "title" => "Buy rice", "done" => false]], JSON_PRETTY_PRINT));
  $tasks = json_decode(file_get_contents("tasks.json"), true);
  echo $tasks[0]["title"], " ", var_export($tasks[0]["done"], true), "\\n";
  '''),
  M('''
  `array_combine($header, $row)` pairs header names with values, so the code reads `$record['city']` instead of `$row[0]`. Passing `escape: ""` turns off PHP's old non-standard backslash escaping, which newer PHP versions recommend.
  ''', '''
  `array_combine($header, $row)` memasangkan nama header dengan nilainya, sehingga kode membaca `$record['city']` alih-alih `$row[0]`. Mengirim `escape: ""` mematikan escaping backslash lama milik PHP yang tidak standar, seperti yang dianjurkan versi PHP terbaru.
  '''),
], [
  Q(('How do you add text to the end of an existing file in one call?', 'Bagaimana menambah teks di akhir file yang sudah ada dalam satu panggilan?'),
    [('`file_put_contents($p, $t, FILE_APPEND)`', '`file_put_contents($p, $t, FILE_APPEND)`'), ('`file_put_contents($p, $t)`', '`file_put_contents($p, $t)`'), ('`fopen($p, "w")`', '`fopen($p, "w")`')], 0,
    ('Mode "w" truncates the file.', 'Mode "w" mengosongkan file.')),
  Q(('Why read a large file with `fgets` instead of `file_get_contents`?', 'Mengapa membaca file besar dengan `fgets` alih-alih `file_get_contents`?'),
    [('Only one line is in memory at a time', 'Hanya satu baris yang ada di memori pada satu waktu'), ('It is required for text', 'Wajib untuk teks'), ('fgets parses CSV', 'fgets mem-parse CSV')], 0,
    ('file_get_contents loads everything.', 'file_get_contents memuat semuanya.')),
  Q(('Why put `fclose` in `finally`?', 'Mengapa menaruh `fclose` di `finally`?'),
    [('The handle is closed even if processing throws', 'Handle tetap ditutup walaupun pemrosesan melempar exception'), ('It is faster', 'Lebih cepat'), ('PHP requires it', 'PHP mewajibkannya')], 0,
    ('finally always runs.', 'finally selalu berjalan.')),
  Q(('How should you write a CSV field that contains a comma?', 'Bagaimana menulis field CSV yang berisi koma?'),
    [('Use fputcsv, which quotes it', 'Pakai fputcsv, yang memberinya tanda kutip'), ('Join with implode(",")', 'Gabungkan dengan implode(",")'), ('Remove the comma', 'Hapus komanya')], 0,
    ('fgetcsv reads it back correctly.', 'fgetcsv membacanya kembali dengan benar.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Closures and arrow functions, callables and first-class callable syntax, array_map, array_filter and array_reduce, composing functions, generators for lazy pipelines, and pure functions.',
   'Closure dan arrow function, callable dan sintaks first-class callable, array_map, array_filter, dan array_reduce, menyusun fungsi, generator untuk pipeline malas, dan fungsi murni.'),
  25, [
  M('''
  ## Functions as values

  In PHP a function can be stored in a variable, passed as an argument and returned. An **arrow function** `fn($x) => $x * 2` is a one-expression closure that captures outer variables automatically; `function ($x) use ($rate) { … }` is the longer form. `strlen(...)` (first-class callable syntax) turns an existing function or method into a `Closure`. Parameters typed `callable` accept all of these.
  ''', '''
  ## Fungsi sebagai nilai

  Di PHP sebuah fungsi bisa disimpan dalam variabel, dikirim sebagai argumen, dan dikembalikan. **Arrow function** `fn($x) => $x * 2` adalah closure satu ekspresi yang menangkap variabel luar secara otomatis; `function ($x) use ($rate) { … }` adalah bentuk panjangnya. `strlen(...)` (sintaks first-class callable) mengubah fungsi atau method yang sudah ada menjadi `Closure`. Parameter bertipe `callable` menerima semua bentuk itu.
  '''),
  R('''
  <?php
  $square = fn(int $x): int => $x * $x;
  $rate = 0.11;
  $withTax = fn(int $price): float => $price * (1 + $rate);
  $upper = strtoupper(...);

  function applyTwice(callable $f, mixed $x): mixed
  {
      return $f($f($x));
  }

  function multiplier(int $factor): Closure
  {
      return fn(int $x) => $x * $factor;
  }

  $triple = multiplier(3);
  echo $square(5), " ", $withTax(10000), " ", $upper("halo"), "\\n";
  echo applyTwice($square, 3), " ", applyTwice($triple, 2), " ", applyTwice(fn($s) => "[$s]", "x"), "\\n";
  '''),
  M('''
  `multiplier(3)` returns a closure that remembers `$factor = 3`: each call to `multiplier` creates a new, independent function.

  ## map, filter, reduce

  `array_map($fn, $array)` transforms each element, `array_filter($array, $fn)` keeps the elements for which `$fn` returns true (with their keys), and `array_reduce($array, $fn, $initial)` folds everything into one value. Together they describe *what* happens to the data. A plain `foreach` is still fine when it is clearer.
  ''', '''
  `multiplier(3)` mengembalikan closure yang mengingat `$factor = 3`: setiap panggilan `multiplier` membuat fungsi baru yang mandiri.

  ## map, filter, reduce

  `array_map($fn, $array)` mengubah setiap elemen, `array_filter($array, $fn)` menyimpan elemen yang membuat `$fn` mengembalikan true (beserta key-nya), dan `array_reduce($array, $fn, $awal)` melipat semuanya menjadi satu nilai. Bersama-sama mereka menggambarkan *apa* yang terjadi pada data. `foreach` biasa tetap boleh ketika itu lebih jelas.
  '''),
  D('pipeline'),
  R('''
  <?php
  $orders = [
      ["customer" => "ana", "amount" => 50000, "status" => "paid"],
      ["customer" => "budi", "amount" => 20000, "status" => "cancelled"],
      ["customer" => "ana", "amount" => 75000, "status" => "paid"],
      ["customer" => "cici", "amount" => 30000, "status" => "paid"],
  ];

  $paid = array_filter($orders, fn($o) => $o["status"] === "paid");
  $amounts = array_map(fn($o) => $o["amount"], $paid);
  $total = array_reduce($amounts, fn($sum, $a) => $sum + $a, 0);
  $customers = array_values(array_unique(array_column($paid, "customer")));
  $biggest = array_reduce($paid, fn($best, $o) => $best === null || $o["amount"] > $best["amount"] ? $o : $best);

  echo "paid total $total\\n";
  echo "customers ", implode(",", $customers), "\\n";
  echo "largest {$biggest['customer']} {$biggest['amount']}\\n";
  '''),
  M('''
  `array_column` picks one field from every row, a common shortcut for `array_map` over records.

  ## Generators: lazy pipelines

  A function containing `yield` is a **generator**: calling it returns an object that produces values one at a time, only when asked. A pipeline of generators processes a huge file or an endless sequence without holding everything in memory, because each value flows through all the steps before the next one is read.
  ''', '''
  `array_column` mengambil satu field dari setiap baris, jalan pintas yang umum untuk `array_map` atas record.

  ## Generator: pipeline malas

  Fungsi yang berisi `yield` adalah **generator**: memanggilnya mengembalikan objek yang menghasilkan nilai satu per satu, hanya ketika diminta. Pipeline berisi generator memproses file yang sangat besar atau deret tanpa akhir tanpa menyimpan semuanya di memori, karena setiap nilai melewati semua langkah sebelum nilai berikutnya dibaca.
  '''),
  R('''
  <?php
  function naturals(): Generator
  {
      $n = 1;
      while (true) {
          yield $n++;
      }
  }

  function mapG(callable $f, iterable $xs): Generator
  {
      foreach ($xs as $x) {
          yield $f($x);
      }
  }

  function filterG(callable $keep, iterable $xs): Generator
  {
      foreach ($xs as $x) {
          if ($keep($x)) {
              yield $x;
          }
      }
  }

  function take(int $n, iterable $xs): array
  {
      $out = [];
      foreach ($xs as $x) {
          if (count($out) === $n) {
              break;
          }
          $out[] = $x;
      }
      return $out;
  }

  $evenSquares = filterG(fn($n) => $n % 2 === 0, mapG(fn($n) => $n * $n, naturals()));
  echo implode(" ", take(5, $evenSquares)), "\\n";
  '''),
  M('''
  `naturals()` never ends, yet the program finishes: `take` stops asking after five values, so only the first ten numbers are ever produced.
  ''', '''
  `naturals()` tidak pernah berakhir, tetapi programnya selesai: `take` berhenti meminta setelah lima nilai, jadi hanya sepuluh bilangan pertama yang pernah dihasilkan.
  '''),
], [
  Q(('What does `fn($x) => $x + $y` capture?', 'Apa yang ditangkap `fn($x) => $x + $y`?'),
    [('$y by value, automatically', '$y berdasarkan nilai, secara otomatis'), ('Nothing', 'Tidak ada'), ('$y by reference', '$y berdasarkan referensi')], 0,
    ('A long closure needs use ($y).', 'Closure panjang butuh use ($y).')),
  Q(('What does `array_reduce([1, 2, 3], fn($c, $x) => $c + $x, 0)` return?', 'Apa yang dikembalikan `array_reduce([1, 2, 3], fn($c, $x) => $c + $x, 0)`?'),
    [('6', '6'), ('[1, 3, 6]', '[1, 3, 6]'), ('0', '0')], 0,
    ('The callback receives the carry and the item.', 'Callback menerima nilai bawaan (carry) dan itemnya.')),
  Q(('What does `strlen(...)` create?', 'Apa yang dibuat `strlen(...)`?'),
    [('A Closure for strlen', 'Closure untuk strlen'), ('A call with no arguments', 'Panggilan tanpa argumen'), ('A syntax error', 'Error sintaks')], 0,
    ('This is first-class callable syntax.', 'Ini sintaks first-class callable.')),
  Q(('When does a generator compute its values?', 'Kapan generator menghitung nilainya?'),
    [('One at a time, when the consumer asks for the next one', 'Satu per satu, ketika pemakainya meminta yang berikutnya'), ('All at once when called', 'Semuanya sekaligus saat dipanggil'), ('Never', 'Tidak pernah')], 0,
    ('That is why infinite generators work.', 'Itulah sebabnya generator tanpa akhir bisa bekerja.')),
])
