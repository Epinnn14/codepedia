import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'ruby'

lesson(L, 'collections', ('Arrays', 'Array'),
  ('Creating and indexing arrays, negative indexes and slices, adding and removing with push, pop, shift and insert, sorting with sort_by, map and select, destructive versus non-destructive methods, and nested arrays.',
   'Membuat dan mengindeks array, indeks negatif dan slice, menambah dan menghapus dengan push, pop, shift, dan insert, mengurutkan dengan sort_by, map dan select, method yang mengubah dibanding yang tidak, dan array bersarang.'),
  25, [
  M('''
  ## Arrays

  An `Array` is an ordered, growable list of any objects. `[]` creates one, `<<` or `push` appends, `arr[0]` reads, `arr[-1]` is the last element, and `size` gives the length. Reading past the end returns `nil` instead of raising; `fetch` raises an `IndexError` when you want that.
  ''', '''
  ## Array

  `Array` adalah list berurutan yang bisa membesar dan berisi objek apa pun. `[]` membuatnya, `<<` atau `push` menambah di akhir, `arr[0]` membaca, `arr[-1]` adalah elemen terakhir, dan `size` memberi panjangnya. Membaca melewati ujung mengembalikan `nil` alih-alih me-raise; `fetch` me-raise `IndexError` ketika kamu menginginkannya.
  '''),
  D('list-index'),
  R('''
  fruits = ["apple", "mango"]
  fruits << "salak"
  fruits.unshift("durian")
  puts "#{fruits.size}: #{fruits.join(', ')}"
  p fruits[0], fruits[-1], fruits[9], fruits.first(2), fruits.last

  last = fruits.pop
  first = fruits.shift
  fruits.insert(1, "kiwi")
  p first, last, fruits
  p fruits.include?("mango"), fruits.index("mango"), fruits.fetch(9, "none")
  fruits.fetch(9)
  '''),
  M('''
  ## Slices and ranges

  `arr[start, length]` and `arr[range]` return a new array. `slice!` and `delete_at` remove in place, `delete` removes every element equal to a value, and `compact` drops `nil`s. Methods that change the array are either named for it (`push`, `delete`, `insert`) or end in `!`.
  ''', '''
  ## Slice dan range

  `arr[awal, panjang]` dan `arr[range]` mengembalikan array baru. `slice!` dan `delete_at` menghapus di tempat, `delete` menghapus setiap elemen yang sama dengan sebuah nilai, dan `compact` membuang `nil`. Method yang mengubah array dinamai sesuai tindakannya (`push`, `delete`, `insert`) atau diakhiri `!`.
  '''),
  R('''
  nums = [10, 20, 30, 40, 50]
  p nums[1, 3], nums[1..3], nums[-2..], nums.take(2), nums.drop(3)
  removed = nums.slice!(1, 2)
  p nums, removed
  nums.delete_at(0)
  p nums, [1, nil, 2, nil].compact, [3, 1, 3, 2].uniq, [[1, 2], [3]].flatten
  p nums.rotate(1), nums + [60], nums - [40], nums * 2
  '''),
  M('''
  ## Sorting and transforming

  `sort` returns a sorted copy and `sort!` sorts in place; `sort_by { |x| key }` sorts by a computed key, and an array key such as `[-score, name]` sorts by several fields. `map` transforms each element, `select` and `reject` filter, `sum`, `min`, `max`, `minmax` and `tally` summarise. These all return new arrays and leave the original alone.
  ''', '''
  ## Mengurutkan dan mengubah

  `sort` mengembalikan salinan terurut dan `sort!` mengurutkan di tempat; `sort_by { |x| key }` mengurutkan berdasarkan key yang dihitung, dan key berupa array seperti `[-score, name]` mengurutkan berdasarkan beberapa field. `map` mengubah setiap elemen, `select` dan `reject` menyaring, `sum`, `min`, `max`, `minmax`, dan `tally` meringkas. Semuanya mengembalikan array baru dan membiarkan aslinya.
  '''),
  R('''
  scores = [70, 95, 80, 60]
  p scores.sort, scores, scores.max, scores.sum, scores.minmax

  players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]]
  players.sort_by { |name, score| [-score, name] }.each_with_index do |(name, score), i|
    puts "#{i + 1}. #{name} #{score}"
  end

  p [1, 2, 3].map { |n| n * 2 }, (1..6).select(&:even?), (1..6).reject(&:even?)
  p %w[a b a c a].tally, [3, 1, 2].sort.reverse, [[1, "b"], [1, "a"]].sort
  '''),
  M('''
  `[-score, name]` sorts by score from high to low (negated) and then by name. `|(name, score), i|` destructures the pair inside the block parameters.
  ''', '''
  `[-score, name]` mengurutkan berdasarkan skor dari tinggi ke rendah (dinegasikan) lalu berdasarkan nama. `|(name, score), i|` membongkar pasangan itu di dalam parameter blok.
  '''),
], [
  Q(('What does `[1, 2, 3][5]` return?', 'Apa yang dikembalikan `[1, 2, 3][5]`?'),
    [('nil', 'nil'), ('IndexError', 'IndexError'), ('0', '0')], 0,
    ('fetch(5) would raise IndexError.', 'fetch(5) akan me-raise IndexError.')),
  Q(('What is the difference between `sort` and `sort!`?', 'Apa beda `sort` dan `sort!`?'),
    [('sort! changes the array in place', 'sort! mengubah array di tempat'), ('None', 'Tidak ada'), ('sort! sorts descending', 'sort! mengurutkan menurun')], 0,
    ('sort returns a sorted copy.', 'sort mengembalikan salinan terurut.')),
  Q(('What does `%w[a b a].tally` return?', 'Apa yang dikembalikan `%w[a b a].tally`?'),
    [('{"a" => 2, "b" => 1}', '{"a" => 2, "b" => 1}'), ('3', '3'), ('["a", "b"]', '["a", "b"]')], 0,
    ('tally counts equal elements.', 'tally menghitung elemen yang sama.')),
  Q(('How do you sort players by score descending, then name?', 'Bagaimana mengurutkan pemain berdasarkan skor menurun, lalu nama?'),
    [('`sort_by { |n, s| [-s, n] }`', '`sort_by { |n, s| [-s, n] }`'), ('`sort.reverse`', '`sort.reverse`'), ('`sort_by(&:last)`', '`sort_by(&:last)`')], 0,
    ('Arrays compare element by element.', 'Array dibandingkan elemen demi elemen.')),
])

