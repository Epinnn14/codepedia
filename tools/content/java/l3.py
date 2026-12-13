import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'java'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Arrays and the Arrays helpers, ArrayList and the List interface, immutable List.of, sorting with Comparator, and records as lightweight tuples.',
   'Array dan helper Arrays, ArrayList dan interface List, List.of yang tidak bisa diubah, mengurutkan dengan Comparator, dan record sebagai tuple ringan.'),
  25, [
  M('''
  ## Arrays

  An array has a fixed length chosen when it is created: `new int[5]` (filled with zeros) or `{3, 1, 2}`. Elements are indexed from 0 and `length` is a field, not a method. `Arrays.toString`, `Arrays.sort`, `Arrays.fill` and `Arrays.copyOf` are the everyday helpers. Printing an array directly shows a cryptic type and address, so use `Arrays.toString`.
  ''', '''
  ## Array

  Array punya panjang tetap yang dipilih saat dibuat: `new int[5]` (diisi nol) atau `{3, 1, 2}`. Elemen diindeks mulai 0 dan `length` adalah field, bukan method. `Arrays.toString`, `Arrays.sort`, `Arrays.fill`, dan `Arrays.copyOf` adalah helper sehari-hari. Mencetak array secara langsung menampilkan tipe dan alamat yang membingungkan, jadi pakai `Arrays.toString`.
  '''),
  D('list-index'),
  R('''
  import java.util.Arrays;

  public class Main {
      public static void main(String[] args) {
          int[] scores = {78, 92, 85};
          String[] names = new String[2];
          names[0] = "Ana";
          System.out.println(Arrays.toString(scores) + " " + scores.length + " " + scores[scores.length - 1]);
          System.out.println(Arrays.toString(names));
          int[] sorted = Arrays.copyOf(scores, scores.length);
          Arrays.sort(sorted);
          System.out.println(Arrays.toString(sorted) + " " + Arrays.toString(scores));
          int[][] grid = new int[2][3];
          grid[1][2] = 7;
          System.out.println(Arrays.deepToString(grid));
      }
  }
  '''),
  M('''
  Unused slots of an object array hold `null`. On a desktop JVM, reading outside an array throws `ArrayIndexOutOfBoundsException`; in this browser build bounds are not checked, so always keep indexes within `0 .. length - 1`.

  ## ArrayList and List

  `ArrayList<E>` is a resizable list: `add`, `get`, `set`, `remove`, `size`, `contains`, `indexOf`. Declare variables with the **interface** type `List<String>` so the implementation can change later. Lists hold objects only, so numbers are stored as `Integer` (Java boxes and unboxes them automatically).
  ''', '''
  Slot yang tidak terpakai pada array objek berisi `null`. Di JVM desktop, membaca di luar array melempar `ArrayIndexOutOfBoundsException`; di build browser ini batasnya tidak diperiksa, jadi selalu jaga indeks di dalam `0 .. length - 1`.

  ## ArrayList dan List

  `ArrayList<E>` adalah list yang ukurannya bisa berubah: `add`, `get`, `set`, `remove`, `size`, `contains`, `indexOf`. Deklarasikan variabel dengan tipe **interface** `List<String>` agar implementasinya bisa diganti nanti. List hanya menampung objek, jadi angka disimpan sebagai `Integer` (Java membungkus dan membukanya secara otomatis).
  '''),
  R('''
  import java.util.ArrayList;
  import java.util.List;

  public class Main {
      public static void main(String[] args) {
          List<String> queue = new ArrayList<>();
          queue.add("Ana");
          queue.add("Budi");
          queue.add("Cici");
          queue.add(0, "Dedi");
          queue.remove("Budi");
          queue.set(1, "Eka");
          System.out.println(queue + " " + queue.size() + " " + queue.get(0) + " " + queue.contains("Cici"));

          List<Integer> nums = new ArrayList<>(List.of(10, 20, 30));
          nums.remove(Integer.valueOf(20)); // the value 20
          nums.remove(0);                   // the element at index 0
          System.out.println(nums);
      }
  }
  '''),
  M('''
  `remove(int)` removes by **index** while `remove(Object)` removes by **value**; with a `List<Integer>` the difference matters.

  ## Immutable lists

  `List.of(…)` creates an **unmodifiable** list: calling `add` throws `UnsupportedOperationException`. Use it for fixed data; wrap it in `new ArrayList<>(…)` when you need to change it. `List.copyOf` makes an unmodifiable copy.
  ''', '''
  `remove(int)` menghapus berdasarkan **indeks** sedangkan `remove(Object)` menghapus berdasarkan **nilai**; dengan `List<Integer>` perbedaannya penting.

  ## List yang tidak bisa diubah

  `List.of(…)` membuat list yang **tidak bisa diubah**: memanggil `add` melempar `UnsupportedOperationException`. Pakai untuk data tetap; bungkus dengan `new ArrayList<>(…)` ketika kamu perlu mengubahnya. `List.copyOf` membuat salinan yang tidak bisa diubah.
  '''),
  R('''
  import java.util.List;

  public class Main {
      public static void main(String[] args) {
          List<String> days = List.of("Mon", "Tue", "Wed");
          try {
              days.add("Thu");
          } catch (UnsupportedOperationException e) {
              System.out.println("List.of cannot change");
          }
          System.out.println(days);
      }
  }
  '''),
  M('''
  ## Sorting with Comparator

  `list.sort(comparator)` sorts in place. `Comparator.comparing(Product::price)` builds a comparator from a key; `.reversed()` flips it and `.thenComparing(…)` breaks ties. `Collections.sort(list)` and `list.sort(null)` use the natural order.
  ''', '''
  ## Mengurutkan dengan Comparator

  `list.sort(comparator)` mengurutkan di tempat. `Comparator.comparing(Product::price)` membangun comparator dari sebuah kunci; `.reversed()` membaliknya dan `.thenComparing(…)` memutuskan yang seri. `Collections.sort(list)` dan `list.sort(null)` memakai urutan alaminya.
  '''),
  R('''
  import java.util.*;

  public class Main {
      record Product(String name, int price) {}

      public static void main(String[] args) {
          List<Integer> nums = new ArrayList<>(List.of(10, 9, 1, 25));
          Collections.sort(nums);
          System.out.println(nums + " max " + Collections.max(nums));

          List<Product> products = new ArrayList<>(List.of(
              new Product("tea", 5000), new Product("cake", 18000), new Product("rice", 12000), new Product("milk", 12000)));
          products.sort(Comparator.comparingInt(Product::price).reversed().thenComparing(Product::name));
          for (Product p : products) System.out.println(p.name() + " " + p.price());
      }
  }
  '''),
  M('''
  ## Records as tuples

  Java has no tuple type. A **record** (Java 16) is the idiomatic replacement: `record Pair(String key, int value) {}` declares an immutable class with a constructor, accessors `key()` and `value()`, `equals`, `hashCode` and a readable `toString`, in one line. Use one to return several values from a method.
  ''', '''
  ## Record sebagai tuple

  Java tidak punya tipe tuple. **Record** (Java 16) adalah pengganti yang idiomatik: `record Pair(String key, int value) {}` mendeklarasikan class yang tidak bisa diubah lengkap dengan constructor, accessor `key()` dan `value()`, `equals`, `hashCode`, serta `toString` yang mudah dibaca, dalam satu baris. Pakai untuk mengembalikan beberapa nilai dari sebuah method.
  '''),
  R('''
  public class Main {
      record MinMax(int min, int max) {}

      static MinMax minMax(int... values) {
          int lo = values[0], hi = values[0];
          for (int v : values) {
              lo = Math.min(lo, v);
              hi = Math.max(hi, v);
          }
          return new MinMax(lo, hi);
      }

      public static void main(String[] args) {
          MinMax r = minMax(7, 3, 9, 4);
          System.out.println(r + " range " + (r.max() - r.min()));
          System.out.println(r.equals(new MinMax(3, 9)));
      }
  }
  '''),
], [
  Q(('How do you print an int array readably?', 'Bagaimana mencetak array int agar mudah dibaca?'),
    [('`System.out.println(arr)`', '`System.out.println(arr)`'), ('`Arrays.toString(arr)`', '`Arrays.toString(arr)`'), ('`arr.toString()`', '`arr.toString()`')], 1,
    ('Printing the array itself shows its type and address.', 'Mencetak array langsung menampilkan tipe dan alamatnya.')),
  Q(('What does `list.remove(0)` do on a `List<Integer>`?', 'Apa yang dilakukan `list.remove(0)` pada `List<Integer>`?'),
    [('Removes the value 0', 'Menghapus nilai 0'), ('Removes the element at index 0', 'Menghapus elemen di indeks 0'), ('Clears the list', 'Mengosongkan list')], 1,
    ('Use `remove(Integer.valueOf(0))` for the value.', 'Pakai `remove(Integer.valueOf(0))` untuk nilainya.')),
  Q(('What happens on `List.of(1, 2).add(3)`?', 'Apa yang terjadi pada `List.of(1, 2).add(3)`?'),
    [('Returns [1, 2, 3]', 'Mengembalikan [1, 2, 3]'), ('Throws UnsupportedOperationException', 'Melempar UnsupportedOperationException'), ('A compile error', 'Error kompilasi')], 1,
    ('List.of lists are unmodifiable.', 'List dari List.of tidak bisa diubah.')),
  Q(('What does a `record` give you for free?', 'Apa yang diberikan `record` secara gratis?'),
    [('Mutable fields', 'Field yang bisa diubah'), ('Constructor, accessors, equals, hashCode and toString', 'Constructor, accessor, equals, hashCode, dan toString'), ('A database table', 'Tabel database')], 1,
    ('Records are immutable data carriers.', 'Record adalah pembawa data yang tidak bisa diubah.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('HashMap, TreeMap and LinkedHashMap, get, getOrDefault, merge and computeIfAbsent, iteration order, HashSet and TreeSet, and why keys need equals and hashCode.',
   'HashMap, TreeMap, dan LinkedHashMap, get, getOrDefault, merge, dan computeIfAbsent, urutan iterasi, HashSet dan TreeSet, serta mengapa kunci butuh equals dan hashCode.'),
  25, [
  M('''
  ## Maps

  A `Map<K, V>` stores values by key. `put` adds or replaces, `get` returns the value or `null`, `getOrDefault` gives a fallback, `containsKey` tests, `remove` deletes. Three implementations matter:

  | Class | Order of keys |
  | --- | --- |
  | `HashMap` | no guaranteed order (fastest) |
  | `LinkedHashMap` | insertion order |
  | `TreeMap` | sorted by key |
  ''', '''
  ## Map

  `Map<K, V>` menyimpan nilai berdasarkan kunci. `put` menambah atau mengganti, `get` mengembalikan nilainya atau `null`, `getOrDefault` memberi nilai cadangan, `containsKey` menguji, `remove` menghapus. Tiga implementasi yang penting:

  | Class | Urutan kunci |
  | --- | --- |
  | `HashMap` | tanpa urutan yang dijamin (paling cepat) |
  | `LinkedHashMap` | urutan penambahan |
  | `TreeMap` | terurut menurut kunci |
  '''),
  D('hash-buckets'),
  R('''
  import java.util.*;

  public class Main {
      public static void main(String[] args) {
          Map<String, Integer> stock = new LinkedHashMap<>();
          stock.put("rice", 25);
          stock.put("salt", 4);
          stock.put("coffee", 7);
          stock.put("salt", stock.get("salt") - 1);
          System.out.println(stock + " " + stock.size());
          System.out.println(stock.get("tea") + " " + stock.getOrDefault("tea", 0) + " " + stock.containsKey("rice"));
          stock.remove("rice");
          System.out.println(new TreeMap<>(stock));
      }
  }
  '''),
  M('''
  `get` returns `null` for a missing key; unboxing that `null` into an `int` throws a `NullPointerException`, which is why `getOrDefault` exists.

  ## Counting and grouping

  `merge(key, 1, Integer::sum)` adds 1 to the count, starting from 1 when the key is new. `computeIfAbsent(key, k -> new ArrayList<>())` returns the list for a key, creating it the first time; perfect for grouping.
  ''', '''
  `get` mengembalikan `null` untuk kunci yang tidak ada; membuka `null` itu menjadi `int` melempar `NullPointerException`, itulah sebabnya `getOrDefault` ada.

  ## Menghitung dan mengelompokkan

  `merge(kunci, 1, Integer::sum)` menambahkan 1 pada hitungan, dimulai dari 1 ketika kuncinya baru. `computeIfAbsent(kunci, k -> new ArrayList<>())` mengembalikan list untuk sebuah kunci, membuatnya pada kali pertama; cocok sekali untuk mengelompokkan.
  '''),
  R('''
  import java.util.*;

  public class Main {
      public static void main(String[] args) {
          String[] words = "the cat and the hat and the bat".split(" ");
          Map<String, Integer> counts = new TreeMap<>();
          for (String w : words) counts.merge(w, 1, Integer::sum);
          System.out.println(counts);

          Map<Character, List<String>> byLetter = new TreeMap<>();
          for (String w : words) {
              byLetter.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);
          }
          System.out.println(byLetter);

          List<Map.Entry<String, Integer>> top = new ArrayList<>(counts.entrySet());
          top.sort(Map.Entry.<String, Integer>comparingByValue().reversed());
          System.out.println(top.subList(0, 2));
      }
  }
  '''),
  M('''
  ## Sets

  A `Set<E>` holds each value at most once. `HashSet` has no order, `LinkedHashSet` keeps insertion order, `TreeSet` keeps values sorted. `add` returns `false` if the value was already there. Set algebra uses the bulk methods `retainAll` (intersection), `addAll` (union) and `removeAll` (difference), which change the set, so work on a copy.
  ''', '''
  ## Set

  `Set<E>` menyimpan setiap nilai paling banyak sekali. `HashSet` tidak berurutan, `LinkedHashSet` menjaga urutan penambahan, `TreeSet` menjaga nilainya terurut. `add` mengembalikan `false` jika nilainya sudah ada. Aljabar himpunan memakai method massal `retainAll` (irisan), `addAll` (gabungan), dan `removeAll` (selisih), yang mengubah set-nya, jadi kerjakan pada salinan.
  '''),
  R('''
  import java.util.*;

  public class Main {
      public static void main(String[] args) {
          Set<String> morning = new TreeSet<>(List.of("Ana", "Budi", "Cici"));
          Set<String> evening = new TreeSet<>(List.of("Cici", "Dedi"));
          System.out.println(morning.add("Ana") + " " + morning.contains("Budi"));

          Set<String> both = new TreeSet<>(morning);
          both.retainAll(evening);
          Set<String> all = new TreeSet<>(morning);
          all.addAll(evening);
          Set<String> onlyMorning = new TreeSet<>(morning);
          onlyMorning.removeAll(evening);
          System.out.println(both + " " + all + " " + onlyMorning);

          List<Integer> unique = new ArrayList<>(new LinkedHashSet<>(List.of(3, 1, 3, 2, 1)));
          System.out.println(unique);
      }
  }
  '''),
  M('''
  ## Keys need equals and hashCode

  Hash-based collections find keys with `hashCode()` and confirm them with `equals()`. Two objects that are "equal" must have the same hash code. Records and `String` already do this right; for your own classes, use a record or generate both methods together (lesson 11).
  ''', '''
  ## Kunci butuh equals dan hashCode

  Koleksi berbasis hash menemukan kunci dengan `hashCode()` dan memastikannya dengan `equals()`. Dua objek yang "sama" harus punya hash code yang sama. Record dan `String` sudah melakukannya dengan benar; untuk class buatanmu sendiri, pakai record atau buat kedua method itu bersamaan (pelajaran 11).
  '''),
  R('''
  import java.util.*;

  public class Main {
      record Cell(int row, int col) {}

      static class Plain {
          final int row, col;
          Plain(int row, int col) { this.row = row; this.col = col; }
      }

      public static void main(String[] args) {
          Map<Cell, String> board = new HashMap<>();
          board.put(new Cell(1, 1), "X");
          System.out.println(board.get(new Cell(1, 1)));

          Map<Plain, String> broken = new HashMap<>();
          broken.put(new Plain(1, 1), "X");
          System.out.println(broken.get(new Plain(1, 1)));
      }
  }
  '''),
  M('''
  `Plain` inherits `equals` from `Object`, which compares identity, so a second `new Plain(1, 1)` is a different key and the lookup returns `null`.
  ''', '''
  `Plain` mewarisi `equals` dari `Object`, yang membandingkan identitas, sehingga `new Plain(1, 1)` kedua adalah kunci yang berbeda dan pencariannya mengembalikan `null`.
  '''),
], [
  Q(('Which map keeps keys sorted?', 'Map mana yang menjaga kuncinya terurut?'),
    [('`HashMap`', '`HashMap`'), ('`TreeMap`', '`TreeMap`'), ('`LinkedHashMap`', '`LinkedHashMap`')], 1,
    ('LinkedHashMap keeps insertion order.', 'LinkedHashMap menjaga urutan penambahan.')),
  Q(('What does `counts.merge(w, 1, Integer::sum)` do?', 'Apa yang dilakukan `counts.merge(w, 1, Integer::sum)`?'),
    [('Sets the count to 1', 'Mengatur hitungan menjadi 1'), ('Adds 1, starting at 1 for a new key', 'Menambah 1, dimulai dari 1 untuk kunci baru'), ('Merges two maps', 'Menggabungkan dua map')], 1,
    ('The function combines old and new values.', 'Fungsinya menggabungkan nilai lama dan baru.')),
  Q(('What does `set.retainAll(other)` compute?', 'Apa yang dihitung `set.retainAll(other)`?'),
    [('The union, in a new set', 'Gabungan, di set baru'), ('The intersection, changing `set`', 'Irisan, sambil mengubah `set`'), ('The difference', 'Selisih')], 1,
    ('Work on a copy to keep the original.', 'Kerjakan pada salinan untuk menjaga aslinya.')),
  Q(('Why can a HashMap fail to find an equal-looking key?', 'Mengapa HashMap bisa gagal menemukan kunci yang terlihat sama?'),
    [('HashMap is broken', 'HashMap rusak'), ('The key class does not override equals and hashCode', 'Class kuncinya tidak meng-override equals dan hashCode'), ('Keys must be strings', 'Kunci harus string')], 1,
    ('Records override both automatically.', 'Record meng-override keduanya secara otomatis.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Classes with fields, constructors and methods, encapsulation with private, this, static members, inheritance with extends and super, overriding toString and equals, and records.',
   'Class dengan field, constructor, dan method, enkapsulasi dengan private, this, anggota static, pewarisan dengan extends dan super, meng-override toString dan equals, serta record.'),
  30, [
  M('''
  ## Classes and objects

  A **class** describes a kind of object: its **fields** (data) and **methods** (behaviour). `new` creates an **object** (an instance) and runs a **constructor**, which sets up the fields. Inside the class, `this` refers to the current object.
  ''', '''
  ## Class dan objek

  **Class** menggambarkan suatu jenis objek: **field**-nya (data) dan **method**-nya (perilaku). `new` membuat sebuah **objek** (instance) dan menjalankan **constructor**, yang menyiapkan field-nya. Di dalam class, `this` merujuk ke objek saat ini.
  '''),
  D('class-instances'),
  R('''
  public class Main {
      static class Account {
          private final String owner;
          private long balance;

          Account(String owner, long balance) {
              if (balance < 0) throw new IllegalArgumentException("balance cannot be negative");
              this.owner = owner;
              this.balance = balance;
          }

          void deposit(long amount) {
              if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
              balance += amount;
          }

          long getBalance() { return balance; }
          String getOwner() { return owner; }
      }

      public static void main(String[] args) {
          Account a = new Account("Nina", 50_000);
          Account b = new Account("Budi", 0);
          a.deposit(25_000);
          System.out.println(a.getOwner() + " " + a.getBalance() + ", " + b.getOwner() + " " + b.getBalance());
      }
  }
  '''),
  M('''
  - **Encapsulation**: fields are `private`, so other code must go through methods that enforce the rules (no negative balance).
  - `final` fields must be set in the constructor and never change afterwards.
  - `static class Account` nests the class inside `Main` to keep the example in one file; in a project each public class gets its own file.

  ## static members

  A `static` field or method belongs to the class itself, shared by all objects: counters, constants, factory methods such as `Temperature.fromFahrenheit`.
  ''', '''
  - **Enkapsulasi**: field bersifat `private`, sehingga kode lain harus lewat method yang menegakkan aturannya (tidak ada saldo negatif).
  - Field `final` harus diisi di constructor dan tidak pernah berubah setelahnya.
  - `static class Account` menyarangkan class di dalam `Main` agar contohnya tetap satu file; di sebuah proyek, setiap class publik punya filenya sendiri.

  ## Anggota static

  Field atau method `static` milik class itu sendiri, dipakai bersama oleh semua objek: penghitung, konstanta, method pabrik seperti `Temperature.fromFahrenheit`.
  '''),
  R('''
  public class Main {
      static class Temperature {
          static int created = 0;
          private final double celsius;

          private Temperature(double celsius) {
              this.celsius = celsius;
              created++;
          }

          static Temperature fromCelsius(double c) { return new Temperature(c); }
          static Temperature fromFahrenheit(double f) { return new Temperature((f - 32) * 5 / 9); }

          @Override
          public String toString() { return String.format("%.1f°C", celsius); }
      }

      public static void main(String[] args) {
          Temperature a = Temperature.fromCelsius(30);
          Temperature b = Temperature.fromFahrenheit(98.6);
          System.out.println(a + " " + b + " created " + Temperature.created);
      }
  }
  '''),
  M('''
  `toString()` decides how an object prints; `@Override` asks the compiler to confirm that a method really replaces an inherited one, catching typos such as `tostring`.

  ## Inheritance

  `class Dog extends Animal` inherits Animal's fields and methods. `super(…)` calls the parent's constructor and `super.method()` the parent's version of a method. A variable of type `Animal` can hold any subclass, and calls go to the subclass's override (**polymorphism**). Java allows only one parent class; prefer composition when "is a" does not really hold.
  ''', '''
  `toString()` menentukan cara sebuah objek dicetak; `@Override` meminta compiler memastikan bahwa sebuah method memang menggantikan method warisan, sehingga salah ketik seperti `tostring` tertangkap.

  ## Pewarisan

  `class Dog extends Animal` mewarisi field dan method dari Animal. `super(…)` memanggil constructor induknya dan `super.method()` versi method milik induk. Variabel bertipe `Animal` bisa menampung subclass apa pun, dan pemanggilan diteruskan ke override milik subclass (**polimorfisme**). Java hanya mengizinkan satu class induk; utamakan komposisi ketika hubungan "adalah" sebenarnya tidak berlaku.
  '''),
  R('''
  import java.util.List;

  public class Main {
      static abstract class Shape {
          private final String name;
          Shape(String name) { this.name = name; }
          abstract double area();
          String describe() { return String.format("%s with area %.2f", name, area()); }
      }

      static class Circle extends Shape {
          private final double r;
          Circle(double r) { super("circle"); this.r = r; }
          @Override double area() { return Math.PI * r * r; }
      }

      static class Square extends Shape {
          private final double side;
          Square(double side) { super("square"); this.side = side; }
          @Override double area() { return side * side; }
          @Override String describe() { return super.describe() + " (side " + side + ")"; }
      }

      public static void main(String[] args) {
          List<Shape> shapes = List.of(new Circle(1), new Square(3));
          for (Shape s : shapes) System.out.println(s.describe());
      }
  }
  '''),
  M('''
  An `abstract` class cannot be created with `new` and may declare `abstract` methods that every subclass must implement.

  ## equals, hashCode and records

  By default `equals` compares identity. Classes whose objects are values (a point, a money amount) should override `equals` and `hashCode` together. A **record** does all of this for you and is the modern choice for plain data.
  ''', '''
  Class `abstract` tidak bisa dibuat dengan `new` dan boleh mendeklarasikan method `abstract` yang wajib diimplementasikan setiap subclass.

  ## equals, hashCode, dan record

  Secara bawaan `equals` membandingkan identitas. Class yang objeknya merupakan nilai (sebuah titik, sejumlah uang) sebaiknya meng-override `equals` dan `hashCode` bersamaan. **Record** melakukan semua ini untukmu dan merupakan pilihan modern untuk data biasa.
  '''),
  R('''
  import java.util.Objects;

  public class Main {
      static final class Money {
          private final long amount;
          private final String currency;

          Money(long amount, String currency) {
              this.amount = amount;
              this.currency = currency;
          }

          @Override
          public boolean equals(Object o) {
              return o instanceof Money m && m.amount == amount && m.currency.equals(currency);
          }

          @Override
          public int hashCode() { return Objects.hash(amount, currency); }

          @Override
          public String toString() { return currency + " " + amount; }
      }

      record Point(int x, int y) {
          Point {
              if (x < 0 || y < 0) throw new IllegalArgumentException("negative coordinate");
          }
          double distance() { return Math.sqrt(x * x + y * y); }
      }

      public static void main(String[] args) {
          System.out.println(new Money(500, "IDR").equals(new Money(500, "IDR")) + " " + new Money(500, "IDR"));
          Point p = new Point(3, 4);
          System.out.println(p + " " + p.distance() + " " + p.equals(new Point(3, 4)));
      }
  }
  '''),
  M('''
  The record's **compact constructor** (`Point { … }`) validates the values before the fields are set. Records can also have methods, like `distance()`.
  ''', '''
  **Compact constructor** milik record (`Point { … }`) memvalidasi nilainya sebelum field diisi. Record juga boleh punya method, seperti `distance()`.
  '''),
], [
  Q(('Why make fields `private`?', 'Mengapa membuat field `private`?'),
    [('Speed', 'Kecepatan'), ('So only the class’s methods can change them and enforce its rules', 'Agar hanya method class itu yang bisa mengubahnya dan menegakkan aturannya'), ('It is required', 'Diwajibkan')], 1,
    ('This is encapsulation.', 'Inilah enkapsulasi.')),
  Q(('What does `@Override` do?', 'Apa yang dilakukan `@Override`?'),
    [('Makes a method faster', 'Membuat method lebih cepat'), ('Asks the compiler to check that the method replaces an inherited one', 'Meminta compiler memeriksa bahwa method itu menggantikan method warisan'), ('Hides the parent method at run time', 'Menyembunyikan method induk saat berjalan')], 1,
    ('Typos in overrides become compile errors.', 'Salah ketik di override menjadi error kompilasi.')),
  Q(('How many classes can a Java class extend?', 'Berapa class yang bisa diwarisi sebuah class Java?'),
    [('One', 'Satu'), ('Any number', 'Berapa pun'), ('Two', 'Dua')], 0,
    ('Interfaces allow implementing several types.', 'Interface memungkinkan mengimplementasikan beberapa tipe.')),
  Q(('What must accompany an `equals` override?', 'Apa yang harus menyertai override `equals`?'),
    [('`toString`', '`toString`'), ('`hashCode`', '`hashCode`'), ('`clone`', '`clone`')], 1,
    ('Equal objects must have equal hash codes.', 'Objek yang sama harus punya hash code yang sama.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Interfaces with default methods, implementing several interfaces, sealed interfaces with records, generic classes and methods, bounded type parameters, and wildcards.',
   'Interface dengan default method, mengimplementasikan beberapa interface, sealed interface dengan record, class dan method generic, parameter tipe yang dibatasi, dan wildcard.'),
  30, [
  M('''
  ## Interfaces

  An `interface` is a contract: a list of method signatures a class promises to provide with `implements`. A class can implement **many** interfaces. Interfaces may also contain `default` methods with a body, which every implementer gets for free, and `static` helper methods.
  ''', '''
  ## Interface

  `interface` adalah kontrak: daftar signature method yang dijanjikan sebuah class untuk disediakan dengan `implements`. Sebuah class bisa mengimplementasikan **banyak** interface. Interface juga boleh berisi method `default` dengan isi, yang didapat setiap pengimplementasinya secara gratis, serta method helper `static`.
  '''),
  R('''
  import java.util.List;

  public class Main {
      interface Shape {
          double area();
          default String describe() { return "shape with area " + String.format("%.2f", area()); }
      }

      interface Named {
          String name();
      }

      record Rect(double w, double h) implements Shape, Named {
          public double area() { return w * h; }
          public String name() { return "rectangle"; }
      }

      record Circle(double r) implements Shape {
          public double area() { return Math.PI * r * r; }
          @Override public String describe() { return "circle with area " + String.format("%.2f", area()); }
      }

      public static void main(String[] args) {
          List<Shape> shapes = List.of(new Rect(2, 3), new Circle(1));
          double total = 0;
          for (Shape s : shapes) {
              System.out.println(s instanceof Named n ? n.name() + ": " + s.describe() : s.describe());
              total += s.area();
          }
          System.out.printf("total %.2f%n", total);
      }
  }
  '''),
  M('''
  `Rect` uses the default `describe` it gets for free, while `Circle` overrides it. `s instanceof Named n` checks for the second interface.

  ## Sealed interfaces

  A `sealed` interface lists exactly which types may implement it. Combined with records and a `switch`, the compiler knows every possible case and complains if one is missing, without a `default`.
  ''', '''
  `Rect` memakai `describe` bawaan yang didapatnya secara gratis, sedangkan `Circle` meng-override-nya. `s instanceof Named n` memeriksa interface kedua.

  ## Sealed interface

  Interface `sealed` mendaftar dengan tepat tipe mana yang boleh mengimplementasikannya. Dipadukan dengan record dan `switch`, compiler tahu setiap kemungkinan case dan protes jika ada yang terlewat, tanpa `default`.
  '''),
  R('''
  public class Main {
      sealed interface Payment permits Cash, Card, Transfer {}
      record Cash(long amount) implements Payment {}
      record Card(long amount, String last4) implements Payment {}
      record Transfer(long amount, String bank) implements Payment {}

      static String receipt(Payment p) {
          return switch (p) {
              case Cash c -> "cash " + c.amount();
              case Card c -> "card ****" + c.last4() + " " + c.amount();
              case Transfer t -> "transfer via " + t.bank() + " " + t.amount();
          };
      }

      public static void main(String[] args) {
          Payment[] payments = {new Cash(50_000), new Card(120_000, "4242"), new Transfer(75_000, "BCA")};
          for (Payment p : payments) System.out.println(receipt(p));
      }
  }
  '''),
  M('''
  ## Generics

  A **type parameter** `<T>` lets a class or method work with any type while staying type-safe: a `Box<String>` only holds strings, and the compiler inserts no casts you could get wrong. Generic methods put the parameter before the return type: `static <T> T first(List<T> list)`.
  ''', '''
  ## Generic

  **Parameter tipe** `<T>` memungkinkan class atau method bekerja dengan tipe apa pun sambil tetap aman tipe: `Box<String>` hanya menampung string, dan compiler tidak menyisipkan cast yang bisa salah. Method generic menaruh parameternya sebelum tipe kembali: `static <T> T first(List<T> list)`.
  '''),
  R('''
  import java.util.*;

  public class Main {
      static class Stack<T> {
          private final List<T> items = new ArrayList<>();
          void push(T item) { items.add(item); }
          Optional<T> pop() {
              return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1));
          }
          int size() { return items.size(); }
      }

      static <T> T firstOr(List<T> list, T fallback) {
          return list.isEmpty() ? fallback : list.get(0);
      }

      public static void main(String[] args) {
          Stack<String> stack = new Stack<>();
          stack.push("a");
          stack.push("b");
          System.out.println(stack.pop().orElse("empty") + " " + stack.size());
          System.out.println(stack.pop().orElse("empty") + " " + stack.pop().orElse("empty"));
          System.out.println(firstOr(List.of(3, 4), 0) + " " + firstOr(List.<String>of(), "none"));
      }
  }
  '''),
  M('''
  `Optional<T>` says "maybe a value" in the type, instead of returning `null`; `orElse`, `map` and `isPresent` handle both cases.

  ## Bounds and wildcards

  `<T extends Comparable<T>>` restricts `T` to types that can be compared, so the method may call `compareTo`. In parameters, the wildcard `List<? extends Number>` accepts a list of any number type for reading; `List<? super Integer>` accepts lists you can add integers to. The rule of thumb is **PECS**: producer `extends`, consumer `super`.
  ''', '''
  `Optional<T>` menyatakan "mungkin ada nilai" di dalam tipe, alih-alih mengembalikan `null`; `orElse`, `map`, dan `isPresent` menangani kedua kasus.

  ## Batasan dan wildcard

  `<T extends Comparable<T>>` membatasi `T` pada tipe yang bisa dibandingkan, sehingga method boleh memanggil `compareTo`. Di parameter, wildcard `List<? extends Number>` menerima list bertipe angka apa pun untuk dibaca; `List<? super Integer>` menerima list yang bisa ditambahi integer. Pegangannya adalah **PECS**: producer `extends`, consumer `super`.
  '''),
  R('''
  import java.util.*;

  public class Main {
      static <T extends Comparable<T>> T max(List<T> items) {
          T best = items.get(0);
          for (T item : items) {
              if (item.compareTo(best) > 0) best = item;
          }
          return best;
      }

      static double sum(List<? extends Number> numbers) {
          double total = 0;
          for (Number n : numbers) total += n.doubleValue();
          return total;
      }

      static void addSquares(List<? super Integer> out, int n) {
          for (int i = 1; i <= n; i++) out.add(i * i);
      }

      public static void main(String[] args) {
          System.out.println(max(List.of(3, 9, 4)) + " " + max(List.of("kiwi", "apple")));
          System.out.println(sum(List.of(1, 2, 3)) + " " + sum(List.of(0.5, 0.25)));
          List<Number> numbers = new ArrayList<>();
          addSquares(numbers, 4);
          System.out.println(numbers);
      }
  }
  '''),
], [
  Q(('How many interfaces can a class implement?', 'Berapa interface yang bisa diimplementasikan sebuah class?'),
    [('One', 'Satu'), ('Any number', 'Berapa pun'), ('None', 'Tidak ada')], 1,
    ('Only one class can be extended.', 'Hanya satu class yang bisa diwarisi.')),
  Q(('What does a `sealed` interface allow the compiler to do?', 'Apa yang dimungkinkan interface `sealed` bagi compiler?'),
    [('Run faster', 'Berjalan lebih cepat'), ('Check that a switch covers every permitted type', 'Memeriksa bahwa switch mencakup setiap tipe yang diizinkan'), ('Hide methods', 'Menyembunyikan method')], 1,
    ('No default case is needed.', 'Tidak perlu case default.')),
  Q(('What does `<T extends Comparable<T>>` mean?', 'Apa arti `<T extends Comparable<T>>`?'),
    [('T must be a subclass of Comparable', 'T harus subclass dari Comparable'), ('T must be comparable with itself, so compareTo can be called', 'T harus bisa dibandingkan dengan dirinya sendiri, sehingga compareTo bisa dipanggil'), ('T is any type', 'T tipe apa saja')], 1,
    ('Bounds unlock methods of the bound type.', 'Batasan membuka method dari tipe batasnya.')),
  Q(('What is `Optional<T>` for?', 'Untuk apa `Optional<T>`?'),
    [('Optional parameters', 'Parameter opsional'), ('A return value that may be absent, instead of null', 'Nilai kembali yang mungkin tidak ada, alih-alih null'), ('Lazy loading', 'Lazy loading')], 1,
    ('It makes "maybe" visible in the type.', 'Ia membuat "mungkin" terlihat di tipe.')),
])
