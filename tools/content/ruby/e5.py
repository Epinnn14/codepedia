import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'ruby'

exam(L, 'memory', [
  Q(('After `b = a` (an array), what does `b = [0]` change?', 'Setelah `b = a` (sebuah array), apa yang diubah `b = [0]`?'),
    [('Only what the name b refers to', 'Hanya apa yang dirujuk nama b'), ('The array a refers to', 'Array yang dirujuk a'), ('Both', 'Keduanya')], 0,
    ('b << 0 would change the shared array.', 'b << 0 akan mengubah array bersama itu.')),
  Q(('What does `a.equal?(b)` test?', 'Apa yang diuji `a.equal?(b)`?'),
    [('Whether a and b are the very same object', 'Apakah a dan b adalah objek yang persis sama'), ('Whether their values are equal', 'Apakah nilainya sama'), ('Whether they have the same class', 'Apakah class-nya sama')], 0,
    ('== compares values.', '== membandingkan nilai.')),
  Q(('When does Ruby free an object\'s memory?', 'Kapan Ruby membebaskan memori sebuah objek?'),
    [('When the garbage collector finds nothing refers to it', 'Ketika garbage collector menemukan tidak ada yang merujuknya'), ('When you call free', 'Ketika kamu memanggil free'), ('At the end of each method', 'Di akhir setiap method')], 0,
    ('A growing cache keeps objects alive.', 'Cache yang terus membesar membuat objek tetap hidup.')),
], [
  T(('Linked stack', 'Stack berantai'),
    ('''
    Implement a stack of integers as a linked list: `Node = Data.define(:value, :below)` (immutable nodes) and `class LinkedStack` holding the top node and a size. Provide `push(v)`, `pop` and `peek` (both return `nil` when empty) and `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. Do not use an Array for the stack.
    ''', '''
    Implementasikan stack berisi bilangan bulat sebagai linked list: `Node = Data.define(:value, :below)` (node yang immutable) dan `class LinkedStack` yang memegang node teratas dan ukurannya. Sediakan `push(v)`, `pop` dan `peek` (keduanya mengembalikan `nil` jika kosong), serta `size`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Jangan memakai Array untuk stack-nya.
    '''),
    '''
    Node = Data.define(:value, :below)

    class LinkedStack
      @TODO@
    end

    stack = LinkedStack.new
    while (line = gets)
      command, n = line.split
    end
    puts "left #{stack.size}"
    ''',
    '''
    Node = Data.define(:value, :below)

    class LinkedStack
      attr_reader :size

      def initialize
        @top = nil
        @size = 0
      end

      def push(v)
        @top = Node.new(v, @top)
        @size += 1
      end

      def pop
        return nil unless @top

        value = @top.value
        @top = @top.below
        @size -= 1
        value
      end

      def peek = @top&.value
    end

    stack = LinkedStack.new
    while (line = gets)
      command, n = line.split
      case command
      when "push" then stack.push(n.to_i)
      when "pop" then puts((v = stack.pop) ? "popped #{v}" : "empty")
      else puts((v = stack.peek) ? "peeked #{v}" : "empty")
      end
    end
    puts "left #{stack.size}"
    ''',
    ct('memory', 0),
    ('''
    **Theory.** Each `Node` refers to the node below it, so the stack is a chain of objects. `push` creates a node pointing at the old top; `pop` moves `@top` to `@top.below`. The popped node is no longer referenced, so the garbage collector reclaims it later; nodes never change, only `@top` does.

    **Practice.** `@top&.value` returns `nil` for an empty stack without an `if`, and `nil` is falsy for the caller's check.
    ''', '''
    **Teori.** Setiap `Node` merujuk ke node di bawahnya, jadi stack-nya adalah rantai objek. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `@top` ke `@top.below`. Node yang di-pop tidak dirujuk lagi, jadi garbage collector mengambilnya kembali nanti; node tidak pernah berubah, hanya `@top` yang berubah.

    **Praktik.** `@top&.value` mengembalikan `nil` untuk stack kosong tanpa `if`, dan `nil` bernilai falsy untuk pemeriksaan di pemanggil.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one array: `user_a = []` and `user_b = user_a`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `user_a.equal?(user_b)`.
    ''', '''
    Dua pengguna berbagi satu array: `user_a = []` dan `user_b = user_a`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `user_a.equal?(user_b)`.
    '''),
    '''
    user_a = []
    user_b = user_a
    while (line = gets)
      user, command, song = line.chomp.split(" ", 3)
      list = user == "a" ? user_a : user_b
      @TODO@
    end
    puts "same #{user_a.equal?(user_b)}"
    ''',
    '''
    user_a = []
    user_b = user_a
    while (line = gets)
      user, command, song = line.chomp.split(" ", 3)
      list = user == "a" ? user_a : user_b
      case command
      when "add"
        list << song
      when "remove"
        index = list.index(song)
        index ? list.delete_at(index) : puts("not found")
      else
        puts "#{user}: #{list.empty? ? 'empty' : list.join(', ')}"
      end
    end
    puts "same #{user_a.equal?(user_b)}"
    ''',
    ct('memory', 1, fix=lambda o: o.replace('owners 3', 'same true')),
    ('''
    **Theory.** `user_b = user_a` copies the reference, so both names reach one array: a song added through `b` is visible through `a`, and `equal?` is true. `delete(song)` would remove **every** copy, so the first match is found with `index` and removed with `delete_at`.

    **Practice.** `split(" ", 3)` stops after three pieces, so a song title with spaces stays whole.
    ''', '''
    **Teori.** `user_b = user_a` menyalin referensinya, jadi kedua nama menjangkau satu array: lagu yang ditambah lewat `b` terlihat lewat `a`, dan `equal?` bernilai true. `delete(song)` akan menghapus **setiap** salinan, jadi kecocokan pertama dicari dengan `index` lalu dihapus dengan `delete_at`.

    **Praktik.** `split(" ", 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What does `fiber.resume` do?', 'Apa yang dilakukan `fiber.resume`?'),
    [('Runs the fiber until its next Fiber.yield or its end', 'Menjalankan fiber sampai Fiber.yield berikutnya atau sampai selesai'), ('Starts a thread', 'Memulai thread'), ('Restarts it from the top', 'Memulainya ulang dari atas')], 0,
    ('alive? tells whether it has finished.', 'alive? memberi tahu apakah ia sudah selesai.')),
  Q(('Why do Ruby threads speed up many HTTP calls but not number crunching?', 'Mengapa thread Ruby mempercepat banyak panggilan HTTP tetapi tidak perhitungan angka?'),
    [('The GVL is released while waiting for I/O', 'GVL dilepas selama menunggu I/O'), ('HTTP is faster', 'HTTP lebih cepat'), ('Threads only work for strings', 'Thread hanya bekerja untuk string')], 0,
    ('Use processes for CPU-heavy work.', 'Pakai proses untuk pekerjaan berat di CPU.')),
  Q(('What does `mutex.synchronize { … }` guarantee?', 'Apa yang dijamin `mutex.synchronize { … }`?'),
    [('Only one thread runs the block at a time', 'Hanya satu thread yang menjalankan blok itu pada satu waktu'), ('The block runs faster', 'Bloknya berjalan lebih cepat'), ('The block runs in a fiber', 'Bloknya berjalan di fiber')], 0,
    ('Every thread must use the same mutex.', 'Setiap thread harus memakai mutex yang sama.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks with Fibers. Each input line is `name work`. Write `def job(work)` returning a `Fiber` that, for each slice of at most 3 units, yields `[ran, left]`. The scheduler resumes every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif dengan Fiber. Setiap baris input berisi `nama kerja`. Tulis `def job(work)` yang mengembalikan `Fiber` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `[ran, left]`. Penjadwal melanjutkan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.
    '''),
    '''
    def job(work)
      Fiber.new do
        @TODO@
      end
    end

    jobs = $stdin.each_line.map do |line|
      name, work = line.split
      [name, job(work.to_i)]
    end
    round = 0
    puts "rounds #{round}"
    ''',
    '''
    def job(work)
      Fiber.new do
        while work.positive?
          slice = [3, work].min
          work -= slice
          Fiber.yield [slice, work]
        end
      end
    end

    jobs = $stdin.each_line.map do |line|
      name, work = line.split
      [name, job(work.to_i)]
    end
    round = 0
    until jobs.empty?
      round += 1
      jobs.reject! do |name, fiber|
        ran, left = fiber.resume
        puts "#{name} ran #{ran}, #{left} left"
        next false unless left.zero?

        puts "#{name} finished at round #{round}"
        true
      end
    end
    puts "rounds #{round}"
    ''',
    ct('concurrency', 0),
    ('''
    **Theory.** A Fiber runs until `Fiber.yield` and then pauses with `work` remembered; the next `resume` continues right after it. Resuming every job once per round is cooperative multitasking in one thread. Yielding `[ran, left]` lets the scheduler see that a job is done in the same round.

    **Practice.** `reject!` with a block that returns `true` for finished jobs removes them while iterating, safely.
    ''', '''
    **Teori.** Fiber berjalan sampai `Fiber.yield` lalu berhenti sejenak dengan `work` tetap diingat; `resume` berikutnya berlanjut tepat setelahnya. Melanjutkan setiap job sekali per ronde adalah multitasking kooperatif dalam satu thread. Meng-yield `[ran, left]` membuat penjadwal bisa melihat bahwa sebuah job selesai di ronde yang sama.

    **Praktik.** `reject!` dengan blok yang mengembalikan `true` untuk job yang selesai menghapusnya sambil beriterasi, dengan aman.
    ''')),
  T(('Guarded visit counters', 'Penghitung kunjungan terjaga'),
    ('''
    Write `class VisitCounter` for the pages `/home`, `/shop`, `/cart`, `/help`, safe to call from many threads: a `Mutex` guards a hash of counts, and `hit(path)` returns the page's new count, or `nil` for an unknown path, doing the read and the update inside `synchronize`. Each input line is a path: print `<path> #<n>` or `<path> 404`. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Tulis `class VisitCounter` untuk halaman `/home`, `/shop`, `/cart`, `/help`, yang aman dipanggil dari banyak thread: sebuah `Mutex` menjaga hash berisi hitungan, dan `hit(path)` mengembalikan hitungan baru halaman itu, atau `nil` untuk path yang tidak dikenal, dengan pembacaan dan pembaruan dilakukan di dalam `synchronize`. Setiap baris input berisi path: cetak `<path> #<n>` atau `<path> 404`. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.
    '''),
    '''
    class VisitCounter
      PAGES = %w[/home /shop /cart /help].freeze

      @TODO@
    end

    counter = VisitCounter.new
    while (line = gets)
      path = line.strip
    end
    ''',
    '''
    class VisitCounter
      PAGES = %w[/home /shop /cart /help].freeze

      def initialize
        @lock = Mutex.new
        @counts = PAGES.to_h { |page| [page, 0] }
      end

      def hit(path)
        return nil unless @counts.key?(path)

        @lock.synchronize { @counts[path] += 1 }
      end

      def report
        @lock.synchronize { @counts.select { |_, n| n.positive? } }
      end
    end

    counter = VisitCounter.new
    while (line = gets)
      path = line.strip
      n = counter.hit(path)
      puts n ? "#{path} ##{n}" : "#{path} 404"
    end
    report = counter.report
    report.each { |page, n| puts "#{page} #{n}" }
    puts "total #{report.values.sum}"
    ''',
    ct('concurrency', 1),
    ('''
    **Theory.** `@counts[path] += 1` is a read, an add and a write; two threads could both read 1 and both write 2. Inside `@lock.synchronize { … }` only one thread at a time runs the block, and the block's value (the new count) is returned, so each caller gets its own number. The hash keeps the pages in list order because it was built from `PAGES`.

    **Practice.** `PAGES.to_h { |page| [page, 0] }` builds the starting counts in one line.
    ''', '''
    **Teori.** `@counts[path] += 1` terdiri dari baca, tambah, dan tulis; dua thread bisa sama-sama membaca 1 lalu sama-sama menulis 2. Di dalam `@lock.synchronize { … }` hanya satu thread pada satu waktu yang menjalankan bloknya, dan nilai blok (hitungan baru) dikembalikan, jadi setiap pemanggil mendapat nomornya sendiri. Hash menjaga halaman sesuai urutan daftar karena dibangun dari `PAGES`.

    **Praktik.** `PAGES.to_h { |page| [page, 0] }` membangun hitungan awal dalam satu baris.
    ''')),
])