lesson(L, 'maps-sets', ('Hashes and sets', 'Hash dan himpunan'),
  ('Hashes with symbol and string keys, reading safely with fetch and dig, default values, iterating and transforming hashes, counting and grouping with tally and group_by, and Set.',
   'Hash dengan key symbol dan string, membaca dengan aman lewat fetch dan dig, nilai bawaan, iterasi dan transformasi hash, menghitung dan mengelompokkan dengan tally dan group_by, dan Set.'),
  25, [
  M('''
  ## Hashes

  A `Hash` maps keys to values and keeps insertion order. Symbol keys have a short syntax (`{ name: "Sari" }` means `{ :name => "Sari" }`); other keys use `=>`. `h[key]` returns `nil` for a missing key, `fetch` raises `KeyError` or returns a default you give, `key?` tests, `delete` removes, and `dig` reads nested data without failing on a missing level.
  ''', '''
  ## Hash

  `Hash` memetakan key ke nilai dan menjaga urutan penyisipan. Key symbol punya sintaks pendek (`{ name: "Sari" }` berarti `{ :name => "Sari" }`); key lain memakai `=>`. `h[key]` mengembalikan `nil` untuk key yang tidak ada, `fetch` me-raise `KeyError` atau mengembalikan nilai bawaan yang kamu berikan, `key?` menguji, `delete` menghapus, dan `dig` membaca data bersarang tanpa gagal pada tingkat yang tidak ada.
  '''),
  D('hash-buckets'),
  R('''
  ages = { "Sari" => 21, "Budi" => 25 }
  ages["Cici"] = 19
  ages["Sari"] += 1
  p ages["Dedi"], ages.fetch("Dedi", -1), ages.key?("Budi"), ages.size
  ages.each { |name, age| puts "#{name} is #{age}" }
  p ages.keys, ages.values.sum, ages.min_by { |_, age| age }

  user = { name: "Sari", address: { city: "Bandung" } }
  p user[:name], user.dig(:address, :city), user.dig(:phone, :mobile)
  ages.fetch("Dedi")
  '''),
  M('''
  ## Default values, counting and grouping

  `Hash.new(0)` returns 0 for a missing key, which makes counting a one-liner: `counts[word] += 1`. For lists, `tally` counts equal elements and `group_by` groups them by a computed key. `sort_by`, `max_by`, `select`, `transform_values` and `to_h` work on hashes too.
  ''', '''
  ## Nilai bawaan, menghitung, dan mengelompokkan

  `Hash.new(0)` mengembalikan 0 untuk key yang tidak ada, sehingga menghitung cukup satu baris: `counts[word] += 1`. Untuk list, `tally` menghitung elemen yang sama dan `group_by` mengelompokkan berdasarkan key yang dihitung. `sort_by`, `max_by`, `select`, `transform_values`, dan `to_h` juga bekerja pada hash.
  '''),
  R('''
  text = "the cat and the hat the end"
  counts = Hash.new(0)
  text.split.each { |word| counts[word] += 1 }
  p counts.sort_by { |word, n| [-n, word] }.first(2).to_h
  p text.split.tally.max_by { |_, n| n }

  orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]]
  by_status = orders.group_by { |_, status| status }.transform_values { |rows| rows.map(&:first) }
  p by_status
  p({ a: 1, b: 2, c: 3 }.select { |_, v| v.odd? }, { a: 1 }.merge({ b: 2 }), [[:x, 1], [:y, 2]].to_h)
  '''),
  M('''
  Never write `Hash.new([])`: the same array object would be shared by every key. Use `Hash.new { |h, k| h[k] = [] }`, which creates a new array per key.

  ## Sets

  `Set` holds unique elements with fast membership tests. `include?` (or `===`), `<<` and `delete` work on single elements, and `&`, `|`, `-` and `^` give intersection, union, difference and symmetric difference. Arrays also have `&`, `|` and `-`, which is often enough for small lists.
  ''', '''
  Jangan pernah menulis `Hash.new([])`: objek array yang sama akan dipakai bersama oleh setiap key. Pakai `Hash.new { |h, k| h[k] = [] }`, yang membuat array baru per key.

  ## Himpunan

  `Set` menyimpan elemen unik dengan pengujian keanggotaan yang cepat. `include?` (atau `===`), `<<`, dan `delete` bekerja pada satu elemen, dan `&`, `|`, `-`, serta `^` memberi irisan, gabungan, selisih, dan selisih simetris. Array juga punya `&`, `|`, dan `-`, yang sering kali cukup untuk list kecil.
  '''),
  R('''
  require "set"

  seen = Set.new
  %w[ana budi ana cici budi].each do |name|
    puts "repeat: #{name}" unless seen.add?(name)
  end
  p seen.to_a

  a = Set["ana", "budi", "cici"]
  b = Set["cici", "dedi", "ana"]
  p (a & b).sort, (a - b).to_a, (a | b).sort, (a ^ b).sort, a.subset?(a | b)
  p %w[x x y] & %w[y z], %w[x y] | %w[y z]
  '''),
], [
  Q(('What does `{ name: "Sari" }[:age]` return?', 'Apa yang dikembalikan `{ name: "Sari" }[:age]`?'),
    [('nil', 'nil'), ('KeyError', 'KeyError'), ('0', '0')], 0,
    ('fetch(:age) would raise KeyError.', 'fetch(:age) akan me-raise KeyError.')),
  Q(('Why is `Hash.new(0)` handy for counting?', 'Mengapa `Hash.new(0)` praktis untuk menghitung?'),
    [('Missing keys read as 0, so counts[k] += 1 just works', 'Key yang tidak ada terbaca 0, jadi counts[k] += 1 langsung bekerja'), ('It sorts keys', 'Ia mengurutkan key'), ('It limits the size', 'Ia membatasi ukurannya')], 0,
    ('tally does it for a list.', 'tally melakukannya untuk list.')),
  Q(('What is wrong with `Hash.new([])`?', 'Apa yang salah dengan `Hash.new([])`?'),
    [('Every missing key shares one array', 'Setiap key yang tidak ada berbagi satu array'), ('It raises an error', 'Ia me-raise error'), ('Nothing', 'Tidak ada')], 0,
    ('Use a block: Hash.new { |h, k| h[k] = [] }.', 'Pakai blok: Hash.new { |h, k| h[k] = [] }.')),
  Q(('What does `set.add?(x)` return when x is already in the set?', 'Apa yang dikembalikan `set.add?(x)` ketika x sudah ada di himpunan?'),
    [('nil', 'nil'), ('The set', 'Himpunannya'), ('An error', 'Error')], 0,
    ('add? returns the set when x was added.', 'add? mengembalikan himpunannya ketika x ditambahkan.')),
])

