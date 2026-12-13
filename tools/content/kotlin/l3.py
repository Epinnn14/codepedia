import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'kotlin'

lesson(L, 'collections', ('Lists and arrays', 'List dan array'),
  ('Read-only List and MutableList, arrays, indexing and getOrNull, adding and removing, slicing with subList and take, sorting with sortedBy and compareBy, map and filter, and windowed.',
   'List hanya-baca dan MutableList, array, indeks dan getOrNull, menambah dan menghapus, slicing dengan subList dan take, mengurutkan dengan sortedBy dan compareBy, map dan filter, serta windowed.'),
  25, [
  M('''
  ## Lists

  `listOf(…)` creates a **read-only** `List`: it has no `add` or `remove`. `mutableListOf(…)` creates a `MutableList` that can change. Reading past the end with `list[9]` throws `IndexOutOfBoundsException`; `getOrNull(9)` returns `null` and `getOrElse` a default. `Array<T>` and `IntArray` have a fixed size and exist mostly for interop and performance; lists are the everyday choice.
  ''', '''
  ## List

  `listOf(…)` membuat `List` **hanya-baca**: tidak punya `add` atau `remove`. `mutableListOf(…)` membuat `MutableList` yang bisa berubah. Membaca melewati ujung dengan `list[9]` melempar `IndexOutOfBoundsException`; `getOrNull(9)` mengembalikan `null` dan `getOrElse` nilai bawaan. `Array<T>` dan `IntArray` berukuran tetap dan terutama ada untuk interop dan performa; list adalah pilihan sehari-hari.
  '''),
  D('list-index'),
  R('''
  fun main() {
      val fruits = mutableListOf("apple", "mango")
      fruits += "salak"
      fruits.add(0, "durian")
      println("${fruits.size}: ${fruits.joinToString()}")
      println("${fruits[0]} ${fruits.last()} ${fruits.getOrNull(9)} ${fruits.first()}")
      fruits.removeAt(0)
      fruits.remove("salak")
      println("$fruits ${"mango" in fruits} ${fruits.indexOf("mango")}")

      val fixed = intArrayOf(3, 1, 2)
      fixed[0] = 9
      println("${fixed.toList()} ${fixed.size}")
      val readOnly: List<Int> = listOf(1, 2)
      println(readOnly + 3)
      println(fruits[9])
  }
  '''),
  M('''
  `readOnly + 3` builds a **new** list; the original is unchanged. `+=` on a `MutableList` adds in place.

  ## Slicing and sorting

  `subList`, `take`, `drop`, `takeLast` and `slice` return parts of a list. `sorted()` and `sortedDescending()` return sorted copies; `sortedBy { key }` sorts by a computed key, and `sortedWith(compareByDescending<T> { … }.thenBy { … })` combines several keys. `sort()` sorts a `MutableList` in place. `map`, `filter`, `sum`, `maxOrNull` and `windowed` cover most loop needs.
  ''', '''
  `readOnly + 3` membangun list **baru**; yang asli tidak berubah. `+=` pada `MutableList` menambah di tempat.

  ## Slicing dan mengurutkan

  `subList`, `take`, `drop`, `takeLast`, dan `slice` mengembalikan sebagian list. `sorted()` dan `sortedDescending()` mengembalikan salinan terurut; `sortedBy { key }` mengurutkan berdasarkan key yang dihitung, dan `sortedWith(compareByDescending<T> { … }.thenBy { … })` menggabungkan beberapa key. `sort()` mengurutkan `MutableList` di tempat. `map`, `filter`, `sum`, `maxOrNull`, dan `windowed` mencakup sebagian besar kebutuhan loop.
  '''),
  R('''
  fun main() {
      val nums = listOf(10, 20, 30, 40, 50)
      println("${nums.subList(1, 4)} ${nums.take(2)} ${nums.drop(3)} ${nums.takeLast(2)} ${nums.slice(listOf(0, 2))}")
      println("${nums.windowed(3).map { it.sum() }} ${nums.chunked(2)}")

      val scores = mutableListOf(70, 95, 80, 60)
      println("${scores.sorted()} $scores ${scores.maxOrNull()} ${scores.sum()}")
      scores.sortDescending()
      println(scores)

      data class Player(val name: String, val score: Int)
      val players = listOf(Player("ana", 80), Player("budi", 95), Player("cici", 80), Player("dedi", 70))
      val ranked = players.sortedWith(compareByDescending<Player> { it.score }.thenBy { it.name })
      ranked.forEachIndexed { i, p -> println("${i + 1}. ${p.name} ${p.score}") }
      println("${nums.map { it / 10 }} ${nums.filter { it > 25 }} ${emptyList<Int>().maxOrNull()}")
  }
  '''),
  M('''
  `maxOrNull()` returns `null` for an empty list instead of throwing, so the empty case is visible in the type. A `data class` declared inside `main` is fine for a small example; lesson 11 covers classes.
  ''', '''
  `maxOrNull()` mengembalikan `null` untuk list kosong alih-alih melempar exception, sehingga kasus kosong terlihat di tipenya. `data class` yang dideklarasikan di dalam `main` tidak masalah untuk contoh kecil; pelajaran 11 membahas class.
  '''),
], [
  Q(('Can you call `add` on a list made with `listOf`?', 'Bisakah memanggil `add` pada list yang dibuat dengan `listOf`?'),
    [('No, List is read-only; use mutableListOf', 'Tidak, List hanya-baca; pakai mutableListOf'), ('Yes', 'Ya'), ('Only once', 'Hanya sekali')], 0,
    ('list + x returns a new list.', 'list + x mengembalikan list baru.')),
  Q(('What does `listOf(1, 2).getOrNull(5)` return?', 'Apa yang dikembalikan `listOf(1, 2).getOrNull(5)`?'),
    [('null', 'null'), ('An exception', 'Exception'), ('0', '0')], 0,
    ('list[5] would throw.', 'list[5] akan melempar exception.')),
  Q(('What is the difference between `sorted()` and `sort()`?', 'Apa beda `sorted()` dan `sort()`?'),
    [('sorted() returns a copy; sort() sorts a MutableList in place', 'sorted() mengembalikan salinan; sort() mengurutkan MutableList di tempat'), ('None', 'Tidak ada'), ('sort() is descending', 'sort() menurun')], 0,
    ('The -ed names return new collections.', 'Nama berakhiran -ed mengembalikan koleksi baru.')),
  Q(('What does `listOf(1, 2, 3, 4).windowed(2)` return?', 'Apa yang dikembalikan `listOf(1, 2, 3, 4).windowed(2)`?'),
    [('[[1, 2], [2, 3], [3, 4]]', '[[1, 2], [2, 3], [3, 4]]'), ('[[1, 2], [3, 4]]', '[[1, 2], [3, 4]]'), ('[3, 7]', '[3, 7]')], 0,
    ('chunked(2) gives [[1, 2], [3, 4]].', 'chunked(2) memberi [[1, 2], [3, 4]].')),
])

