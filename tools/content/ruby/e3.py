import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'ruby'

exam(L, 'collections', [
  Q(('What does `[1, 2, 3].fetch(10)` do?', 'Apa yang dilakukan `[1, 2, 3].fetch(10)`?'),
    [('Raises IndexError', 'Me-raise IndexError'), ('Returns nil', 'Mengembalikan nil'), ('Returns 3', 'Mengembalikan 3')], 0,
    ('[10] would return nil.', '[10] akan mengembalikan nil.')),
  Q(('What does `[1, 2, 3, 4].rotate(1)` return?', 'Apa yang dikembalikan `[1, 2, 3, 4].rotate(1)`?'),
    [('[2, 3, 4, 1]', '[2, 3, 4, 1]'), ('[4, 1, 2, 3]', '[4, 1, 2, 3]'), ('[1, 2, 3, 4]', '[1, 2, 3, 4]')], 0,
    ('rotate(-1) goes the other way.', 'rotate(-1) bergerak ke arah sebaliknya.')),
  Q(('What does `[3, 1, 2].sort!` do?', 'Apa yang dilakukan `[3, 1, 2].sort!`?'),
    [('Sorts the array in place', 'Mengurutkan array di tempat'), ('Returns a sorted copy and keeps the original', 'Mengembalikan salinan terurut dan mempertahankan aslinya'), ('Raises', 'Me-raise')], 0,
    ('sort returns a copy.', 'sort mengembalikan salinan.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).
    '''),
    '''
    players = $stdin.each_line.map do |line|
      name, score = line.split
      [name, score.to_i]
    end
    @TODO@
    ''',
    '''
    players = $stdin.each_line.map do |line|
      name, score = line.split
      [name, score.to_i]
    end
    ranked = players.sort_by { |name, score| [-score, name] }
    rank = 0
    ranked.each_with_index do |(name, score), i|
      rank = i + 1 if i.zero? || score != ranked[i - 1][1]
      puts "#{rank}. #{name} #{score}"
    end
    ''',
    ct('collections', 0),
    ('''
    **Theory.** `sort_by` with the key `[-score, name]` compares arrays element by element: score from high to low (negated), then name. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

    **Practice.** `|(name, score), i|` unpacks each pair together with its index.
    ''', '''
    **Teori.** `sort_by` dengan key `[-score, name]` membandingkan array elemen demi elemen: skor dari tinggi ke rendah (dinegasikan), lalu nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

    **Praktik.** `|(name, score), i|` membongkar setiap pasangan bersama indeksnya.
    ''')),
  T(('Rotate and window', 'Rotasi dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.
    '''),
    '''
    nums = gets.split.map(&:to_i)
    k = gets.to_i
    @TODO@
    ''',
    '''
    nums = gets.split.map(&:to_i)
    k = gets.to_i
    puts nums.rotate(k).join(" ")
    puts nums.size < 3 ? "too short" : nums.each_cons(3).map(&:sum).max
    ''',
    ct('collections', 1),
    ('''
    **Theory.** `rotate(k)` returns a new array and handles any `k`, including values larger than the length, so `nums` itself is unchanged for the second part. `each_cons(3)` yields every run of three neighbours; summing each and taking `max` gives the best window.

    **Practice.** Knowing the built-in methods turns a sliding-window loop into one readable line; for very long lists the manual O(1)-per-step window is faster.
    ''', '''
    **Teori.** `rotate(k)` mengembalikan array baru dan menangani `k` berapa pun, termasuk yang lebih besar dari panjangnya, jadi `nums` sendiri tidak berubah untuk bagian kedua. `each_cons(3)` menghasilkan setiap deret tiga tetangga; menjumlahkan masing-masing lalu mengambil `max` memberi jendela terbaik.

    **Praktik.** Mengenal method bawaan mengubah loop jendela geser menjadi satu baris yang mudah dibaca; untuk list yang sangat panjang, jendela manual dengan O(1) per langkah lebih cepat.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `Hash.new(0)[:x]` return?', 'Apa yang dikembalikan `Hash.new(0)[:x]`?'),
    [('0', '0'), ('nil', 'nil'), ('KeyError', 'KeyError')], 0,
    ('The default does not store the key.', 'Nilai bawaan tidak menyimpan key-nya.')),
  Q(('What does `%w[a b a].tally` return?', 'Apa yang dikembalikan `%w[a b a].tally`?'),
    [('{"a" => 2, "b" => 1}', '{"a" => 2, "b" => 1}'), ('["a", "b"]', '["a", "b"]'), ('3', '3')], 0,
    ('group_by groups instead of counting.', 'group_by mengelompokkan alih-alih menghitung.')),
  Q(('What does `Set[1, 2] & Set[2, 3]` return?', 'Apa yang dikembalikan `Set[1, 2] & Set[2, 3]`?'),
    [('Set[2]', 'Set[2]'), ('Set[1, 2, 3]', 'Set[1, 2, 3]'), ('Set[1, 3]', 'Set[1, 3]')], 0,
    ('| is union, - is difference.', '| adalah gabungan, - adalah selisih.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.
    '''),
    '''
    text = $stdin.read
    @TODO@
    ''',
    '''
    text = $stdin.read
    counts = text.downcase.scan(/[a-z]+/).tally
    counts.sort_by { |word, n| [-n, word] }.first(3).each do |word, n|
      puts "#{word} #{n}"
    end
    ''',
    ct('maps-sets', 0),
    ('''
    **Theory.** `scan(/[a-z]+/)` returns every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `tally` turns the list into a hash of counts. `sort_by` with `[-n, word]` orders by count (high first) and then alphabetically, and `first(3)` takes at most three.

    **Practice.** Each step names one idea: find words, count them, order them, take three.
    ''', '''
    **Teori.** `scan(/[a-z]+/)` mengembalikan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `tally` mengubah list menjadi hash berisi hitungan. `sort_by` dengan `[-n, word]` mengurutkan berdasarkan jumlah (yang tinggi dulu) lalu menurut abjad, dan `first(3)` mengambil paling banyak tiga.

    **Praktik.** Setiap langkah menamai satu gagasan: temukan kata, hitung, urutkan, ambil tiga.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `Set`.
    ''', '''
    Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai `Set`.
    '''),
    '''
    require "set"

    a = Set.new(gets.to_s.split)
    b = Set.new(gets.to_s.split)
    @TODO@
    ''',
    '''
    require "set"

    def show(names) = names.empty? ? "-" : names.sort.join(", ")

    a = Set.new(gets.to_s.split)
    b = Set.new(gets.to_s.split)
    puts "both: #{show(a & b)}"
    puts "only A: #{show(a - b)}"
    puts "only B: #{show(b - a)}"
    ''',
    ct('maps-sets', 1),
    ('''
    **Theory.** A `Set` drops duplicates as it is built, so `x x y` becomes `{x, y}`. `&` and `-` return **new** sets and leave `a` and `b` unchanged, so all three lines can use the original sets. `gets.to_s` turns a missing line (`nil`) into an empty string.

    **Practice.** One `show` helper handles sorting, joining and the `-` case.
    ''', '''
    **Teori.** `Set` membuang duplikat saat dibangun, jadi `x x y` menjadi `{x, y}`. `&` dan `-` mengembalikan himpunan **baru** dan membiarkan `a` dan `b` tidak berubah, jadi ketiga baris bisa memakai himpunan aslinya. `gets.to_s` mengubah baris yang tidak ada (`nil`) menjadi string kosong.

    **Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-`.
    ''')),
])

