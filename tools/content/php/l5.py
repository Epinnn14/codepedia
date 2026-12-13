import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'php'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Copy-on-write arrays, objects as handles, clone and __clone for deep copies, & references, reference counting with __destruct, the cycle collector, and WeakMap.',
   'Array copy-on-write, objek sebagai handle, clone dan __clone untuk salinan dalam, referensi &, penghitungan referensi dengan __destruct, pengumpul siklus, dan WeakMap.'),
  30, [
  M('''
  ## Arrays copy, objects share

  Assigning an **array** gives the new variable its own copy. PHP makes this cheap with **copy-on-write**: both variables share the same memory until one of them changes. Assigning an **object** copies a *handle*, so both variables reach the same object. The same rules apply when passing arguments to functions.
  ''', '''
  ## Array disalin, objek dibagi

  Memberikan sebuah **array** memberi variabel baru salinannya sendiri. PHP membuat ini murah dengan **copy-on-write**: kedua variabel berbagi memori yang sama sampai salah satunya berubah. Memberikan sebuah **objek** menyalin *handle*-nya, jadi kedua variabel menjangkau objek yang sama. Aturan yang sama berlaku ketika mengirim argumen ke fungsi.
  '''),
  D('names-objects'),
  R('''
  <?php
  $a = [1, 2, 3];
  $b = $a;          // copy (shared until changed)
  $b[] = 4;
  echo count($a), " ", count($b), "\\n";

  class Playlist
  {
      public array $songs = [];
  }

  $mine = new Playlist();
  $alias = $mine;   // same object
  $alias->songs[] = "Bengawan Solo";
  echo count($mine->songs), " ", var_export($mine === $alias, true), "\\n";

  function addSong(Playlist $p): void
  {
      $p->songs[] = "Kopi Dangdut"; // the caller sees this
  }
  function replace(Playlist $p): void
  {
      $p = new Playlist(); // only the local handle changes
  }
  addSong($mine);
  replace($mine);
  echo implode(", ", $mine->songs), "\\n";
  '''),
  M('''
  `===` on objects is true only for the same instance; `==` compares their properties.

  ## clone, shallow and deep

  `clone $obj` makes a new object with copies of the properties. Array properties are copied too (they are values), but object properties still point at the same inner objects: a **shallow copy**. Define `__clone` to deep-copy those inner objects. `&` creates a **reference**: two names for one variable, which is rarely needed outside `foreach` and functions like `sort`.
  ''', '''
  `===` pada objek bernilai true hanya untuk instance yang sama; `==` membandingkan property-nya.

  ## clone, dangkal dan dalam

  `clone $obj` membuat objek baru dengan salinan property-nya. Property berupa array ikut disalin (karena array adalah nilai), tetapi property berupa objek tetap menunjuk ke objek di dalamnya yang sama: **salinan dangkal**. Definisikan `__clone` untuk menyalin dalam objek-objek itu. `&` membuat **referensi**: dua nama untuk satu variabel, yang jarang dibutuhkan di luar `foreach` dan fungsi seperti `sort`.
  '''),
  D('shallow-copy'),
  R('''
  <?php
  class Address
  {
      public function __construct(public string $city) {}
  }

  class Customer
  {
      public array $tags = [];
      public function __construct(public string $name, public Address $address) {}
  }

  class SafeCustomer extends Customer
  {
      public function __clone()
      {
          $this->address = clone $this->address; // deep-copy the inner object
      }
  }

  $c1 = new Customer("Sari", new Address("Bandung"));
  $c2 = clone $c1;
  $c2->tags[] = "vip";
  $c2->address->city = "Medan";
  echo count($c1->tags), " ", $c1->address->city, "\\n";

  $s1 = new SafeCustomer("Budi", new Address("Solo"));
  $s2 = clone $s1;
  $s2->address->city = "Malang";
  echo $s1->address->city, " ", $s2->address->city, "\\n";

  $x = 1;
  $y = &$x;
  $y++;
  echo "$x $y\\n";
  '''),
  M('''
  ## When memory is freed

  PHP counts references to each value. When the count drops to zero (the last variable is unset, reassigned or goes out of scope), the memory is freed **immediately** and the object's `__destruct` runs. Objects that refer to each other in a cycle never reach zero, so a separate **cycle collector** finds and frees them from time to time. A `WeakMap` holds data about objects without keeping them alive. In web requests all memory is released at the end of the request anyway.
  ''', '''
  ## Kapan memori dibebaskan

  PHP menghitung referensi ke setiap nilai. Ketika hitungannya turun ke nol (variabel terakhir di-unset, diberi nilai baru, atau keluar dari cakupan), memorinya dibebaskan **saat itu juga** dan `__destruct` milik objek berjalan. Objek yang saling merujuk dalam siklus tidak pernah mencapai nol, jadi **pengumpul siklus** terpisah menemukan dan membebaskannya dari waktu ke waktu. `WeakMap` menyimpan data tentang objek tanpa membuatnya tetap hidup. Pada permintaan web semua memori dilepas di akhir permintaan.
  '''),
  R('''
  <?php
  class Connection
  {
      public function __construct(public string $name)
      {
          echo "open {$this->name}\\n";
      }

      public function __destruct()
      {
          echo "close {$this->name}\\n";
      }
  }

  function useConnection(): void
  {
      $c = new Connection("temp");
      echo "using temp\\n";
  } // $c goes out of scope: closed here

  $db = new Connection("db");
  $other = $db;
  useConnection();
  unset($db);
  echo "db still referenced by \\$other\\n";
  $other = null;
  echo "after releasing\\n";

  $cache = new WeakMap();
  $key = new Connection("cached");
  $cache[$key] = "metadata";
  echo count($cache), "\\n";
  unset($key);
  echo count($cache), "\\n";
  '''),
], [
  Q(('After `$b = $a;` where `$a` is an array, does `$b[] = 1;` change `$a`?', 'Setelah `$b = $a;` dengan `$a` sebuah array, apakah `$b[] = 1;` mengubah `$a`?'),
    [('No, arrays are copied (lazily)', 'Tidak, array disalin (secara malas)'), ('Yes', 'Ya'), ('Only the first time', 'Hanya pertama kali')], 0,
    ('Objects are different: their handle is copied.', 'Objek berbeda: handle-nya yang disalin.')),
  Q(('What does `clone` copy for an object property?', 'Apa yang disalin `clone` untuk property berupa objek?'),
    [('The handle, so both copies share the inner object', 'Handle-nya, jadi kedua salinan berbagi objek di dalamnya'), ('A deep copy', 'Salinan dalam'), ('Nothing', 'Tidak ada')], 0,
    ('__clone can deep-copy it.', '__clone bisa menyalinnya secara dalam.')),
  Q(('When does `__destruct` run for an object without cycles?', 'Kapan `__destruct` berjalan untuk objek tanpa siklus?'),
    [('As soon as the last reference is gone', 'Begitu referensi terakhirnya hilang'), ('At a random later time', 'Di waktu acak kemudian'), ('Never', 'Tidak pernah')], 0,
    ('Reference counting makes it immediate.', 'Penghitungan referensi membuatnya langsung.')),
  Q(('What does a WeakMap avoid?', 'Apa yang dihindari WeakMap?'),
    [('Keeping its key objects alive', 'Membuat objek key-nya tetap hidup'), ('Duplicate keys', 'Key ganda'), ('Copying values', 'Menyalin nilai')], 0,
    ('Entries vanish when the object is freed.', 'Entri hilang ketika objeknya dibebaskan.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('How PHP serves many requests with processes, generators as cooperative tasks, Fibers and event loops (ReactPHP, Amp), and protecting shared files with flock.',
   'Cara PHP melayani banyak permintaan dengan proses, generator sebagai task kooperatif, Fiber dan event loop (ReactPHP, Amp), dan melindungi file bersama dengan flock.'),
  25, [
  M('''
  ## Processes, not threads

  A classic PHP application runs each web request in its own worker process (PHP-FPM or a web server module). Nothing is shared between requests in memory: shared state lives in a database, a cache such as Redis, or files. Many requests are handled at the same time simply because many workers run side by side, so ordinary PHP code never needs locks for its variables. Long jobs go to a **queue** that background workers process.
  ''', '''
  ## Proses, bukan thread

  Aplikasi PHP klasik menjalankan setiap permintaan web di proses worker-nya sendiri (PHP-FPM atau modul web server). Tidak ada yang dibagi antar permintaan di memori: state bersama tinggal di database, cache seperti Redis, atau file. Banyak permintaan ditangani bersamaan hanya karena banyak worker berjalan berdampingan, jadi kode PHP biasa tidak pernah butuh lock untuk variabelnya. Pekerjaan panjang dikirim ke **antrean** yang diproses worker di latar belakang.
  '''),
  M('''
  ## Cooperative tasks with generators

  Inside one process, concurrency means **interleaving** work while waiting. A generator pauses at every `yield` and keeps its local variables, so a simple scheduler can advance several generators in turn. This is the idea behind event loops: each task runs until it would wait, then hands control back.
  ''', '''
  ## Task kooperatif dengan generator

  Di dalam satu proses, konkurensi berarti **menyelang-nyeling** pekerjaan sambil menunggu. Generator berhenti sejenak di setiap `yield` dan mempertahankan variabel lokalnya, jadi penjadwal sederhana bisa memajukan beberapa generator secara bergiliran. Inilah gagasan di balik event loop: setiap task berjalan sampai ia akan menunggu, lalu mengembalikan kendali.
  '''),
  D('event-loop'),
  R('''
  <?php
  function job(string $name, int $steps): Generator
  {
      for ($i = 1; $i <= $steps; $i++) {
          yield "$name step $i/$steps"; // pause here
      }
  }

  $jobs = [job("download", 3), job("resize", 2), job("email", 1)];
  $tick = 0;
  while ($jobs) {
      $tick++;
      foreach ($jobs as $k => $job) {
          if ($job->valid()) {
              echo "tick $tick: ", $job->current(), "\\n";
              $job->next();
          } else {
              unset($jobs[$k]);
          }
      }
  }
  '''),
  M('''
  ## Fibers and event loops

  PHP 8.1 added **Fibers**: a function that can suspend itself anywhere (not only at `yield`) and be resumed later, with its whole call stack. Libraries such as ReactPHP, Amp and Revolt use Fibers with an event loop to run many network operations at once in a single process, and servers such as Swoole, RoadRunner and FrankenPHP keep the application in memory between requests. Fibers do not run in this browser build of PHP, so this example is for reading.
  ''', '''
  ## Fiber dan event loop

  PHP 8.1 menambahkan **Fiber**: fungsi yang bisa menghentikan dirinya di mana saja (tidak hanya di `yield`) dan dilanjutkan kemudian, beserta seluruh call stack-nya. Pustaka seperti ReactPHP, Amp, dan Revolt memakai Fiber dengan event loop untuk menjalankan banyak operasi jaringan sekaligus dalam satu proses, dan server seperti Swoole, RoadRunner, dan FrankenPHP menyimpan aplikasi di memori di antara permintaan. Fiber tidak berjalan di build PHP untuk browser ini, jadi contoh ini untuk dibaca.
  '''),
  S('''
  <?php
  $fiber = new Fiber(function (string $url): string {
      $reply = Fiber::suspend("waiting for $url"); // pause, hand a value out
      return "got $reply";
  });

  echo $fiber->start("api/users"), "\\n";   // waiting for api/users
  $fiber->resume("200 OK");                // continue where it paused
  echo $fiber->getReturn(), "\\n";          // got 200 OK

  // With Amp, two requests run at the same time in one process:
  // [$a, $b] = Amp\\Future\\await([Amp\\async(fn() => $http->request($r1)), Amp\\async(fn() => $http->request($r2))]);
  '''),
  M('''
  ## Shared files and locks

  When several processes write the same file, their writes can interleave or overwrite each other. `flock($handle, LOCK_EX)` takes an exclusive lock: other processes asking for the same lock wait until it is released. Read the current value, change it and write it back **while holding the lock**, then release it with `LOCK_UN`. Databases solve the same problem with transactions and row locks.
  ''', '''
  ## File bersama dan lock

  Ketika beberapa proses menulis ke file yang sama, tulisan mereka bisa saling menyelang atau menimpa. `flock($handle, LOCK_EX)` mengambil lock eksklusif: proses lain yang meminta lock yang sama menunggu sampai lock-nya dilepas. Baca nilai saat ini, ubah, lalu tulis kembali **selama memegang lock**, kemudian lepaskan dengan `LOCK_UN`. Database memecahkan masalah yang sama dengan transaksi dan lock baris.
  '''),
  R('''
  <?php
  function incrementCounter(string $path): int
  {
      $h = fopen($path, "c+"); // create if missing, do not truncate
      try {
          flock($h, LOCK_EX);  // other processes wait here
          $value = (int) stream_get_contents($h) + 1;
          ftruncate($h, 0);
          rewind($h);
          fwrite($h, (string) $value);
          fflush($h);
          return $value;
      } finally {
          flock($h, LOCK_UN);
          fclose($h);
      }
  }

  foreach (["/home", "/shop", "/home"] as $page) {
      $total = incrementCounter("visits.txt");
      echo "$page counted, total visits $total\\n";
  }
  '''),
], [
  Q(('How does a PHP-FPM server handle many requests at once?', 'Bagaimana server PHP-FPM menangani banyak permintaan sekaligus?'),
    [('Many worker processes, one request each', 'Banyak proses worker, masing-masing satu permintaan'), ('Threads sharing variables', 'Thread yang berbagi variabel'), ('One request at a time', 'Satu permintaan pada satu waktu')], 0,
    ('Shared state lives in a database or cache.', 'State bersama tinggal di database atau cache.')),
  Q(('What does `yield` do inside a function?', 'Apa yang dilakukan `yield` di dalam fungsi?'),
    [('Hands out a value and pauses until the next one is requested', 'Menyerahkan nilai lalu berhenti sejenak sampai nilai berikutnya diminta'), ('Ends the function', 'Mengakhiri fungsi'), ('Starts a thread', 'Memulai thread')], 0,
    ('Locals survive between values.', 'Variabel lokal bertahan di antara nilai.')),
  Q(('What can a Fiber do that a generator cannot?', 'Apa yang bisa dilakukan Fiber tetapi tidak bisa dilakukan generator?'),
    [('Suspend from deep inside nested function calls', 'Berhenti sejenak dari dalam panggilan fungsi yang bersarang'), ('Run on another CPU core', 'Berjalan di core CPU lain'), ('Nothing', 'Tidak ada')], 0,
    ('Both are cooperative, single-threaded.', 'Keduanya kooperatif dan satu thread.')),
  Q(('Why read, change and write a counter file while holding `flock`?', 'Mengapa membaca, mengubah, dan menulis file penghitung selama memegang `flock`?'),
    [('So another process cannot update it in between and lose a count', 'Agar proses lain tidak bisa memperbaruinya di tengah dan menghilangkan hitungan'), ('It makes writing faster', 'Membuat penulisan lebih cepat'), ('PHP requires it', 'PHP mewajibkannya')], 0,
    ('Databases use transactions for this.', 'Database memakai transaksi untuk ini.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with PHPUnit, assertions and data providers, testing exceptions, a small check helper, assert(), var_dump and debugging tools, and static analysis.',
   'Unit test dengan PHPUnit, assertion dan data provider, menguji exception, fungsi bantu pemeriksa kecil, assert(), var_dump dan perkakas debugging, serta analisis statis.'),
  25, [
  M('''
  ## Unit tests with PHPUnit

  **PHPUnit** is the standard test framework (Pest is a popular layer on top). A test class extends `TestCase`; each public method whose name starts with `test` (or has the `#[Test]` attribute) is a test. `assertSame($expected, $actual)` compares with `===`, `expectException` checks that code throws, and a `#[DataProvider]` runs one test with many inputs. Tests run with `vendor/bin/phpunit`.
  ''', '''
  ## Unit test dengan PHPUnit

  **PHPUnit** adalah framework tes standar (Pest adalah lapisan populer di atasnya). Class tes mewarisi `TestCase`; setiap method publik yang namanya diawali `test` (atau punya atribut `#[Test]`) adalah sebuah tes. `assertSame($harapan, $hasil)` membandingkan dengan `===`, `expectException` memeriksa bahwa kode melempar exception, dan `#[DataProvider]` menjalankan satu tes dengan banyak input. Tes dijalankan dengan `vendor/bin/phpunit`.
  '''),
  S('''
  <?php
  use PHPUnit\\Framework\\Attributes\\DataProvider;
  use PHPUnit\\Framework\\TestCase;

  final class PriceTest extends TestCase
  {
      public function testTenPercent(): void
      {
          $this->assertSame(45000, discount(50000, 10));
      }

      public static function cases(): array
      {
          return [[1000, 0, 1000], [999, 50, 500]];
      }

      #[DataProvider('cases')]
      public function testDiscounts(int $price, int $percent, int $expected): void
      {
          $this->assertSame($expected, discount($price, $percent));
      }

      public function testNegativePercent(): void
      {
          $this->expectException(InvalidArgumentException::class);
          discount(100, -5);
      }
  }
  '''),
  S('''
  $ vendor/bin/phpunit tests
  OK (4 tests, 4 assertions)
  ''', 'text'),
  M('''
  ## A check helper

  The core of a test framework is small: run code, compare with the expected value, and report both values when they differ. A helper that prints the name, the actual and the expected value makes a failing check easy to diagnose.
  ''', '''
  ## Fungsi bantu pemeriksa

  Inti framework tes itu kecil: jalankan kode, bandingkan dengan nilai yang diharapkan, dan laporkan kedua nilai ketika berbeda. Fungsi bantu yang mencetak nama, nilai sebenarnya, dan nilai yang diharapkan membuat pemeriksaan yang gagal mudah didiagnosis.
  '''),
  R('''
  <?php
  function discount(int $price, int $percent): int
  {
      return $price - intdiv($price * $percent, 100);
  }

  function initials(string $name): string
  {
      $words = preg_split('/\\s+/', trim($name));
      return implode("", array_map(fn($w) => $w[0] . ".", $words));
  }

  $run = 0;
  $failed = 0;
  function check(string $name, mixed $got, mixed $want): void
  {
      global $run, $failed;
      $run++;
      if ($got !== $want) {
          $failed++;
          echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\\n";
      }
  }

  check("10% off", discount(50000, 10), 45000);
  check("half of 999", discount(999, 50), 499);
  check("initials", initials("budi santoso"), "B.S.");
  check("one word", initials("Ana"), "A.");
  echo "$run run, $failed failed\\n";
  '''),
  M('''
  Two checks fail for different reasons. `discount(999, 50)` is `500` because `intdiv` rounds the discount down, so the **expectation** was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `strtoupper`. Printing both values tells you which one to fix.

  ## Debugging and static analysis

  - `var_dump`, `print_r` and `var_export` show values with their structure; `debug_print_backtrace()` shows how the code got there.
  - `assert($cond)` checks an assumption in development (turned off in production with `zend.assertions=-1`).
  - **Xdebug** adds breakpoints and step-by-step debugging in VS Code or PhpStorm.
  - **PHPStan** and **Psalm** read your code without running it and find type errors, wrong calls and dead code; together with `strict_types` they catch many bugs before any test runs.
  ''', '''
  Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500` karena `intdiv` membulatkan potongannya ke bawah, jadi **harapannya** yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `strtoupper`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

  ## Debugging dan analisis statis

  - `var_dump`, `print_r`, dan `var_export` menampilkan nilai beserta strukturnya; `debug_print_backtrace()` menunjukkan jalur kode sampai ke titik itu.
  - `assert($kondisi)` memeriksa asumsi saat pengembangan (dimatikan di produksi dengan `zend.assertions=-1`).
  - **Xdebug** menambahkan breakpoint dan debugging langkah demi langkah di VS Code atau PhpStorm.
  - **PHPStan** dan **Psalm** membaca kodemu tanpa menjalankannya dan menemukan error tipe, panggilan yang salah, dan kode mati; bersama `strict_types` keduanya menangkap banyak bug sebelum tes apa pun berjalan.
  '''),
  R('''
  <?php
  function average(array $xs): float
  {
      assert(count($xs) > 0, "average() needs at least one value");
      return array_sum($xs) / count($xs);
  }

  echo average([2, 4, 9]), "\\n";
  var_dump(["id" => 7, "tags" => ["home"]]);
  echo average([]), "\\n";
  '''),
], [
  Q(('Which PHPUnit assertion compares with `===`?', 'Assertion PHPUnit mana yang membandingkan dengan `===`?'),
    [('assertSame', 'assertSame'), ('assertEquals', 'assertEquals'), ('assertTrue', 'assertTrue')], 0,
    ('assertEquals compares loosely.', 'assertEquals membandingkan secara longgar.')),
  Q(('How do you test that a function throws?', 'Bagaimana menguji bahwa sebuah fungsi melempar exception?'),
    [('`$this->expectException(X::class)` before calling it', '`$this->expectException(X::class)` sebelum memanggilnya'), ('Wrap it in echo', 'Membungkusnya dengan echo'), ('You cannot', 'Tidak bisa')], 0,
    ('The test fails if nothing is thrown.', 'Tesnya gagal jika tidak ada yang dilempar.')),
  Q(('What does PHPStan do?', 'Apa yang dilakukan PHPStan?'),
    [('Finds bugs by analysing code without running it', 'Menemukan bug dengan menganalisis kode tanpa menjalankannya'), ('Runs tests', 'Menjalankan tes'), ('Formats code', 'Memformat kode')], 0,
    ('php-cs-fixer formats code.', 'php-cs-fixer memformat kode.')),
  Q(('A check fails. What can be wrong?', 'Sebuah pemeriksaan gagal. Apa yang mungkin salah?'),
    [('The code or the expectation', 'Kodenya atau harapannya'), ('Only the code', 'Hanya kodenya'), ('Only PHP', 'Hanya PHP')], 0,
    ('Read both values to decide.', 'Baca kedua nilai untuk memutuskan.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('strict_types and typed code, constructor promotion and readonly value objects, match, nullsafe ?->, named arguments, enums instead of magic strings, PSR-12 naming, and tools like php-cs-fixer and PHPStan.',
   'strict_types dan kode bertipe, constructor promotion dan value object readonly, match, nullsafe ?->, argumen bernama, enum alih-alih string ajaib, penamaan PSR-12, serta perkakas seperti php-cs-fixer dan PHPStan.'),
  25, [
  M('''
  ## Modern PHP in a few rules

  - Start every file with `declare(strict_types=1);` and type every parameter, return value and property.
  - Use small immutable **value objects** (`final readonly class`) instead of loose arrays for data with meaning.
  - Prefer `match` to `switch`, `===` to `==`, and enums to magic strings.
  - Use `?->` and `??` for missing values instead of nested `if`s.
  - Name arguments when a call would otherwise be a row of unexplained values.
  ''', '''
  ## PHP modern dalam beberapa aturan

  - Awali setiap file dengan `declare(strict_types=1);` dan beri tipe setiap parameter, nilai kembalian, dan property.
  - Pakai **value object** kecil yang immutable (`final readonly class`) alih-alih array lepas untuk data yang punya makna.
  - Utamakan `match` dibanding `switch`, `===` dibanding `==`, dan enum dibanding string ajaib.
  - Pakai `?->` dan `??` untuk nilai yang tidak ada alih-alih `if` bersarang.
  - Sebut nama argumen ketika sebuah panggilan akan menjadi deretan nilai yang tidak jelas maknanya.
  '''),
  R('''
  <?php
  declare(strict_types=1);

  enum CupSize: string
  {
      case Small = 'small';
      case Medium = 'medium';
      case Large = 'large';
  }

  final readonly class Coffee
  {
      public function __construct(
          public CupSize $size = CupSize::Medium,
          public bool $extraShot = false,
          public ?string $note = null,
      ) {}

      public function price(): int
      {
          $base = match ($this->size) {
              CupSize::Small => 15000,
              CupSize::Medium => 20000,
              CupSize::Large => 26000,
          };
          return $base + ($this->extraShot ? 6000 : 0);
      }

      public function with(?CupSize $size = null, ?bool $extraShot = null): self
      {
          return new self($size ?? $this->size, $extraShot ?? $this->extraShot, $this->note);
      }
  }

  $order = new Coffee(extraShot: true);
  $big = $order->with(size: CupSize::Large);
  echo $order->size->value, " ", $order->price(), " | ", $big->size->value, " ", $big->price(), "\\n";
  $customer = null; // e.g. a guest checkout
  echo $order->note ?? "no note", ", ", $customer?->address?->city ?? "unknown city", "\\n";
  '''),
  M('''
  `readonly class` makes every property readonly, so "changing" a coffee means building a new one; the `with` method keeps that convenient. Named arguments let `new Coffee(extraShot: true)` skip the size.

  ## Naming and tools

  - PSR-12 and PER coding style: classes in `PascalCase`, methods and variables in `camelCase`, constants in `UPPER_CASE`, one class per file, 4-space indentation, braces on their own line for classes and methods.
  - Let **php-cs-fixer** or **PHP_CodeSniffer** format the code, and **PHPStan** or **Psalm** check it, in CI.
  - Small functions with typed inputs and outputs, no hidden global state, early returns instead of deep nesting.
  ''', '''
  `readonly class` membuat setiap property readonly, jadi "mengubah" kopi berarti membangun yang baru; method `with` menjaga hal itu tetap praktis. Argumen bernama membuat `new Coffee(extraShot: true)` bisa melewati ukurannya.

  ## Penamaan dan perkakas

  - Gaya PSR-12 dan PER: class dengan `PascalCase`, method dan variabel dengan `camelCase`, konstanta dengan `UPPER_CASE`, satu class per file, indentasi 4 spasi, kurung kurawal di baris tersendiri untuk class dan method.
  - Biarkan **php-cs-fixer** atau **PHP_CodeSniffer** memformat kode, dan **PHPStan** atau **Psalm** memeriksanya, di CI.
  - Fungsi kecil dengan input dan output bertipe, tanpa state global tersembunyi, return lebih awal alih-alih percabangan yang dalam.
  '''),
  R('''
  <?php
  declare(strict_types=1);

  // Before: loose arrays, magic strings, nested ifs
  function labelOld($order)
  {
      if ($order) {
          if ($order['status'] == 'paid') {
              return 'Lunas: ' . $order['customer'];
          } else {
              if ($order['status'] == 'pending') {
                  return 'Menunggu';
              }
          }
      }
      return 'Tidak dikenal';
  }

  // After: a value object, an enum, match and early returns
  enum Status: string
  {
      case Paid = 'paid';
      case Pending = 'pending';
  }

  final readonly class Order
  {
      public function __construct(public string $customer, public Status $status) {}
  }

  function label(?Order $order): string
  {
      if ($order === null) {
          return 'Tidak dikenal';
      }
      return match ($order->status) {
          Status::Paid => "Lunas: {$order->customer}",
          Status::Pending => 'Menunggu',
      };
  }

  echo labelOld(['status' => 'paid', 'customer' => 'Sari']), " | ", label(new Order('Sari', Status::Paid)), "\\n";
  echo labelOld(null), " | ", label(null), "\\n";
  echo label(new Order('Budi', Status::from('pending'))), "\\n";
  '''),
], [
  Q(('What does `final readonly class` give you?', 'Apa yang diberikan `final readonly class`?'),
    [('An immutable class that cannot be extended', 'Class immutable yang tidak bisa diwarisi'), ('A class with no properties', 'Class tanpa property'), ('A singleton', 'Singleton')], 0,
    ('Change it by creating a new object.', 'Ubah dengan membuat objek baru.')),
  Q(('What does `$customer?->address?->city ?? "unknown"` give when `$customer` is null?', 'Apa hasil `$customer?->address?->city ?? "unknown"` ketika `$customer` bernilai null?'),
    [('"unknown", without an error', '"unknown", tanpa error'), ('Throws an Error', 'Melempar Error'), ('Gives 0', 'Memberi 0')], 0,
    ('?-> short-circuits to null.', '?-> berhenti dengan null.')),
  Q(('Which naming does PSR-12 use for methods?', 'Penamaan mana yang dipakai PSR-12 untuk method?'),
    [('camelCase', 'camelCase'), ('snake_case', 'snake_case'), ('PascalCase', 'PascalCase')], 0,
    ('Classes use PascalCase.', 'Class memakai PascalCase.')),
  Q(('Why prefer an enum over strings like "paid"?', 'Mengapa enum lebih baik daripada string seperti "paid"?'),
    [('Typos become errors and match can check every case', 'Salah ketik menjadi error dan match bisa memeriksa setiap case'), ('Enums are faster to type', 'Enum lebih cepat diketik'), ('Strings are deprecated', 'String sudah usang')], 0,
    ('Status::from() converts input strings.', 'Status::from() mengubah string input.')),
])
