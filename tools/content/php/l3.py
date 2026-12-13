import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'php'

lesson(L, 'collections', ('Arrays as lists', 'Array sebagai list'),
  ('PHP arrays as ordered lists, adding and removing with [] and array functions, slicing and splicing, sorting with sort and usort, array_map and array_filter, and the list-versus-map trap.',
   'Array PHP sebagai list berurutan, menambah dan menghapus dengan [] dan fungsi array, slicing dan splicing, mengurutkan dengan sort dan usort, array_map dan array_filter, serta jebakan list lawan map.'),
  25, [
  M('''
  ## One type for lists and maps

  PHP has a single `array` type that is an **ordered map**: every element has a key and the order of insertion is kept. A list is simply an array whose keys are 0, 1, 2…. `[]` creates an array, `$a[] = x` appends, `$a[0]` reads by index, and `count($a)` gives the length. Reading an index that does not exist gives a warning and `null`, not an exception.
  ''', '''
  ## Satu tipe untuk list dan map

  PHP punya satu tipe `array` yang merupakan **map berurutan**: setiap elemen punya key dan urutan penyisipan dipertahankan. List hanyalah array yang key-nya 0, 1, 2…. `[]` membuat array, `$a[] = x` menambah di akhir, `$a[0]` membaca berdasarkan indeks, dan `count($a)` memberi panjangnya. Membaca indeks yang tidak ada memberi warning dan `null`, bukan exception.
  '''),
  D('list-index'),
  R('''
  <?php
  $fruits = ["apple", "mango"];
  $fruits[] = "salak";
  array_unshift($fruits, "durian");
  echo count($fruits), ": ", implode(", ", $fruits), "\\n";
  echo $fruits[0], " ", $fruits[count($fruits) - 1], " ", end($fruits), "\\n";

  $last = array_pop($fruits);
  $first = array_shift($fruits);
  echo "$first $last | ", implode(", ", $fruits), "\\n";
  var_dump(in_array("mango", $fruits), array_search("mango", $fruits), $fruits[9] ?? "none");
  '''),
  M('''
  `array_push`/`array_pop` work at the end, `array_unshift`/`array_shift` at the start (and renumber the keys). `in_array` tests membership and `array_search` returns the key or `false`. `??` reads a missing index without a warning.

  ## Slicing, splicing and the key trap

  `array_slice($a, start, length)` returns a part without changing `$a`; `array_splice` removes or inserts **in place**. Removing an element with `unset($a[1])` leaves a gap in the keys, so the array is no longer a 0-based list; `array_values` renumbers it. `array_is_list` checks.
  ''', '''
  `array_push`/`array_pop` bekerja di akhir, `array_unshift`/`array_shift` di awal (dan menomori ulang key-nya). `in_array` menguji keanggotaan dan `array_search` mengembalikan key atau `false`. `??` membaca indeks yang tidak ada tanpa warning.

  ## Slicing, splicing, dan jebakan key

  `array_slice($a, awal, panjang)` mengembalikan sebagian tanpa mengubah `$a`; `array_splice` menghapus atau menyisipkan **di tempat**. Menghapus elemen dengan `unset($a[1])` meninggalkan celah di key-nya, jadi array itu bukan lagi list berbasis 0; `array_values` menomorinya ulang. `array_is_list` memeriksanya.
  '''),
  R('''
  <?php
  $nums = [10, 20, 30, 40, 50];
  echo implode(",", array_slice($nums, 1, 3)), " | ", implode(",", array_slice($nums, -2)), "\\n";
  $removed = array_splice($nums, 1, 2, [99]);
  echo implode(",", $nums), " removed ", implode(",", $removed), "\\n";

  unset($nums[1]);
  print_r($nums);
  var_dump(array_is_list($nums));
  $nums = array_values($nums);
  var_dump(array_is_list($nums));
  echo json_encode([1, 2]), " ", json_encode([0 => 1, 2 => 2]), "\\n";
  '''),
  M('''
  The gap shows up when the array is turned into JSON: a list becomes `[…]`, but an array with keys 0 and 2 becomes an object `{"0":1,"2":2}`, a classic API bug.

  ## Sorting and transforming

  `sort` and `rsort` sort a list **in place** and renumber it; `usort` takes a comparison callback, usually written with `<=>`. Since PHP 8 sorting is stable. `array_map` transforms every element, `array_filter` keeps the ones a callback accepts (and keeps their keys), and `array_sum`, `max` and `min` reduce to one value.
  ''', '''
  Celah itu muncul ketika array diubah menjadi JSON: list menjadi `[…]`, tetapi array dengan key 0 dan 2 menjadi objek `{"0":1,"2":2}`, bug API yang klasik.

  ## Mengurutkan dan mengubah

  `sort` dan `rsort` mengurutkan list **di tempat** dan menomorinya ulang; `usort` menerima callback perbandingan, biasanya ditulis dengan `<=>`. Sejak PHP 8 pengurutannya stabil. `array_map` mengubah setiap elemen, `array_filter` menyimpan elemen yang diterima callback (dan mempertahankan key-nya), dan `array_sum`, `max`, serta `min` meringkas menjadi satu nilai.
  '''),
  R('''
  <?php
  $scores = [70, 95, 80, 60];
  sort($scores);
  echo implode(" ", $scores), " | max ", max($scores), " sum ", array_sum($scores), "\\n";

  $players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]];
  usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
  foreach ($players as $i => [$name, $score]) {
      echo $i + 1, ". $name $score\\n";
  }

  $doubled = array_map(fn($n) => $n * 2, [1, 2, 3]);
  $evens = array_filter([1, 2, 3, 4, 5, 6], fn($n) => $n % 2 === 0);
  echo implode(",", $doubled), " | ", json_encode($evens), " | ", json_encode(array_values($evens)), "\\n";
  '''),
  M('''
  Comparing arrays with `<=>` compares element by element, so `[$b[1], $a[0]] <=> [$a[1], $b[0]]` sorts by score descending and then by name ascending in one line. Note that `array_filter` kept keys 1, 3 and 5, so wrap it in `array_values` before treating the result as a list.
  ''', '''
  Membandingkan array dengan `<=>` dilakukan elemen demi elemen, jadi `[$b[1], $a[0]] <=> [$a[1], $b[0]]` mengurutkan berdasarkan skor menurun lalu nama menaik dalam satu baris. Perhatikan bahwa `array_filter` mempertahankan key 1, 3, dan 5, jadi bungkus dengan `array_values` sebelum memperlakukan hasilnya sebagai list.
  '''),
], [
  Q(('What does `$a[] = 5;` do?', 'Apa yang dilakukan `$a[] = 5;`?'),
    [('Appends 5 to the array', 'Menambahkan 5 di akhir array'), ('Replaces the array', 'Mengganti array'), ('Sets index 0', 'Mengatur indeks 0')], 0,
    ('Same as array_push($a, 5).', 'Sama dengan array_push($a, 5).')),
  Q(('After `unset($a[1])` on `[10, 20, 30]`, what are the keys?', 'Setelah `unset($a[1])` pada `[10, 20, 30]`, apa saja key-nya?'),
    [('0 and 2', '0 dan 2'), ('0 and 1', '0 dan 1'), ('1 and 2', '1 dan 2')], 0,
    ('array_values renumbers.', 'array_values menomori ulang.')),
  Q(('What does `sort($a)` return?', 'Apa yang dikembalikan `sort($a)`?'),
    [('true; it sorts $a in place', 'true; ia mengurutkan $a di tempat'), ('A sorted copy', 'Salinan yang terurut'), ('null', 'null')], 0,
    ('Don\'t write $a = sort($a).', 'Jangan menulis $a = sort($a).')),
  Q(('Does `array_filter` renumber the keys?', 'Apakah `array_filter` menomori ulang key-nya?'),
    [('No, it keeps the original keys', 'Tidak, ia mempertahankan key aslinya'), ('Yes', 'Ya'), ('Only for lists', 'Hanya untuk list')], 0,
    ('Use array_values afterwards for a list.', 'Pakai array_values setelahnya untuk mendapatkan list.')),
])

