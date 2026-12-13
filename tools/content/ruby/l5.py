import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'ruby'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Variables as references, object_id and equal?, mutation versus reassignment, dup and clone as shallow copies, deep copies, freeze, the garbage collector, and WeakRef.',
   'Variabel sebagai referensi, object_id dan equal?, mengubah dibanding memberi nilai baru, dup dan clone sebagai salinan dangkal, salinan dalam, freeze, garbage collector, dan WeakRef.'),
  30, [
  M('''
  ## Variables refer to objects

  Every Ruby variable holds a **reference** to an object. Assigning (`b = a`) copies the reference, so both names reach the same object, and **mutating** it through one name (`b << 4`) shows through the other. **Reassigning** a name (`b = [9]`) only points that name elsewhere. `equal?` (or comparing `object_id`) tells whether two names are the same object. Small integers, symbols, `nil`, `true` and `false` are immutable, so sharing them is always safe.
  ''', '''
  ## Variabel merujuk ke objek

  Setiap variabel Ruby memegang **referensi** ke sebuah objek. Memberikan nilai (`b = a`) menyalin referensinya, jadi kedua nama menjangkau objek yang sama, dan **mengubah** objek itu lewat satu nama (`b << 4`) terlihat lewat nama lainnya. **Memberi nilai baru** ke sebuah nama (`b = [9]`) hanya mengarahkan nama itu ke tempat lain. `equal?` (atau membandingkan `object_id`) memberi tahu apakah dua nama adalah objek yang sama. Bilangan bulat kecil, symbol, `nil`, `true`, dan `false` bersifat immutable, jadi membaginya selalu aman.
  '''),
  D('names-objects'),
  R('''
  a = [1, 2, 3]
  b = a
  b << 4
  p a, a.equal?(b)
  b = [9]
  p a, b

  def add_song(list) = list << "Kopi Dangdut"   # the caller sees this
  def replace(list) = (list = ["new"])          # only the local name changes

  songs = ["Bengawan Solo"]
  add_song(songs)
  replace(songs)
  p songs

  greeting = "hi"
  shout = greeting.upcase    # a new string
  greeting2 = greeting
  greeting2 << "!"           # mutates the shared string
  p greeting, shout
  '''),
  M('''
  ## Shallow and deep copies

  `dup` and `clone` copy an object, but only one level deep: a copied array still holds the **same** inner objects, so changing an inner string or hash changes it in both. For a **deep copy**, copy each level yourself (`map(&:dup)`), or round-trip through `Marshal.dump`/`Marshal.load` for plain data. `clone` also keeps the frozen state; `dup` does not.
  ''', '''
  ## Salinan dangkal dan dalam

  `dup` dan `clone` menyalin sebuah objek, tetapi hanya satu tingkat: array yang disalin tetap memegang objek di dalamnya yang **sama**, jadi mengubah string atau hash di dalamnya mengubahnya di kedua tempat. Untuk **salinan dalam**, salin setiap tingkat sendiri (`map(&:dup)`), atau lakukan bolak-balik lewat `Marshal.dump`/`Marshal.load` untuk data biasa. `clone` juga mempertahankan status beku; `dup` tidak.
  '''),
  D('shallow-copy'),
  R('''
  playlist = { name: "road trip", songs: ["Bengawan Solo"] }
  shallow = playlist.dup
  shallow[:name] = "copy"
  shallow[:songs] << "Kopi Dangdut"
  p playlist

  deep = Marshal.load(Marshal.dump(playlist))
  deep[:songs] << "Rayuan Pulau Kelapa"
  p playlist[:songs].size, deep[:songs].size

  frozen = "fixed".freeze
  p frozen.dup.frozen?, frozen.clone.frozen?
  rows = [[1, 2], [3, 4]].freeze
  rows[0] << 99   # freeze is shallow too
  p rows
  rows << [5]
  '''),
  M('''
  `freeze` is shallow as well: the outer array cannot change, but the arrays inside it can.

  ## Garbage collection

  Ruby frees memory automatically: the **garbage collector** finds objects that nothing references any more and reclaims them. You never free memory by hand, but you can keep it alive by accident, for example in a constant or a cache that only grows. `ObjectSpace` and `GC.stat` show what the process holds, and a `WeakRef` refers to an object without keeping it alive.
  ''', '''
  `freeze` juga dangkal: array luarnya tidak bisa berubah, tetapi array di dalamnya bisa.

  ## Garbage collection

  Ruby membebaskan memori secara otomatis: **garbage collector** menemukan objek yang tidak dirujuk apa pun lagi dan mengambilnya kembali. Kamu tidak pernah membebaskan memori secara manual, tetapi kamu bisa membuatnya tetap hidup tanpa sengaja, misalnya di konstanta atau cache yang hanya terus membesar. `ObjectSpace` dan `GC.stat` menunjukkan apa yang dipegang proses, dan `WeakRef` merujuk ke sebuah objek tanpa membuatnya tetap hidup.
  '''),
  R('''
  require "weakref"
  require "objspace"

  CACHE = {}
  def remember(key) = CACHE[key] ||= "value for #{key}" * 100

  1_000.times { |i| remember(i) }
  p CACHE.size, ObjectSpace.memsize_of(CACHE) > 0
  CACHE.clear    # without this, the cache keeps every value alive

  big = "x" * 1_000_000
  ref = WeakRef.new(big)
  p ref.weakref_alive?, ref.size
  big = nil
  p GC.count >= 0
  '''),
], [
  Q(('After `b = a` with an array, what does `b << 1` change?', 'Setelah `b = a` dengan sebuah array, apa yang diubah `b << 1`?'),
    [('The one array both names refer to', 'Satu array yang dirujuk kedua nama'), ('Only b', 'Hanya b'), ('Nothing', 'Tidak ada')], 0,
    ('b = [1] would only move the name b.', 'b = [1] hanya memindahkan nama b.')),
  Q(('What does `dup` copy for an array of strings?', 'Apa yang disalin `dup` untuk array berisi string?'),
    [('The array, but the same string objects', 'Array-nya, tetapi objek string-nya sama'), ('Everything, deeply', 'Semuanya, secara dalam'), ('Nothing', 'Tidak ada')], 0,
    ('map(&:dup) copies the strings too.', 'map(&:dup) juga menyalin string-nya.')),
  Q(('Is `freeze` deep?', 'Apakah `freeze` bersifat dalam?'),
    [('No, inner objects can still change', 'Tidak, objek di dalamnya masih bisa berubah'), ('Yes', 'Ya'), ('Only for hashes', 'Hanya untuk hash')], 0,
    ('Freeze each level for full immutability.', 'Bekukan setiap tingkat untuk immutability penuh.')),
  Q(('How can a program keep memory alive by accident?', 'Bagaimana program bisa membuat memori tetap hidup tanpa sengaja?'),
    [('A constant or cache that keeps growing', 'Konstanta atau cache yang terus membesar'), ('Using local variables', 'Memakai variabel lokal'), ('Calling GC.start', 'Memanggil GC.start')], 0,
    ('Referenced objects are never collected.', 'Objek yang masih dirujuk tidak pernah dikumpulkan.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('Threads and the global VM lock, Mutex and Queue, Fibers and enumerators as coroutines, the fiber scheduler for non-blocking I/O, Ractors, and how Ruby web servers scale.',
   'Thread dan global VM lock, Mutex dan Queue, Fiber dan enumerator sebagai coroutine, fiber scheduler untuk I/O non-blocking, Ractor, dan cara web server Ruby menskalakan diri.'),
  25, [
  M('''
  ## Threads and the GVL

  `Thread.new { … }` runs a block concurrently. The standard Ruby interpreter has a **global VM lock (GVL)**: only one thread runs Ruby code at a time, but a thread waiting for I/O (network, disk, `sleep`) releases it, so threads speed up I/O-heavy work such as many HTTP calls. Shared data still needs a `Mutex`, and a `Queue` passes work between threads safely. Threads are not available in this browser build, so this example is for reading.
  ''', '''
  ## Thread dan GVL

  `Thread.new { … }` menjalankan sebuah blok secara bersamaan. Interpreter Ruby standar punya **global VM lock (GVL)**: hanya satu thread yang menjalankan kode Ruby pada satu waktu, tetapi thread yang menunggu I/O (jaringan, disk, `sleep`) melepasnya, jadi thread mempercepat pekerjaan yang banyak I/O seperti banyak panggilan HTTP. Data bersama tetap butuh `Mutex`, dan `Queue` mengoper pekerjaan antar thread dengan aman. Thread tidak tersedia di build browser ini, jadi contoh ini untuk dibaca.
  '''),
  S('''
  counter = 0
  lock = Mutex.new
  threads = 4.times.map do
    Thread.new do
      1_000.times { lock.synchronize { counter += 1 } }
    end
  end
  threads.each(&:join)
  puts counter # 4000

  jobs = Queue.new
  %w[a.jpg b.jpg c.jpg].each { |f| jobs << f }
  jobs.close
  workers = 2.times.map { Thread.new { while (f = jobs.pop) do puts "resize #{f}" end } }
  workers.each(&:join)
  '''),
  M('''
  ## Fibers: cooperative tasks

  A **Fiber** is a block of code that can pause itself with `Fiber.yield` and be resumed later, keeping its local state. Several fibers advanced in turn give cooperative multitasking in one thread. Ruby 3's **fiber scheduler** (used by the `async` gem and Falcon) builds on this: when a fiber waits for I/O, the scheduler runs another one, so thousands of connections can be served without threads.
  ''', '''
  ## Fiber: task kooperatif

  **Fiber** adalah potongan kode yang bisa menghentikan dirinya sejenak dengan `Fiber.yield` dan dilanjutkan kemudian, sambil mempertahankan state lokalnya. Beberapa fiber yang dimajukan bergiliran memberi multitasking kooperatif dalam satu thread. **Fiber scheduler** di Ruby 3 (dipakai gem `async` dan Falcon) dibangun di atas ini: ketika sebuah fiber menunggu I/O, scheduler menjalankan fiber lain, jadi ribuan koneksi bisa dilayani tanpa thread.
  '''),
  D('event-loop'),
  R('''
  def job(name, steps)
    Fiber.new do
      1.upto(steps) { |i| Fiber.yield "#{name} step #{i}/#{steps}" }
      nil
    end
  end

  jobs = [job("download", 3), job("resize", 2), job("email", 1)]
  tick = 0
  until jobs.empty?
    tick += 1
    jobs.each do |fiber|
      message = fiber.resume
      puts "tick #{tick}: #{message}" if message
    end
    jobs.select!(&:alive?)
  end
  '''),
  M('''
  An `Enumerator` is built the same way: its block runs until it produces a value with `<<`, then pauses. That is why `next` on an enumerator returns one value at a time.

  ## Ractors and processes

  **Ractors** (Ruby 3.0, still experimental) run Ruby code in parallel on several cores by isolating their objects: they share nothing mutable and communicate by sending messages. In production, Ruby web servers such as Puma run several **processes** (workers), each with a few threads, so a multi-core server is fully used. Background jobs go to a queue processed by Sidekiq or Solid Queue.
  ''', '''
  `Enumerator` dibangun dengan cara yang sama: bloknya berjalan sampai menghasilkan nilai dengan `<<`, lalu berhenti sejenak. Itulah sebabnya `next` pada enumerator mengembalikan satu nilai setiap kali.

  ## Ractor dan proses

  **Ractor** (Ruby 3.0, masih eksperimental) menjalankan kode Ruby secara paralel di beberapa core dengan mengisolasi objeknya: mereka tidak berbagi apa pun yang bisa diubah dan berkomunikasi dengan mengirim pesan. Di produksi, web server Ruby seperti Puma menjalankan beberapa **proses** (worker), masing-masing dengan beberapa thread, sehingga server multi-core terpakai penuh. Pekerjaan latar belakang dikirim ke antrean yang diproses Sidekiq atau Solid Queue.
  '''),
  R('''
  ticket = Enumerator.new do |y|
    n = 0
    loop { y << "T#{n += 1}" }
  end
  p ticket.next, ticket.next, ticket.next

  visits = Hash.new(0)
  log = []
  %w[/home /shop /home].each do |path|
    visits[path] += 1
    log << "#{path} ##{visits[path]}"
  end
  p log, visits
  '''),
], [
  Q(('What does the GVL mean for CPU-heavy Ruby threads?', 'Apa arti GVL untuk thread Ruby yang berat di CPU?'),
    [('Only one runs Ruby code at a time, so they do not speed it up', 'Hanya satu yang menjalankan kode Ruby pada satu waktu, jadi tidak mempercepatnya'), ('They run on all cores', 'Mereka berjalan di semua core'), ('They cannot be created', 'Mereka tidak bisa dibuat')], 0,
    ('I/O waits release the lock.', 'Menunggu I/O melepas lock-nya.')),
  Q(('What does `Fiber.yield` do?', 'Apa yang dilakukan `Fiber.yield`?'),
    [('Pauses the fiber and hands a value to whoever resumed it', 'Menjeda fiber dan menyerahkan nilai kepada yang melanjutkannya'), ('Ends the program', 'Mengakhiri program'), ('Starts a thread', 'Memulai thread')], 0,
    ('resume continues it.', 'resume melanjutkannya.')),
  Q(('Why use `lock.synchronize { counter += 1 }` with threads?', 'Mengapa memakai `lock.synchronize { counter += 1 }` dengan thread?'),
    [('counter += 1 is read, add, write and could lose updates', 'counter += 1 terdiri dari baca, tambah, tulis dan bisa kehilangan pembaruan'), ('It is faster', 'Lebih cepat'), ('Ruby requires it', 'Ruby mewajibkannya')], 0,
    ('Even with the GVL, a switch can happen between steps.', 'Bahkan dengan GVL, perpindahan bisa terjadi di antara langkah.')),
  Q(('How does Puma use a multi-core server?', 'Bagaimana Puma memakai server multi-core?'),
    [('Several worker processes, each with threads', 'Beberapa proses worker, masing-masing dengan thread'), ('One thread', 'Satu thread'), ('Ractors only', 'Hanya Ractor')], 0,
    ('Processes do not share the GVL.', 'Proses tidak berbagi GVL.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with Minitest and RSpec, assertions and expectations, testing exceptions, a small check helper, p, pp and binding.irb for debugging, and RuboCop.',
   'Unit test dengan Minitest dan RSpec, assertion dan expectation, menguji exception, fungsi bantu pemeriksa kecil, p, pp, dan binding.irb untuk debugging, serta RuboCop.'),
  25, [
  M('''
  ## Minitest and RSpec

  Ruby ships with **Minitest**: a test class inherits from `Minitest::Test`, each method starting with `test_` is a test, and assertions such as `assert_equal expected, actual` and `assert_raises(SomeError) { … }` check results. **RSpec** is the other popular choice, with `describe`/`it` blocks and `expect(actual).to eq(expected)`. Both print the expected and actual values when a test fails. The runner uses threads, so here the tests are shown, not run.
  ''', '''
  ## Minitest dan RSpec

  Ruby menyertakan **Minitest**: class tes mewarisi `Minitest::Test`, setiap method yang diawali `test_` adalah sebuah tes, dan assertion seperti `assert_equal harapan, hasil` dan `assert_raises(SomeError) { … }` memeriksa hasilnya. **RSpec** adalah pilihan populer lainnya, dengan blok `describe`/`it` dan `expect(hasil).to eq(harapan)`. Keduanya mencetak nilai harapan dan hasil ketika tes gagal. Runner-nya memakai thread, jadi di sini tesnya ditampilkan, tidak dijalankan.
  '''),
  S('''
  require "minitest/autorun"
  require_relative "../lib/prices"

  class PricesTest < Minitest::Test
    def test_ten_percent
      assert_equal 45_000, Prices.discount(50_000, 10)
    end

    def test_negative_percent_raises
      assert_raises(ArgumentError) { Prices.discount(100, -5) }
    end
  end
  '''),
  S('''
  RSpec.describe Prices do
    it "takes ten percent off" do
      expect(Prices.discount(50_000, 10)).to eq(45_000)
    end

    it "rejects a negative percent" do
      expect { Prices.discount(100, -5) }.to raise_error(ArgumentError)
    end
  end
  # $ bundle exec rspec  ->  2 examples, 0 failures
  '''),
  M('''
  ## A check helper

  The core of a test framework fits in a few lines: compare, and on failure print both values with `inspect` so differences such as `"5"` versus `5` are visible.
  ''', '''
  ## Fungsi bantu pemeriksa

  Inti framework tes cukup beberapa baris: bandingkan, dan saat gagal cetak kedua nilai dengan `inspect` agar perbedaan seperti `"5"` dan `5` terlihat.
  '''),
  R('''
  def discount(price, percent) = price - price * percent / 100

  def initials(name) = name.split.map { |w| "#{w[0]}." }.join

  $run = 0
  $failed = 0
  def check(name, got, want)
    $run += 1
    return if got == want

    $failed += 1
    puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
  end

  check("10% off", discount(50_000, 10), 45_000)
  check("half of 999", discount(999, 50), 499)
  check("initials", initials("budi santoso"), "B.S.")
  check("one word", initials("Ana"), "A.")
  puts "#{$run} run, #{$failed} failed"
  '''),
  M('''
  Two checks fail for different reasons. `discount(999, 50)` is `500`, because `999 * 50 / 100` rounds the **discount** down, so the expectation was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `upcase`. Printing both values tells you which to fix.

  ## Debugging and linting

  - `p` prints a value with `inspect` and returns it, so it can be dropped into an expression; `pp` pretty-prints nested data.
  - `binding.irb` (or `debug` gem's `binding.break`) stops the program and opens a console with the local variables.
  - Read the backtrace from the top: the message and class, then the first line in your own code.
  - **RuboCop** checks style and common bugs; `rubocop -a` fixes many automatically.
  ''', '''
  Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500`, karena `999 * 50 / 100` membulatkan **potongannya** ke bawah, jadi harapannya yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `upcase`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

  ## Debugging dan linting

  - `p` mencetak nilai dengan `inspect` lalu mengembalikannya, jadi bisa disisipkan ke dalam ekspresi; `pp` mencetak data bersarang dengan rapi.
  - `binding.irb` (atau `binding.break` dari gem `debug`) menghentikan program dan membuka konsol berisi variabel lokal.
  - Baca backtrace dari atas: pesan dan class-nya, lalu baris pertama yang ada di kodemu sendiri.
  - **RuboCop** memeriksa gaya dan bug yang umum; `rubocop -a` memperbaiki banyak di antaranya secara otomatis.
  '''),
  R('''
  def average(values)
    raise ArgumentError, "average needs at least one value" if values.empty?

    values.sum.fdiv(values.size)
  end

  total = p(average([2, 4, 9])) * 2
  p total
  pp({ id: 7, tags: ["home"], owner: { name: "Sari", city: "Bandung" } })
  average([])
  '''),
], [
  Q(('In Minitest, what is the order of arguments to `assert_equal`?', 'Di Minitest, bagaimana urutan argumen `assert_equal`?'),
    [('Expected first, then actual', 'Harapan dulu, lalu hasil'), ('Actual first', 'Hasil dulu'), ('It does not matter', 'Tidak berpengaruh')], 0,
    ('Swapping them makes failure messages misleading.', 'Menukarnya membuat pesan kegagalan menyesatkan.')),
  Q(('How does RSpec check that code raises?', 'Bagaimana RSpec memeriksa bahwa kode me-raise error?'),
    [('`expect { … }.to raise_error(SomeError)`', '`expect { … }.to raise_error(SomeError)`'), ('`expect(…).to eq(error)`', '`expect(…).to eq(error)`'), ('It cannot', 'Tidak bisa')], 0,
    ('Note the block, not parentheses.', 'Perhatikan bloknya, bukan tanda kurung.')),
  Q(('What does `p value` return?', 'Apa yang dikembalikan `p value`?'),
    [('The value itself', 'Nilai itu sendiri'), ('nil', 'nil'), ('A string', 'Sebuah string')], 0,
    ('puts returns nil.', 'puts mengembalikan nil.')),
  Q(('What does RuboCop do?', 'Apa yang dilakukan RuboCop?'),
    [('Checks style and common bugs, and can fix many', 'Memeriksa gaya dan bug umum, dan bisa memperbaiki banyak di antaranya'), ('Runs tests', 'Menjalankan tes'), ('Installs gems', 'Memasang gem')], 0,
    ('rubocop -a autocorrects.', 'rubocop -a memperbaiki otomatis.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('snake_case and predicate? and bang! names, guard clauses, Enumerable instead of index loops, keyword arguments, safe navigation and fetch, Data for value objects, frozen string literals, and RuboCop.',
   'Penamaan snake_case, predicate?, dan bang!, guard clause, Enumerable alih-alih loop indeks, argumen keyword, safe navigation dan fetch, Data untuk value object, literal string beku, dan RuboCop.'),
  25, [
  M('''
  ## Ruby in a few rules

  - `snake_case` for methods and variables, `CamelCase` for classes and modules, `SCREAMING_SNAKE_CASE` for constants; `?` for methods that answer yes/no, `!` for the version that mutates or is riskier.
  - Guard clauses (`return … if …`) instead of deep nesting; `unless` only for simple negative conditions.
  - `each`, `map`, `select`, `sum` and friends instead of index loops.
  - Keyword arguments for anything beyond one or two obvious parameters.
  - `&.`, `fetch` and `dig` for missing values; `Data.define` for small value objects.
  ''', '''
  ## Ruby dalam beberapa aturan

  - `snake_case` untuk method dan variabel, `CamelCase` untuk class dan module, `SCREAMING_SNAKE_CASE` untuk konstanta; `?` untuk method yang menjawab ya/tidak, `!` untuk versi yang mengubah atau lebih berisiko.
  - Guard clause (`return … if …`) alih-alih percabangan yang dalam; `unless` hanya untuk kondisi negatif yang sederhana.
  - `each`, `map`, `select`, `sum`, dan kawan-kawannya alih-alih loop indeks.
  - Argumen keyword untuk apa pun di luar satu atau dua parameter yang sudah jelas.
  - `&.`, `fetch`, dan `dig` untuk nilai yang tidak ada; `Data.define` untuk value object kecil.
  '''),
  R('''
  # frozen_string_literal: true

  Coffee = Data.define(:size, :extra_shot, :note) do
    PRICES = { small: 15_000, medium: 20_000, large: 26_000 }.freeze

    def initialize(size: :medium, extra_shot: false, note: nil) = super

    def price = PRICES.fetch(size) + (extra_shot ? 6_000 : 0)
    def large? = size == :large
  end

  order = Coffee.new(extra_shot: true)
  big = order.with(size: :large)
  puts "#{order.size} #{order.price} | #{big.size} #{big.price} #{big.large?}"
  customer = nil
  puts order.note || "no note", customer&.address&.city || "unknown city"
  Coffee.new(size: :huge).price
  '''),
  M('''
  Overriding `initialize` with keyword defaults and calling `super` gives `Data` default values. `fetch` turns an unknown size into a `KeyError` right away instead of a `nil` that fails later.

  ## Before and after

  The same logic written two ways: the first uses nested conditions and string keys that are easy to mistype, the second uses a guard clause, symbols and `case`.
  ''', '''
  Meng-override `initialize` dengan nilai bawaan keyword lalu memanggil `super` memberi `Data` nilai bawaan. `fetch` mengubah ukuran yang tidak dikenal menjadi `KeyError` saat itu juga, alih-alih `nil` yang baru gagal kemudian.

  ## Sebelum dan sesudah

  Logika yang sama ditulis dengan dua cara: yang pertama memakai kondisi bersarang dan key string yang mudah salah ketik, yang kedua memakai guard clause, symbol, dan `case`.
  '''),
  R('''
  # Before
  def label_old(order)
    if order != nil
      if order["status"] == "paid"
        return "Lunas: " + order["customer"]
      else
        if order["status"] == "pending"
          return "Menunggu"
        end
      end
    end
    return "Tidak dikenal"
  end

  # After
  Order = Data.define(:customer, :status)

  def label(order)
    return "Tidak dikenal" if order.nil?

    case order.status
    in :paid then "Lunas: #{order.customer}"
    in :pending then "Menunggu"
    end
  end

  puts label_old({ "status" => "paid", "customer" => "Sari" }), label(Order.new("Sari", :paid))
  puts label_old(nil), label(nil)
  puts label(Order.new("Budi", :pending))

  numbers = [4, 7, 10, 3]
  total = 0
  numbers.each_index { |i| total += numbers[i] if numbers[i].even? } # index loop
  p total, numbers.select(&:even?).sum                             # idiomatic
  '''),
  M('''
  ## Tools

  - **RuboCop** enforces the community style guide and catches common bugs; **Standard** is a zero-configuration preset of it.
  - `# frozen_string_literal: true` at the top of each file prevents accidental string mutation and saves memory.
  - **Sorbet** or **RBS with Steep** add optional type checking for larger code bases.
  ''', '''
  ## Perkakas

  - **RuboCop** menerapkan panduan gaya komunitas dan menangkap bug yang umum; **Standard** adalah preset-nya yang tanpa konfigurasi.
  - `# frozen_string_literal: true` di awal setiap file mencegah perubahan string yang tidak disengaja dan menghemat memori.
  - **Sorbet** atau **RBS dengan Steep** menambahkan pemeriksaan tipe opsional untuk basis kode yang lebih besar.
  '''),
], [
  Q(('What does a `?` at the end of a method name mean by convention?', 'Apa arti `?` di akhir nama method menurut konvensi?'),
    [('It returns true or false', 'Ia mengembalikan true atau false'), ('It may raise', 'Ia mungkin me-raise'), ('It is private', 'Ia privat')], 0,
    ('! marks the mutating or riskier version.', '! menandai versi yang mengubah atau lebih berisiko.')),
  Q(('Why use `hash.fetch(:size)` instead of `hash[:size]` for required data?', 'Mengapa memakai `hash.fetch(:size)` alih-alih `hash[:size]` untuk data yang wajib ada?'),
    [('A missing key fails at once with KeyError', 'Key yang tidak ada langsung gagal dengan KeyError'), ('It is faster', 'Lebih cepat'), ('[] cannot read symbols', '[] tidak bisa membaca symbol')], 0,
    ('[] returns nil, which fails later.', '[] mengembalikan nil, yang baru gagal kemudian.')),
  Q(('What does `# frozen_string_literal: true` do?', 'Apa yang dilakukan `# frozen_string_literal: true`?'),
    [('Makes every string literal in the file frozen', 'Membuat setiap literal string di file itu beku'), ('Freezes all objects', 'Membekukan semua objek'), ('Nothing, it is a comment', 'Tidak ada, itu hanya komentar')], 0,
    ('It is a magic comment Ruby reads.', 'Itu komentar ajaib yang dibaca Ruby.')),
  Q(('Which naming fits a Ruby method?', 'Penamaan mana yang cocok untuk method Ruby?'),
    [('`total_price`', '`total_price`'), ('`TotalPrice`', '`TotalPrice`'), ('`totalPrice`', '`totalPrice`')], 0,
    ('Classes use CamelCase.', 'Class memakai CamelCase.')),
])