exam(L, 'testing', [
  Q(('What does Minitest\'s `assert_equal 5, add(2, 3)` expect first?', 'Apa yang diharapkan lebih dulu oleh `assert_equal 5, add(2, 3)` di Minitest?'),
    [('The expected value', 'Nilai harapan'), ('The actual value', 'Nilai hasil'), ('A message', 'Pesan')], 0,
    ('Swapping them makes failures misleading.', 'Menukarnya membuat pesan kegagalan menyesatkan.')),
  Q(('How does RSpec check equality?', 'Bagaimana RSpec memeriksa kesetaraan?'),
    [('`expect(actual).to eq(expected)`', '`expect(actual).to eq(expected)`'), ('`assert actual == expected`', '`assert actual == expected`'), ('`check(actual, expected)`', '`check(actual, expected)`')], 0,
    ('raise_error checks exceptions.', 'raise_error memeriksa exception.')),
  Q(('Why print values with `inspect` in a failure message?', 'Mengapa mencetak nilai dengan `inspect` di pesan kegagalan?'),
    [('It shows quotes and types, so "5" and 5 look different', 'Ia menampilkan tanda kutip dan tipe, jadi "5" dan 5 terlihat berbeda'), ('It is shorter', 'Lebih pendek'), ('Ruby requires it', 'Ruby mewajibkannya')], 0,
    ('p uses inspect too.', 'p juga memakai inspect.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `split_bill(total, people)` should return each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `nil` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the method so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `split_bill(total, people)` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `nil` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki method-nya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.
    '''),
    '''
    def split_bill(total, people)
      @TODO@
      return nil if people.zero?

      Array.new(people, total / people)
    end

    def run_tests
      cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
      cases.count { |args, want| split_bill(*args) == want }
    end

    puts "tests #{run_tests}/3"
    ''',
    '''
    def split_bill(total, people)
      return nil if people.zero?

      base, extra = total.divmod(people)
      Array.new(people) { |i| i < extra ? base + 1 : base }
    end

    def run_tests
      cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
      cases.count { |args, want| split_bill(*args) == want }
    end

    puts "tests #{run_tests}/3"
    while (line = gets)
      total, people = line.split.map(&:to_i)
      shares = split_bill(total, people)
      puts shares ? shares.join(" ") : "error: no people"
    end
    ''',
    ct('testing', 0),
    ('''
    **Theory.** The starter passed 2 of 3 tests: the failing case `split_bill(10, 3)` shows the remainder was lost (3 + 3 + 3 = 9). `divmod` gives the base share and how many people pay one more, and `Array.new(people) { |i| … }` builds each share from its position. Running the tests before reading input means a broken method is noticed first.

    **Practice.** `split_bill(*args)` spreads each case's arguments, so the table of cases stays compact.
    ''', '''
    **Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `split_bill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). `divmod` memberi bagian dasar dan berapa orang yang membayar satu lebih banyak, dan `Array.new(people) { |i| … }` membangun setiap bagian dari posisinya. Menjalankan tes sebelum membaca input berarti method yang rusak ketahuan lebih dulu.

    **Praktik.** `split_bill(*args)` menyebarkan argumen setiap kasus, sehingga tabel kasusnya tetap ringkas.
    ''')),
  T(('Check helper', 'Fungsi bantu pemeriksa'),
    ('''
    Write `class Checker` with `check(name, got, want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>` (values shown with `inspect`), and counts passes and failures, plus `summary` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, call `check` with the expected value as an Integer, and finish with the summary.
    ''', '''
    Tulis `class Checker` dengan `check(name, got, want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>` (nilai ditampilkan dengan `inspect`), dan menghitung yang lulus dan gagal, serta `summary` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung, panggil `check` dengan nilai harapan sebagai Integer, lalu akhiri dengan ringkasannya.
    '''),
    '''
    class Checker
      @TODO@
    end

    checker = Checker.new
    while (line = gets)
      name, expr, want = line.split
    end
    puts checker.summary
    ''',
    '''
    class Checker
      def initialize
        @passed = 0
        @failed = 0
      end

      def check(name, got, want)
        if got == want
          @passed += 1
          puts "ok #{name}"
        else
          @failed += 1
          puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
        end
      end

      def summary = "#{@passed} passed, #{@failed} failed"
    end

    def evaluate(expr)
      a, op, b = expr.match(/\\A(-?\\d+)([-+*])(-?\\d+)\\z/).captures
      a.to_i.public_send(op, b.to_i)
    end

    checker = Checker.new
    while (line = gets)
      name, expr, want = line.split
      checker.check(name, evaluate(expr), want.to_i)
    end
    puts checker.summary
    ''',
    ct('testing', 1),
    ('''
    **Theory.** A check is only useful if a failure shows both values; `inspect` makes types visible. Operators are methods in Ruby, so `a.public_send("+", b)` calls `+` by name, which replaces a `case` over the operator. The regular expression captures the first number with its optional minus, the operator and the second number.

    **Practice.** Keeping the counters inside an object avoids global variables.
    ''', '''
    **Teori.** Pemeriksaan hanya berguna jika kegagalan menampilkan kedua nilai; `inspect` membuat tipenya terlihat. Operator adalah method di Ruby, jadi `a.public_send("+", b)` memanggil `+` berdasarkan namanya, yang menggantikan `case` atas operatornya. Regular expression itu menangkap bilangan pertama beserta minus opsionalnya, operator, dan bilangan kedua.

    **Praktik.** Menyimpan penghitung di dalam objek menghindari variabel global.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which name fits a Ruby method that returns true or false?', 'Nama mana yang cocok untuk method Ruby yang mengembalikan true atau false?'),
    [('`empty?`', '`empty?`'), ('`is_empty`', '`is_empty`'), ('`isEmpty`', '`isEmpty`')], 0,
    ('A trailing ? marks predicates.', '? di akhir menandai predikat.')),
  Q(('What is a guard clause?', 'Apa itu guard clause?'),
    [('An early return for a special case at the top of a method', 'return lebih awal untuk kasus khusus di bagian atas method'), ('A rescue block', 'Blok rescue'), ('A private method', 'Method privat')], 0,
    ('It keeps the main path unindented.', 'Ia menjaga jalur utama tanpa indentasi.')),
  Q(('How do you "change" a field of a Data object?', 'Bagaimana "mengubah" field objek Data?'),
    [('`obj.with(field: value)` returns a modified copy', '`obj.with(field: value)` mengembalikan salinan yang diubah'), ('`obj.field = value`', '`obj.field = value`'), ('You cannot copy it', 'Tidak bisa disalin')], 0,
    ('Data objects are immutable.', 'Objek Data bersifat immutable.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written like C (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `def summary(nums)` with Enumerable methods and interpolation. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.
    ''', '''
    Starter-nya berjalan tetapi ditulis seperti C (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `def summary(nums)` dengan method Enumerable dan interpolasi. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.
    '''),
    '''
    def summary(nums)
      @TODO@
      sum = 0
      max = -999_999_999_999
      evens = 0
      i = 0
      while i < nums.length
        sum = sum + nums[i]
        max = nums[i] if nums[i] > max
        evens = evens + 1 if nums[i] % 2 == 0
        i = i + 1
      end
      max_text = max == -999_999_999_999 ? "-" : max.to_s
      "count=" + nums.length.to_s + " sum=" + sum.to_s + " max=" + max_text + " evens=" + evens.to_s
    end

    nums = []
    while (line = gets)
      value = Integer(line.strip, exception: false)
      nums << value if value
    end
    puts summary(nums)
    ''',
    '''
    def summary(nums)
      "count=#{nums.size} sum=#{nums.sum} max=#{nums.max || '-'} evens=#{nums.count(&:even?)}"
    end

    nums = $stdin.each_line.filter_map { |line| Integer(line.strip, exception: false) }
    puts summary(nums)
    ''',
    ct('idioms', 0),
    ('''
    **Theory.** The sentinel `-999_999_999_999` is a bug waiting to happen: a list that really contains that number would print `-`. `nums.max` returns `nil` for an empty list, so `|| '-'` states the real condition. `sum`, `count(&:even?)` and `filter_map` (map and drop `nil`s) each name what the old code did by hand.

    **Practice.** One interpolated string replaces eight `+` and `to_s` calls.
    ''', '''
    **Teori.** Penanda `-999_999_999_999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. `nums.max` mengembalikan `nil` untuk list kosong, jadi `|| '-'` menyatakan kondisi sebenarnya. `sum`, `count(&:even?)`, dan `filter_map` (map lalu buang `nil`) masing-masing menamai apa yang dilakukan kode lama secara manual.

    **Praktik.** Satu string interpolasi menggantikan delapan panggilan `+` dan `to_s`.
    ''')),
  T(('Orders with defaults', 'Pesanan dengan nilai bawaan'),
    ('''
    Define `Order = Data.define(:item, :qty, :express, :note)` with keyword defaults `item: "unknown"`, `qty: 1`, `express: false`, `note: nil` (override `initialize` and call `super`), and a `to_s` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `Order.new` and apply each valid pair with `with`. Unknown keys and bad values (`qty` must be an integer, `express` must be `true` or `false`) are ignored.
    ''', '''
    Definisikan `Order = Data.define(:item, :qty, :express, :note)` dengan nilai bawaan keyword `item: "unknown"`, `qty: 1`, `express: false`, `note: nil` (override `initialize` lalu panggil `super`), dan `to_s` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `Order.new` lalu terapkan setiap pasangan yang valid dengan `with`. Key yang tidak dikenal dan nilai yang buruk (`qty` harus bilangan bulat, `express` harus `true` atau `false`) diabaikan.
    '''),
    '''
    Order = Data.define(:item, :qty, :express, :note) do
      @TODO@
    end

    while (line = gets)
      order = Order.new
      puts order
    end
    ''',
    '''
    Order = Data.define(:item, :qty, :express, :note) do
      def initialize(item: "unknown", qty: 1, express: false, note: nil) = super

      def to_s
        text = "#{qty}x #{item}"
        text += " (express)" if express
        text += " - #{note}" if note
        text
      end
    end

    def parse(key, value)
      case key
      when "item", "note" then { key.to_sym => value }
      when "qty" then (n = Integer(value, exception: false)) && { qty: n }
      when "express" then %w[true false].include?(value) && { express: value == "true" }
      end
    end

    while (line = gets)
      order = Order.new
      line.split.each do |pair|
        key, value = pair.split("=", 2)
        change = parse(key, value)
        order = order.with(**change) if change
      end
      puts order
    end
    ''',
    ct('idioms', 1),
    ('''
    **Theory.** `Data` objects are immutable, so each valid pair produces a new order with `with(**change)`; the double splat turns the small hash into keyword arguments. Defaults live in one place, the overridden `initialize`, and `super` passes the keywords on. `parse` returns `nil` or `false` for anything invalid, so a single `if change` ignores it.

    **Practice.** `to_s` keeps the display rule next to the data, so `puts order` prints the line.
    ''', '''
    **Teori.** Objek `Data` bersifat immutable, jadi setiap pasangan yang valid menghasilkan pesanan baru dengan `with(**change)`; double splat mengubah hash kecil itu menjadi argumen keyword. Nilai bawaan tinggal di satu tempat, `initialize` yang di-override, dan `super` meneruskan keyword-nya. `parse` mengembalikan `nil` atau `false` untuk apa pun yang tidak valid, jadi satu `if change` mengabaikannya.

    **Praktik.** `to_s` menaruh aturan tampilan di samping datanya, sehingga `puts order` mencetak barisnya.
    ''')),
])
