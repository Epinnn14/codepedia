import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'ruby'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading lines with gets and $stdin.each_line, chomp and split, converting input safely, printf and format alignment, $stderr and warn, and building output with join.',
   'Membaca baris dengan gets dan $stdin.each_line, chomp dan split, mengubah input dengan aman, perataan printf dan format, $stderr dan warn, dan menyusun output dengan join.'),
  20, [
  M('''
  ## Reading input

  `gets` returns the next line of standard input **including** its newline, or `nil` at the end, so `while (line = gets)` reads every line; `chomp` removes the newline. `$stdin.each_line` and `$stdin.read` read lines lazily or everything at once. `split` turns a line into words and `map(&:to_i)` converts them.
  ''', '''
  ## Membaca input

  `gets` mengembalikan baris berikutnya dari standard input **beserta** karakter baris barunya, atau `nil` di akhir, jadi `while (line = gets)` membaca setiap baris; `chomp` membuang baris barunya. `$stdin.each_line` dan `$stdin.read` membaca baris secara malas atau semuanya sekaligus. `split` mengubah baris menjadi kata dan `map(&:to_i)` mengubah tipenya.
  '''),
  R('''
  name, age = gets.split
  puts "#{name} will be #{age.to_i + 1} next year"

  while (line = gets)
    numbers = line.split.map(&:to_f)
    puts "sum #{numbers.sum}"
  end
  ''', stdin='Sari 24\n1.5 2.25\n3 x\n'),
  M('''
  `name, age = gets.split` assigns the two words to two variables. The last line shows the danger of converting blindly: `"x".to_f` is `0.0`, so `3 x` sums to `3.0` without any complaint.

  ## Validating numbers

  The strict converters `Integer(text)` and `Float(text)` raise `ArgumentError` for bad text, and with `exception: false` they return `nil` instead, which makes a clean "check and convert" in one step. A regular expression such as `/\\A-?\\d+\\z/` states exactly which characters are allowed.
  ''', '''
  `name, age = gets.split` memberikan kedua kata itu ke dua variabel. Baris terakhir menunjukkan bahayanya mengubah tanpa memeriksa: `"x".to_f` bernilai `0.0`, jadi `3 x` dijumlahkan menjadi `3.0` tanpa keluhan apa pun.

  ## Memvalidasi bilangan

  Pengubah yang ketat `Integer(teks)` dan `Float(teks)` me-raise `ArgumentError` untuk teks yang buruk, dan dengan `exception: false` mengembalikan `nil`, sehingga "periksa lalu ubah" bisa dilakukan dalam satu langkah. Regular expression seperti `/\\A-?\\d+\\z/` menyatakan persis karakter mana yang boleh.
  '''),
  R('''
  sum = 0
  $stdin.each_line.with_index(1) do |line, n|
    text = line.chomp
    if text.empty?
      puts "#{n}: empty"
    elsif (value = Integer(text, exception: false))
      sum += value
      puts "#{n}: ok #{value}"
    else
      puts "#{n}: bad #{text.inspect}"
    end
  end
  puts "sum #{sum}"
  p Integer(" 5", exception: false), Integer("1_000", exception: false), "12" =~ /\\A-?\\d+\\z/
  ''', stdin='21\n12abc\n\n-4\n'),
  M('''
  `Integer` accepts surrounding spaces and underscores (`"1_000"`), so use a pattern when the rule must be stricter. `inspect` shows a string with its quotes, which makes invisible spaces visible.

  ## Writing output

  `puts`, `print` and `p` write to standard output. `printf` and `format` use the same `%` codes as C: a width after `%`, `-` to left-align, `.2f` for two decimals. Errors and diagnostics go to standard error with `warn` or `$stderr.puts`, so they stay visible when output is redirected to a file. Collect long output in an array and `join` it once.
  ''', '''
  `Integer` menerima spasi di sekitarnya dan garis bawah (`"1_000"`), jadi pakai pola ketika aturannya harus lebih ketat. `inspect` menampilkan string beserta tanda kutipnya, sehingga spasi yang tak terlihat menjadi terlihat.

  ## Menulis output

  `puts`, `print`, dan `p` menulis ke standard output. `printf` dan `format` memakai kode `%` yang sama dengan C: lebar setelah `%`, `-` untuk rata kiri, `.2f` untuk dua desimal. Error dan pesan diagnosis ditulis ke standard error dengan `warn` atau `$stderr.puts`, sehingga tetap terlihat ketika output dialihkan ke file. Kumpulkan output panjang dalam array lalu `join` sekali.
  '''),
  R('''
  items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]]
  rows = items.map do |name, qty, price|
    format("%-8s%3d %8d", name, qty, qty * price)
  end
  grand = items.sum { |_, qty, price| qty * price }
  puts rows.join("\\n")
  puts "-" * 20
  printf("%-12s%8d\\n", "TOTAL", grand)
  warn "report printed"
  '''),
], [
  Q(('What does `gets` return at the end of input?', 'Apa yang dikembalikan `gets` di akhir input?'),
    [('nil', 'nil'), ('An empty string', 'String kosong'), ('false', 'false')], 0,
    ('An empty line returns "\\n".', 'Baris kosong mengembalikan "\\n".')),
  Q(('What is `Integer("12abc", exception: false)`?', 'Berapa `Integer("12abc", exception: false)`?'),
    [('nil', 'nil'), ('12', '12'), ('0', '0')], 0,
    ('"12abc".to_i would give 12.', '"12abc".to_i akan memberi 12.')),
  Q(('Which call writes to standard error?', 'Panggilan mana yang menulis ke standard error?'),
    [('`warn "oops"`', '`warn "oops"`'), ('`puts "oops"`', '`puts "oops"`'), ('`p "oops"`', '`p "oops"`')], 0,
    ('$stderr.puts works too.', '$stderr.puts juga bisa.')),
  Q(('What does `format("%-6s|", "ab")` produce?', 'Apa hasil `format("%-6s|", "ab")`?'),
    [('`"ab    |"`', '`"ab    |"`'), ('`"    ab|"`', '`"    ab|"`'), ('`"ab|"`', '`"ab|"`')], 0,
    ('- left-aligns in 6 columns.', '- meratakan ke kiri dalam 6 kolom.')),
])

