import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'ruby'

exam(L, 'errors', [
  Q(('Which class should your own exceptions inherit from?', 'Exception buatanmu sebaiknya mewarisi class mana?'),
    [('StandardError', 'StandardError'), ('Exception', 'Exception'), ('Error', 'Error')], 0,
    ('A bare rescue catches StandardError.', 'rescue tanpa class menangkap StandardError.')),
  Q(('What does `else` in a begin/rescue block do?', 'Apa yang dilakukan `else` di blok begin/rescue?'),
    [('Runs only when nothing was raised', 'Berjalan hanya ketika tidak ada yang di-raise'), ('Runs always', 'Selalu berjalan'), ('Runs after a rescue', 'Berjalan setelah rescue')], 0,
    ('ensure runs always.', 'ensure selalu berjalan.')),
  Q(('What does `Integer("x")` raise?', 'Apa yang di-raise `Integer("x")`?'),
    [('ArgumentError', 'ArgumentError'), ('TypeError', 'TypeError'), ('Nothing', 'Tidak ada')], 0,
    ('Integer(nil) raises TypeError.', 'Integer(nil) me-raise TypeError.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `def parse_line(line)` returning `[key, value]` or raising a custom `ConfigError` (a `StandardError`) with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Strip spaces around key and value. Rescue the error per line and print `<key> = <value>` or `line <n>: <message>`.
    ''', '''
    Setiap baris berisi `key=value`. Tulis `def parse_line(line)` yang mengembalikan `[key, value]` atau me-raise `ConfigError` buatan sendiri (sebuah `StandardError`) dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Rescue error-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.
    '''),
    '''
    class ConfigError < StandardError; end

    def parse_line(line)
      @TODO@
    end

    $stdin.each_line.with_index(1) do |line, n|
    end
    ''',
    '''
    class ConfigError < StandardError; end

    def parse_line(line)
      raise ConfigError, "missing '='" unless line.include?("=")

      key, value = line.split("=", 2).map(&:strip)
      raise ConfigError, "empty key" if key.empty?

      number = Integer(value, 10, exception: false)
      raise ConfigError, "bad number" unless number&.between?(0, 65_535)

      [key, number]
    end

    $stdin.each_line.with_index(1) do |line, n|
      key, value = parse_line(line.chomp)
      puts "#{key} = #{value}"
    rescue ConfigError => e
      puts "line #{n}: #{e.message}"
    end
    ''',
    ct('errors', 0),
    ('''
    **Theory.** A custom exception class lets the caller rescue exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. `split("=", 2)` splits at the first `=` only. `Integer(value, 10, exception: false)` returns `nil` for bad text, and `number&.between?` is `nil` (falsy) in that case, so one `unless` covers both bad text and out-of-range values.

    **Practice.** A `do … end` block can carry its own `rescue`, so one bad line does not stop the rest.
    ''', '''
    **Teori.** Class exception buatan sendiri membuat pemanggil bisa me-rescue tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. `split("=", 2)` hanya memecah di `=` pertama. `Integer(value, 10, exception: false)` mengembalikan `nil` untuk teks yang buruk, dan `number&.between?` bernilai `nil` (falsy) dalam kasus itu, jadi satu `unless` mencakup teks yang buruk sekaligus nilai di luar rentang.

    **Praktik.** Blok `do … end` bisa membawa `rescue`-nya sendiri, jadi satu baris yang buruk tidak menghentikan sisanya.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn, truncating towards zero like C (`-9` divided by `2` is `-4`). Write `def chain(words)` that converts every word with `Integer(word, 10)` first (raising `ArgumentError` for a bad word) and lets a zero divisor raise `ZeroDivisionError`. Print the result, `invalid` or `undefined`.
    ''', '''
    Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan, memotong ke arah nol seperti C (`-9` dibagi `2` adalah `-4`). Tulis `def chain(words)` yang mengubah setiap kata dengan `Integer(word, 10)` lebih dulu (me-raise `ArgumentError` untuk kata yang buruk) dan membiarkan pembagi nol me-raise `ZeroDivisionError`. Cetak hasilnya, `invalid`, atau `undefined`.
    '''),
    '''
    def chain(words)
      @TODO@
    end

    while (line = gets)
      words = line.split
    end
    ''',
    '''
    def chain(words)
      start, *divisors = words.map { |w| Integer(w, 10) }
      divisors.reduce(start) { |value, d| value.quo(d).truncate }
    end

    while (line = gets)
      words = line.split
      begin
        puts chain(words)
      rescue ArgumentError
        puts "invalid"
      rescue ZeroDivisionError
        puts "undefined"
      end
    end
    ''',
    ct('errors', 1),
    ('''
    **Theory.** Two kinds of failure travel through the same call: `Integer` raises `ArgumentError` for bad text, and `quo` raises `ZeroDivisionError` for a zero divisor. Separate `rescue` clauses handle each. Converting every word before dividing means a bad word is reported even when a zero comes first. `quo(d).truncate` divides exactly and cuts towards zero, because Ruby's `/` would round `-9 / 2` down to `-5`.

    **Practice.** `start, *divisors = …` splits the first number from the rest in one line.
    ''', '''
    **Teori.** Dua jenis kegagalan melewati panggilan yang sama: `Integer` me-raise `ArgumentError` untuk teks yang buruk, dan `quo` me-raise `ZeroDivisionError` untuk pembagi nol. Klausa `rescue` terpisah menangani masing-masing. Mengubah setiap kata sebelum membagi berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu. `quo(d).truncate` membagi secara tepat lalu memotong ke arah nol, karena `/` milik Ruby akan membulatkan `-9 / 2` ke bawah menjadi `-5`.

    **Praktik.** `start, *divisors = …` memisahkan bilangan pertama dari sisanya dalam satu baris.
    ''')),
])

exam(L, 'modules', [
  Q(('What does `require_relative "money"` load?', 'Apa yang dimuat `require_relative "money"`?'),
    [('money.rb next to the current file, once', 'money.rb di samping file saat ini, sekali saja'), ('A gem called money', 'Gem bernama money'), ('money.rb every time it is called', 'money.rb setiap kali dipanggil')], 0,
    ('require searches the load path for gems.', 'require mencari gem di load path.')),
  Q(('How do you call a class method `c_to_f` on the module `Temperature`?', 'Bagaimana memanggil method class `c_to_f` pada module `Temperature`?'),
    [('`Temperature.c_to_f(20)`', '`Temperature.c_to_f(20)`'), ('`Temperature::new.c_to_f(20)`', '`Temperature::new.c_to_f(20)`'), ('`c_to_f(Temperature)`', '`c_to_f(Temperature)`')], 0,
    ('Define it with def self.c_to_f.', 'Definisikan dengan def self.c_to_f.')),
  Q(('What does `bundle exec` guarantee?', 'Apa yang dijamin `bundle exec`?'),
    [('The program runs with the gem versions in Gemfile.lock', 'Program berjalan dengan versi gem di Gemfile.lock'), ('The program runs faster', 'Program berjalan lebih cepat'), ('Gems are updated', 'Gem diperbarui')], 0,
    ('Commit Gemfile.lock.', 'Commit Gemfile.lock.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    Write a `module Temperature` with class methods `c_to_f`, `f_to_c` and `c_to_k` and a helper `round1` (rounding to one decimal) that is hidden with `private_class_method`. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.
    ''', '''
    Tulis `module Temperature` dengan method class `c_to_f`, `f_to_c`, dan `c_to_k` serta fungsi bantu `round1` (membulatkan ke satu desimal) yang disembunyikan dengan `private_class_method`. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.
    '''),
    '''
    module Temperature
      @TODO@
    end

    while (line = gets)
      value, conversion = line.split
    end
    ''',
    '''
    module Temperature
      def self.c_to_f(c) = round1(c * 9 / 5 + 32)
      def self.f_to_c(f) = round1((f - 32) * 5 / 9)
      def self.c_to_k(c) = round1(c + 273.15)

      def self.round1(x) = x.round(1)
      private_class_method :round1
    end

    while (line = gets)
      value, conversion = line.split
      x = Float(value)
      result =
        case conversion
        when "C>F" then Temperature.c_to_f(x)
        when "F>C" then Temperature.f_to_c(x)
        when "C>K" then Temperature.c_to_k(x)
        end
      puts result ? format("%.1f", result) : "unsupported"
    end
    ''',
    ct('modules', 0),
    ('''
    **Theory.** A module groups related methods under one name, and `def self.…` makes them callable as `Temperature.c_to_f`. `private_class_method :round1` keeps the helper out of the public interface, so callers cannot depend on it. `Float#round(1)` rounds halves away from zero.

    **Practice.** A `case` without `else` returns `nil` for an unknown conversion, and the `puts` turns that into `unsupported`.
    ''', '''
    **Teori.** Module mengelompokkan method yang berkaitan di bawah satu nama, dan `def self.…` membuatnya bisa dipanggil sebagai `Temperature.c_to_f`. `private_class_method :round1` menjauhkan fungsi bantu itu dari antarmuka publik, sehingga pemanggil tidak bisa bergantung padanya. `Float#round(1)` membulatkan setengah menjauhi nol.

    **Praktik.** `case` tanpa `else` mengembalikan `nil` untuk konversi yang tidak dikenal, dan `puts` mengubahnya menjadi `unsupported`.
    ''')),
  T(('Inventory class', 'Class inventaris'),
    ('''
    Inside `module Store`, write `class Inventory` with a private hash of stock and public methods `add(item, qty)`, `take(item, qty)` (returns false and changes nothing if not enough) and `report` (`item:qty` pairs joined by spaces, sorted by item, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.
    ''', '''
    Di dalam `module Store`, tulis `class Inventory` dengan hash stok privat dan method publik `add(item, qty)`, `take(item, qty)` (mengembalikan false dan tidak berubah jika stok kurang), dan `report` (pasangan `item:jumlah` digabung spasi, terurut menurut item, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.
    '''),
    '''
    module Store
      class Inventory
        @TODO@
      end
    end

    inventory = Store::Inventory.new
    while (line = gets)
      command, item, qty = line.split
    end
    ''',
    '''
    module Store
      class Inventory
        def initialize
          @stock = Hash.new(0)
        end

        def add(item, qty)
          @stock[item] += qty
        end

        def take(item, qty)
          return false if @stock[item] < qty

          @stock[item] -= qty
          @stock.delete(item) if @stock[item].zero?
          true
        end

        def report
          return "empty" if @stock.empty?

          @stock.sort.map { |item, qty| "#{item}:#{qty}" }.join(" ")
        end
      end
    end

    inventory = Store::Inventory.new
    while (line = gets)
      command, item, qty = line.split
      if command == "add"
        inventory.add(item, qty.to_i)
      elsif !inventory.take(item, qty.to_i)
        puts "no"
      end
    end
    puts inventory.report
    ''',
    ct('modules', 1),
    ('''
    **Theory.** `Store::Inventory` lives in its own namespace, and `@stock` is reachable only through `add` and `take`, which keep the rule "never below zero". `Hash.new(0)` reads a missing item as 0, so `take` needs no special case for unknown items. Deleting items that reach zero means `report` never has to filter.

    **Practice.** `sort` on a hash returns `[key, value]` pairs ordered by key.
    ''', '''
    **Teori.** `Store::Inventory` tinggal di namespace-nya sendiri, dan `@stock` hanya bisa dijangkau lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". `Hash.new(0)` membaca item yang tidak ada sebagai 0, jadi `take` tidak butuh kasus khusus untuk item yang tidak dikenal. Menghapus item yang mencapai nol berarti `report` tidak perlu menyaring.

    **Praktik.** `sort` pada hash mengembalikan pasangan `[key, value]` yang terurut menurut key.
    ''')),
])

