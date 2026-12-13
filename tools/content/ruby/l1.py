import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'ruby'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What Ruby is for, puts, print and p, string interpolation, syntax errors, and exceptions that stop a program.',
   'Untuk apa Ruby dibuat, puts, print, dan p, interpolasi string, syntax error, dan exception yang menghentikan program.'),
  15, [
  M('''
  ## What Ruby is

  Ruby is a dynamically typed, object-oriented language designed to make programmers happy: code reads close to English and small programs stay small. It powers Ruby on Rails (GitHub, Shopify and Basecamp started with it), scripts and command-line tools, and test tools such as RSpec. In Ruby **everything is an object**, even numbers and `nil`, so every value has methods.

  On this page your code runs on **Ruby 3.4 compiled to WebAssembly** (ruby.wasm), the same interpreter you would run with `ruby main.rb`. Threads are not available in the browser; the concurrency lesson points that out.
  ''', '''
  ## Apa itu Ruby

  Ruby adalah bahasa berorientasi objek bertipe dinamis yang dirancang agar programmer senang: kodenya terbaca mendekati bahasa Inggris dan program kecil tetap kecil. Ruby menggerakkan Ruby on Rails (GitHub, Shopify, dan Basecamp bermula dengannya), skrip dan perkakas baris perintah, serta perkakas tes seperti RSpec. Di Ruby **semuanya adalah objek**, bahkan bilangan dan `nil`, jadi setiap nilai punya method.

  Di halaman ini kodemu berjalan di **Ruby 3.4 yang dikompilasi ke WebAssembly** (ruby.wasm), interpreter yang sama dengan yang kamu jalankan dengan `ruby main.rb`. Thread tidak tersedia di browser; pelajaran konkurensi menunjukkan hal itu.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  `puts` prints values, each followed by a newline; `print` prints without one; `p` prints a value the way you would write it in code (strings with quotes), which is handy for debugging. Strings in double quotes understand `\\n` and **interpolation**: `#{expression}` is evaluated and inserted. There are no semicolons and no `main` function: the file runs from top to bottom. Parentheses around method arguments are optional.
  ''', '''
  ## Program pertamamu

  `puts` mencetak nilai, masing-masing diikuti baris baru; `print` mencetak tanpa baris baru; `p` mencetak nilai sebagaimana kamu menulisnya di kode (string dengan tanda kutip), yang berguna untuk debugging. String bertanda kutip ganda memahami `\\n` dan **interpolasi**: `#{ekspresi}` dievaluasi lalu disisipkan. Tidak ada titik koma dan tidak ada fungsi `main`: file berjalan dari atas ke bawah. Tanda kurung di sekitar argumen method bersifat opsional.
  '''),
  R('''
  puts "hello what can we build now?"
  year = 2026
  puts "20 lessons in #{year}"
  puts 'single quotes keep #{year} as text'
  print "no newline, "
  puts "then one"
  p "p shows quotes", 42
  puts 3.even?, 10.to_s.length
  '''),
  M('''
  `3.even?` calls a method on the number 3: methods ending in `?` answer yes or no by convention. `puts` with several arguments prints each on its own line.

  ## Comments and syntax errors

  `#` starts a comment that runs to the end of the line; `=begin … =end` at the start of lines comments out a block. Before running, Ruby **parses** the whole file; a syntax mistake stops it with a *syntax error* that names the file and line, and nothing runs.
  ''', '''
  `3.even?` memanggil method pada bilangan 3: method yang diakhiri `?` menjawab ya atau tidak menurut konvensi. `puts` dengan beberapa argumen mencetak masing-masing di barisnya sendiri.

  ## Komentar dan syntax error

  `#` memulai komentar yang berlaku sampai akhir baris; `=begin … =end` di awal baris menjadikan satu blok sebagai komentar. Sebelum berjalan, Ruby **mem-parse** seluruh file; kesalahan sintaks menghentikannya dengan *syntax error* yang menyebut file dan barisnya, dan tidak ada yang berjalan.
  '''),
  R('''
  # Adds 11% tax to a price in rupiah.
  def with_tax(price)
    price + price * 11 / 100
  end

  puts "start"
  puts with_tax(12500)
  if with_tax(100) > 100
    puts "taxed"
  '''),
  M('''
  The `if` has no matching `end`, so Ruby reaches the end of the file still expecting one. Blocks in Ruby (`def`, `if`, `do`, `class`) close with `end`; an editor that indents automatically makes a missing `end` easy to spot.

  ## Exceptions

  Other mistakes only appear while the program runs: dividing by zero, calling a method that does not exist on a value, converting text that is not a number. Ruby **raises an exception**. If nothing rescues it (lesson 13), the program stops and prints the exception's message, class and where it happened. Output printed before that point stays.
  ''', '''
  `if` itu tidak punya pasangan `end`, jadi Ruby mencapai akhir file sambil masih menunggunya. Blok di Ruby (`def`, `if`, `do`, `class`) ditutup dengan `end`; editor yang membuat indentasi otomatis membuat `end` yang hilang mudah terlihat.

  ## Exception

  Kesalahan lain baru muncul ketika program berjalan: membagi dengan nol, memanggil method yang tidak ada pada sebuah nilai, mengubah teks yang bukan bilangan. Ruby **me-raise exception**. Jika tidak ada yang me-rescue-nya (pelajaran 13), program berhenti dan mencetak pesan exception, class-nya, dan di mana terjadinya. Output yang sudah tercetak sebelum titik itu tetap ada.
  '''),
  R('''
  prices = [12500, 5000, 0]
  prices.each do |p|
    puts "per item: #{100000 / p}"
  end
  puts "never printed"
  '''),
  M('''
  The first two lines are printed, then `100000 / 0` raises `ZeroDivisionError` and the program stops. The class name in parentheses is what you would rescue.

  ## How to read this course

  Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.
  ''', '''
  Dua baris pertama tercetak, lalu `100000 / 0` me-raise `ZeroDivisionError` dan program berhenti. Nama class di dalam kurung itulah yang akan kamu rescue.

  ## Cara membaca kursus ini

  Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.
  '''),
], [
  Q(('What does `puts "Total: #{2 + 3}"` print?', 'Apa yang dicetak `puts "Total: #{2 + 3}"`?'),
    [('`Total: 5`', '`Total: 5`'), ('`Total: #{2 + 3}`', '`Total: #{2 + 3}`'), ('An error', 'Error')], 0,
    ('Single quotes would print it literally.', 'Kutip tunggal akan mencetaknya apa adanya.')),
  Q(('What is the difference between `puts "hi"` and `p "hi"`?', 'Apa beda `puts "hi"` dan `p "hi"`?'),
    [('p shows the quotes, as in code', 'p menampilkan tanda kutip, seperti di kode'), ('None', 'Tidak ada'), ('p prints nothing', 'p tidak mencetak apa pun')], 0,
    ('p is for debugging.', 'p untuk debugging.')),
  Q(('How does Ruby close an `if`, `def` or `class` block?', 'Bagaimana Ruby menutup blok `if`, `def`, atau `class`?'),
    [('With `end`', 'Dengan `end`'), ('With `}`', 'Dengan `}`'), ('By indentation', 'Dengan indentasi')], 0,
    ('Braces are used for short blocks: { |x| … }.', 'Kurung kurawal dipakai untuk blok pendek: { |x| … }.')),
  Q(('What happens when an exception is raised and nothing rescues it?', 'Apa yang terjadi ketika exception di-raise dan tidak ada yang me-rescue-nya?'),
    [('The program stops and prints the message and class', 'Program berhenti dan mencetak pesan serta class-nya'), ('Ruby skips the line', 'Ruby melewati baris itu'), ('It returns nil', 'Ia mengembalikan nil')], 0,
    ('Lesson 13 shows begin and rescue.', 'Pelajaran 13 menunjukkan begin dan rescue.')),
])