lesson(L, 'conditionals', ('Conditionals', 'Percabangan'),
  ('if, elsif, else and unless, modifier ifs, truthiness, case/when with ranges and classes, pattern matching with case/in, and guard clauses.',
   'if, elsif, else, dan unless, if sebagai modifier, nilai truthy, case/when dengan range dan class, pattern matching dengan case/in, dan guard clause.'),
  20, [
  M('''
  ## if, elsif, else, unless

  `if condition … elsif … else … end` picks a branch; only `false` and `nil` are falsy. `unless` is "if not". A short statement can take an `if` or `unless` **modifier** at the end: `return 0 if kg <= 0`. In Ruby `if` is an expression, so its value can be assigned: `label = if … then … else … end`.
  ''', '''
  ## if, elsif, else, unless

  `if kondisi … elsif … else … end` memilih sebuah cabang; hanya `false` dan `nil` yang falsy. `unless` berarti "jika tidak". Pernyataan pendek bisa diberi **modifier** `if` atau `unless` di akhir: `return 0 if kg <= 0`. Di Ruby `if` adalah ekspresi, jadi nilainya bisa diberikan ke variabel: `label = if … then … else … end`.
  '''),
  R('''
  def shipping_fee(kg, abroad)
    return 0 if kg <= 0
    return 50_000 + kg.ceil * 80_000 if abroad

    if kg <= 1
      9_000
    else
      9_000 + (kg - 1).ceil * 4_000
    end
  end

  puts shipping_fee(0.5, false), shipping_fee(2.3, false), shipping_fee(9.5, true)

  stock = 0
  puts "restock soon" unless stock.positive?
  label = stock.zero? ? "sold out" : "in stock"
  puts label
  '''),
  M('''
  A method returns the value of its last expression, so the `if`/`else` at the end needs no `return`. Guard clauses at the top handle special cases early and keep the main path unindented.

  ## case / when

  `case value when … end` compares with `===`, which is smarter than `==`: a **range** matches numbers inside it, a **class** matches its instances, and a **regex** matches strings. One `when` can list several values, and there is no fall-through.
  ''', '''
  Method mengembalikan nilai ekspresi terakhirnya, jadi `if`/`else` di akhir tidak butuh `return`. Guard clause di bagian atas menangani kasus khusus lebih awal dan menjaga jalur utama tanpa indentasi.

  ## case / when

  `case nilai when … end` membandingkan dengan `===`, yang lebih pintar daripada `==`: **range** cocok dengan bilangan di dalamnya, **class** cocok dengan instance-nya, dan **regex** cocok dengan string. Satu `when` boleh berisi beberapa nilai, dan tidak ada fall-through.
  '''),
  R('''
  def grade(score)
    case score
    when 85..100 then "A"
    when 70...85 then "B"
    when 55...70 then "C"
    when 0...55 then "D"
    else "invalid"
    end
  end

  def describe(value)
    case value
    when nil then "nothing"
    when Integer, Float then "number #{value}"
    when /\\A\\d{4}-\\d{2}-\\d{2}\\z/ then "a date"
    when String then "text #{value}"
    else "something else"
    end
  end

  p [90, 70, 54, 101].map { |s| grade(s) }
  p [nil, 3, 2.5, "2026-12-12", "hi", [1]].map { |v| describe(v) }
  '''),
  M('''
  ## Pattern matching

  `case … in` (pattern matching) checks the **shape** of data and pulls values out of it at the same time: array patterns `[x, y]`, hash patterns `{name: String => name}`, alternatives with `|`, and guards with `if`. When no pattern matches and there is no `else`, it raises `NoMatchingPatternError`, so a forgotten case is never silent.
  ''', '''
  ## Pattern matching

  `case … in` (pattern matching) memeriksa **bentuk** data sekaligus mengeluarkan nilai darinya: pola array `[x, y]`, pola hash `{name: String => name}`, alternatif dengan `|`, dan penjaga dengan `if`. Ketika tidak ada pola yang cocok dan tidak ada `else`, ia me-raise `NoMatchingPatternError`, jadi kasus yang terlupa tidak pernah diam-diam.
  '''),
  R('''
  def handle(event)
    case event
    in { type: "click", x: Integer => x, y: Integer => y }
      "click at #{x},#{y}"
    in { type: "key", key: "Enter" | "Return" }
      "submit"
    in { type: "key", key: String => key } if key.length == 1
      "typed #{key}"
    in [command, *args]
      "command #{command} with #{args.size} args"
    end
  end

  puts handle({ type: "click", x: 3, y: 4 })
  puts handle({ type: "key", key: "Return" })
  puts handle({ type: "key", key: "a" })
  puts handle(["move", 1, 2])
  puts handle({ type: "scroll" })
  '''),
], [
  Q(('Is `0` truthy in Ruby?', 'Apakah `0` bernilai truthy di Ruby?'),
    [('Yes, only false and nil are falsy', 'Ya, hanya false dan nil yang falsy'), ('No', 'Tidak'), ('Only in case', 'Hanya di case')], 0,
    ('Use .zero? to test for zero.', 'Pakai .zero? untuk menguji nol.')),
  Q(('What does `when 70...85` match?', 'Apa yang dicocokkan `when 70...85`?'),
    [('70 up to 84 (85 excluded)', '70 sampai 84 (85 tidak termasuk)'), ('Only 70 and 85', 'Hanya 70 dan 85'), ('70 up to 85', '70 sampai 85')], 0,
    ('case/when uses Range#===.', 'case/when memakai Range#===.')),
  Q(('What does `case … in` raise when nothing matches and there is no else?', 'Apa yang di-raise `case … in` ketika tidak ada yang cocok dan tidak ada else?'),
    [('NoMatchingPatternError', 'NoMatchingPatternError'), ('Nothing, it returns nil', 'Tidak ada, ia mengembalikan nil'), ('ArgumentError', 'ArgumentError')], 0,
    ('case/when returns nil instead.', 'case/when justru mengembalikan nil.')),
  Q(('What does `return 0 if kg <= 0` do?', 'Apa yang dilakukan `return 0 if kg <= 0`?'),
    [('Returns 0 early when kg is not positive', 'Mengembalikan 0 lebih awal ketika kg tidak positif'), ('Always returns 0', 'Selalu mengembalikan 0'), ('A syntax error', 'Error sintaks')], 0,
    ('A modifier if reads left to right.', 'Modifier if dibaca dari kiri ke kanan.')),
])