lesson(L, 'maps-sets', ('Maps and sets', 'Map dan set'),
  ('Read-only and mutable maps, reading with get, getValue and getOrDefault, iterating entries, counting with groupingBy and eachCount, groupBy, sorted maps, and sets with intersect, union and subtract.',
   'Map hanya-baca dan yang bisa diubah, membaca dengan get, getValue, dan getOrDefault, iterasi entri, menghitung dengan groupingBy dan eachCount, groupBy, map terurut, dan set dengan intersect, union, dan subtract.'),
  25, [
  M('''
  ## Maps

  `mapOf("a" to 1)` creates a read-only `Map` and `mutableMapOf()` a mutable one; both keep insertion order. `map[key]` returns the value or `null`, so the result type is nullable; `getValue` throws for a missing key and `getOrDefault` supplies a fallback. `map[key] = value` adds or replaces in a mutable map, `remove` deletes, and `for ((k, v) in map)` iterates the entries.
  ''', '''
  ## Map

  `mapOf("a" to 1)` membuat `Map` hanya-baca dan `mutableMapOf()` yang bisa diubah; keduanya menjaga urutan penyisipan. `map[key]` mengembalikan nilainya atau `null`, jadi tipe hasilnya nullable; `getValue` melempar exception untuk key yang tidak ada dan `getOrDefault` memberi nilai cadangan. `map[key] = value` menambah atau mengganti di map yang bisa diubah, `remove` menghapus, dan `for ((k, v) in map)` beriterasi atas entrinya.
  '''),
  D('hash-buckets'),
  R('''
  fun main() {
      val ages = mutableMapOf("Sari" to 21, "Budi" to 25)
      ages["Cici"] = 19
      ages["Sari"] = ages.getValue("Sari") + 1
      ages.merge("Budi", 1, Int::plus)
      println("${ages["Dedi"]} ${ages.getOrDefault("Dedi", -1)} ${"Budi" in ages} ${ages.size}")
      for ((name, age) in ages) println("$name is $age")
      println("${ages.keys} ${ages.values.sum()} ${ages.minBy { it.value }.key}")
      println(ages.toSortedMap())
      println(ages.getValue("Dedi"))
  }
  '''),
  M('''
  `merge(key, value, Int::plus)` adds to an existing value or inserts it, which is handy for totals. `toSortedMap()` gives a map ordered by key.

  ## Counting and grouping

  `groupingBy { key }.eachCount()` counts elements by a key in one call, and `groupBy` collects them into lists. For counting by hand, `counts[w] = (counts[w] ?: 0) + 1` or `getOrPut` work on a `MutableMap`. Maps have `filter`, `mapValues`, `maxBy` and `entries.sortedBy` too.
  ''', '''
  `merge(key, value, Int::plus)` menambah ke nilai yang sudah ada atau menyisipkannya, praktis untuk total. `toSortedMap()` memberi map yang terurut menurut key.

  ## Menghitung dan mengelompokkan

  `groupingBy { key }.eachCount()` menghitung elemen berdasarkan sebuah key dalam satu panggilan, dan `groupBy` mengumpulkannya ke dalam list. Untuk menghitung secara manual, `counts[w] = (counts[w] ?: 0) + 1` atau `getOrPut` bekerja pada `MutableMap`. Map juga punya `filter`, `mapValues`, `maxBy`, dan `entries.sortedBy`.
  '''),
  R('''
  fun main() {
      val words = "the cat and the hat the end".split(" ")
      val counts = words.groupingBy { it }.eachCount()
      println(counts)
      println(counts.entries.sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key }).take(2))

      val manual = mutableMapOf<String, Int>()
      for (w in words) manual[w] = (manual[w] ?: 0) + 1
      println(manual == counts)

      val orders = listOf("ana" to "paid", "budi" to "cancelled", "cici" to "paid")
      val byStatus = orders.groupBy({ it.second }, { it.first })
      println(byStatus)
      println(mapOf("a" to 1, "b" to 2, "c" to 3).filter { it.value % 2 == 1 }.mapValues { it.value * 10 })
  }
  '''),
  M('''
  ## Sets

  `setOf` and `mutableSetOf` hold unique elements and keep insertion order; `add` returns `false` for a duplicate. `intersect`, `union` and `subtract` (also written `-`) return new sets. `toSet()` removes duplicates from a list, and `sorted()` turns a set into a sorted list.
  ''', '''
  ## Set

  `setOf` dan `mutableSetOf` menyimpan elemen unik dan menjaga urutan penyisipan; `add` mengembalikan `false` untuk duplikat. `intersect`, `union`, dan `subtract` (juga ditulis `-`) mengembalikan set baru. `toSet()` membuang duplikat dari list, dan `sorted()` mengubah set menjadi list terurut.
  '''),
  R('''
  fun main() {
      val seen = mutableSetOf<String>()
      for (name in listOf("ana", "budi", "ana", "cici", "budi")) {
          if (!seen.add(name)) println("repeat: $name")
      }
      println(seen)

      val a = setOf("ana", "budi", "cici")
      val b = setOf("cici", "dedi", "ana")
      println("${(a intersect b).sorted()} ${a - b} ${(a union b).sorted()} ${listOf(3, 1, 3, 2).toSet()}")
      println("${"ana" in a} ${a.containsAll(listOf("ana", "cici"))}")
  }
  '''),
], [
  Q(('What type does `map["k"]` have for a `Map<String, Int>`?', 'Apa tipe `map["k"]` untuk `Map<String, Int>`?'),
    [('Int?', 'Int?'), ('Int', 'Int'), ('Any', 'Any')], 0,
    ('getValue("k") returns Int but throws if missing.', 'getValue("k") mengembalikan Int tetapi melempar jika tidak ada.')),
  Q(('What does `listOf("a", "b", "a").groupingBy { it }.eachCount()` return?', 'Apa yang dikembalikan `listOf("a", "b", "a").groupingBy { it }.eachCount()`?'),
    [('{a=2, b=1}', '{a=2, b=1}'), ('[a, b]', '[a, b]'), ('3', '3')], 0,
    ('groupBy would give lists instead of counts.', 'groupBy akan memberi list alih-alih hitungan.')),
  Q(('What does `mutableSetOf(1).add(1)` return?', 'Apa yang dikembalikan `mutableSetOf(1).add(1)`?'),
    [('false', 'false'), ('true', 'true'), ('An exception', 'Exception')], 0,
    ('The element was already there.', 'Elemennya sudah ada.')),
  Q(('Which keeps keys sorted?', 'Mana yang menjaga key tetap terurut?'),
    [('toSortedMap()', 'toSortedMap()'), ('mutableMapOf()', 'mutableMapOf()'), ('setOf()', 'setOf()')], 0,
    ('mapOf keeps insertion order.', 'mapOf menjaga urutan penyisipan.')),
])

