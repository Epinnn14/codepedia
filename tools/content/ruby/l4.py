import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'ruby'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('begin, rescue, else and ensure, the exception hierarchy and StandardError, raising and defining your own exceptions, retry, method-level rescue, and wrapping errors with a cause.',
   'begin, rescue, else, dan ensure, hierarki exception dan StandardError, me-raise dan mendefinisikan exception sendiri, retry, rescue di tingkat method, dan membungkus error dengan cause.'),
  25, [
  M('''
  ## begin, rescue, ensure

  Code that may fail goes in `begin … end`. A `rescue SomeError => e` clause handles matching exceptions, `else` runs when nothing was raised, and `ensure` runs in every case, which is the place to release resources. A bare `rescue` catches `StandardError` and its subclasses, which covers ordinary errors (`ZeroDivisionError`, `ArgumentError`, `KeyError`, `NoMethodError`) but not system-level ones such as `Interrupt`. Inside a method, `rescue` can be written directly without `begin`.
  ''', '''
  ## begin, rescue, ensure

  Kode yang mungkin gagal ditaruh di `begin … end`. Klausa `rescue SomeError => e` menangani exception yang cocok, `else` berjalan ketika tidak ada yang di-raise, dan `ensure` berjalan dalam setiap keadaan, tempat untuk melepas sumber daya. `rescue` tanpa tipe menangkap `StandardError` dan turunannya, yang mencakup error biasa (`ZeroDivisionError`, `ArgumentError`, `KeyError`, `NoMethodError`) tetapi tidak yang tingkat sistem seperti `Interrupt`. Di dalam method, `rescue` bisa ditulis langsung tanpa `begin`.
  '''),
  D('exception-flow'),
  R('''
  def per_item(total, count)
    total / count
  end

  [[100_000, 4], [5000, 0]].each do |total, count|
    begin
      share = per_item(total, count)
    rescue ZeroDivisionError => e
      puts "cannot split: #{e.message}"
    else
      puts "share: #{share}"
    ensure
      puts "checked #{total}/#{count}"
    end
  end

  def parse_age(text)
    Integer(text)
  rescue ArgumentError
    nil
  end
  p parse_age("21"), parse_age("abc")
  '''),
  M('''
  ## Raising your own exceptions

  `raise SomeError, "message"` stops the current method and unwinds until a matching `rescue`. Define your own exceptions by subclassing `StandardError` so callers can rescue exactly yours; extra data goes in attributes. `rescue A, B => e` handles several classes. `retry` inside `rescue` runs the `begin` block again, useful for temporary failures.
  ''', '''
  ## Me-raise exception sendiri

  `raise SomeError, "pesan"` menghentikan method saat ini dan membongkar call stack sampai ada `rescue` yang cocok. Definisikan exception sendiri dengan mewarisi `StandardError` agar pemanggil bisa me-rescue tepat milikmu; data tambahan disimpan di atribut. `rescue A, B => e` menangani beberapa class. `retry` di dalam `rescue` menjalankan blok `begin` lagi, berguna untuk kegagalan sementara.
  '''),
  R('''
  class InsufficientFunds < StandardError
    attr_reader :balance, :wanted

    def initialize(balance, wanted)
      @balance = balance
      @wanted = wanted
      super("insufficient funds: balance #{balance}, wanted #{wanted}")
    end
  end

  def withdraw(balance, amount)
    raise ArgumentError, "amount must be positive, got #{amount}" unless amount.positive?
    raise InsufficientFunds.new(balance, amount) if amount > balance

    balance - amount
  end

  [30, 80, -5].each do |amount|
    left = withdraw(50, amount)
    puts "left #{left}"
  rescue InsufficientFunds => e
    puts "#{e.message} (short by #{e.wanted - e.balance})"
  rescue ArgumentError, TypeError => e
    puts "bad input: #{e.message}"
  end

  attempts = 0
  begin
    attempts += 1
    raise IOError, "network busy" if attempts < 3

    puts "sent after #{attempts} attempts"
  rescue IOError
    retry
  end
  '''),
  M('''
  A `do … end` block can have `rescue` clauses directly, as the loop shows. Put a limit on `retry`, here `attempts < 3`, or a permanent failure will loop forever.

  ## Wrapping errors

  When you rescue an exception only to raise a clearer one, Ruby records the original as `cause` automatically. Avoid `rescue Exception`: it also catches `Interrupt` and `SystemExit`, so Ctrl+C would stop working. Rescue the specific classes you can handle and let the rest reach a single handler at the top.
  ''', '''
  Blok `do … end` bisa punya klausa `rescue` secara langsung, seperti yang ditunjukkan loop itu. Beri batas pada `retry`, di sini `attempts < 3`, atau kegagalan permanen akan berulang selamanya.

  ## Membungkus error

  Ketika kamu me-rescue exception hanya untuk me-raise yang lebih jelas, Ruby mencatat yang asli sebagai `cause` secara otomatis. Hindari `rescue Exception`: ia juga menangkap `Interrupt` dan `SystemExit`, jadi Ctrl+C akan berhenti bekerja. Rescue class spesifik yang bisa kamu tangani dan biarkan sisanya mencapai satu penangan di tingkat atas.
  '''),
  R('''
  require "json"

  class ConfigError < StandardError; end

  def load_config(path)
    JSON.parse(File.read(path))
  rescue Errno::ENOENT
    raise ConfigError, "cannot read #{path}"
  rescue JSON::ParserError
    raise ConfigError, "invalid JSON in #{path}"
  end

  File.write("app.json", '{"port": 8080')
  %w[missing.json app.json].each do |path|
    load_config(path)
  rescue ConfigError => e
    cause = e.cause ? " (cause: #{e.cause.class})" : ""
    puts "#{e.message}#{cause}"
  end
  '''),
], [
  Q(('What does a bare `rescue` (no class) catch?', 'Apa yang ditangkap `rescue` tanpa class?'),
    [('StandardError and its subclasses', 'StandardError dan turunannya'), ('Every exception', 'Setiap exception'), ('Nothing', 'Tidak ada')], 0,
    ('rescue Exception would also catch Interrupt.', 'rescue Exception juga akan menangkap Interrupt.')),
  Q(('When does `ensure` run?', 'Kapan `ensure` berjalan?'),
    [('Always, whether or not something was raised', 'Selalu, baik ada yang di-raise maupun tidak'), ('Only after an error', 'Hanya setelah error'), ('Only without errors', 'Hanya tanpa error')], 0,
    ('else runs only when nothing was raised.', 'else hanya berjalan ketika tidak ada yang di-raise.')),
  Q(('Which class should your own exceptions usually inherit from?', 'Exception buatanmu biasanya mewarisi class mana?'),
    [('StandardError', 'StandardError'), ('Exception', 'Exception'), ('Object', 'Object')], 0,
    ('Then a plain rescue catches them.', 'Dengan begitu rescue biasa menangkapnya.')),
  Q(('What does `retry` do inside `rescue`?', 'Apa yang dilakukan `retry` di dalam `rescue`?'),
    [('Runs the begin block again', 'Menjalankan blok begin lagi'), ('Re-raises the error', 'Me-raise ulang error-nya'), ('Skips the error', 'Melewati error-nya')], 0,
    ('Always limit the attempts.', 'Selalu batasi jumlah percobaannya.')),
])