exam(L, 'files', [
  Q(('What does `File.open(p, "w") { |f| … }` do with an existing file?', 'Apa yang dilakukan `File.open(p, "w") { |f| … }` terhadap file yang sudah ada?'),
    [('Empties it, and closes it when the block ends', 'Mengosongkannya, lalu menutupnya ketika blok selesai'), ('Appends to it', 'Menambah di akhirnya'), ('Refuses to open it', 'Menolak membukanya')], 0,
    ('Mode "a" appends.', 'Mode "a" menambah.')),
  Q(('What does `File.readlines(p, chomp: true)` return?', 'Apa yang dikembalikan `File.readlines(p, chomp: true)`?'),
    [('An array of lines without newlines', 'Array berisi baris tanpa baris baru'), ('One string', 'Satu string'), ('A File object', 'Objek File')], 0,
    ('Without chomp each line keeps its newline.', 'Tanpa chomp setiap baris mempertahankan baris barunya.')),
  Q(('Why use the csv library instead of `line.split(",")`?', 'Mengapa memakai pustaka csv alih-alih `line.split(",")`?'),
    [('It handles quoted fields that contain commas', 'Ia menangani field berkutip yang berisi koma'), ('It is shorter', 'Lebih pendek'), ('split cannot split', 'split tidak bisa memecah')], 0,
    ('It writes them correctly too.', 'Ia juga menulisnya dengan benar.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after stripping spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.
    '''),
    '''
    PATH = "notes.txt"
    notes = $stdin.each_line.map(&:strip).reject(&:empty?)
    @TODO@
    ''',
    '''
    PATH = "notes.txt"
    notes = $stdin.each_line.map(&:strip).reject(&:empty?)
    File.open(PATH, "w") do |f|
      notes.each.with_index(1) { |text, n| f.puts "#{n}. #{text}" }
    end
    File.write(PATH, "(#{notes.size} notes)\\n", mode: "a")
    print File.read(PATH)
    ''',
    ct('files', 0),
    ('''
    **Theory.** `File.open` with a block closes the file when the block ends, so everything is flushed before the next step reads it. `File.write(…, mode: "a")` opens the existing file, appends and closes it. Reading it back with `File.read` shows what was actually stored.

    **Practice.** `print` (not `puts`) prints the file exactly, because its last line already ends with a newline.
    ''', '''
    **Teori.** `File.open` dengan blok menutup file ketika blok selesai, jadi semuanya sudah ditulis sebelum langkah berikutnya membacanya. `File.write(…, mode: "a")` membuka file yang sudah ada, menambah di akhir, lalu menutupnya. Membacanya kembali dengan `File.read` menunjukkan apa yang benar-benar tersimpan.

    **Praktik.** `print` (bukan `puts`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with the `csv` library, skipping the header. A row must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan pustaka `csv`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    '''
    require "csv"

    File.write("temps.csv", $stdin.read)
    temps = Hash.new { |h, k| h[k] = [] }
    bad = 0
    @TODO@
    puts "bad lines: #{bad}"
    ''',
    '''
    require "csv"

    File.write("temps.csv", $stdin.read)
    temps = Hash.new { |h, k| h[k] = [] }
    bad = 0
    CSV.foreach("temps.csv").drop(1).each do |row|
      value = row.size == 2 ? Float(row[1], exception: false) : nil
      if value.nil?
        bad += 1
      else
        temps[row[0]] << value
      end
    end
    temps.sort.each { |city, values| puts format("%s avg %.1f", city, values.sum / values.size) }
    puts "bad lines: #{bad}"
    ''',
    ct('files', 1),
    ('''
    **Theory.** `CSV.foreach` parses each row into an array of fields, so `row.size == 2` catches rows with too few or too many fields, and `Float(…, exception: false)` rejects non-numbers. `Hash.new { |h, k| h[k] = [] }` creates a fresh array for each new city, so readings are grouped without a separate check.

    **Practice.** `drop(1)` skips the header row; `sort` orders the cities by name.
    ''', '''
    **Teori.** `CSV.foreach` mem-parse setiap baris menjadi array berisi field, jadi `row.size == 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak, dan `Float(…, exception: false)` menolak yang bukan bilangan. `Hash.new { |h, k| h[k] = [] }` membuat array baru untuk setiap kota baru, sehingga bacaan dikelompokkan tanpa pemeriksaan terpisah.

    **Praktik.** `drop(1)` melewati baris header; `sort` mengurutkan kota menurut nama.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `->(x) { x * 2 }.(5)` return?', 'Apa yang dikembalikan `->(x) { x * 2 }.(5)`?'),
    [('10', '10'), ('A lambda', 'Sebuah lambda'), ('An error', 'Error')], 0,
    ('.() is short for .call().', '.() adalah singkatan .call().')),
  Q(('What does `[1, 2, 3, 4].partition(&:even?)` return?', 'Apa yang dikembalikan `[1, 2, 3, 4].partition(&:even?)`?'),
    [('[[2, 4], [1, 3]]', '[[2, 4], [1, 3]]'), ('[2, 4]', '[2, 4]'), ('2', '2')], 0,
    ('The first array holds the matches.', 'Array pertama berisi yang cocok.')),
  Q(('What does `(f >> g).(x)` compute?', 'Apa yang dihitung `(f >> g).(x)`?'),
    [('g(f(x))', 'g(f(x))'), ('f(g(x))', 'f(g(x))'), ('f(x) + g(x)', 'f(x) + g(x)')], 0,
    ('<< composes the other way.', '<< menyusun ke arah sebaliknya.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using Enumerable methods (no `while` or index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan method Enumerable (tanpa `while` atau loop indeks atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.
    '''),
    '''
    Order = Data.define(:customer, :amount, :status)

    orders = $stdin.each_line.map do |line|
      customer, amount, status = line.split
      Order.new(customer, amount.to_i, status)
    end
    @TODO@
    ''',
    '''
    Order = Data.define(:customer, :amount, :status)

    orders = $stdin.each_line.map do |line|
      customer, amount, status = line.split
      Order.new(customer, amount.to_i, status)
    end
    paid = orders.select { |o| o.status == "paid" }
    largest = paid.reduce { |best, o| o.amount > best.amount ? o : best }
    names = paid.map(&:customer).uniq.sort

    puts "paid total #{paid.sum(&:amount)}"
    puts "cancelled #{orders.count { |o| o.status == 'cancelled' }}"
    puts largest ? "largest #{largest.customer} #{largest.amount}" : "largest none"
    puts "customers #{names.empty? ? 'none' : names.join(',')}"
    ''',
    ct('functional', 0),
    ('''
    **Theory.** Each method names one step: `select` filters, `map` extracts, `uniq` removes duplicates, `sort` orders, `sum` and `count` reduce. `reduce` without a start value returns `nil` for an empty list; replacing the best order only when the amount is strictly greater keeps the first one on ties (`max_by` makes no such promise).

    **Practice.** A `Data` value turns each line into named fields, so the pipeline reads `o.amount` instead of `parts[1]`.
    ''', '''
    **Teori.** Setiap method menamai satu langkah: `select` menyaring, `map` mengambil, `uniq` membuang duplikat, `sort` mengurutkan, `sum` dan `count` meringkas. `reduce` tanpa nilai awal mengembalikan `nil` untuk list kosong; mengganti pesanan terbaik hanya ketika jumlahnya benar-benar lebih besar mempertahankan yang pertama jika seri (`max_by` tidak menjanjikan hal itu).

    **Praktik.** Nilai `Data` mengubah setiap baris menjadi field bernama, sehingga pipeline membaca `o.amount` alih-alih `parts[1]`.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build an array of `[name, lambda]` pairs from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the lambdas in order, printing `<step> -> <value>` after each, and finally `result <value>`.
    ''', '''
    Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun array berisi pasangan `[nama, lambda]` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan lambda-nya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.
    '''),
    '''
    x = gets.to_i
    steps = gets.to_s.split
    pipeline = []
    @TODO@
    puts "result #{x}"
    ''',
    '''
    def build(step)
      name, arg = step.split(":", 2)
      n = arg && Integer(arg, exception: false)
      case [name, arg.nil?, n.nil?]
      in ["neg", true, _] then ->(v) { -v }
      in ["sq", true, _] then ->(v) { v * v }
      in ["add", false, false] then ->(v) { v + n }
      in ["mul", false, false] then ->(v) { v * n }
      else nil
      end
    end

    x = gets.to_i
    steps = gets.to_s.split
    pipeline = []
    steps.each do |step|
      fn = build(step)
      fn ? pipeline << [step, fn] : puts("skip #{step}")
    end
    pipeline.each do |name, fn|
      x = fn.(x)
      puts "#{name} -> #{x}"
    end
    puts "result #{x}"
    ''',
    ct('functional', 1),
    ('''
    **Theory.** A lambda is a closure: `->(v) { v + n }` remembers the `n` that existed when it was created, so each step keeps its own number after `build` returns. Pattern matching on `[name, arg.nil?, n.nil?]` checks the step's shape in one place: `neg` and `sq` must have no argument, `add` and `mul` need a valid number.

    **Practice.** Storing the step name next to the lambda lets the second loop print what it applies.
    ''', '''
    **Teori.** Lambda adalah closure: `->(v) { v + n }` mengingat `n` yang ada ketika ia dibuat, jadi setiap langkah mempertahankan bilangannya sendiri setelah `build` selesai. Pattern matching pada `[name, arg.nil?, n.nil?]` memeriksa bentuk langkah di satu tempat: `neg` dan `sq` tidak boleh punya argumen, `add` dan `mul` butuh bilangan yang valid.

    **Praktik.** Menyimpan nama langkah di samping lambda-nya membuat loop kedua bisa mencetak apa yang diterapkannya.
    ''')),
])