lesson(L, 'loops', ('Loops and iterators', 'Perulangan dan iterator'),
  ('Iterators with blocks: times, each, each_with_index, upto and step; while, until and loop; next, break and redo; break with a value; and why Ruby code rarely uses for.',
   'Iterator dengan blok: times, each, each_with_index, upto, dan step; while, until, dan loop; next, break, dan redo; break dengan nilai; dan mengapa kode Ruby jarang memakai for.'),
  20, [
  M('''
  ## Iterators and blocks

  Ruby code loops mostly with **iterators**: methods that call a **block** for each element. `3.times { … }`, `list.each { |x| … }`, `1.upto(5)`, `10.step(1, -3)` and `each_with_index` cover most cases. A block is written with `{ |x| … }` for one line or `do |x| … end` for several. A `for` loop exists but is rarely used.
  ''', '''
  ## Iterator dan blok

  Kode Ruby kebanyakan melakukan perulangan dengan **iterator**: method yang memanggil **blok** untuk setiap elemen. `3.times { … }`, `list.each { |x| … }`, `1.upto(5)`, `10.step(1, -3)`, dan `each_with_index` mencakup sebagian besar kasus. Blok ditulis dengan `{ |x| … }` untuk satu baris atau `do |x| … end` untuk beberapa baris. Loop `for` ada tetapi jarang dipakai.
  '''),
  R('''
  1.upto(3) do |i|
    puts (1..3).map { |j| format("%4d", i * j) }.join
  end

  3.times { |i| print i, " " }
  puts
  10.step(1, -3) { |n| print n, " " }
  puts

  prices = { "tea" => 5000, "cake" => 18000 }
  prices.each { |item, price| puts "#{item} costs #{price}" }
  %w[a b c].each_with_index { |letter, i| print "#{i}:#{letter} " }
  puts
  '''),
  M('''
  ## while, until, loop

  `while condition` repeats while true and `until condition` while false. `loop do … end` repeats forever until a `break`. A `begin … end while condition` runs the body at least once.
  ''', '''
  ## while, until, loop

  `while kondisi` mengulang selama kondisinya true dan `until kondisi` selama kondisinya false. `loop do … end` mengulang selamanya sampai ada `break`. `begin … end while kondisi` menjalankan isinya setidaknya sekali.
  '''),
  R('''
  n = 27
  steps = 0
  until n == 1
    n = n.even? ? n / 2 : 3 * n + 1
    steps += 1
  end
  puts "collatz steps: #{steps}"

  tries = 0
  begin
    tries += 1
  end while tries < 0
  puts "ran #{tries} time"

  count = 0
  loop do
    count += 1
    break if count == 4
  end
  puts count
  '''),
  M('''
  ## next and break

  `next` skips to the next iteration and `break` leaves the loop. Because iterators are methods, `break` can also carry a value out of the iteration: `list.each { |x| break x if … }` returns the first match. For searches, though, `find`, `any?` and `index` (lesson 16) say it more directly.
  ''', '''
  ## next dan break

  `next` melompat ke iterasi berikutnya dan `break` keluar dari loop. Karena iterator adalah method, `break` juga bisa membawa nilai keluar dari iterasi: `list.each { |x| break x if … }` mengembalikan kecocokan pertama. Untuk pencarian, `find`, `any?`, dan `index` (pelajaran 16) menyatakannya lebih langsung.
  '''),
  R('''
  grid = [[3, 8, 1], [9, 4, 7], [2, 6, 5]]
  target = 4
  found = grid.each_with_index do |row, r|
    c = row.index(target)
    break [r, c] if c
  end
  puts "found #{target} at row #{found[0]}, column #{found[1]}"

  odd = []
  (1..10).each do |n|
    next if n.even?
    break if n > 7

    odd << n
  end
  p odd
  p (1..10).select(&:odd?).take_while { |n| n <= 7 }
  '''),
], [
  Q(('How many times does `3.times { }` run its block?', 'Berapa kali `3.times { }` menjalankan bloknya?'),
    [('3, with i from 0 to 2', '3, dengan i dari 0 sampai 2'), ('4', '4'), ('2', '2')], 0,
    ('1.upto(3) gives 1 to 3.', '1.upto(3) memberi 1 sampai 3.')),
  Q(('What does `until x == 1` mean?', 'Apa arti `until x == 1`?'),
    [('Repeat while x is not 1', 'Ulang selama x bukan 1'), ('Repeat while x is 1', 'Ulang selama x bernilai 1'), ('Run once', 'Berjalan sekali')], 0,
    ('until is while not.', 'until adalah while not.')),
  Q(('What does `list.each { |x| break x if x > 2 }` return when 5 is in the list?', 'Apa yang dikembalikan `list.each { |x| break x if x > 2 }` ketika 5 ada di list?'),
    [('The first element greater than 2', 'Elemen pertama yang lebih besar dari 2'), ('The list', 'List-nya'), ('nil', 'nil')], 0,
    ('find { |x| x > 2 } says it directly.', 'find { |x| x > 2 } menyatakannya langsung.')),
  Q(('Which block syntax is used for multi-line blocks by convention?', 'Sintaks blok mana yang dipakai untuk blok banyak baris menurut konvensi?'),
    [('do |x| … end', 'do |x| … end'), ('{ |x| … }', '{ |x| … }'), ('begin … end', 'begin … end')], 0,
    ('Braces are for one-liners.', 'Kurung kurawal untuk satu baris.')),
])