lesson(L, 'maps-sets', ('Associative arrays and sets', 'Array asosiatif dan himpunan'),
  ('Associative arrays as maps, adding, reading safely and deleting keys, looping with keys, counting with array_count_values, sorting by key or value, and sets built from array keys.',
   'Array asosiatif sebagai map, menambah, membaca dengan aman, dan menghapus key, loop dengan key, menghitung dengan array_count_values, mengurutkan berdasarkan key atau nilai, dan himpunan yang dibangun dari key array.'),
  25, [
  M('''
  ## Arrays with string keys

  The same `array` type is PHP's map: `['tea' => 5000]`. Keys are strings or ints (a numeric string key such as `"7"` becomes the int `7`). `$m[$key] = $v` adds or replaces, `isset($m[$key])` is true when the key exists and the value is not `null`, `array_key_exists` is true even for `null`, and `unset` deletes. Insertion order is kept, which makes output predictable.
  ''', '''
  ## Array dengan key string

  Tipe `array` yang sama adalah map milik PHP: `['tea' => 5000]`. Key berupa string atau int (key string numerik seperti `"7"` menjadi int `7`). `$m[$key] = $v` menambah atau mengganti, `isset($m[$key])` bernilai true ketika key-nya ada dan nilainya bukan `null`, `array_key_exists` bernilai true bahkan untuk `null`, dan `unset` menghapus. Urutan penyisipan dipertahankan, sehingga output mudah ditebak.
  '''),
  D('hash-buckets'),
  R('''
  <?php
  $ages = ['Sari' => 21, 'Budi' => 25];
  $ages['Cici'] = 19;
  $ages['Sari']++;
  $ages['Dedi'] = null;
  var_dump(isset($ages['Dedi']), array_key_exists('Dedi', $ages), $ages['Eka'] ?? -1);
  unset($ages['Dedi']);
  foreach ($ages as $name => $age) {
      echo "$name is $age\\n";
  }
  echo implode(",", array_keys($ages)), " | ", array_sum($ages), "\\n";
  var_dump(array_keys(["7" => 'a', "07" => 'b']));
  '''),
  M('''
  The last line shows the key rule: `"7"` became the int `7`, while `"07"` is not a canonical number and stays a string.

  ## Counting and grouping

  Counting with a map is a two-step pattern: read the current count with `?? 0`, add one, store it. `array_count_values` does it in one call for a list of strings or ints. For grouping, append to `$groups[$key][]`, which creates the inner array the first time.
  ''', '''
  Baris terakhir menunjukkan aturan key-nya: `"7"` menjadi int `7`, sedangkan `"07"` bukan bilangan kanonik dan tetap menjadi string.

  ## Menghitung dan mengelompokkan

  Menghitung dengan map adalah pola dua langkah: baca hitungan sekarang dengan `?? 0`, tambah satu, simpan. `array_count_values` melakukannya dalam satu panggilan untuk list berisi string atau int. Untuk mengelompokkan, tambahkan ke `$groups[$key][]`, yang membuat array di dalamnya pada kali pertama.
  '''),
  R('''
  <?php
  $text = "the cat and the hat the end";
  $counts = [];
  foreach (explode(" ", $text) as $word) {
      $counts[$word] = ($counts[$word] ?? 0) + 1;
  }
  arsort($counts);
  print_r(array_slice($counts, 0, 2, true));
  print_r(array_count_values(["a", "b", "a"]));

  $orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]];
  $byStatus = [];
  foreach ($orders as [$customer, $status]) {
      $byStatus[$status][] = $customer;
  }
  ksort($byStatus);
  echo json_encode($byStatus), "\\n";
  '''),
  M('''
  `asort`/`arsort` sort by value and `ksort`/`krsort` by key, all **keeping** the key-value pairs together (plain `sort` would throw the keys away). `uasort` and `uksort` take a callback.

  ## Sets

  PHP has no separate set type. The usual set is an array whose **keys** are the members: adding is `$set[$x] = true`, membership is `isset($set[$x])` (fast, unlike `in_array`, which scans). For lists of values, `array_unique`, `array_intersect`, `array_diff` and `array_merge` give the set operations.
  ''', '''
  `asort`/`arsort` mengurutkan berdasarkan nilai dan `ksort`/`krsort` berdasarkan key, semuanya **mempertahankan** pasangan key-nilai (`sort` biasa akan membuang key-nya). `uasort` dan `uksort` menerima callback.

  ## Himpunan

  PHP tidak punya tipe himpunan tersendiri. Himpunan yang biasa dipakai adalah array yang **key**-nya adalah anggotanya: menambah dengan `$set[$x] = true`, memeriksa keanggotaan dengan `isset($set[$x])` (cepat, tidak seperti `in_array` yang memindai). Untuk list berisi nilai, `array_unique`, `array_intersect`, `array_diff`, dan `array_merge` memberi operasi himpunan.
  '''),
  R('''
  <?php
  $seen = [];
  foreach (["ana", "budi", "ana", "cici", "budi"] as $name) {
      if (isset($seen[$name])) {
          echo "repeat: $name\\n";
          continue;
      }
      $seen[$name] = true;
  }
  echo implode(",", array_keys($seen)), "\\n";

  $a = ["ana", "budi", "cici"];
  $b = ["cici", "dedi", "ana"];
  $both = array_values(array_intersect($a, $b));
  $onlyA = array_values(array_diff($a, $b));
  $all = array_values(array_unique(array_merge($a, $b)));
  sort($both);
  sort($all);
  echo implode(",", $both), " | ", implode(",", $onlyA), " | ", implode(",", $all), "\\n";
  '''),
], [
  Q(('What does `isset($m["k"])` return when `$m["k"]` is null?', 'Apa yang dikembalikan `isset($m["k"])` ketika `$m["k"]` bernilai null?'),
    [('false', 'false'), ('true', 'true'), ('null', 'null')], 0,
    ('array_key_exists returns true.', 'array_key_exists mengembalikan true.')),
  Q(('Which function sorts by value and keeps the keys?', 'Fungsi mana yang mengurutkan berdasarkan nilai dan mempertahankan key-nya?'),
    [('asort', 'asort'), ('sort', 'sort'), ('ksort', 'ksort')], 0,
    ('ksort sorts by key.', 'ksort mengurutkan berdasarkan key.')),
  Q(('What does `$counts[$w] = ($counts[$w] ?? 0) + 1;` do for a new word?', 'Apa yang dilakukan `$counts[$w] = ($counts[$w] ?? 0) + 1;` untuk kata baru?'),
    [('Stores 1 without a warning', 'Menyimpan 1 tanpa warning'), ('Throws an error', 'Melempar error'), ('Stores null', 'Menyimpan null')], 0,
    ('?? supplies 0 for the missing key.', '?? memberi 0 untuk key yang tidak ada.')),
  Q(('Why use array keys for a set instead of `in_array`?', 'Mengapa memakai key array untuk himpunan alih-alih `in_array`?'),
    [('Key lookup is fast; in_array scans every element', 'Pencarian key cepat; in_array memindai setiap elemen'), ('in_array does not exist', 'in_array tidak ada'), ('Keys can repeat', 'Key bisa berulang')], 0,
    ('Keys are unique, so duplicates vanish too.', 'Key bersifat unik, jadi duplikat juga hilang.')),
])

