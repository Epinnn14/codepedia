import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'csharp'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Arrays, List<T> with Add, Insert, Remove and indexing, sorting with Sort and comparisons, useful LINQ queries on lists, jagged and 2D arrays, and tuples with named elements.',
   'Array, List<T> dengan Add, Insert, Remove, dan pengindeksan, mengurutkan dengan Sort dan pembanding, query LINQ yang berguna pada list, array jagged dan 2D, serta tuple dengan elemen bernama.'),
  30, [
  M('''
  ## Arrays and List<T>

  An array (`int[]`) has a fixed length set when it is created; indexes are checked, so going past the end throws. `List<T>` is the growable list you will use most: `Add`, `Insert`, `Remove` (by value), `RemoveAt` (by index), `Contains`, `IndexOf`, `Count`, and `[i]` to read or write. Both support `^1` for "last" and ranges like `list[1..3]` for arrays.
  ''', '''
  ## Array dan List<T>

  Array (`int[]`) punya panjang tetap yang ditentukan saat dibuat; indeksnya diperiksa, jadi melewati akhir melempar exception. `List<T>` adalah list yang bisa bertambah dan paling sering kamu pakai: `Add`, `Insert`, `Remove` (berdasarkan nilai), `RemoveAt` (berdasarkan indeks), `Contains`, `IndexOf`, `Count`, dan `[i]` untuk membaca atau menulis. Keduanya mendukung `^1` untuk "yang terakhir", dan array mendukung rentang seperti `arr[1..3]`.
  '''),
  D('list-index'),
  R('''
  int[] week = new int[7];        // seven zeros
  week[2] = 5;
  string[] names = { "Ana", "Budi", "Cici" };
  Console.WriteLine($"{week.Length} {week[2]} {names[^1]} {string.Join(",", names[0..2])}");

  var queue = new List<string> { "Ana", "Budi", "Cici" };
  queue.Add("Dedi");
  queue.Insert(0, "Eka");
  queue.Remove("Budi");
  queue.RemoveAt(queue.Count - 1);
  Console.WriteLine($"{string.Join(" ", queue)} ({queue.Count})");
  Console.WriteLine($"{queue.Contains("Ana")} {queue.IndexOf("Cici")} {queue[0]}");

  int[][] jagged = { new[] { 1, 2 }, new[] { 3 } };
  int[,] grid = new int[2, 3];
  grid[1, 2] = 7;
  Console.WriteLine($"{jagged[0].Length} {jagged[1][0]} {grid.GetLength(1)} {grid[1, 2]}");
  '''),
  M('''
  A **jagged** array `int[][]` is an array of arrays whose rows can differ in length; a **rectangular** array `int[,]` is one block.

  ## Sorting and searching

  `list.Sort()` sorts in place; pass a comparison lambda `(a, b) => …` that returns negative, zero or positive to choose the order. `CompareTo` does the comparing for numbers and strings. LINQ's `OrderBy(x => key).ThenBy(…)` returns a new sorted sequence and leaves the original alone, and it is **stable**.
  ''', '''
  Array **jagged** `int[][]` adalah array berisi array yang barisnya boleh berbeda panjang; array **rectangular** `int[,]` adalah satu blok.

  ## Mengurutkan dan mencari

  `list.Sort()` mengurutkan di tempat; berikan lambda pembanding `(a, b) => …` yang mengembalikan negatif, nol, atau positif untuk memilih urutannya. `CompareTo` melakukan perbandingannya untuk angka dan string. `OrderBy(x => kunci).ThenBy(…)` dari LINQ mengembalikan deret terurut yang baru dan membiarkan aslinya, serta bersifat **stabil**.
  '''),
  R('''
  var nums = new List<int> { 10, 9, 1, 25, 9 };
  nums.Sort();
  Console.WriteLine(string.Join(" ", nums));
  nums.Sort((a, b) => b.CompareTo(a)); // descending
  Console.WriteLine(string.Join(" ", nums));
  Console.WriteLine($"{nums.Max()} {nums.Sum()} {nums.Count(n => n > 9)} {nums.Find(n => n < 5)} {nums.Distinct().Count()}");

  var products = new List<(string Name, int Price)>
  {
      ("tea", 5000), ("cake", 18000), ("rice", 12000), ("milk", 12000),
  };
  var sorted = products.OrderByDescending(p => p.Price).ThenBy(p => p.Name);
  Console.WriteLine(string.Join(" ", sorted.Select(p => $"{p.Name}:{p.Price}")));
  Console.WriteLine($"first still {products[0].Name}");
  '''),
  M('''
  The list of tuples uses **named tuple elements** (`p.Name`, `p.Price`). `OrderByDescending(...).ThenBy(...)` sorts by price descending and breaks ties by name.

  ## Tuples and deconstruction

  A tuple `(string Name, int Age)` groups a few values without declaring a type. `var (name, age) = person;` **deconstructs** it into variables. For data that travels far or has behaviour, a `record` (lesson 11) is clearer.
  ''', '''
  List berisi tuple memakai **elemen tuple bernama** (`p.Name`, `p.Price`). `OrderByDescending(...).ThenBy(...)` mengurutkan berdasarkan harga menurun dan memutus seri dengan nama.

  ## Tuple dan dekonstruksi

  Tuple `(string Name, int Age)` mengelompokkan beberapa nilai tanpa mendeklarasikan tipe. `var (name, age) = person;` **mendekonstruksi**-nya menjadi variabel. Untuk data yang berpindah jauh atau punya perilaku, `record` (pelajaran 11) lebih jelas.
  '''),
  R('''
  (string Name, int Age) person = ("Sari", 24);
  var (name, age) = person;
  Console.WriteLine($"{name} {age} {person.Name}");

  static (int Min, int Max, double Mean) Stats(List<int> values) =>
      (values.Min(), values.Max(), values.Average());

  var s = Stats(new List<int> { 7, 3, 9, 4 });
  Console.WriteLine($"{s.Min} {s.Max} {s.Mean:F2}");

  var swap = (a: 1, b: 2);
  (swap.a, swap.b) = (swap.b, swap.a);
  Console.WriteLine($"{swap.a} {swap.b}");
  '''),
], [
  Q(('What does `list.Remove("Budi")` remove?', 'Apa yang dihapus `list.Remove("Budi")`?'),
    [('The first element equal to "Budi"', 'Elemen pertama yang sama dengan "Budi"'), ('The element at index "Budi"', 'Elemen di indeks "Budi"'), ('All elements', 'Semua elemen')], 0,
    ('RemoveAt removes by index.', 'RemoveAt menghapus berdasarkan indeks.')),
  Q(('What does `arr[^1]` mean?', 'Apa arti `arr[^1]`?'),
    [('The last element', 'Elemen terakhir'), ('The first element', 'Elemen pertama'), ('An error', 'Sebuah error')], 0,
    ('^ counts from the end.', '^ menghitung dari belakang.')),
  Q(('Does `OrderBy` change the original list?', 'Apakah `OrderBy` mengubah list aslinya?'),
    [('No, it returns a new sorted sequence', 'Tidak, ia mengembalikan deret terurut yang baru'), ('Yes', 'Ya'), ('Only for arrays', 'Hanya untuk array')], 0,
    ('list.Sort sorts in place.', 'list.Sort mengurutkan di tempat.')),
  Q(('What does `var (a, b) = pair;` do?', 'Apa yang dilakukan `var (a, b) = pair;`?'),
    [('Deconstructs the tuple into two variables', 'Mendekonstruksi tuple menjadi dua variabel'), ('Creates an array', 'Membuat array'), ('Compares a and b', 'Membandingkan a dan b')], 0,
    ('Records can be deconstructed too.', 'Record juga bisa didekonstruksi.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('Dictionary<K,V> with the indexer, TryGetValue and ContainsKey, counting and grouping, SortedDictionary for ordered keys, HashSet<T> and set operations, and keys made from records.',
   'Dictionary<K,V> dengan indexer, TryGetValue dan ContainsKey, menghitung dan mengelompokkan, SortedDictionary untuk kunci terurut, HashSet<T> dan operasi himpunan, serta kunci yang dibuat dari record.'),
  25, [
  M('''
  ## Dictionary<TKey, TValue>

  `Dictionary<K, V>` is a hash table: fast lookups by key, no guaranteed order. `d[key] = value` adds or replaces; **reading** `d[key]` for a missing key throws `KeyNotFoundException`, so use `TryGetValue` or `ContainsKey` when the key may be absent. `SortedDictionary<K, V>` keeps keys sorted.
  ''', '''
  ## Dictionary<TKey, TValue>

  `Dictionary<K, V>` adalah hash table: pencarian cepat berdasarkan kunci, tanpa urutan yang dijamin. `d[key] = value` menambah atau mengganti; **membaca** `d[key]` untuk kunci yang tidak ada melempar `KeyNotFoundException`, jadi pakai `TryGetValue` atau `ContainsKey` ketika kuncinya mungkin tidak ada. `SortedDictionary<K, V>` menjaga kunci tetap terurut.
  '''),
  D('hash-buckets'),
  R('''
  var stock = new Dictionary<string, int> { ["rice"] = 25, ["salt"] = 4 };
  stock["coffee"] = 7;
  stock["salt"] -= 1;
  Console.WriteLine($"{stock.Count} {stock.ContainsKey("tea")}");
  if (stock.TryGetValue("rice", out int rice))
      Console.WriteLine($"rice: {rice}");
  Console.WriteLine($"tea: {stock.GetValueOrDefault("tea", 0)}");
  stock.Remove("coffee");
  foreach (var (item, qty) in stock)
      Console.WriteLine($"{item}={qty}");
  try
  {
      Console.WriteLine(stock["tea"]);
  }
  catch (KeyNotFoundException)
  {
      Console.WriteLine("tea is not in the dictionary");
  }
  '''),
  M('''
  `foreach (var (item, qty) in stock)` deconstructs each key/value pair. A `Dictionary` usually returns entries in insertion order in practice, but the documentation does not promise it; use `SortedDictionary` or sort when order matters.

  ## Counting and grouping

  Counting needs the "get or default, then store" step: `counts[w] = counts.GetValueOrDefault(w) + 1;`. LINQ's `GroupBy` groups items by a key in one call, and `ToDictionary` builds a dictionary from a sequence.
  ''', '''
  `foreach (var (item, qty) in stock)` mendekonstruksi setiap pasangan kunci/nilai. Dalam praktiknya `Dictionary` biasanya mengembalikan entri sesuai urutan penyisipan, tetapi dokumentasinya tidak menjanjikan hal itu; pakai `SortedDictionary` atau urutkan ketika urutan penting.

  ## Menghitung dan mengelompokkan

  Menghitung butuh langkah "ambil atau bawaan, lalu simpan": `counts[w] = counts.GetValueOrDefault(w) + 1;`. `GroupBy` dari LINQ mengelompokkan item berdasarkan kunci dalam satu pemanggilan, dan `ToDictionary` membangun dictionary dari sebuah deret.
  '''),
  R('''
  string text = "the cat and the hat and the bat";
  var counts = new SortedDictionary<string, int>();
  foreach (string w in text.Split(' '))
      counts[w] = counts.GetValueOrDefault(w) + 1;
  Console.WriteLine(string.Join(" ", counts.Select(kv => $"{kv.Key}:{kv.Value}")));

  var byLetter = text.Split(' ').GroupBy(w => w[0]).OrderBy(g => g.Key);
  foreach (var group in byLetter)
      Console.Write($"{group.Key}={group.Count()} ");
  Console.WriteLine();

  var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key).Take(2);
  Console.WriteLine(string.Join(", ", top.Select(kv => kv.Key)));
  var lengths = text.Split(' ').Distinct().ToDictionary(w => w, w => w.Length);
  Console.WriteLine($"{lengths.Count} distinct words, 'and' has {lengths["and"]} letters");
  '''),
  M('''
  `GetValueOrDefault` here is a dictionary method in modern .NET (the browser build gets it from this site's helpers).

  ## Sets and custom keys

  `HashSet<T>` stores unique values; `Add` returns `false` when the value is already there. `UnionWith`, `IntersectWith` and `ExceptWith` change a set in place, while LINQ's `Union`, `Intersect` and `Except` return new sequences. `SortedSet<T>` keeps values sorted. A **record** makes a good key: records compare by value and generate a matching hash code.
  ''', '''
  `GetValueOrDefault` di sini adalah method dictionary di .NET modern (build browser mendapatkannya dari fungsi bantu situs ini).

  ## Set dan kunci buatan sendiri

  `HashSet<T>` menyimpan nilai unik; `Add` mengembalikan `false` ketika nilainya sudah ada. `UnionWith`, `IntersectWith`, dan `ExceptWith` mengubah set di tempat, sedangkan `Union`, `Intersect`, dan `Except` dari LINQ mengembalikan deret baru. `SortedSet<T>` menjaga nilai tetap terurut. **Record** menjadi kunci yang baik: record dibandingkan berdasarkan nilai dan membuat hash code yang sesuai.
  '''),
  R('''
  var morning = new SortedSet<string> { "Ana", "Budi", "Cici" };
  var evening = new SortedSet<string> { "Cici", "Dedi" };
  var seen = new HashSet<string>();
  Console.WriteLine($"{seen.Add("Ana")} {seen.Add("Ana")} {seen.Count}");

  Console.WriteLine(string.Join(",", morning.Intersect(evening)));
  Console.WriteLine(string.Join(",", morning.Union(evening)));
  Console.WriteLine(string.Join(",", morning.Except(evening)));

  var board = new Dictionary<Cell, char> { [new Cell(0, 0)] = 'X', [new Cell(1, 1)] = 'O' };
  Console.WriteLine($"{board[new Cell(1, 1)]} {board.ContainsKey(new Cell(2, 2))} {board.Count}");

  record Cell(int Row, int Col);
  '''),
], [
  Q(('What happens when you read `d["x"]` for a missing key?', 'Apa yang terjadi ketika kamu membaca `d["x"]` untuk kunci yang tidak ada?'),
    [('KeyNotFoundException is thrown', 'KeyNotFoundException dilempar'), ('It returns null', 'Mengembalikan null'), ('It inserts "x"', 'Menyisipkan "x"')], 0,
    ('Use TryGetValue when the key may be missing.', 'Pakai TryGetValue ketika kuncinya mungkin tidak ada.')),
  Q(('Which dictionary keeps keys sorted?', 'Dictionary mana yang menjaga kunci tetap terurut?'),
    [('`SortedDictionary`', '`SortedDictionary`'), ('`Dictionary`', '`Dictionary`'), ('`HashSet`', '`HashSet`')], 0,
    ('Dictionary promises no order.', 'Dictionary tidak menjanjikan urutan.')),
  Q(('What does `set.Add(x)` return when x is already present?', 'Apa yang dikembalikan `set.Add(x)` ketika x sudah ada?'),
    [('false', 'false'), ('true', 'true'), ('It throws', 'Melempar exception')], 0,
    ('Handy for spotting duplicates.', 'Berguna untuk menemukan duplikat.')),
  Q(('Why do records make good dictionary keys?', 'Mengapa record menjadi kunci dictionary yang baik?'),
    [('They compare by value and provide a matching hash code', 'Dibandingkan berdasarkan nilai dan menyediakan hash code yang sesuai'), ('They are faster than strings', 'Lebih cepat daripada string'), ('They are sorted', 'Mereka terurut')], 0,
    ('Two Cell(1, 1) values are equal.', 'Dua nilai Cell(1, 1) dianggap sama.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Classes with fields, properties and methods, constructors and primary constructors, access modifiers, static members, records for data, structs, enums, and overriding ToString.',
   'Class dengan field, property, dan method, konstruktor dan primary constructor, access modifier, member static, record untuk data, struct, enum, dan meng-override ToString.'),
  30, [
  M('''
  ## Classes and properties

  A `class` bundles data and behaviour. Data is usually exposed through **properties** (`public decimal Balance { get; private set; }`), which look like fields to callers but let the class control writes. Mark members `private` unless other code needs them. A **constructor** sets up a valid object; C# 12 also allows a **primary constructor** on the class line, `class Account(string owner)`, whose parameter is available in the whole class.
  ''', '''
  ## Class dan property

  `class` membungkus data dan perilaku. Data biasanya diekspos lewat **property** (`public decimal Balance { get; private set; }`), yang terlihat seperti field bagi pemanggil tetapi membuat class bisa mengendalikan penulisan. Tandai member `private` kecuali kode lain membutuhkannya. **Konstruktor** menyiapkan objek yang sah; C# 12 juga membolehkan **primary constructor** di baris class, `class Account(string owner)`, yang parameternya tersedia di seluruh class.
  '''),
  D('class-instances'),
  R('''
  var nina = new Account("Nina");
  nina.Deposit(75_000m);
  Console.WriteLine(nina.Withdraw(100_000m) ? "ok" : $"refused, balance {nina.Balance}");
  nina.Withdraw(25_000m);
  Console.WriteLine(nina);
  // nina.Balance = 1_000_000m; // error CS0272: the setter is private
  Console.WriteLine($"accounts opened: {Account.Opened}");

  class Account
  {
      public static int Opened { get; private set; }
      public string Owner { get; }
      public decimal Balance { get; private set; }

      public Account(string owner)
      {
          Owner = owner;
          Opened++;
      }

      public void Deposit(decimal amount) => Balance += amount;

      public bool Withdraw(decimal amount)
      {
          if (amount > Balance) return false;
          Balance -= amount;
          return true;
      }

      public override string ToString() => $"{Owner}: {Balance:N0}";
  }
  '''),
  M('''
  `Owner` has only a `get`, so it can be set in the constructor and never again. `static` members belong to the type, not to one object. Overriding `ToString` controls how the object prints.

  ## Records, structs and enums

  A **record** is a class designed for data: one line declares properties, a constructor, value-based equality (`==` compares contents), a readable `ToString` and deconstruction; `with` makes a changed copy. A **struct** is a value type (copied on assignment), good for small values like a point. An `enum` names a fixed set of states.
  ''', '''
  `Owner` hanya punya `get`, jadi bisa diatur di konstruktor dan tidak pernah lagi. Member `static` milik tipe itu, bukan milik satu objek. Meng-override `ToString` mengendalikan cara objek dicetak.

  ## Record, struct, dan enum

  **Record** adalah class yang dirancang untuk data: satu baris mendeklarasikan property, konstruktor, kesetaraan berbasis nilai (`==` membandingkan isi), `ToString` yang mudah dibaca, dan dekonstruksi; `with` membuat salinan yang diubah. **Struct** adalah tipe nilai (disalin saat diberikan), cocok untuk nilai kecil seperti titik. `enum` menamai sekumpulan status yang tetap.
  '''),
  R('''
  var order = new Order(7, "leave at the door", Status.Pending);
  var paid = order with { Status = Status.Paid };
  Console.WriteLine(order);
  Console.WriteLine(paid);
  Console.WriteLine($"{order == paid} {order == new Order(7, "leave at the door", Status.Pending)}");
  var (id, note, status) = paid;
  Console.WriteLine($"#{id} {status} ({(int)status})");

  var a = new Point(1, 2);
  var b = a;   // struct: a copy
  b.X = 10;
  Console.WriteLine($"{a.X} {b.X}");

  enum Status { Pending, Paid, Shipped }
  record Order(int Id, string Note, Status Status);
  struct Point(int x, int y)
  {
      public int X = x;
      public int Y = y;
  }
  '''),
  M('''
  Records compare by value, so two separately created orders with the same data are equal. Because `Point` is a struct, changing `b` does not affect `a`.
  ''', '''
  Record dibandingkan berdasarkan nilai, jadi dua pesanan yang dibuat terpisah dengan data sama dianggap sama. Karena `Point` adalah struct, mengubah `b` tidak memengaruhi `a`.
  '''),
], [
  Q(('Why use a property with a private setter?', 'Mengapa memakai property dengan setter privat?'),
    [('Callers can read it but only the class can change it', 'Pemanggil bisa membacanya tetapi hanya class itu yang bisa mengubahnya'), ('It is faster', 'Lebih cepat'), ('It is required', 'Diwajibkan')], 0,
    ('Encapsulation protects the rules.', 'Enkapsulasi melindungi aturannya.')),
  Q(('How does `==` compare two records?', 'Bagaimana `==` membandingkan dua record?'),
    [('By their property values', 'Berdasarkan nilai property-nya'), ('By reference', 'Berdasarkan referensi'), ('By name', 'Berdasarkan nama')], 0,
    ('Classes compare by reference by default.', 'Class dibandingkan berdasarkan referensi secara bawaan.')),
  Q(('What does `order with { Status = Status.Paid }` do?', 'Apa yang dilakukan `order with { Status = Status.Paid }`?'),
    [('Creates a copy with Status changed', 'Membuat salinan dengan Status yang diubah'), ('Changes order', 'Mengubah order'), ('Compares', 'Membandingkan')], 0,
    ('The original stays the same.', 'Yang asli tetap sama.')),
  Q(('What happens when you assign one struct variable to another?', 'Apa yang terjadi ketika kamu memberikan satu variabel struct ke variabel lain?'),
    [('The value is copied', 'Nilainya disalin'), ('Both refer to the same object', 'Keduanya merujuk ke objek yang sama'), ('Compile error', 'Error kompilasi')], 0,
    ('Structs are value types.', 'Struct adalah tipe nilai.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Interfaces and implementing them, abstract classes and inheritance with virtual and override, polymorphism through a list of interfaces, generic methods and classes, and constraints with where.',
   'Interface dan cara mengimplementasikannya, abstract class dan pewarisan dengan virtual dan override, polimorfisme lewat list berisi interface, method dan class generik, serta batasan dengan where.'),
  30, [
  M('''
  ## Interfaces

  An **interface** lists members a type promises to provide: `interface IPriced { decimal Price { get; } string Label(); }`. A class or record implements it with `: IPriced`, and code that works with `IPriced` accepts any of them. By convention interface names start with `I`. A class can implement many interfaces but inherit from only one class.
  ''', '''
  ## Interface

  **Interface** mendaftar member yang dijanjikan sebuah tipe: `interface IPriced { decimal Price { get; } string Label(); }`. Class atau record mengimplementasikannya dengan `: IPriced`, dan kode yang bekerja dengan `IPriced` menerima yang mana pun. Menurut konvensi nama interface diawali `I`. Sebuah class boleh mengimplementasikan banyak interface tetapi hanya mewarisi satu class.
  '''),
  R('''
  var cart = new List<IPriced>
  {
      new Food("nasi", 15_000m),
      new Ticket("concert", 2, 250_000m),
  };
  decimal total = 0;
  foreach (IPriced item in cart)
  {
      Console.WriteLine($"{item.Label()}: {item.Price:N0}");
      total += item.Price;
  }
  Console.WriteLine($"total {total:N0}");

  interface IPriced
  {
      decimal Price { get; }
      string Label();
  }

  record Food(string Name, decimal Price) : IPriced
  {
      public string Label() => Name;
  }

  record Ticket(string Event, int Seats, decimal Each) : IPriced
  {
      public decimal Price => Seats * Each;
      public string Label() => $"{Event} x{Seats}";
  }
  '''),
  M('''
  `Food` gets its `Price` property from the record's parameter list, while `Ticket` computes it. The loop only knows about `IPriced`.

  ## Abstract classes and inheritance

  An **abstract class** can hold shared code and leave some members `abstract` for children to fill in. `virtual` members have a default that children may `override`. Prefer interfaces for "can do", and inheritance only when children really share code and state.
  ''', '''
  `Food` mendapat property `Price` dari daftar parameter record-nya, sedangkan `Ticket` menghitungnya. Loop-nya hanya tahu tentang `IPriced`.

  ## Abstract class dan pewarisan

  **Abstract class** bisa menyimpan kode bersama dan menyisakan sebagian member `abstract` untuk diisi anak-anaknya. Member `virtual` punya implementasi bawaan yang boleh di-`override` oleh anak. Utamakan interface untuk "bisa melakukan", dan pewarisan hanya ketika anak-anaknya benar-benar berbagi kode dan state.
  '''),
  R('''
  Shape[] shapes = { new Circle(1), new Rect(2, 3), new Square(2) };
  foreach (Shape s in shapes)
      Console.WriteLine(s.Describe());

  abstract class Shape
  {
      public abstract double Area();
      public virtual string Name => GetType().Name.ToLower();
      public string Describe() => $"{Name} with area {Area():F2}";
  }

  class Circle(double r) : Shape
  {
      public override double Area() => Math.PI * r * r;
  }

  class Rect(double w, double h) : Shape
  {
      public override double Area() => w * h;
  }

  class Square(double side) : Rect(side, side)
  {
      public override string Name => "square (a special rect)";
  }
  '''),
  M('''
  `Square` inherits `Area` from `Rect` and overrides only `Name`. `Describe` lives once in `Shape` and works for every subclass.

  ## Generics and constraints

  A **generic** method or class takes a type parameter `T`: `List<T>` and `Dictionary<K, V>` are generic. A `where` clause **constrains** `T` so the body can use what it needs: `where T : IComparable<T>` allows `CompareTo`, `where T : IPriced` allows `Price`.
  ''', '''
  `Square` mewarisi `Area` dari `Rect` dan hanya meng-override `Name`. `Describe` tinggal sekali di `Shape` dan bekerja untuk setiap subclass.

  ## Generic dan batasan

  Method atau class **generik** menerima parameter tipe `T`: `List<T>` dan `Dictionary<K, V>` adalah generik. Klausa `where` **membatasi** `T` agar badannya bisa memakai yang dibutuhkan: `where T : IComparable<T>` mengizinkan `CompareTo`, `where T : IPriced` mengizinkan `Price`.
  '''),
  R('''
  Console.WriteLine($"{Largest(new[] { 3, 9, 4 })} {Largest(new[] { "kiwi", "apple" })}");
  var stack = new Stack<string>();
  stack.Push("a");
  stack.Push("b");
  Console.WriteLine($"{stack.Pop()} {stack.Count} {stack.Pop()} {stack.TryPop(out _)}");

  static T Largest<T>(IEnumerable<T> items) where T : IComparable<T>
  {
      T best = default!;
      bool first = true;
      foreach (T item in items)
      {
          if (first || item.CompareTo(best) > 0) best = item;
          first = false;
      }
      return best;
  }

  class Stack<T>
  {
      private readonly List<T> _items = new();
      public int Count => _items.Count;
      public void Push(T item) => _items.Add(item);
      public T Pop()
      {
          T top = _items[^1];
          _items.RemoveAt(_items.Count - 1);
          return top;
      }
      public bool TryPop(out T item)
      {
          item = default!;
          if (_items.Count == 0) return false;
          item = Pop();
          return true;
      }
  }
  '''),
  M('''
  This hand-written `Stack<T>` shadows the one in `System.Collections.Generic` because it is declared in the program itself. `default!` is the default value of `T` (null or zero) with a note to the compiler that it will be replaced before use.
  ''', '''
  `Stack<T>` buatan sendiri ini membayangi yang ada di `System.Collections.Generic` karena dideklarasikan di program itu sendiri. `default!` adalah nilai bawaan `T` (null atau nol) dengan catatan bagi compiler bahwa nilai itu akan diganti sebelum dipakai.
  '''),
], [
  Q(('How many classes can a C# class inherit from?', 'Berapa banyak class yang bisa diwarisi sebuah class C#?'),
    [('One, but it can implement many interfaces', 'Satu, tetapi boleh mengimplementasikan banyak interface'), ('Any number', 'Berapa saja'), ('None', 'Tidak ada')], 0,
    ('Interfaces give flexibility.', 'Interface memberi keluwesan.')),
  Q(('What does `abstract` on a method require?', 'Apa yang disyaratkan `abstract` pada sebuah method?'),
    [('Every non-abstract subclass must override it', 'Setiap subclass yang tidak abstrak wajib meng-override-nya'), ('Nothing', 'Tidak ada'), ('It must be static', 'Harus static')], 0,
    ('virtual provides a default instead.', 'virtual menyediakan implementasi bawaan sebagai gantinya.')),
  Q(('What does `where T : IComparable<T>` allow?', 'Apa yang diizinkan `where T : IComparable<T>`?'),
    [('Calling CompareTo on T values', 'Memanggil CompareTo pada nilai T'), ('T to be null', 'T bernilai null'), ('Nothing', 'Tidak ada')], 0,
    ('Constraints unlock operations.', 'Batasan membuka operasi.')),
  Q(('Why can a `List<IPriced>` hold Food and Ticket together?', 'Mengapa `List<IPriced>` bisa menyimpan Food dan Ticket bersamaan?'),
    [('Both implement IPriced', 'Keduanya mengimplementasikan IPriced'), ('They are the same type', 'Keduanya bertipe sama'), ('Lists accept anything', 'List menerima apa saja')], 0,
    ('Code depends on the interface, not the class.', 'Kode bergantung pada interface, bukan class.')),
])