exam(L, 'oop', [
  Q(('How do other objects read an instance variable `@balance`?', 'Bagaimana objek lain membaca variabel instance `@balance`?'),
    [('Through a method such as attr_reader :balance', 'Lewat method seperti attr_reader :balance'), ('Directly as obj.@balance', 'Langsung sebagai obj.@balance'), ('They cannot', 'Tidak bisa')], 0,
    ('Instance variables are always private.', 'Variabel instance selalu privat.')),
  Q(('What do you get by including Comparable and defining `<=>`?', 'Apa yang kamu dapat dengan meng-include Comparable dan mendefinisikan `<=>`?'),
    [('<, >, ==, between? and clamp', '<, >, ==, between?, dan clamp'), ('each and map', 'each dan map'), ('Nothing', 'Tidak ada')], 0,
    ('max and sort also work on lists of them.', 'max dan sort juga bekerja pada list berisi objek itu.')),
  Q(('What does `to_s` control?', 'Apa yang dikendalikan `to_s`?'),
    [('How puts and interpolation show the object', 'Bagaimana puts dan interpolasi menampilkan objek'), ('How it is compared', 'Bagaimana ia dibandingkan'), ('How it is copied', 'Bagaimana ia disalin')], 0,
    ('inspect is what p uses.', 'inspect yang dipakai p.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Write `class Account` with `attr_reader :owner, :balance`, an `initialize(owner)` that starts the balance at 0, `deposit(amount)` and `withdraw(amount)` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Tulis `class Account` dengan `attr_reader :owner, :balance`, `initialize(owner)` yang memulai saldo dari 0, `deposit(amount)`, dan `withdraw(amount)` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    '''
    class Account
      @TODO@
    end

    account = Account.new(gets.chomp)
    while (line = gets)
      command, amount = line.split
    end
    ''',
    '''
    class Account
      attr_reader :owner, :balance

      def initialize(owner)
        @owner = owner
        @balance = 0
      end

      def deposit(amount)
        @balance += amount
        true
      end

      def withdraw(amount)
        return false if amount > @balance

        @balance -= amount
        true
      end
    end

    account = Account.new(gets.chomp)
    while (line = gets)
      command, amount = line.split
      ok = command == "deposit" ? account.deposit(amount.to_i) : account.withdraw(amount.to_i)
      puts ok ? "ok #{account.balance}" : "error: insufficient funds (#{account.balance})"
    end
    puts "#{account.owner}: #{account.balance}"
    ''',
    ct('oop', 0),
    ('''
    **Theory.** `@balance` can only be changed by the class's own methods; `attr_reader` exposes it for reading but writes no setter. So the only way to lower the balance is `withdraw`, which refuses to go below zero. That is encapsulation.

    **Practice.** Returning `true`/`false` lets the caller decide what to print; the class never prints.
    ''', '''
    **Teori.** `@balance` hanya bisa diubah oleh method class itu sendiri; `attr_reader` membukanya untuk dibaca tetapi tidak menuliskan setter. Jadi satu-satunya cara menurunkan saldo adalah `withdraw`, yang menolak turun di bawah nol. Itulah enkapsulasi.

    **Praktik.** Mengembalikan `true`/`false` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak pernah mencetak.
    ''')),
  T(('Money type', 'Tipe uang'),
    ('''
    Write `class Money` holding rupiah as an Integer `amount` (frozen after creation), with `+`, `*` by an Integer, `<=>` plus `include Comparable`, and `to_s` returning `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.
    ''', '''
    Tulis `class Money` yang menyimpan rupiah sebagai Integer `amount` (dibekukan setelah dibuat), dengan `+`, `*` dengan Integer, `<=>` ditambah `include Comparable`, dan `to_s` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.
    '''),
    '''
    class Money
      attr_reader :amount

      def initialize(amount)
        @amount = amount
        freeze
      end
      @TODO@
    end

    lines = []
    while (line = gets)
      price, qty = line.split.map(&:to_i)
    end
    ''',
    '''
    class Money
      include Comparable
      attr_reader :amount

      def initialize(amount)
        @amount = amount
        freeze
      end

      def +(other) = Money.new(amount + other.amount)
      def *(n) = Money.new(amount * n)
      def <=>(other) = amount <=> other.amount
      def to_s = "Rp" + amount.to_s.reverse.scan(/\\d{1,3}/).join(".").reverse
    end

    lines = []
    while (line = gets)
      price, qty = line.split.map(&:to_i)
      unit = Money.new(price)
      total = unit * qty
      lines << total
      puts "#{qty} x #{unit} = #{total}"
    end
    puts "total #{lines.reduce(Money.new(0), :+)}"
    puts "max #{lines.max}"
    ''',
    ct('oop', 1),
    ('''
    **Theory.** Operators are methods, so `def +(other)` and `def *(n)` let `Money` values be added and multiplied; each returns a **new** frozen object. Defining `<=>` and including `Comparable` gives comparisons, and that is all `max` needs. `to_s` is what interpolation calls.

    **Practice.** `reduce(Money.new(0), :+)` sums the lines starting from zero, so an empty input would still print `Rp0`.
    ''', '''
    **Teori.** Operator adalah method, jadi `def +(other)` dan `def *(n)` membuat nilai `Money` bisa dijumlahkan dan dikalikan; masing-masing mengembalikan objek beku yang **baru**. Mendefinisikan `<=>` dan meng-include `Comparable` memberi perbandingan, dan hanya itu yang dibutuhkan `max`. `to_s` itulah yang dipanggil interpolasi.

    **Praktik.** `reduce(Money.new(0), :+)` menjumlahkan baris mulai dari nol, jadi input kosong tetap mencetak `Rp0`.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What makes an object usable where `area` is called, in Ruby?', 'Apa yang membuat sebuah objek bisa dipakai di tempat `area` dipanggil, di Ruby?'),
    [('Responding to area, whatever its class', 'Merespons area, apa pun class-nya'), ('Inheriting from Shape', 'Mewarisi Shape'), ('Declaring an interface', 'Mendeklarasikan interface')], 0,
    ('This is duck typing.', 'Inilah duck typing.')),
  Q(('What does a module do when a class `include`s it?', 'Apa yang dilakukan module ketika sebuah class meng-`include`-nya?'),
    [('Adds its methods to the class\'s instances', 'Menambahkan method-nya ke instance class itu'), ('Makes the class a module', 'Menjadikan class itu module'), ('Copies its constants only', 'Hanya menyalin konstantanya')], 0,
    ('The module joins the ancestors chain.', 'Module itu bergabung ke rantai ancestors.')),
  Q(('How do Ruby strings "Ada" and "ada" compare with `<=>`?', 'Bagaimana string Ruby "Ada" dan "ada" dibandingkan dengan `<=>`?'),
    [('By byte, so "ada" is larger', 'Berdasarkan byte, jadi "ada" lebih besar'), ('Equal, ignoring case', 'Sama, tanpa membedakan huruf'), ('By length', 'Berdasarkan panjang')], 0,
    ('casecmp ignores case.', 'casecmp mengabaikan huruf besar/kecil.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Write a module `Priced` with `line` returning `<label>: <price>` and a `price` that raises `NotImplementedError`. Include it in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in an array, print each `line`, then `total <sum>`.
    ''', '''
    Tulis module `Priced` dengan `line` yang mengembalikan `<label>: <harga>` dan `price` yang me-raise `NotImplementedError`. Include module itu di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di array, cetak setiap `line`, lalu `total <jumlah>`.
    '''),
    '''
    module Priced
      @TODO@
    end

    items = []
    while (line = gets)
      kind, *rest = line.split
    end
    ''',
    '''
    module Priced
      def price = raise(NotImplementedError, "#{self.class} must define price")
      def line = "#{label}: #{price}"
    end

    class Food
      include Priced
      attr_reader :label, :price

      def initialize(name, cost)
        @label = name
        @price = cost
      end
    end

    class Ticket
      include Priced

      def initialize(event, seats, each)
        @event = event
        @seats = seats
        @each = each
      end

      def label = "#{@event} x#{@seats}"
      def price = @seats * @each
    end

    items = []
    while (line = gets)
      kind, *rest = line.split
      items << (kind == "food" ? Food.new(rest[0], rest[1].to_i) : Ticket.new(rest[0], rest[1].to_i, rest[2].to_i))
    end
    items.each { |item| puts item.line }
    puts "total #{items.sum(&:price)}"
    ''',
    ct('interfaces', 0),
    ('''
    **Theory.** The module states the contract (`price` must exist) and shares `line`, written only in terms of `label` and `price`. `Food` gets its `label` and `price` from `attr_reader`, `Ticket` computes them, and both work with `line` and `sum(&:price)` without a common parent class.

    **Practice.** `kind, *rest = line.split` takes the first word and collects the rest into an array.
    ''', '''
    **Teori.** Module itu menyatakan kontraknya (`price` wajib ada) dan membagikan `line`, yang hanya ditulis dengan `label` dan `price`. `Food` mendapat `label` dan `price` dari `attr_reader`, `Ticket` menghitungnya, dan keduanya bekerja dengan `line` dan `sum(&:price)` tanpa class induk bersama.

    **Praktik.** `kind, *rest = line.split` mengambil kata pertama dan mengumpulkan sisanya ke dalam array.
    ''')),
  T(('Largest of any type', 'Terbesar dari tipe apa pun'),
    ('''
    Write `def largest(items)` returning the largest element compared with `<=>` (the first one on ties), or `nil` for an empty array, without using `max`. The input has three lines: integers, then decimals, then words (any may be empty). Convert the first line with `Integer` and the second with `Float`, keep the words as strings, and print `largest: <value>` or `largest: none` for each line.
    ''', '''
    Tulis `def largest(items)` yang mengembalikan elemen terbesar yang dibandingkan dengan `<=>` (yang pertama jika seri), atau `nil` untuk array kosong, tanpa memakai `max`. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Ubah baris pertama dengan `Integer` dan baris kedua dengan `Float`, biarkan kata tetap string, lalu cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.
    '''),
    '''
    def largest(items)
      @TODO@
      nil
    end

    lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
    ''',
    '''
    def largest(items)
      items.reduce { |best, x| (x <=> best).positive? ? x : best }
    end

    lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
    lines.each do |items|
      best = largest(items)
      puts "largest: #{best.nil? ? 'none' : best}"
    end
    ''',
    ct('interfaces', 1),
    ('''
    **Theory.** Ruby needs no generics: `largest` works for any objects that understand `<=>`, which Integers, Floats and Strings all do. Strings compare byte by byte, so `ada` is larger than `Ada`. `reduce` without a start value uses the first element and returns `nil` for an empty array; replacing only when `<=>` is positive keeps the first element on ties.

    **Practice.** `_1` is the implicit first block parameter, handy in very short blocks.
    ''', '''
    **Teori.** Ruby tidak butuh generik: `largest` bekerja untuk objek apa pun yang memahami `<=>`, dan Integer, Float, serta String semuanya memahaminya. String dibandingkan byte demi byte, jadi `ada` lebih besar daripada `Ada`. `reduce` tanpa nilai awal memakai elemen pertama dan mengembalikan `nil` untuk array kosong; mengganti hanya ketika `<=>` positif mempertahankan elemen pertama jika seri.

    **Praktik.** `_1` adalah parameter blok pertama yang implisit, praktis untuk blok yang sangat pendek.
    ''')),
])