lesson(L, 'oop', ('Classes and objects', 'Class dan objek'),
  ('Classes with properties and methods, constructor promotion, visibility, readonly properties, static members and class constants, inheritance with parent::, and __toString.',
   'Class dengan property dan method, constructor promotion, visibilitas, property readonly, member static dan konstanta class, pewarisan dengan parent::, dan __toString.'),
  30, [
  M('''
  ## Classes and objects

  A class bundles data (**properties**) with the code that works on it (**methods**). `new Account("Sari")` creates an object and runs `__construct`. Inside a method, `$this` is the current object and `->` reaches its members. **Constructor promotion** (`public function __construct(private string $owner)`) declares and assigns a property in one place. `private` members are only reachable inside the class, `protected` also in subclasses, `public` everywhere.
  ''', '''
  ## Class dan objek

  Class membungkus data (**property**) bersama kode yang mengolahnya (**method**). `new Account("Sari")` membuat objek dan menjalankan `__construct`. Di dalam method, `$this` adalah objek saat ini dan `->` menjangkau member-nya. **Constructor promotion** (`public function __construct(private string $owner)`) mendeklarasikan dan mengisi property di satu tempat. Member `private` hanya bisa dijangkau di dalam class, `protected` juga di subclass, `public` di mana saja.
  '''),
  D('class-instances'),
  R('''
  <?php
  declare(strict_types=1);

  class Account
  {
      private int $balance = 0;

      public function __construct(public readonly string $owner)
      {
      }

      public function deposit(int $amount): void
      {
          $this->balance += $amount;
      }

      public function withdraw(int $amount): bool
      {
          if ($amount > $this->balance) {
              return false;
          }
          $this->balance -= $amount;
          return true;
      }

      public function balance(): int
      {
          return $this->balance;
      }
  }

  $acc = new Account("Sari");
  $acc->deposit(100);
  var_dump($acc->withdraw(30), $acc->withdraw(500));
  echo "{$acc->owner}: {$acc->balance()}\\n";
  $acc->owner = "Budi";
  '''),
  M('''
  `readonly` properties can be set once, in the constructor, and never again; the last line throws an `Error`. `$balance` is `private`, so the only way to change it is through `deposit` and `withdraw`, which protect the rule "never below zero".

  ## Static members, constants and __toString

  `static` properties and methods belong to the class, not to an object, and are reached with `::` (`self::` inside the class). Class constants (`const RATE = 0.11;`) are fixed values. The magic method `__toString` decides how an object looks when used as a string, for example in `echo`.
  ''', '''
  Property `readonly` bisa diatur sekali, di constructor, dan tidak pernah lagi; baris terakhir melempar `Error`. `$balance` bersifat `private`, jadi satu-satunya cara mengubahnya adalah lewat `deposit` dan `withdraw`, yang menjaga aturan "tidak pernah di bawah nol".

  ## Member static, konstanta, dan __toString

  Property dan method `static` milik class, bukan milik objek, dan dijangkau dengan `::` (`self::` di dalam class). Konstanta class (`const RATE = 0.11;`) adalah nilai tetap. Method ajaib `__toString` menentukan bagaimana objek tampil ketika dipakai sebagai string, misalnya di `echo`.
  '''),
  R('''
  <?php
  final class Money
  {
      public const CURRENCY = "Rp";
      private static int $created = 0;

      public function __construct(public readonly int $amount)
      {
          self::$created++;
      }

      public function plus(Money $other): Money
      {
          return new Money($this->amount + $other->amount);
      }

      public static function created(): int
      {
          return self::$created;
      }

      public function __toString(): string
      {
          return self::CURRENCY . number_format($this->amount, 0, ",", ".");
      }
  }

  $total = (new Money(12500))->plus(new Money(1250000));
  echo $total, "\\n";
  echo Money::created(), " objects, currency ", Money::CURRENCY, "\\n";
  '''),
  M('''
  `Money` is **immutable**: `plus` returns a new object instead of changing `$this`, so a `Money` value can be shared safely. `final` stops other classes from extending it.

  ## Inheritance

  `class Savings extends Account` inherits every public and protected member and can add or **override** methods. `parent::method()` calls the version from the parent class, which is how an override extends behaviour instead of copying it. `instanceof` checks the class of an object, including parents.
  ''', '''
  `Money` bersifat **immutable**: `plus` mengembalikan objek baru alih-alih mengubah `$this`, sehingga nilai `Money` aman dibagikan. `final` mencegah class lain mewarisinya.

  ## Pewarisan

  `class Savings extends Account` mewarisi setiap member public dan protected dan bisa menambah atau **meng-override** method. `parent::method()` memanggil versi dari class induk, begitulah override memperluas perilaku alih-alih menyalinnya. `instanceof` memeriksa class sebuah objek, termasuk induknya.
  '''),
  R('''
  <?php
  class Animal
  {
      public function __construct(protected string $name)
      {
      }

      public function describe(): string
      {
          return "{$this->name} makes {$this->sound()}";
      }

      protected function sound(): string
      {
          return "a sound";
      }
  }

  class Cat extends Animal
  {
      protected function sound(): string
      {
          return "meow";
      }
  }

  class Kitten extends Cat
  {
      public function describe(): string
      {
          return parent::describe() . " (softly)";
      }
  }

  foreach ([new Animal("Ox"), new Cat("Tom"), new Kitten("Mimi")] as $a) {
      echo $a->describe(), "\\n";
  }
  var_dump(new Kitten("x") instanceof Animal);
  '''),
], [
  Q(('What does constructor promotion `__construct(private int $x)` do?', 'Apa yang dilakukan constructor promotion `__construct(private int $x)`?'),
    [('Declares a private property $x and assigns the argument to it', 'Mendeklarasikan property privat $x dan mengisinya dengan argumen'), ('Only declares a parameter', 'Hanya mendeklarasikan parameter'), ('Makes $x static', 'Membuat $x static')], 0,
    ('It saves writing the property and the assignment.', 'Ia menghemat penulisan property dan pengisiannya.')),
  Q(('When can a `readonly` property be assigned?', 'Kapan property `readonly` bisa diisi?'),
    [('Once, from inside the class (usually the constructor)', 'Sekali, dari dalam class (biasanya constructor)'), ('Anytime', 'Kapan saja'), ('Never', 'Tidak pernah')], 0,
    ('A second assignment throws an Error.', 'Pengisian kedua melempar Error.')),
  Q(('How do you call the parent class\'s version of an overridden method?', 'Bagaimana memanggil versi class induk dari method yang di-override?'),
    [('`parent::method()`', '`parent::method()`'), ('`super.method()`', '`super.method()`'), ('`$this->parent()`', '`$this->parent()`')], 0,
    ('self:: refers to the current class.', 'self:: merujuk ke class saat ini.')),
  Q(('What does `__toString` control?', 'Apa yang dikendalikan `__toString`?'),
    [('How the object looks when used as a string', 'Bagaimana objek tampil ketika dipakai sebagai string'), ('How it is compared', 'Bagaimana ia dibandingkan'), ('How it is copied', 'Bagaimana ia disalin')], 0,
    ('echo $obj calls it.', 'echo $obj memanggilnya.')),
])