lesson(L, 'modules', ('Files, modules and gems', 'File, module, dan gem'),
  ('Splitting code with require and require_relative, modules as namespaces, module functions, constants and ::, private helpers, and installing gems with Bundler.',
   'Memecah kode dengan require dan require_relative, module sebagai namespace, module function, konstanta dan ::, fungsi bantu privat, serta memasang gem dengan Bundler.'),
  25, [
  M('''
  ## require and require_relative

  `require_relative "money"` loads `money.rb` from the same folder as the current file, once; `require "json"` loads a library from Ruby's load path (the standard library or installed gems). Everything a file defines at the top level (classes, modules, methods) becomes available after it is loaded. A project usually keeps its code in `lib/` and its entry point in `bin/` or `main.rb`.
  ''', '''
  ## require dan require_relative

  `require_relative "money"` memuat `money.rb` dari folder yang sama dengan file saat ini, sekali saja; `require "json"` memuat pustaka dari load path Ruby (pustaka standar atau gem yang terpasang). Semua yang didefinisikan sebuah file di tingkat atas (class, module, method) tersedia setelah file itu dimuat. Sebuah proyek biasanya menaruh kodenya di `lib/` dan titik masuknya di `bin/` atau `main.rb`.
  '''),
  R('''
  File.write("money.rb", <<~'RUBY')
    module Money
      def self.rupiah(amount) = "Rp" + amount.to_s.reverse.scan(/\\d{1,3}/).join(".").reverse
    end
  RUBY

  require_relative "money"
  p require_relative("money") # false: already loaded
  puts Money.rupiah(1_250_000)
  require "json"
  puts JSON.generate({ shop: "Warung Sari" })
  '''),
  M('''
  The example writes `money.rb` first so that it can run on its own; in a project the file already sits next to `main.rb`.

  ## Modules as namespaces

  A `module` groups classes, methods and constants under one name, so two libraries can both have a `Invoice` class: `Billing::Invoice` and `Shipping::Invoice`. `::` reaches inside a module. A module can also hold helper methods: `module_function` makes them callable as `Temperature.c_to_f`, and `private_class_method` hides helpers that are not part of the public interface.
  ''', '''
  Contoh ini menulis `money.rb` lebih dulu agar bisa berjalan sendiri; di sebuah proyek file itu sudah ada di samping `main.rb`.

  ## Module sebagai namespace

  `module` mengelompokkan class, method, dan konstanta di bawah satu nama, sehingga dua pustaka sama-sama bisa punya class `Invoice`: `Billing::Invoice` dan `Shipping::Invoice`. `::` menjangkau ke dalam module. Module juga bisa berisi method bantu: `module_function` membuatnya bisa dipanggil sebagai `Temperature.c_to_f`, dan `private_class_method` menyembunyikan fungsi bantu yang bukan bagian dari antarmuka publik.
  '''),
  R('''
  module Billing
    VAT = 0.11

    class Invoice
      attr_reader :total
      def initialize(total) = @total = total
      def vat = (total * VAT).floor
    end
  end

  module Shipping
    class Invoice
      attr_reader :courier
      def initialize(courier) = @courier = courier
    end
  end

  module Temperature
    def self.c_to_f(c) = round1(c * 9.0 / 5 + 32)
    def self.f_to_c(f) = round1((f - 32) * 5.0 / 9)

    def self.round1(x) = x.round(1)
    private_class_method :round1
  end

  bill = Billing::Invoice.new(100_000)
  puts "#{bill.class} #{bill.total} vat #{bill.vat}, #{Shipping::Invoice.new('JNE').courier}"
  puts Billing::VAT, Temperature.c_to_f(36.6), Temperature.f_to_c(98.6)
  Temperature.round1(2.345)
  '''),
  M('''
  ## Gems and Bundler

  Libraries are packaged as **gems** and published on rubygems.org. A project lists them in a `Gemfile`; `bundle install` installs them and writes the exact versions to `Gemfile.lock`, and `bundle exec ruby main.rb` (or `require "bundler/setup"`) runs with exactly those versions. Commit both files.
  ''', '''
  ## Gem dan Bundler

  Pustaka dikemas sebagai **gem** dan diterbitkan di rubygems.org. Sebuah proyek mendaftarnya di `Gemfile`; `bundle install` memasangnya dan menulis versi tepatnya ke `Gemfile.lock`, dan `bundle exec ruby main.rb` (atau `require "bundler/setup"`) berjalan dengan tepat versi-versi itu. Commit kedua file itu.
  '''),
  S('''
  # Gemfile
  source "https://rubygems.org"

  ruby "~> 3.4"
  gem "httparty", "~> 0.22"

  group :test do
    gem "rspec", "~> 3.13"
  end
  '''),
  S('''
  $ bundle install
  $ bundle exec ruby main.rb
  $ bundle add dotenv        # adds the gem to the Gemfile and installs it
  ''', 'text'),
], [
  Q(('What is the difference between `require` and `require_relative`?', 'Apa beda `require` dan `require_relative`?'),
    [('require_relative resolves the path from the current file\'s folder', 'require_relative mencari path dari folder file saat ini'), ('None', 'Tidak ada'), ('require loads every time', 'require memuat setiap kali')], 0,
    ('require searches the load path.', 'require mencari di load path.')),
  Q(('How do you reach `Invoice` inside the module `Billing`?', 'Bagaimana menjangkau `Invoice` di dalam module `Billing`?'),
    [('`Billing::Invoice`', '`Billing::Invoice`'), ('`Billing.Invoice`', '`Billing.Invoice`'), ('`Billing/Invoice`', '`Billing/Invoice`')], 0,
    (':: reaches constants inside modules.', ':: menjangkau konstanta di dalam module.')),
  Q(('Which file records the exact gem versions installed?', 'File mana yang mencatat versi gem yang terpasang secara tepat?'),
    [('Gemfile.lock', 'Gemfile.lock'), ('Gemfile', 'Gemfile'), ('main.rb', 'main.rb')], 0,
    ('Commit both.', 'Commit keduanya.')),
  Q(('What does `private_class_method :round1` do?', 'Apa yang dilakukan `private_class_method :round1`?'),
    [('Makes Temperature.round1 callable only from inside the module', 'Membuat Temperature.round1 hanya bisa dipanggil dari dalam module'), ('Deletes it', 'Menghapusnya'), ('Makes it faster', 'Membuatnya lebih cepat')], 0,
    ('Calling it from outside raises NoMethodError.', 'Memanggilnya dari luar me-raise NoMethodError.')),
])