lesson(L, 'variables', ('Variables and types', 'Variabel dan tipe'),
  ('Variables and naming, Integer, Float, String, Symbol, true, false and nil, everything as an object with .class, constants, frozen strings, and converting with to_i, Integer() and Float().',
   'Variabel dan penamaan, Integer, Float, String, Symbol, true, false, dan nil, semuanya objek dengan .class, konstanta, string beku, dan konversi dengan to_i, Integer(), dan Float().'),
  20, [
  M('''
  ## Variables

  A variable is created by assigning to it: `count = 3`. Names are `snake_case`. Ruby is **dynamically typed**: a variable can hold any object, and the object knows its class, which `.class` reports. Integers have no size limit, floats are double precision, and `nil` means "no value". Only `false` and `nil` are falsy; `0` and `""` are truthy, unlike many languages.
  ''', '''
  ## Variabel

  Variabel dibuat dengan memberinya nilai: `count = 3`. Nama memakai `snake_case`. Ruby **bertipe dinamis**: variabel bisa memegang objek apa pun, dan objek itu tahu class-nya, yang dilaporkan `.class`. Integer tidak punya batas ukuran, float berpresisi ganda, dan `nil` berarti "tidak ada nilai". Hanya `false` dan `nil` yang falsy; `0` dan `""` bernilai truthy, tidak seperti banyak bahasa lain.
  '''),
  R('''
  count = 3
  price = 12_500.50
  name = "Sari"
  active = true
  nothing = nil
  status = :paid
  [count, price, name, active, nothing, status].each { |v| puts "#{v.inspect} is #{v.class}" }

  big = 2**100
  puts big, big.class
  puts "0 is truthy" if 0
  puts "nil.to_a gives #{nil.to_a.inspect}"
  '''),
  M('''
  `:paid` is a **Symbol**: an immutable, unique name, used for hash keys and fixed options. `2**100` is still an exact `Integer`: Ruby switches to big numbers automatically.

  ## Constants and frozen objects

  A name starting with a capital letter is a **constant**: `TAX_RATE = 0.11`. Reassigning one only prints a warning, so constants are a convention more than a lock. `.freeze` makes an object immutable; changing a frozen object raises `FrozenError`. A magic comment `# frozen_string_literal: true` at the top freezes every string literal in the file, which many projects use.
  ''', '''
  `:paid` adalah **Symbol**: nama yang immutable dan unik, dipakai untuk key hash dan opsi yang tetap. `2**100` tetap `Integer` yang tepat: Ruby beralih ke bilangan besar secara otomatis.

  ## Konstanta dan objek beku

  Nama yang diawali huruf kapital adalah **konstanta**: `TAX_RATE = 0.11`. Memberinya nilai baru hanya mencetak warning, jadi konstanta lebih merupakan konvensi daripada kunci. `.freeze` membuat objek immutable; mengubah objek yang beku me-raise `FrozenError`. Komentar ajaib `# frozen_string_literal: true` di bagian atas membekukan setiap literal string di file itu, yang dipakai banyak proyek.
  '''),
  R('''
  TAX_RATE = 0.11
  SHOP = "Warung Sari".freeze
  subtotal = 40_000
  puts "#{SHOP}: tax #{subtotal * TAX_RATE}"
  puts SHOP.frozen?, Float::INFINITY, Integer.sqrt(50)

  SHOP << "!"
  '''),
  M('''
  ## Converting values

  Ruby never converts types silently: `"5" + 3` raises a `TypeError`. You convert explicitly. `to_i`, `to_f` and `to_s` are forgiving: `"42abc".to_i` is `42` and `"abc".to_i` is `0`. `Integer("42")` and `Float("3.5")` are strict and raise `ArgumentError` for bad text; `Integer("x", exception: false)` returns `nil` instead.
  ''', '''
  ## Mengubah nilai

  Ruby tidak pernah mengubah tipe diam-diam: `"5" + 3` me-raise `TypeError`. Kamu mengubahnya secara eksplisit. `to_i`, `to_f`, dan `to_s` bersifat pemaaf: `"42abc".to_i` bernilai `42` dan `"abc".to_i` bernilai `0`. `Integer("42")` dan `Float("3.5")` bersifat ketat dan me-raise `ArgumentError` untuk teks yang buruk; `Integer("x", exception: false)` justru mengembalikan `nil`.
  '''),
  R('''
  p "42abc".to_i, "abc".to_i, "3.7".to_f, 99.to_s, 7.9.to_i, 7.9.round, 7.5.round, 6.5.round
  p Integer("42"), Integer("x", exception: false), Float("1e3")
  p "5" + 3.to_s, "5".to_i + 3
  p 7 / 2, 7 / 2.0, 7.fdiv(2)
  Integer("12abc")
  '''),
  M('''
  `7.5.round` and `6.5.round` both round **away from zero** (to 8 and 7). `7 / 2` is integer division (3) because both sides are integers; one float makes the result a float. The last line shows the strict converter refusing bad input, which is what you want when reading user data.
  ''', '''
  `7.5.round` dan `6.5.round` sama-sama membulatkan **menjauhi nol** (menjadi 8 dan 7). `7 / 2` adalah pembagian bilangan bulat (3) karena kedua sisinya bilangan bulat; satu float membuat hasilnya float. Baris terakhir menunjukkan pengubah yang ketat menolak input buruk, persis yang kamu inginkan ketika membaca data pengguna.
  '''),
], [
  Q(('Which values are falsy in Ruby?', 'Nilai mana yang falsy di Ruby?'),
    [('Only false and nil', 'Hanya false dan nil'), ('false, nil, 0 and ""', 'false, nil, 0, dan ""'), ('Only false', 'Hanya false')], 0,
    ('0 and "" are truthy.', '0 dan "" bernilai truthy.')),
  Q(('What does `"5" + 3` do?', 'Apa yang dilakukan `"5" + 3`?'),
    [('Raises a TypeError', 'Me-raise TypeError'), ('Returns 8', 'Mengembalikan 8'), ('Returns "53"', 'Mengembalikan "53"')], 0,
    ('Convert explicitly with to_i or to_s.', 'Ubah secara eksplisit dengan to_i atau to_s.')),
  Q(('What is `"abc".to_i`?', 'Berapa `"abc".to_i`?'),
    [('0', '0'), ('nil', 'nil'), ('An ArgumentError', 'ArgumentError')], 0,
    ('Integer("abc") would raise.', 'Integer("abc") akan me-raise.')),
  Q(('What makes a name a constant in Ruby?', 'Apa yang menjadikan sebuah nama konstanta di Ruby?'),
    [('Starting with a capital letter', 'Diawali huruf kapital'), ('The const keyword', 'Kata kunci const'), ('Calling freeze', 'Memanggil freeze')], 0,
    ('freeze makes an object immutable, a different thing.', 'freeze membuat objek immutable, hal yang berbeda.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Integer and float arithmetic, / and % with negatives, divmod and **, comparison and <=>, == versus equal?, logical operators, ||=, the safe navigation operator &., and ranges.',
   'Aritmetika integer dan float, / dan % dengan bilangan negatif, divmod dan **, perbandingan dan <=>, == dibanding equal?, operator logika, ||=, operator safe navigation &., dan range.'),
  20, [
  M('''
  ## Arithmetic

  Operators are methods: `2 + 3` calls `+` on 2. With two integers, `/` is integer division that rounds **down** (towards negative infinity), and `%` has the sign of the right-hand side, so `-7 / 2` is `-4` and `-7 % 2` is `1`. `divmod` returns both at once, `**` is power, and floats follow the usual IEEE rules.
  ''', '''
  ## Aritmetika

  Operator adalah method: `2 + 3` memanggil `+` pada 2. Dengan dua bilangan bulat, `/` adalah pembagian bilangan bulat yang membulatkan **ke bawah** (ke arah minus tak hingga), dan `%` mengikuti tanda sisi kanan, jadi `-7 / 2` adalah `-4` dan `-7 % 2` adalah `1`. `divmod` mengembalikan keduanya sekaligus, `**` adalah pangkat, dan float mengikuti aturan IEEE biasa.
  '''),
  R('''
  puts 7 + 2, 7 - 2, 7 * 2
  p 7 / 2, -7 / 2, 7 % 3, -7 % 3, 7.divmod(2), 2**10, 2**-1
  p 7.0 / 2, 0.1 + 0.2, (0.1 + 0.2 - 0.3).abs < 1e-9, 1 / 0.0
  seconds = 3725
  hours, rest = seconds.divmod(3600)
  minutes, secs = rest.divmod(60)
  puts format("%d:%02d:%02d", hours, minutes, secs)
  '''),
  M('''
  `2**-1` gives the exact fraction `(1/2)`, a `Rational`. `hours, rest = seconds.divmod(3600)` assigns two variables from the returned array. Ruby's floor-division rule differs from C, Java and Go (which truncate), so `-7 / 2` is a classic porting bug.

  ## Comparison

  `==` compares values (`1 == 1.0` is true), `eql?` also compares types, and `equal?` is true only for the very same object. `<=>` (the spaceship) returns -1, 0 or 1, and any class that defines it and includes `Comparable` gets `<`, `>`, `between?` and `clamp` for free.
  ''', '''
  `2**-1` memberi pecahan tepat `(1/2)`, sebuah `Rational`. `hours, rest = seconds.divmod(3600)` mengisi dua variabel dari array yang dikembalikan. Aturan pembagian ke bawah milik Ruby berbeda dari C, Java, dan Go (yang memotong), jadi `-7 / 2` adalah bug klasik ketika memindahkan kode.

  ## Perbandingan

  `==` membandingkan nilai (`1 == 1.0` bernilai true), `eql?` juga membandingkan tipe, dan `equal?` bernilai true hanya untuk objek yang persis sama. `<=>` (spaceship) mengembalikan -1, 0, atau 1, dan setiap class yang mendefinisikannya lalu meng-include `Comparable` mendapat `<`, `>`, `between?`, dan `clamp` secara cuma-cuma.
  '''),
  R('''
  p 1 == 1.0, 1.eql?(1.0), "a" == "a", "a".equal?("a")
  s = "same"
  t = s
  p s.equal?(t)
  p 1 <=> 2, "b" <=> "a", [1, 2] <=> [1, 3]
  p 5.between?(1, 10), 15.clamp(0, 10)
  age = 20
  member = false
  p age >= 18 && !member, age < 13 || member
  '''),
  M('''
  ## nil handling and ranges

  `a || b` returns `a` if it is truthy, otherwise `b`, so `name || "guest"` supplies a default and `x ||= 5` assigns only when `x` is `nil` or `false`. `obj&.method` (safe navigation) returns `nil` instead of failing when `obj` is `nil`. `1..5` is a range including 5, `1...5` excludes it; ranges work in loops, `include?`, slicing and `case`.
  ''', '''
  ## Menangani nil dan range

  `a || b` mengembalikan `a` jika truthy, selain itu `b`, jadi `name || "guest"` memberi nilai bawaan dan `x ||= 5` hanya memberi nilai ketika `x` bernilai `nil` atau `false`. `obj&.method` (safe navigation) mengembalikan `nil` alih-alih gagal ketika `obj` bernilai `nil`. `1..5` adalah range yang mencakup 5, `1...5` tidak mencakupnya; range bekerja di loop, `include?`, slicing, dan `case`.
  '''),
  R('''
  settings = { theme: "dark" }
  theme = settings[:theme] || "light"
  lang = settings[:lang] || "id"
  settings[:lang] ||= "en"
  puts "#{theme} #{lang} #{settings[:lang]}"

  user = nil
  p user&.upcase, "sari"&.upcase
  stock = 0
  puts stock.positive? ? "in stock" : "sold out"

  p (1..5).to_a, (1...5).to_a, (1..10).step(3).to_a, (1..5).include?(5), ("a".."e").to_a.join
  total = 10_000
  total += 2_500
  total *= 2
  puts total
  '''),
], [
  Q(('What is `-7 / 2` in Ruby?', 'Berapa `-7 / 2` di Ruby?'),
    [('-4', '-4'), ('-3', '-3'), ('-3.5', '-3.5')], 0,
    ('Integer division rounds down.', 'Pembagian bilangan bulat membulatkan ke bawah.')),
  Q(('What does `x ||= 5` do when x is 0?', 'Apa yang dilakukan `x ||= 5` ketika x bernilai 0?'),
    [('Nothing, 0 is truthy', 'Tidak ada, 0 bernilai truthy'), ('Sets x to 5', 'Mengisi x dengan 5'), ('Raises an error', 'Me-raise error')], 0,
    ('Only nil and false trigger it.', 'Hanya nil dan false yang memicunya.')),
  Q(('What does `user&.name` return when user is nil?', 'Apa yang dikembalikan `user&.name` ketika user bernilai nil?'),
    [('nil', 'nil'), ('NoMethodError', 'NoMethodError'), ('""', '""')], 0,
    ('Without &. it would raise NoMethodError.', 'Tanpa &. ia akan me-raise NoMethodError.')),
  Q(('Which range excludes its end?', 'Range mana yang tidak mencakup ujungnya?'),
    [('`1...5`', '`1...5`'), ('`1..5`', '`1..5`'), ('Both', 'Keduanya')], 0,
    ('Three dots exclude.', 'Tiga titik tidak mencakup.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Single and double quotes, interpolation, heredocs, string methods with ! and ?, split and join, format, mutable strings and frozen literals, and Unicode-aware text.',
   'Kutip tunggal dan ganda, interpolasi, heredoc, method string dengan ! dan ?, split dan join, format, string yang bisa diubah dan literal beku, serta teks yang memahami Unicode.'),
  25, [
  M('''
  ## Writing strings

  Single quotes take text literally; double quotes understand escapes and `#{…}` interpolation. A **heredoc** writes multi-line text; `<<~TXT` removes the common indentation so it can follow the code. `%w[a b c]` is a short way to write an array of words.
  ''', '''
  ## Menulis string

  Kutip tunggal mengambil teks apa adanya; kutip ganda memahami escape dan interpolasi `#{…}`. **Heredoc** menulis teks banyak baris; `<<~TXT` membuang indentasi yang sama sehingga bisa mengikuti kodenya. `%w[a b c]` adalah cara singkat menulis array berisi kata.
  '''),
  R('''
  user = { name: "Sari", city: "Bandung" }
  items = 3
  puts 'literal: #{items}\\n'
  puts "#{user[:name]} from #{user[:city]} has #{items} items"
  total = 37_500
  puts <<~TXT
    Receipt for #{user[:name]}
      Items: #{items}
    Total: Rp#{total}
  TXT
  p %w[rice eggs tea]
  '''),
  M('''
  ## String methods

  Strings come with many methods. Most return a **new** string; versions ending in `!` change the string in place, and methods ending in `?` answer yes or no. Indexing accepts negative positions and ranges: `s[0]`, `s[-1]`, `s[0, 4]`, `s[0..3]`. `split` and `join` convert between strings and arrays.
  ''', '''
  ## Method string

  String punya banyak method. Kebanyakan mengembalikan string **baru**; versi yang diakhiri `!` mengubah string di tempat, dan method yang diakhiri `?` menjawab ya atau tidak. Indeks menerima posisi negatif dan range: `s[0]`, `s[-1]`, `s[0, 4]`, `s[0..3]`. `split` dan `join` mengubah antara string dan array.
  '''),
  R('''
  s = "  budi santoso  "
  name = s.strip
  p s.length, name.length, name.upcase, name.capitalize, name.split.map(&:capitalize).join(" ")
  p name.include?("san"), name.start_with?("budi"), name.index("x"), name.index("san")
  p name[0], name[-1], name[0, 4], name[5..], name.reverse, name.sub("budi", "Budi"), "-" * 5

  csv = "rice,eggs,,tea"
  parts = csv.split(",")
  p parts, parts.reject(&:empty?).join(" | ")

  word = +"kopi"   # + gives a mutable copy
  word.upcase!
  word << " susu"
  p word
  '''),
  M('''
  `split` with no argument splits on any run of whitespace. `map(&:capitalize)` calls `capitalize` on each element (lesson 16). The `+"kopi"` gives a string that may be changed in place; Ruby 3.4 warns when a plain string literal is mutated, and with `# frozen_string_literal: true` it raises.

  ## Formatting and Unicode

  `format` (also `%` on a string) builds formatted text: `%d`, `%.2f`, `%5s` right-aligned, `%-5s` left-aligned, `%05d` zero-padded. `ljust`, `rjust` and `center` pad strings. Ruby strings are Unicode-aware: `length` counts characters, `bytesize` counts bytes, and `upcase` handles letters such as `é`.
  ''', '''
  `split` tanpa argumen memecah pada deretan spasi apa pun. `map(&:capitalize)` memanggil `capitalize` pada setiap elemen (pelajaran 16). `+"kopi"` memberi string yang boleh diubah di tempat; Ruby 3.4 memberi warning ketika literal string biasa diubah, dan dengan `# frozen_string_literal: true` ia me-raise error.

  ## Format dan Unicode

  `format` (juga `%` pada string) membangun teks berformat: `%d`, `%.2f`, `%5s` rata kanan, `%-5s` rata kiri, `%05d` diisi nol. `ljust`, `rjust`, dan `center` menambah spasi pada string. String Ruby memahami Unicode: `length` menghitung karakter, `bytesize` menghitung byte, dan `upcase` menangani huruf seperti `é`.
  '''),
  R('''
  item = "Kopi"
  price = 18_500
  puts format("[%-8s][%8s][%05d][%.2f]", item, item, 42, 3.14159)
  puts "%s x%d = Rp%s" % [item, 3, (price * 3).to_s.reverse.scan(/\\d{1,3}/).join(".").reverse]
  puts item.ljust(8, ".") + "|" + item.rjust(8) + "|" + item.center(10, "*")

  city = "Café Medan"
  p city.length, city.bytesize, city.upcase, city[0, 4], city.chars.first(4)
  '''),
  M('''
  Ruby has no built-in thousands separator, so the second line reverses the digits, groups them in threes and reverses back; Rails adds `number_with_delimiter` for this.
  ''', '''
  Ruby tidak punya pemisah ribuan bawaan, jadi baris kedua membalik digitnya, mengelompokkannya per tiga, lalu membaliknya kembali; Rails menambahkan `number_with_delimiter` untuk ini.
  '''),
], [
  Q(('What does `puts \'#{1 + 1}\'` print?', 'Apa yang dicetak `puts \'#{1 + 1}\'`?'),
    [('`#{1 + 1}`', '`#{1 + 1}`'), ('`2`', '`2`'), ('An error', 'Error')], 0,
    ('Single quotes do not interpolate.', 'Kutip tunggal tidak menyisipkan.')),
  Q(('What is the difference between `upcase` and `upcase!`?', 'Apa beda `upcase` dan `upcase!`?'),
    [('upcase! changes the string in place', 'upcase! mengubah string di tempat'), ('None', 'Tidak ada'), ('upcase! raises on lower case', 'upcase! me-raise pada huruf kecil')], 0,
    ('upcase returns a new string.', 'upcase mengembalikan string baru.')),
  Q(('What does `"a,b,,c".split(",")` return?', 'Apa yang dikembalikan `"a,b,,c".split(",")`?'),
    [('["a", "b", "", "c"]', '["a", "b", "", "c"]'), ('["a", "b", "c"]', '["a", "b", "c"]'), ('"a b c"', '"a b c"')], 0,
    ('reject(&:empty?) removes the empty item.', 'reject(&:empty?) membuang item kosong.')),
  Q(('What is `"Café".length`?', 'Berapa `"Café".length`?'),
    [('4', '4'), ('5', '5'), ('3', '3')], 0,
    ('bytesize would be 5.', 'bytesize akan bernilai 5.')),
])