lesson(L, 'oop', ('Classes and objects', 'Class dan objek'),
  ('Classes with initialize and instance variables, attr_reader and attr_accessor, public and private methods, to_s and inspect, class methods and constants, inheritance with super, and Struct and Data for simple values.',
   'Class dengan initialize dan variabel instance, attr_reader dan attr_accessor, method public dan private, to_s dan inspect, method class dan konstanta, pewarisan dengan super, dan Struct serta Data untuk nilai sederhana.'),
  30, [
  M('''
  ## Classes

  A class bundles data with the methods that work on it. `Account.new("Sari")` creates an object and calls `initialize`. Instance variables start with `@` and are **always private**: other code reaches them only through methods. `attr_reader :owner` writes a getter for you, `attr_accessor` a getter and a setter. Methods listed after `private` can only be called from inside the object.
  ''', '''
  ## Class

  Class membungkus data bersama method yang mengolahnya. `Account.new("Sari")` membuat objek dan memanggil `initialize`. Variabel instance diawali `@` dan **selalu privat**: kode lain hanya menjangkaunya lewat method. `attr_reader :owner` menuliskan getter untukmu, `attr_accessor` getter dan setter. Method yang ditulis setelah `private` hanya bisa dipanggil dari dalam objek.
  '''),
  D('class-instances'),
  R('''
  class Account
    attr_reader :owner, :balance

    def initialize(owner)
      @owner = owner
      @balance = 0
    end

    def deposit(amount)
      @balance += amount
      self
    end

    def withdraw(amount)
      return false if amount > @balance

      @balance -= amount
      log("withdrew #{amount}")
      true
    end

    def to_s = "#{owner}: #{balance}"

    private

    def log(message) = puts("[#{owner}] #{message}")
  end

  acc = Account.new("Sari")
  acc.deposit(100).deposit(50)
  p acc.withdraw(30), acc.withdraw(500)
  puts acc
  acc.balance = 0
  '''),
  M('''
  `deposit` returns `self`, so calls can be chained. There is no `balance=` setter, so the last line raises `NoMethodError`: the only way to change the balance is through `deposit` and `withdraw`. `puts acc` calls `to_s`.

  ## Class methods, constants and inheritance

  `def self.name` defines a class method, called on the class itself. Constants inside a class are reached with `Class::NAME`. `class Cat < Animal` inherits methods; `super` calls the parent's version of the current method. Including the `Comparable` module and defining `<=>` gives an object `<`, `>`, `==`, `clamp` and sorting.
  ''', '''
  `deposit` mengembalikan `self`, jadi panggilan bisa dirangkai. Tidak ada setter `balance=`, jadi baris terakhir me-raise `NoMethodError`: satu-satunya cara mengubah saldo adalah lewat `deposit` dan `withdraw`. `puts acc` memanggil `to_s`.

  ## Method class, konstanta, dan pewarisan

  `def self.nama` mendefinisikan method class, yang dipanggil pada class itu sendiri. Konstanta di dalam class dijangkau dengan `Class::NAMA`. `class Cat < Animal` mewarisi method; `super` memanggil versi induk dari method saat ini. Meng-include modul `Comparable` dan mendefinisikan `<=>` memberi objek kemampuan `<`, `>`, `==`, `clamp`, dan pengurutan.
  '''),
  R('''
  class Money
    include Comparable
    CURRENCY = "Rp"

    attr_reader :amount

    def self.zero = new(0)

    def initialize(amount)
      @amount = amount
      freeze
    end

    def +(other) = Money.new(amount + other.amount)
    def <=>(other) = amount <=> other.amount
    def to_s = CURRENCY + amount.to_s.reverse.scan(/\\d{1,3}/).join(".").reverse
  end

  class Animal
    def initialize(name) = @name = name
    def describe = "#{@name} makes #{sound}"
    def sound = "a sound"
  end

  class Cat < Animal
    def sound = "meow"
  end

  class Kitten < Cat
    def describe = super + " (softly)"
  end

  total = Money.new(12_500) + Money.new(1_250_000)
  puts total, Money.zero, [Money.new(5), Money.new(2)].max, Money.new(3) > Money.new(1)
  [Animal.new("Ox"), Cat.new("Tom"), Kitten.new("Mimi")].each { |a| puts a.describe }
  p Kitten.ancestors.first(3), Kitten.new("x").is_a?(Animal)
  '''),
  M('''
  `Money` freezes itself in `initialize`, so it is **immutable**: `+` returns a new `Money`. Operators are ordinary methods, which is why `def +(other)` works.

  ## Struct and Data

  For simple value types, `Struct.new(:x, :y)` creates a class with accessors, equality and `to_s`; its fields can be changed. `Data.define(:x, :y)` (Ruby 3.2) creates an **immutable** value object with keyword construction and `with` for modified copies.
  ''', '''
  `Money` membekukan dirinya di `initialize`, jadi ia **immutable**: `+` mengembalikan `Money` baru. Operator adalah method biasa, sebabnya `def +(other)` bisa bekerja.

  ## Struct dan Data

  Untuk tipe nilai sederhana, `Struct.new(:x, :y)` membuat class dengan accessor, kesetaraan, dan `to_s`; field-nya bisa diubah. `Data.define(:x, :y)` (Ruby 3.2) membuat value object yang **immutable** dengan pembuatan lewat keyword dan `with` untuk salinan yang diubah.
  '''),
  R('''
  Point = Struct.new(:x, :y) do
    def distance_to_origin = Math.sqrt(x**2 + y**2)
  end

  Order = Data.define(:item, :qty) do
    def to_s = "#{qty}x #{item}"
  end

  pt = Point.new(3, 4)
  pt.x = 6
  p pt, pt.distance_to_origin.round(2), Point.new(1, 2) == Point.new(1, 2)

  order = Order.new(item: "tea", qty: 2)
  bigger = order.with(qty: 5)
  puts order, bigger
  p order == Order.new(item: "tea", qty: 2), order.frozen?
  '''),
], [
  Q(('Can code outside a class read `@balance` directly?', 'Bisakah kode di luar class membaca `@balance` secara langsung?'),
    [('No, instance variables are private; use a reader method', 'Tidak, variabel instance bersifat privat; pakai method pembaca'), ('Yes', 'Ya'), ('Only subclasses', 'Hanya subclass')], 0,
    ('attr_reader :balance writes the reader.', 'attr_reader :balance menuliskan pembacanya.')),
  Q(('What does `attr_accessor :name` create?', 'Apa yang dibuat `attr_accessor :name`?'),
    [('name and name= methods', 'Method name dan name='), ('Only name', 'Hanya name'), ('A constant', 'Konstanta')], 0,
    ('attr_reader creates only the getter.', 'attr_reader hanya membuat getter.')),
  Q(('What does `super` inside an overridden method do?', 'Apa yang dilakukan `super` di dalam method yang di-override?'),
    [('Calls the parent class\'s version of that method', 'Memanggil versi class induk dari method itu'), ('Creates the parent object', 'Membuat objek induk'), ('Calls initialize', 'Memanggil initialize')], 0,
    ('Without arguments it passes the same ones.', 'Tanpa argumen ia mengirim argumen yang sama.')),
  Q(('What is the main difference between Struct and Data?', 'Apa perbedaan utama Struct dan Data?'),
    [('Data objects are immutable', 'Objek Data bersifat immutable'), ('Struct has no equality', 'Struct tidak punya kesetaraan'), ('Data cannot have methods', 'Data tidak bisa punya method')], 0,
    ('with makes modified copies.', 'with membuat salinan yang diubah.')),
])