lesson(L, 'files', ('Files and paths', 'File dan path'),
  ('Reading and writing whole files, File.open with a block that closes the file, reading line by line with each_line and foreach, appending, CSV and JSON files, and checking paths with File and Dir.',
   'Membaca dan menulis file utuh, File.open dengan blok yang menutup file, membaca baris per baris dengan each_line dan foreach, menambah isi, file CSV dan JSON, serta memeriksa path dengan File dan Dir.'),
  25, [
  M('''
  ## Whole files

  `File.write(path, text)` creates or replaces a file and returns the number of bytes; with `mode: "a"` it appends. `File.read(path)` returns the whole text and `File.readlines(path, chomp: true)` an array of lines. `File.exist?`, `File.size` and `File.delete` check, measure and remove. A missing file raises `Errno::ENOENT`.
  ''', '''
  ## File utuh

  `File.write(path, teks)` membuat atau mengganti file dan mengembalikan jumlah byte; dengan `mode: "a"` ia menambah di akhir. `File.read(path)` mengembalikan seluruh teks dan `File.readlines(path, chomp: true)` array berisi baris. `File.exist?`, `File.size`, dan `File.delete` memeriksa, mengukur, dan menghapus. File yang tidak ada me-raise `Errno::ENOENT`.
  '''),
  R('''
  path = "notes.txt"
  bytes = File.write(path, "buy rice\\ncall Budi\\n")
  File.write(path, "pay bill\\n", mode: "a")
  puts "wrote #{bytes} bytes, now #{File.size(path)}"
  print File.read(path)
  lines = File.readlines(path, chomp: true)
  p lines.size, lines.last, File.exist?(path), File.exist?("nothing.txt")
  File.delete(path)
  p File.exist?(path)
  File.read("nothing.txt")
  '''),
  M('''
  ## File.open with a block

  `File.open(path, mode) { |f| … }` opens a file, passes it to the block, and **closes it when the block ends**, even if the block raises. Modes are `"r"` (read), `"w"` (write, truncating), `"a"` (append). Inside, `f.puts`, `f.write` and `f.each_line` work like on standard input and output. `File.foreach(path)` reads one line at a time, so memory stays small for big files.
  ''', '''
  ## File.open dengan blok

  `File.open(path, mode) { |f| … }` membuka file, mengirimkannya ke blok, dan **menutupnya ketika blok selesai**, bahkan jika blok itu me-raise error. Mode-nya adalah `"r"` (baca), `"w"` (tulis, mengosongkan), `"a"` (menambah). Di dalamnya, `f.puts`, `f.write`, dan `f.each_line` bekerja seperti pada standard input dan output. `File.foreach(path)` membaca satu baris setiap kali, jadi memori tetap kecil untuk file besar.
  '''),
  R('''
  File.write("log.txt", "INFO start\\nERROR disk full\\nINFO retry\\nERROR timeout\\n")

  def count_errors(path) = File.foreach(path).count { |line| line.start_with?("ERROR") }

  puts "#{count_errors('log.txt')} errors"
  File.open("summary.txt", "w") do |f|
    f.puts "checked log.txt"
    f.printf("%d errors\\n", count_errors("log.txt"))
  end # closed here
  print File.read("summary.txt")
  File.open("log.txt") { |f| p f.gets, f.readline.chomp, f.each_line.count }
  '''),
  M('''
  ## CSV and JSON files

  The `csv` library reads and writes CSV correctly, including quoted fields with commas; `CSV.foreach(path, headers: true)` yields each row as a `CSV::Row` you can index by column name. The `json` library turns hashes and arrays into JSON text with `JSON.generate` or `JSON.pretty_generate`, and back with `JSON.parse` (`symbolize_names: true` gives symbol keys).
  ''', '''
  ## File CSV dan JSON

  Pustaka `csv` membaca dan menulis CSV dengan benar, termasuk field berkutip yang berisi koma; `CSV.foreach(path, headers: true)` menghasilkan setiap baris sebagai `CSV::Row` yang bisa diindeks dengan nama kolom. Pustaka `json` mengubah hash dan array menjadi teks JSON dengan `JSON.generate` atau `JSON.pretty_generate`, dan sebaliknya dengan `JSON.parse` (`symbolize_names: true` memberi key symbol).
  '''),
  R('''
  require "csv"
  require "json"

  CSV.open("cities.csv", "w") do |csv|
    csv << ["city", "note"]
    csv << ["Jakarta", "hot, humid"]
    csv << ["Bandung", 'says "cool"']
  end
  print File.read("cities.csv")
  CSV.foreach("cities.csv", headers: true) { |row| puts "#{row['city']} -> #{row['note']}" }

  File.write("tasks.json", JSON.pretty_generate([{ id: 1, title: "Buy rice", done: false }]))
  tasks = JSON.parse(File.read("tasks.json"), symbolize_names: true)
  p tasks.first[:title], tasks.first[:done]
  p Dir.glob("*.{csv,json}").sort, File.extname("tasks.json"), File.basename("/data/tasks.json", ".json")
  '''),
], [
  Q(('What happens to the file in `File.open(p, "w") { |f| … }` when the block ends?', 'Apa yang terjadi pada file di `File.open(p, "w") { |f| … }` ketika bloknya selesai?'),
    [('It is closed, even after an exception', 'File ditutup, bahkan setelah exception'), ('It stays open', 'Tetap terbuka'), ('It is deleted', 'Dihapus')], 0,
    ('That is why the block form is preferred.', 'Itulah sebabnya bentuk blok lebih disukai.')),
  Q(('How do you append text with File.write?', 'Bagaimana menambah teks dengan File.write?'),
    [('`File.write(p, text, mode: "a")`', '`File.write(p, text, mode: "a")`'), ('`File.write(p, text)`', '`File.write(p, text)`'), ('`File.append(p)`', '`File.append(p)`')], 0,
    ('Without the mode the file is replaced.', 'Tanpa mode itu file-nya diganti.')),
  Q(('What does reading a missing file raise?', 'Apa yang di-raise ketika membaca file yang tidak ada?'),
    [('Errno::ENOENT', 'Errno::ENOENT'), ('KeyError', 'KeyError'), ('Nothing, it returns nil', 'Tidak ada, ia mengembalikan nil')], 0,
    ('File.exist? checks first.', 'File.exist? memeriksa lebih dulu.')),
  Q(('Why read a large file with `File.foreach`?', 'Mengapa membaca file besar dengan `File.foreach`?'),
    [('It reads one line at a time', 'Ia membaca satu baris setiap kali'), ('It is required for text', 'Wajib untuk teks'), ('It parses CSV', 'Ia mem-parse CSV')], 0,
    ('File.read loads everything.', 'File.read memuat semuanya.')),
])