lesson(L, 'interfaces', ('Interfaces, abstract classes and traits', 'Interface, class abstrak, dan trait'),
  ('Interfaces as contracts, abstract classes, polymorphism through type declarations, traits for shared code, enums with methods, and generics through PHPDoc.',
   'Interface sebagai kontrak, class abstrak, polimorfisme lewat deklarasi tipe, trait untuk kode bersama, enum dengan method, dan generik lewat PHPDoc.'),
  30, [
  M('''
  ## Interfaces

  An **interface** lists methods a class promises to have, without their bodies. A class `implements` one or more interfaces, and code that accepts the interface type works with every class that implements it: that is polymorphism. Built-in interfaces such as `Countable`, `Stringable` and `JsonSerializable` let your objects plug into `count()`, string conversion and `json_encode`.
  ''', '''
  ## Interface

  **Interface** mendaftar method yang dijanjikan sebuah class, tanpa isinya. Class meng-`implements` satu interface atau lebih, dan kode yang menerima tipe interface itu bekerja dengan setiap class yang mengimplementasikannya: itulah polimorfisme. Interface bawaan seperti `Countable`, `Stringable`, dan `JsonSerializable` membuat objekmu bisa dipakai dengan `count()`, konversi ke string, dan `json_encode`.
  '''),
  R('''
  <?php
  declare(strict_types=1);

  interface Shape
  {
      public function area(): float;
      public function name(): string;
  }

  final class Circle implements Shape
  {
      public function __construct(private float $r) {}
      public function area(): float { return M_PI * $this->r ** 2; }
      public function name(): string { return "circle"; }
  }

  final class Rect implements Shape
  {
      public function __construct(private float $w, private float $h) {}
      public function area(): float { return $this->w * $this->h; }
      public function name(): string { return "rect"; }
  }

  function totalArea(Shape ...$shapes): float
  {
      return array_sum(array_map(fn(Shape $s) => $s->area(), $shapes));
  }

  $shapes = [new Circle(1), new Rect(2, 3)];
  foreach ($shapes as $s) {
      printf("%s %.2f\\n", $s->name(), $s->area());
  }
  printf("total %.2f\\n", totalArea(...$shapes));
  '''),
  M('''
  ## Abstract classes and traits

  An **abstract class** can mix finished methods with `abstract` ones that subclasses must write; it cannot be instantiated. A class extends only one parent, so for code shared across unrelated classes PHP has **traits**: a `trait` holds methods and properties, and `use TraitName;` inside a class copies them in.
  ''', '''
  ## Class abstrak dan trait

  **Class abstrak** bisa mencampur method yang sudah jadi dengan method `abstract` yang wajib ditulis subclass; class abstrak tidak bisa dibuat objeknya. Sebuah class hanya bisa mewarisi satu induk, jadi untuk kode yang dipakai bersama oleh class-class yang tidak berhubungan, PHP punya **trait**: `trait` berisi method dan property, dan `use NamaTrait;` di dalam class menyalinnya ke sana.
  '''),
  R('''
  <?php
  trait HasTimestamps
  {
      private array $log = [];

      public function touch(string $event): void
      {
          $this->log[] = $event;
      }

      public function history(): string
      {
          return implode(" > ", $this->log);
      }
  }

  abstract class Item implements JsonSerializable
  {
      use HasTimestamps;

      public function __construct(protected string $label) {}

      abstract public function price(): int;

      public function line(): string
      {
          return "{$this->label}: " . $this->price();
      }

      public function jsonSerialize(): array
      {
          return ['label' => $this->label, 'price' => $this->price()];
      }
  }

  final class Food extends Item
  {
      public function __construct(string $label, private int $cost) { parent::__construct($label); }
      public function price(): int { return $this->cost; }
  }

  final class Ticket extends Item
  {
      public function __construct(string $event, private int $seats, private int $each) { parent::__construct("$event x$seats"); }
      public function price(): int { return $this->seats * $this->each; }
  }

  $items = [new Food("nasi", 15000), new Ticket("concert", 2, 250000)];
  foreach ($items as $item) {
      echo $item->line(), "\\n";
  }
  $items[0]->touch("created");
  $items[0]->touch("paid");
  echo $items[0]->history(), "\\n", json_encode($items), "\\n";
  '''),
  M('''
  ## Enums and generics

  An `enum` is a closed set of values. A **backed** enum (`enum Status: string`) maps each case to a string or int, with `from()` and `tryFrom()` to convert back. Enums can have methods and implement interfaces. PHP has no generics in the language; tools such as PHPStan and Psalm read PHPDoc annotations like `@template T` and `@param list<T>` and check them before the code runs.
  ''', '''
  ## Enum dan generik

  `enum` adalah himpunan nilai yang tertutup. Enum **ber-backing** (`enum Status: string`) memetakan setiap case ke string atau int, dengan `from()` dan `tryFrom()` untuk mengubah kembali. Enum bisa punya method dan mengimplementasikan interface. PHP tidak punya generik di bahasanya; perkakas seperti PHPStan dan Psalm membaca anotasi PHPDoc seperti `@template T` dan `@param list<T>` lalu memeriksanya sebelum kode berjalan.
  '''),
  R('''
  <?php
  enum Status: string
  {
      case Paid = 'paid';
      case Pending = 'pending';
      case Cancelled = 'cancelled';

      public function label(): string
      {
          return match ($this) {
              Status::Paid => 'Lunas',
              Status::Pending => 'Menunggu',
              Status::Cancelled => 'Batal',
          };
      }
  }

  /**
   * @template T
   * @param list<T> $items
   * @param callable(T): int $key
   * @return T|null
   */
  function maxBy(array $items, callable $key): mixed
  {
      $best = null;
      foreach ($items as $item) {
          if ($best === null || $key($item) > $key($best)) {
              $best = $item;
          }
      }
      return $best;
  }

  $s = Status::from('paid');
  echo $s->name, " ", $s->value, " ", $s->label(), "\\n";
  var_dump(Status::tryFrom('lost'));
  echo implode(",", array_map(fn(Status $c) => $c->value, Status::cases())), "\\n";
  echo maxBy(["kiwi", "banana", "fig"], strlen(...)), "\\n";
  '''),
], [
  Q(('Can a PHP class implement several interfaces?', 'Bisakah class PHP mengimplementasikan beberapa interface?'),
    [('Yes, but it can extend only one class', 'Ya, tetapi ia hanya bisa mewarisi satu class'), ('No', 'Tidak'), ('Only abstract classes', 'Hanya class abstrak')], 0,
    ('Traits share code across classes.', 'Trait berbagi kode antar class.')),
  Q(('Can you write `new Item(...)` when `Item` is abstract?', 'Bisakah menulis `new Item(...)` ketika `Item` abstrak?'),
    [('No, only its concrete subclasses', 'Tidak, hanya subclass konkretnya'), ('Yes', 'Ya'), ('Only without arguments', 'Hanya tanpa argumen')], 0,
    ('Abstract methods have no body.', 'Method abstrak tidak punya isi.')),
  Q(('What does `Status::tryFrom("lost")` return for an unknown value?', 'Apa yang dikembalikan `Status::tryFrom("lost")` untuk nilai yang tidak dikenal?'),
    [('null', 'null'), ('An exception', 'Exception'), ('The first case', 'Case pertama')], 0,
    ('from() would throw a ValueError.', 'from() akan melempar ValueError.')),
  Q(('Who checks `@template T` annotations?', 'Siapa yang memeriksa anotasi `@template T`?'),
    [('Static analysers like PHPStan and Psalm', 'Penganalisis statis seperti PHPStan dan Psalm'), ('PHP itself at run time', 'PHP sendiri saat berjalan'), ('Nobody', 'Tidak ada')], 0,
    ('PHP ignores doc comments.', 'PHP mengabaikan komentar dokumentasi.')),
])