lesson(L, 'functions', ('Methods and blocks', 'Method dan blok'),
  ('Defining methods with def, implicit return, default, keyword and splat arguments, passing objects, yield and block_given?, endless methods, and recursion.',
   'Mendefinisikan method dengan def, return implisit, argumen bawaan, keyword, dan splat, pengiriman objek, yield dan block_given?, method satu baris, dan rekursi.'),
  25, [
  M('''
  ## Defining methods

  `def name(params) … end` defines a method; it returns the value of its last expression, so `return` is only needed to leave early. Parameters can have defaults, **keyword arguments** (`greeting: "Hello"`) are passed by name in any order, `*rest` collects extra positional arguments into an array and `**opts` extra keywords into a hash. A one-line **endless method** is written `def square(x) = x * x`.
  ''', '''
  ## Mendefinisikan method

  `def nama(param) … end` mendefinisikan method; ia mengembalikan nilai ekspresi terakhirnya, jadi `return` hanya dibutuhkan untuk keluar lebih awal. Parameter bisa punya nilai bawaan, **argumen keyword** (`greeting: "Hello"`) dikirim berdasarkan nama dalam urutan apa pun, `*rest` mengumpulkan argumen posisional tambahan ke dalam array dan `**opts` keyword tambahan ke dalam hash. **Method satu baris** ditulis `def square(x) = x * x`.
  '''),
  R('''
  def greet(name, greeting: "Hello", title: nil)
    who = title ? "#{title} #{name}" : name
    "#{greeting}, #{who}!"
  end

  def average(*values)
    return 0.0 if values.empty?

    values.sum.fdiv(values.size)
  end

  def square(x) = x * x

  puts greet("Sari")
  puts greet("Budi", title: "Pak")
  puts greet("Cici", greeting: "Hi")
  p average(3, 9, 4), average, average(*[1, 2.5]), square(7)
  '''),
  M('''
  `*[1, 2.5]` spreads an array into separate arguments. A misspelled keyword (`greet("x", titel: "Pak")`) raises `ArgumentError`, so keyword arguments are safer than long positional lists.

  ## Passing objects

  Ruby passes **references to objects**: a method can change an object the caller sees (`cart << item`), but assigning a new object to the parameter only changes the local name. Methods that change their receiver usually end in `!` (`sort!`, `upcase!`), a convention that makes mutation visible.
  ''', '''
  `*[1, 2.5]` menyebarkan array menjadi argumen-argumen terpisah. Keyword yang salah ketik (`greet("x", titel: "Pak")`) me-raise `ArgumentError`, jadi argumen keyword lebih aman daripada daftar posisional yang panjang.

  ## Mengirim objek

  Ruby mengirim **referensi ke objek**: method bisa mengubah objek yang dilihat pemanggil (`cart << item`), tetapi memberi objek baru ke parameter hanya mengubah nama lokalnya. Method yang mengubah penerimanya biasanya diakhiri `!` (`sort!`, `upcase!`), konvensi yang membuat perubahan terlihat.
  '''),
  D('call-stack'),
  R('''
  def add_item!(cart, item)
    cart << item           # the caller sees this
  end

  def replace(cart)
    cart = ["new"]         # only the local name changes
    cart
  end

  cart = ["rice"]
  add_item!(cart, "tea")
  replace(cart)
  p cart

  def with_logging(label)
    puts "start #{label}"
    result = block_given? ? yield(label.length) : :no_block
    puts "end #{label}"
    result
  end

  p with_logging("report") { |n| n * 10 }
  p with_logging("plain")
  '''),
  M('''
  `yield` calls the block passed to the method, with arguments, and returns its value; `block_given?` checks whether there is one. This is how `each`, `map` and `File.open` are built.

  ## Recursion

  A method can call itself; every call has its own local variables on the call stack, and every recursive method needs a base case. Ruby has no tail-call optimisation by default, so very deep recursion raises `SystemStackError`; use a loop or an iterator for long chains.
  ''', '''
  `yield` memanggil blok yang dikirim ke method, beserta argumennya, dan mengembalikan nilainya; `block_given?` memeriksa apakah ada blok. Begitulah `each`, `map`, dan `File.open` dibangun.

  ## Rekursi

  Method bisa memanggil dirinya sendiri; setiap panggilan punya variabel lokalnya sendiri di call stack, dan setiap method rekursif butuh kasus dasar. Ruby tidak punya optimasi tail call secara bawaan, jadi rekursi yang sangat dalam me-raise `SystemStackError`; pakai loop atau iterator untuk rantai yang panjang.
  '''),
  R('''
  def factorial(n) = n <= 1 ? 1 : n * factorial(n - 1)

  def count_down(n)
    return "liftoff" if n.zero?

    "#{n} #{count_down(n - 1)}"
  end

  def sum_digits(n) = n < 10 ? n : n % 10 + sum_digits(n / 10)

  p factorial(5), factorial(25)
  puts count_down(3)
  p sum_digits(98_765)
  '''),
], [
  Q(('What does a Ruby method return without `return`?', 'Apa yang dikembalikan method Ruby tanpa `return`?'),
    [('The value of its last expression', 'Nilai ekspresi terakhirnya'), ('nil', 'nil'), ('true', 'true')], 0,
    ('return is for leaving early.', 'return untuk keluar lebih awal.')),
  Q(('How do you call `def greet(name, greeting: "Hi")` with another greeting?', 'Bagaimana memanggil `def greet(name, greeting: "Hi")` dengan sapaan lain?'),
    [('`greet("Sari", greeting: "Halo")`', '`greet("Sari", greeting: "Halo")`'), ('`greet("Sari", "Halo")`', '`greet("Sari", "Halo")`'), ('`greet(greeting = "Halo")`', '`greet(greeting = "Halo")`')], 0,
    ('Keyword arguments are passed by name.', 'Argumen keyword dikirim berdasarkan nama.')),
  Q(('What does `yield` do inside a method?', 'Apa yang dilakukan `yield` di dalam method?'),
    [('Calls the block passed to the method', 'Memanggil blok yang dikirim ke method'), ('Returns early', 'Keluar lebih awal'), ('Pauses a thread', 'Menjeda thread')], 0,
    ('block_given? checks for a block.', 'block_given? memeriksa adanya blok.')),
  Q(('By convention, what does a `!` at the end of a method name signal?', 'Menurut konvensi, apa yang ditandai `!` di akhir nama method?'),
    [('It changes its receiver or is the riskier version', 'Ia mengubah penerimanya atau versi yang lebih berisiko'), ('It returns a boolean', 'Ia mengembalikan boolean'), ('It is private', 'Ia privat')], 0,
    ('? marks yes/no methods.', '? menandai method ya/tidak.')),
])