lesson(L, 'oop', ('Classes and objects', 'Class dan objek'),
  ('Classes with primary constructors, properties with val and var, private set, init blocks, methods and toString, data classes with copy and equals, objects and companion objects, and inheritance with open and override.',
   'Class dengan primary constructor, property dengan val dan var, private set, blok init, method dan toString, data class dengan copy dan equals, object dan companion object, serta pewarisan dengan open dan override.'),
  30, [
  M('''
  ## Classes and properties

  `class Account(val owner: String)` declares a class with a **primary constructor**; `val` and `var` in the parentheses create properties directly. Properties in the body can have a `private set`, so anyone can read them but only the class can change them. `init { }` blocks run during construction and are the place for checks like `require`. `toString()` decides how the object prints.
  ''', '''
  ## Class dan property

  `class Account(val owner: String)` mendeklarasikan class dengan **primary constructor**; `val` dan `var` di dalam tanda kurung langsung membuat property. Property di badan class bisa punya `private set`, sehingga siapa pun bisa membacanya tetapi hanya class itu yang bisa mengubahnya. Blok `init { }` berjalan saat konstruksi dan menjadi tempat pemeriksaan seperti `require`. `toString()` menentukan bagaimana objek tercetak.
  '''),
  D('class-instances'),
  R('''
  class Account(val owner: String) {
      var balance: Long = 0
          private set

      init {
          require(owner.isNotBlank()) { "owner must not be blank" }
      }

      fun deposit(amount: Long) {
          balance += amount
      }

      fun withdraw(amount: Long): Boolean {
          if (amount > balance) return false
          balance -= amount
          return true
      }

      override fun toString() = "$owner: $balance"
  }

  fun main() {
      val acc = Account("Sari")
      acc.deposit(100)
      println("${acc.withdraw(30)} ${acc.withdraw(500)}")
      println(acc)
      Account(" ")
  }
  '''),
  M('''
  `acc.balance = 0` outside the class would not compile because of `private set`. `require` throws an `IllegalArgumentException` with the given message when its condition is false.

  ## Data classes, objects and companions

  A `data class` generates `equals`, `hashCode`, `toString`, `copy` and destructuring from its constructor properties, which is ideal for values. `object` declares a single instance (a singleton). A `companion object` inside a class holds members called on the class itself, such as factory functions and constants.
  ''', '''
  `acc.balance = 0` di luar class tidak akan bisa dikompilasi karena `private set`. `require` melempar `IllegalArgumentException` dengan pesan yang diberikan ketika kondisinya false.

  ## Data class, object, dan companion

  `data class` membuat `equals`, `hashCode`, `toString`, `copy`, dan destructuring dari property constructor-nya, sangat cocok untuk nilai. `object` mendeklarasikan satu instance (singleton). `companion object` di dalam class berisi member yang dipanggil pada class itu sendiri, seperti fungsi factory dan konstanta.
  '''),
  R('''
  data class Money(val amount: Long) : Comparable<Money> {
      operator fun plus(other: Money) = Money(amount + other.amount)
      operator fun times(n: Int) = Money(amount * n)
      override fun compareTo(other: Money) = amount.compareTo(other.amount)
      override fun toString() = "Rp%,d".format(amount).replace(',', '.')

      companion object {
          val ZERO = Money(0)
          fun of(text: String) = Money(text.toLong())
      }
  }

  object Shop {
      const val NAME = "Warung Sari"
      fun greet() = "Welcome to $NAME"
  }

  fun main() {
      val total = Money(12_500) * 3 + Money.of("1250000")
      println("$total ${Money.ZERO} ${Money(5) == Money(5)} ${listOf(Money(5), Money(2)).max()}")
      val (amount) = total
      println(amount)
      println(Shop.greet())
  }
  '''),
  M('''
  `operator fun plus` lets `Money` use `+`, and implementing `Comparable` lets `max()` and `sorted()` work. Two data class objects with the same values are equal with `==`.

  ## Inheritance

  Classes are **final** by default. Mark a class `open` to allow subclasses, and mark each overridable method `open` too; subclasses write `override`. `super.method()` calls the parent's version. `is` checks the type, including parents. Prefer composition and interfaces (lesson 12) when inheritance is not a natural "is a" relationship.
  ''', '''
  `operator fun plus` membuat `Money` bisa memakai `+`, dan mengimplementasikan `Comparable` membuat `max()` dan `sorted()` bekerja. Dua objek data class dengan nilai yang sama dianggap sama dengan `==`.

  ## Pewarisan

  Class bersifat **final** secara bawaan. Tandai class dengan `open` untuk mengizinkan subclass, dan tandai juga setiap method yang boleh di-override dengan `open`; subclass menulis `override`. `super.method()` memanggil versi induk. `is` memeriksa tipe, termasuk induknya. Utamakan komposisi dan interface (pelajaran 12) ketika pewarisan bukan hubungan "adalah sebuah" yang alami.
  '''),
  R('''
  open class Animal(protected val name: String) {
      open fun sound() = "a sound"
      open fun describe() = "$name makes ${sound()}"
  }

  open class Cat(name: String) : Animal(name) {
      override fun sound() = "meow"
  }

  class Kitten(name: String) : Cat(name) {
      override fun describe() = super.describe() + " (softly)"
  }

  fun main() {
      listOf(Animal("Ox"), Cat("Tom"), Kitten("Mimi")).forEach { println(it.describe()) }
      println(Kitten("x") is Animal)
  }
  '''),
], [
  Q(('What does `var balance: Long = 0; private set` allow?', 'Apa yang diizinkan `var balance: Long = 0; private set`?'),
    [('Anyone can read it; only the class can change it', 'Siapa pun bisa membacanya; hanya class itu yang bisa mengubahnya'), ('Nobody can read it', 'Tidak ada yang bisa membacanya'), ('Anyone can change it', 'Siapa pun bisa mengubahnya')], 0,
    ('Encapsulation protects the rules.', 'Enkapsulasi melindungi aturannya.')),
  Q(('What does a data class generate?', 'Apa yang dibuat oleh data class?'),
    [('equals, hashCode, toString, copy and componentN', 'equals, hashCode, toString, copy, dan componentN'), ('Only toString', 'Hanya toString'), ('A database table', 'Tabel database')], 0,
    ('Only from primary constructor properties.', 'Hanya dari property primary constructor.')),
  Q(('Can you subclass a Kotlin class that is not marked open?', 'Bisakah mewarisi class Kotlin yang tidak ditandai open?'),
    [('No, classes are final by default', 'Tidak, class bersifat final secara bawaan'), ('Yes', 'Ya'), ('Only data classes', 'Hanya data class')], 0,
    ('Methods also need open to be overridden.', 'Method juga butuh open agar bisa di-override.')),
  Q(('Where do factory functions and class-level constants usually go?', 'Di mana fungsi factory dan konstanta tingkat class biasanya ditaruh?'),
    [('In a companion object', 'Di companion object'), ('In init', 'Di init'), ('In toString', 'Di toString')], 0,
    ('They are called on the class itself.', 'Mereka dipanggil pada class itu sendiri.')),
])