lesson(L, 'interfaces', ('Modules, mixins and duck typing', 'Module, mixin, dan duck typing'),
  ('Duck typing and respond_to?, modules as mixins with include, Comparable and Enumerable as built-in contracts, raising NotImplementedError for abstract methods, and RBS type signatures.',
   'Duck typing dan respond_to?, module sebagai mixin dengan include, Comparable dan Enumerable sebagai kontrak bawaan, me-raise NotImplementedError untuk method abstrak, dan signature tipe RBS.'),
  30, [
  M('''
  ## Duck typing

  Ruby has no `interface` keyword. Code relies on **duck typing**: if an object responds to the methods you call, it fits, whatever its class. `respond_to?(:area)` checks before calling. A method that every implementer must provide is often declared in a base class or module that raises `NotImplementedError`, which documents the contract and fails loudly when it is missing.
  ''', '''
  ## Duck typing

  Ruby tidak punya kata kunci `interface`. Kode mengandalkan **duck typing**: jika sebuah objek merespons method yang kamu panggil, ia cocok, apa pun class-nya. `respond_to?(:area)` memeriksa sebelum memanggil. Method yang wajib disediakan setiap implementasi sering dideklarasikan di class induk atau module yang me-raise `NotImplementedError`, yang mendokumentasikan kontraknya dan gagal dengan jelas ketika method itu tidak ada.
  '''),
  R('''
  class Circle
    def initialize(r) = @r = r
    def name = "circle"
    def area = Math::PI * @r**2
  end

  class Rect
    def initialize(w, h) = (@w, @h = w, h)
    def name = "rect"
    def area = @w * @h
  end

  class Label
    def name = "label"
  end

  def total_area(shapes) = shapes.sum(&:area)

  shapes = [Circle.new(1), Rect.new(2, 3)]
  shapes.each { |s| puts format("%s %.2f", s.name, s.area) }
  puts format("total %.2f", total_area(shapes))
  p Label.new.respond_to?(:area)
  total_area([Label.new])
  '''),
  M('''
  `Circle` and `Rect` share no parent, yet `total_area` works with both. `Label` has no `area`, so the last call raises `NoMethodError` at run time; tests and type checkers catch such mistakes earlier.

  ## Modules as mixins

  A `module` holds methods that classes can **include**. A class has one parent but can include many modules, which is how Ruby shares behaviour. The standard library's `Comparable` and `Enumerable` are mixins that act like contracts: define `<=>` and get comparisons, define `each` and get `map`, `select`, `sort`, `sum`, `min_by` and dozens more.
  ''', '''
  `Circle` dan `Rect` tidak punya induk bersama, tetapi `total_area` bekerja dengan keduanya. `Label` tidak punya `area`, jadi panggilan terakhir me-raise `NoMethodError` saat berjalan; tes dan pemeriksa tipe menangkap kesalahan seperti itu lebih awal.

  ## Module sebagai mixin

  `module` berisi method yang bisa di-**include** oleh class. Sebuah class punya satu induk tetapi bisa meng-include banyak module, begitulah Ruby berbagi perilaku. `Comparable` dan `Enumerable` di pustaka standar adalah mixin yang berperan seperti kontrak: definisikan `<=>` maka kamu mendapat perbandingan, definisikan `each` maka kamu mendapat `map`, `select`, `sort`, `sum`, `min_by`, dan puluhan lainnya.
  '''),
  R('''
  module Priced
    def price = raise(NotImplementedError, "#{self.class} must define price")
    def line = "#{label}: #{price}"
  end

  class Food
    include Priced
    def initialize(name, cost) = (@name, @cost = name, cost)
    def label = @name
    def price = @cost
  end

  class Ticket
    include Priced
    def initialize(event, seats, each) = (@event, @seats, @each = event, seats, each)
    def label = "#{@event} x#{@seats}"
    def price = @seats * @each
  end

  class Cart
    include Enumerable
    def initialize(*items) = @items = items
    def each(&) = @items.each(&)
  end

  cart = Cart.new(Food.new("nasi", 15_000), Ticket.new("concert", 2, 250_000))
  cart.each { |item| puts item.line }
  p cart.sum(&:price), cart.map(&:label), cart.max_by(&:price).label, cart.count
  p Food.include?(Priced), Food.ancestors.take(3)
  '''),
  M('''
  `Cart` only defines `each`, yet `sum`, `map`, `max_by` and `count` all work, because `Enumerable` builds them on top of `each`. `def each(&) = @items.each(&)` passes the block straight through.

  ## Optional static types

  Type information can live outside the code in **RBS** files (`sig/*.rbs`), checked by **Steep**, or inline with **Sorbet** annotations. Generics are expressed there: `def largest: [T] (Array[T]) -> T?`. Ruby itself ignores them at run time.
  ''', '''
  `Cart` hanya mendefinisikan `each`, tetapi `sum`, `map`, `max_by`, dan `count` semuanya bekerja, karena `Enumerable` membangunnya di atas `each`. `def each(&) = @items.each(&)` meneruskan bloknya langsung.

  ## Tipe statis opsional

  Informasi tipe bisa tinggal di luar kode dalam file **RBS** (`sig/*.rbs`), yang diperiksa oleh **Steep**, atau di dalam kode dengan anotasi **Sorbet**. Generik dinyatakan di sana: `def largest: [T] (Array[T]) -> T?`. Ruby sendiri mengabaikannya saat berjalan.
  '''),
  S('''
  # sig/shapes.rbs
  interface _Shape
    def name: () -> String
    def area: () -> Float
  end

  class Circle
    def initialize: (Float r) -> void
    def name: () -> String
    def area: () -> Float
  end

  def total_area: (Array[_Shape] shapes) -> Float
  def largest: [T < Comparable] (Array[T] items) -> T?
  ''', 'text'),
], [
  Q(('What is duck typing?', 'Apa itu duck typing?'),
    [('An object fits if it responds to the methods used, whatever its class', 'Sebuah objek cocok jika merespons method yang dipakai, apa pun class-nya'), ('Checking classes with is_a?', 'Memeriksa class dengan is_a?'), ('A type annotation', 'Anotasi tipe')], 0,
    ('respond_to? checks for a method.', 'respond_to? memeriksa adanya method.')),
  Q(('What do you get by including Enumerable and defining `each`?', 'Apa yang kamu dapat dengan meng-include Enumerable dan mendefinisikan `each`?'),
    [('map, select, sort, sum and many more', 'map, select, sort, sum, dan banyak lagi'), ('Only each', 'Hanya each'), ('A new class', 'Class baru')], 0,
    ('Comparable needs <=>.', 'Comparable butuh <=>.')),
  Q(('How many modules can a class include?', 'Berapa banyak module yang bisa di-include sebuah class?'),
    [('Any number', 'Berapa pun'), ('One', 'Satu'), ('Two', 'Dua')], 0,
    ('But it has only one parent class.', 'Tetapi ia hanya punya satu class induk.')),
  Q(('Where do RBS type signatures live?', 'Di mana signature tipe RBS berada?'),
    [('In separate .rbs files, checked by tools like Steep', 'Di file .rbs terpisah, diperiksa perkakas seperti Steep'), ('Inside method names', 'Di dalam nama method'), ('Ruby enforces them at run time', 'Ruby memberlakukannya saat berjalan')], 0,
    ('Ruby ignores them while running.', 'Ruby mengabaikannya saat berjalan.')),
])