lesson(L, 'functional', ('Blocks, procs and Enumerable', 'Blok, proc, dan Enumerable'),
  ('Blocks, procs and lambdas, closures, method references with &:name and method(:name), Enumerable chains with map, select, reduce and each_with_object, composing with >>, and lazy enumerators.',
   'Blok, proc, dan lambda, closure, referensi method dengan &:nama dan method(:nama), rantai Enumerable dengan map, select, reduce, dan each_with_object, menyusun dengan >>, dan enumerator malas.'),
  25, [
  M('''
  ## Blocks, procs and lambdas

  A **block** is a chunk of code passed to a method. To store a function in a variable, use a **lambda** (`->(x) { x * 2 }`) or a **proc** (`proc { |x| … }`); call it with `.call(x)` or `.(x)`. Lambdas check their argument count and `return` from themselves, so they behave like methods; procs are looser. All of them are **closures**: they remember the variables around them. `&:upcase` turns a method name into a block, and `method(:puts)` turns a method into an object.
  ''', '''
  ## Blok, proc, dan lambda

  **Blok** adalah potongan kode yang dikirim ke method. Untuk menyimpan fungsi dalam variabel, pakai **lambda** (`->(x) { x * 2 }`) atau **proc** (`proc { |x| … }`); panggil dengan `.call(x)` atau `.(x)`. Lambda memeriksa jumlah argumennya dan `return` dari dirinya sendiri, jadi berperilaku seperti method; proc lebih longgar. Semuanya adalah **closure**: mereka mengingat variabel di sekitarnya. `&:upcase` mengubah nama method menjadi blok, dan `method(:puts)` mengubah method menjadi objek.
  '''),
  R('''
  square = ->(x) { x * x }
  rate = 0.11
  with_tax = ->(price) { (price * (1 + rate)).round }

  def multiplier(factor) = ->(x) { x * factor }

  triple = multiplier(3)
  p square.call(5), with_tax.(10_000), triple[4]
  p %w[a b].map(&:upcase), [[1, 2], [3, 4]].map(&:sum)

  def apply_twice(f, x) = f.(f.(x))
  p apply_twice(square, 3), apply_twice(triple, 2)

  add_then_square = ->(x) { x + 1 } >> square
  p add_then_square.(4), (square << ->(x) { x + 1 }).(4)
  %w[one two].each(&method(:puts))
  '''),
  M('''
  `>>` composes functions left to right (`f >> g` means "f, then g"), `<<` right to left.

  ## Enumerable pipelines

  Every collection includes `Enumerable`, so data flows through named steps: `select` filters, `map` transforms, `sum`, `count`, `min_by` and `max_by` reduce, `group_by`, `tally` and `partition` organise, and `reduce` (also called `inject`) folds everything into one value. `each_with_object` builds a result while iterating. Together they describe *what* happens rather than how.
  ''', '''
  `>>` menyusun fungsi dari kiri ke kanan (`f >> g` berarti "f, lalu g"), `<<` dari kanan ke kiri.

  ## Pipeline Enumerable

  Setiap koleksi meng-include `Enumerable`, jadi data mengalir melalui langkah-langkah bernama: `select` menyaring, `map` mengubah, `sum`, `count`, `min_by`, dan `max_by` meringkas, `group_by`, `tally`, dan `partition` menata, dan `reduce` (disebut juga `inject`) melipat semuanya menjadi satu nilai. `each_with_object` membangun hasil sambil beriterasi. Bersama-sama mereka menggambarkan *apa* yang terjadi alih-alih bagaimana caranya.
  '''),
  D('pipeline'),
  R('''
  Order = Data.define(:customer, :amount, :status)
  orders = [
    Order.new("ana", 50_000, "paid"),
    Order.new("budi", 20_000, "cancelled"),
    Order.new("ana", 75_000, "paid"),
    Order.new("cici", 30_000, "paid"),
  ]

  paid, other = orders.partition { |o| o.status == "paid" }
  puts "paid total #{paid.sum(&:amount)}"
  puts "cancelled #{other.count { |o| o.status == 'cancelled' }}"
  puts "largest #{paid.max_by(&:amount).then { |o| "#{o.customer} #{o.amount}" }}"
  puts "customers #{paid.map(&:customer).uniq.sort.join(',')}"
  p paid.reduce(0) { |sum, o| sum + o.amount }
  p orders.each_with_object(Hash.new(0)) { |o, totals| totals[o.customer] += o.amount }
  '''),
  M('''
  `then` passes a value into a block and returns the block's result, which keeps a pipeline readable.

  ## Lazy enumerators

  Chained methods normally build a full array at every step. `lazy` turns the chain into a **lazy enumerator**: values flow through all steps one at a time, and nothing is computed until `first`, `take(n).to_a` or `to_a` asks for it. That lets a pipeline work on huge files or infinite sequences.
  ''', '''
  `then` mengirim nilai ke blok dan mengembalikan hasil bloknya, yang menjaga pipeline tetap mudah dibaca.

  ## Enumerator malas

  Method yang dirangkai biasanya membangun array penuh di setiap langkah. `lazy` mengubah rantai itu menjadi **enumerator malas**: nilai mengalir melewati semua langkah satu per satu, dan tidak ada yang dihitung sampai `first`, `take(n).to_a`, atau `to_a` memintanya. Itu membuat pipeline bisa bekerja pada file yang sangat besar atau deret tanpa akhir.
  '''),
  R('''
  naturals = (1..Float::INFINITY).lazy
  even_squares = naturals.map { |n| n * n }.select(&:even?)
  p even_squares.first(5)

  fib = Enumerator.new do |y|
    a, b = 0, 1
    loop do
      y << a
      a, b = b, a + b
    end
  end
  p fib.take(10), fib.lazy.select(&:odd?).first(5)
  '''),
], [
  Q(('What is the main difference between a lambda and a proc?', 'Apa perbedaan utama lambda dan proc?'),
    [('A lambda checks its argument count and returns like a method', 'Lambda memeriksa jumlah argumennya dan return seperti method'), ('Procs cannot take arguments', 'Proc tidak bisa menerima argumen'), ('None', 'Tidak ada')], 0,
    ('Use lambdas for stored functions.', 'Pakai lambda untuk fungsi yang disimpan.')),
  Q(('What does `%w[a b].map(&:upcase)` return?', 'Apa yang dikembalikan `%w[a b].map(&:upcase)`?'),
    [('["A", "B"]', '["A", "B"]'), ('"AB"', '"AB"'), ('An error', 'Error')], 0,
    ('&:upcase is the block { |x| x.upcase }.', '&:upcase adalah blok { |x| x.upcase }.')),
  Q(('What does `[1, 2, 3].reduce(0) { |s, x| s + x }` return?', 'Apa yang dikembalikan `[1, 2, 3].reduce(0) { |s, x| s + x }`?'),
    [('6', '6'), ('[1, 3, 6]', '[1, 3, 6]'), ('0', '0')], 0,
    ('sum does the same.', 'sum melakukan hal yang sama.')),
  Q(('Why can `(1..Float::INFINITY).lazy.map { … }.first(5)` finish?', 'Mengapa `(1..Float::INFINITY).lazy.map { … }.first(5)` bisa selesai?'),
    [('Values are computed only as first(5) asks for them', 'Nilai hanya dihitung ketika first(5) memintanya'), ('Ruby limits infinity', 'Ruby membatasi tak hingga'), ('It does not finish', 'Tidak selesai')], 0,
    ('Without lazy, map would never end.', 'Tanpa lazy, map tidak akan pernah berakhir.')),
])