lesson(L, 'interfaces', ('Interfaces, sealed types and generics', 'Interface, sealed type, dan generik'),
  ('Interfaces with abstract and default members, polymorphism, abstract classes, sealed interfaces with exhaustive when, generic functions and classes, and upper bounds.',
   'Interface dengan member abstrak dan bawaan, polimorfisme, class abstrak, sealed interface dengan when yang lengkap, fungsi dan class generik, serta batas atas.'),
  30, [
  M('''
  ## Interfaces

  An `interface` lists members a class promises to have; it can also provide **default implementations** and abstract properties. A class implements any number of interfaces, and code that accepts the interface works with all of them. An `abstract class` can hold state and constructor parameters as well, but a class extends only one.
  ''', '''
  ## Interface

  `interface` mendaftar member yang dijanjikan sebuah class; ia juga bisa menyediakan **implementasi bawaan** dan property abstrak. Sebuah class bisa mengimplementasikan berapa pun interface, dan kode yang menerima interface itu bekerja dengan semuanya. `abstract class` juga bisa menyimpan state dan parameter constructor, tetapi sebuah class hanya bisa mewarisi satu.
  '''),
  R('''
  import kotlin.math.PI

  interface Shape {
      val name: String
      fun area(): Double
      fun describe() = "%s %.2f".format(name, area()) // default implementation
  }

  class Circle(private val r: Double) : Shape {
      override val name = "circle"
      override fun area() = PI * r * r
  }

  class Rect(private val w: Double, private val h: Double) : Shape {
      override val name = "rect"
      override fun area() = w * h
  }

  fun totalArea(shapes: List<Shape>) = shapes.sumOf { it.area() }

  fun main() {
      val shapes = listOf(Circle(1.0), Rect(2.0, 3.0))
      shapes.forEach { println(it.describe()) }
      println("total %.2f".format(totalArea(shapes)))
  }
  '''),
  M('''
  ## Sealed types

  A `sealed interface` (or `sealed class`) has a closed set of subtypes, all known to the compiler. A `when` over it needs no `else`, and adding a new subtype turns every incomplete `when` into a compile error. This is the usual way to model "one of these shapes" results: success or failure, or the events a screen can receive.
  ''', '''
  ## Sealed type

  `sealed interface` (atau `sealed class`) punya himpunan subtipe yang tertutup, semuanya diketahui compiler. `when` atasnya tidak butuh `else`, dan menambahkan subtipe baru mengubah setiap `when` yang belum lengkap menjadi error kompilasi. Inilah cara yang umum untuk memodelkan hasil "salah satu dari bentuk ini": berhasil atau gagal, atau event yang bisa diterima sebuah layar.
  '''),
  R('''
  sealed interface Payment {
      data class Cash(val amount: Long) : Payment
      data class Card(val amount: Long, val last4: String) : Payment
      data object Free : Payment
  }

  fun receipt(p: Payment): String = when (p) {
      is Payment.Cash -> "cash ${p.amount}"
      is Payment.Card -> "card *${p.last4} ${p.amount}"
      Payment.Free -> "free"
  }

  fun main() {
      listOf(Payment.Cash(50_000), Payment.Card(120_000, "4321"), Payment.Free).forEach { println(receipt(it)) }
  }
  '''),
  M('''
  ## Generics

  Type parameters make functions and classes work for many types: `fun <T> firstOrDefault(items: List<T>, default: T): T`. An **upper bound** such as `<T : Comparable<T>>` restricts `T` to types that can be compared, which is what lets the function call `>`. Generic classes such as `class Box<T>(val value: T)` work the same way.
  ''', '''
  ## Generik

  Parameter tipe membuat fungsi dan class bekerja untuk banyak tipe: `fun <T> firstOrDefault(items: List<T>, default: T): T`. **Batas atas** seperti `<T : Comparable<T>>` membatasi `T` ke tipe yang bisa dibandingkan, dan itulah yang membuat fungsinya bisa memanggil `>`. Class generik seperti `class Box<T>(val value: T)` bekerja dengan cara yang sama.
  '''),
  R('''
  fun <T : Comparable<T>> largest(items: List<T>): T? {
      var best: T? = null
      for (item in items) {
          if (best == null || item > best) best = item
      }
      return best
  }

  class Box<T>(val value: T) {
      fun <R> map(f: (T) -> R): Box<R> = Box(f(value))
      override fun toString() = "Box($value)"
  }

  fun main() {
      println("${largest(listOf(3, 9, 4))} ${largest(listOf(1.5, 0.5))} ${largest(listOf("pear", "apple"))} ${largest(emptyList<Int>())}")
      println(Box(21).map { it * 2 }.map { "answer $it" })
  }
  '''),
], [
  Q(('Can a Kotlin interface contain method bodies?', 'Bisakah interface Kotlin berisi badan method?'),
    [('Yes, default implementations', 'Ya, implementasi bawaan'), ('No', 'Tidak'), ('Only static ones', 'Hanya yang statis')], 0,
    ('It cannot hold state in fields.', 'Ia tidak bisa menyimpan state dalam field.')),
  Q(('Why does a `when` over a sealed interface need no else?', 'Mengapa `when` atas sealed interface tidak butuh else?'),
    [('All subtypes are known to the compiler', 'Semua subtipe diketahui compiler'), ('else is forbidden', 'else dilarang'), ('Sealed types cannot be compared', 'Sealed type tidak bisa dibandingkan')], 0,
    ('A new subtype makes incomplete whens fail to compile.', 'Subtipe baru membuat when yang belum lengkap gagal dikompilasi.')),
  Q(('What does `<T : Comparable<T>>` mean?', 'Apa arti `<T : Comparable<T>>`?'),
    [('T must be a type that can compare itself', 'T harus tipe yang bisa membandingkan dirinya'), ('T is a subclass of Comparable only at run time', 'T adalah subclass Comparable hanya saat berjalan'), ('Nothing', 'Tidak ada')], 0,
    ('This is an upper bound.', 'Ini adalah batas atas.')),
  Q(('How many interfaces can a class implement?', 'Berapa banyak interface yang bisa diimplementasikan sebuah class?'),
    [('Any number', 'Berapa pun'), ('One', 'Satu'), ('Two', 'Dua')], 0,
    ('But it extends at most one class.', 'Tetapi ia paling banyak mewarisi satu class.')),
])
