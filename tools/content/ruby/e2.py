import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'ruby'

exam(L, 'input-output', [
  Q(('What does `gets` include at the end of a line?', 'Apa yang disertakan `gets` di akhir baris?'),
    [('The newline character', 'Karakter baris baru'), ('Nothing', 'Tidak ada'), ('A space', 'Spasi')], 0,
    ('chomp removes it.', 'chomp membuangnya.')),
  Q(('What is `"12abc".to_i`?', 'Berapa `"12abc".to_i`?'),
    [('12', '12'), ('nil', 'nil'), ('An error', 'Error')], 0,
    ('Integer("12abc") would raise.', 'Integer("12abc") akan me-raise.')),
  Q(('Which format prints a number right-aligned in 8 columns?', 'Format mana yang mencetak bilangan rata kanan dalam 8 kolom?'),
    [('`%8d`', '`%8d`'), ('`%-8d`', '`%-8d`'), ('`%.8d`', '`%.8d`')], 0,
    ('A minus left-aligns.', 'Tanda minus meratakan ke kiri.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.
    '''),
    '''
    grand = 0
    while (line = gets)
      name, qty, price = line.split
      @TODO@
    end
    puts "-" * 20
    ''',
    '''
    grand = 0
    while (line = gets)
      name, qty, price = line.split
      total = qty.to_i * price.to_i
      grand += total
      puts format("%-8s%3d %8d", name, qty.to_i, total)
    end
    puts "-" * 20
    puts format("%-12s%8d", "TOTAL", grand)
    ''',
    ct('input-output', 0),
    ('''
    **Theory.** In a format, the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` on the right (left-aligned). Longer values are printed in full.

    **Practice.** Keeping a running `grand` total while printing each row avoids a second pass.
    ''', '''
    **Teori.** Di sebuah format, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh.

    **Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan kedua kalinya.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.
    '''),
    '''
    sum = 0
    $stdin.each_line.with_index(1) do |line, n|
      text = line.chomp
      @TODO@
    end
    puts "sum #{sum}"
    ''',
    '''
    CLEAN_INT = /\\A-?\\d+\\z/

    sum = 0
    $stdin.each_line.with_index(1) do |line, n|
      text = line.chomp
      if text.empty?
        puts "#{n}: empty"
      elsif text.match?(CLEAN_INT)
        sum += text.to_i
        puts "#{n}: ok #{text.to_i}"
      else
        puts "#{n}: bad \\"#{text}\\""
      end
    end
    puts "sum #{sum}"
    ''',
    ct('input-output', 1),
    ('''
    **Theory.** `chomp` removes only the newline, so leading or trailing spaces stay and can be rejected. `\\A` and `\\z` anchor the pattern to the whole string; `^` and `$` would match at line boundaries. `Integer(text)` would accept `" 5"` and `"+7"`, which this task forbids, so the pattern decides and `to_i` converts.

    **Practice.** `each_line.with_index(1)` numbers the lines from 1.
    ''', '''
    **Teori.** `chomp` hanya membuang baris baru, jadi spasi di depan atau belakang tetap ada dan bisa ditolak. `\\A` dan `\\z` mengikat pola ke seluruh string; `^` dan `$` akan cocok di batas baris. `Integer(text)` akan menerima `" 5"` dan `"+7"`, yang dilarang soal ini, jadi polanya yang memutuskan dan `to_i` yang mengubah.

    **Praktik.** `each_line.with_index(1)` menomori baris mulai dari 1.
    ''')),
])

exam(L, 'conditionals', [
  Q(('How does `case x when 1..5` compare?', 'Bagaimana `case x when 1..5` membandingkan?'),
    [('With Range#===, so it matches 1 to 5', 'Dengan Range#===, jadi cocok dengan 1 sampai 5'), ('With ==, so only the range itself', 'Dengan ==, jadi hanya range itu sendiri'), ('It does not compile', 'Tidak bisa dijalankan')], 0,
    ('Classes and regexps use === too.', 'Class dan regexp juga memakai ===.')),
  Q(('What does `case … in` do that `case … when` does not?', 'Apa yang dilakukan `case … in` tetapi tidak dilakukan `case … when`?'),
    [('Destructures data and binds variables', 'Membongkar data dan mengikat variabel'), ('Compares numbers', 'Membandingkan bilangan'), ('Nothing', 'Tidak ada')], 0,
    ('It also raises when nothing matches.', 'Ia juga me-raise ketika tidak ada yang cocok.')),
  Q(('What does `puts "big" if n > 10` do when n is 3?', 'Apa yang dilakukan `puts "big" if n > 10` ketika n bernilai 3?'),
    [('Nothing', 'Tidak ada'), ('Prints big', 'Mencetak big'), ('An error', 'Error')], 0,
    ('A modifier if runs the statement only when true.', 'Modifier if menjalankan pernyataan hanya ketika true.')),
], [
  T(('Grade letters', 'Huruf nilai'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `case`/`when` with ranges.
    ''', '''
    Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `case`/`when` dengan range.
    '''),
    '''
    while (line = gets)
      text = line.strip
      score = Integer(text, exception: false)
      @TODO@
    end
    ''',
    '''
    while (line = gets)
      text = line.strip
      score = Integer(text, exception: false)
      grade =
        case score
        when 85..100 then "A"
        when 70..84 then "B"
        when 55..69 then "C"
        when 0..54 then "D"
        else "invalid"
        end
      puts "#{text} #{grade}"
    end
    ''',
    ct('conditionals', 0),
    ('''
    **Theory.** `when 85..100` uses `Range#===`, which is true when the score lies inside the range. A non-number gives `nil` from `Integer(…, exception: false)`, and `nil` is in no range, so it falls to `else` with the out-of-range scores. Because `case` is an expression, its value is assigned to `grade`.

    **Practice.** Listing every range in full makes the boundaries easy to check.
    ''', '''
    **Teori.** `when 85..100` memakai `Range#===`, yang bernilai true ketika nilainya berada di dalam range. Bukan-bilangan memberi `nil` dari `Integer(…, exception: false)`, dan `nil` tidak berada di range mana pun, jadi ia jatuh ke `else` bersama nilai di luar rentang. Karena `case` adalah ekspresi, nilainya diberikan ke `grade`.

    **Praktik.** Menulis setiap range secara lengkap membuat batasnya mudah diperiksa.
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `case` on the operator to print the result. `/` and `%` must truncate towards zero like C (`-9 / 2` is `-4`, `-9 % 2` is `-1`), unlike Ruby's own `/` and `%`. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `case` pada operator untuk mencetak hasilnya. `/` dan `%` harus memotong ke arah nol seperti C (`-9 / 2` adalah `-4`, `-9 % 2` adalah `-1`), berbeda dari `/` dan `%` milik Ruby sendiri. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    '''
    while (line = gets)
      a, op, b = line.split
      a = a.to_i
      b = b.to_i
      @TODO@
    end
    ''',
    '''
    while (line = gets)
      a, op, b = line.split
      a = a.to_i
      b = b.to_i
      result =
        case op
        when "/", "%" then
          if b.zero?
            "error: division by zero"
          elsif op == "/"
            a.quo(b).truncate
          else
            a.remainder(b)
          end
        when "+" then a + b
        when "-" then a - b
        when "*" then a * b
        else "error: unknown operator #{op}"
        end
      puts result
    end
    ''',
    ct('conditionals', 1),
    ('''
    **Theory.** Ruby's integer `/` rounds down (`-9 / 2` is `-5`) and `%` follows the divisor's sign (`-9 % 2` is `1`). `a.quo(b)` gives the exact fraction `-9/2` and `truncate` cuts towards zero; `remainder` keeps the sign of the dividend. Checking for zero first means those methods never see a zero divisor.

    **Practice.** One `when` can list several values, so `/` and `%` share the zero check.
    ''', '''
    **Teori.** `/` pada bilangan bulat di Ruby membulatkan ke bawah (`-9 / 2` adalah `-5`) dan `%` mengikuti tanda pembagi (`-9 % 2` adalah `1`). `a.quo(b)` memberi pecahan tepat `-9/2` dan `truncate` memotong ke arah nol; `remainder` mempertahankan tanda bilangan yang dibagi. Memeriksa nol lebih dulu berarti method-method itu tidak pernah menerima pembagi nol.

    **Praktik.** Satu `when` bisa berisi beberapa nilai, jadi `/` dan `%` berbagi pemeriksaan nol.
    ''')),
])

exam(L, 'loops', [
  Q(('What does `1.upto(3) { |i| print i }` print?', 'Apa yang dicetak `1.upto(3) { |i| print i }`?'),
    [('123', '123'), ('012', '012'), ('0123', '0123')], 0,
    ('3.times gives 0, 1, 2.', '3.times memberi 0, 1, 2.')),
  Q(('What does `next` do inside a block?', 'Apa yang dilakukan `next` di dalam blok?'),
    [('Skips to the next iteration', 'Melompat ke iterasi berikutnya'), ('Leaves the method', 'Keluar dari method'), ('Restarts the loop', 'Mengulang loop dari awal')], 0,
    ('break leaves the loop.', 'break keluar dari loop.')),
  Q(('How do you repeat until a condition becomes true?', 'Bagaimana mengulang sampai sebuah kondisi menjadi true?'),
    [('`until condition … end`', '`until kondisi … end`'), ('`while condition … end`', '`while kondisi … end`'), ('`unless condition … end`', '`unless kondisi … end`')], 0,
    ('unless runs once at most.', 'unless paling banyak berjalan sekali.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.
    '''),
    '''
    n = gets.to_i
    @TODO@
    ''',
    '''
    n = gets.to_i
    1.upto(n) do |row|
      puts (1..n).map { |col| format("%4d", row * col) }.join
    end
    ''',
    ct('loops', 0),
    ('''
    **Theory.** `upto` walks the rows and `(1..n).map` builds the cells of one row, so the inner work runs n × n times. Building each row as a string and printing it once keeps rows and newlines together.

    **Practice.** `format("%4d", …)` right-aligns each product so the columns line up.
    ''', '''
    **Teori.** `upto` menelusuri baris dan `(1..n).map` membangun sel-sel satu baris, jadi pekerjaan di dalamnya berjalan n × n kali. Membangun setiap baris sebagai string lalu mencetaknya sekali menjaga baris dan baris barunya tetap bersama.

    **Praktik.** `format("%4d", …)` meratakan setiap hasil kali ke kanan sehingga kolomnya sejajar.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.
    '''),
    '''
    while (line = gets)
      start = line.to_i
      @TODO@
    end
    ''',
    '''
    while (line = gets)
      start = line.to_i
      n = peak = start
      steps = 0
      until n == 1
        n = n.even? ? n / 2 : 3 * n + 1
        peak = [peak, n].max
        steps += 1
      end
      puts "#{start}: #{steps} steps, peak #{peak}"
    end
    ''',
    ct('loops', 1),
    ('''
    **Theory.** `until n == 1` repeats while the condition is false and checks before each pass, so a start of 1 runs zero steps. Integers never overflow, so large peaks are exact.

    **Practice.** `n = peak = start` sets both variables at once.
    ''', '''
    **Teori.** `until n == 1` mengulang selama kondisinya false dan memeriksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. Integer tidak pernah meluap, jadi puncak yang besar tetap tepat.

    **Praktik.** `n = peak = start` mengisi kedua variabel sekaligus.
    ''')),
])

exam(L, 'functions', [
  Q(('What does a method return when its last line is `x * 2`?', 'Apa yang dikembalikan method ketika baris terakhirnya `x * 2`?'),
    [('The value of x * 2', 'Nilai x * 2'), ('nil', 'nil'), ('true', 'true')], 0,
    ('The last expression is the return value.', 'Ekspresi terakhir adalah nilai kembaliannya.')),
  Q(('What does `def sum(*nums)` accept?', 'Apa yang diterima `def sum(*nums)`?'),
    [('Any number of arguments, collected into an array', 'Berapa pun argumen, dikumpulkan ke dalam array'), ('Exactly one array', 'Tepat satu array'), ('Keywords only', 'Hanya keyword')], 0,
    ('sum(*list) spreads an array into it.', 'sum(*list) menyebarkan array ke dalamnya.')),
  Q(('A method appends to an array it received. Does the caller see the change?', 'Sebuah method menambah isi array yang diterimanya. Apakah pemanggil melihat perubahannya?'),
    [('Yes, both refer to the same array', 'Ya, keduanya merujuk ke array yang sama'), ('No, arrays are copied', 'Tidak, array disalin'), ('Only with &', 'Hanya dengan &')], 0,
    ('Reassigning the parameter would not be seen.', 'Memberi nilai baru ke parameter tidak akan terlihat.')),
], [
  T(('Prime checker', 'Pemeriksa bilangan prima'),
    ('''
    Write `def prime?(n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.
    ''', '''
    Tulis `def prime?(n)` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.
    '''),
    '''
    def prime?(n)
      @TODO@
      false
    end

    count = 0
    while (line = gets)
      n = line.to_i
    end
    puts "primes: #{count}"
    ''',
    '''
    def prime?(n)
      return false if n < 2

      d = 2
      while d * d <= n
        return false if (n % d).zero?

        d += 1
      end
      true
    end

    count = 0
    while (line = gets)
      n = line.to_i
      if prime?(n)
        count += 1
        puts "#{n} prime"
      else
        puts "#{n} not prime"
      end
    end
    puts "primes: #{count}"
    ''',
    ct('functions', 0),
    ('''
    **Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return false` stops as soon as a divisor is found. The `?` in `prime?` follows the convention for methods that answer yes or no.

    **Practice.** A guard clause handles 0 and 1 before the loop.
    ''', '''
    **Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return false` berhenti begitu pembagi ditemukan. `?` pada `prime?` mengikuti konvensi untuk method yang menjawab ya atau tidak.

    **Praktik.** Guard clause menangani 0 dan 1 sebelum loop.
    ''')),
  T(('Min, max and mean', 'Minimum, maksimum, dan rata-rata'),
    ('''
    Write `def stats(values)` returning `nil` for an empty array, otherwise a `Stats` value made with `Stats = Data.define(:min, :max, :mean)`. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `def stats(values)` yang mengembalikan `nil` untuk array kosong, selain itu nilai `Stats` yang dibuat dengan `Stats = Data.define(:min, :max, :mean)`. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.
    '''),
    '''
    Stats = Data.define(:min, :max, :mean)

    def stats(values)
      @TODO@
      nil
    end

    while (line = gets)
      values = line.split.map(&:to_i)
    end
    ''',
    '''
    Stats = Data.define(:min, :max, :mean)

    def stats(values)
      return nil if values.empty?

      Stats.new(min: values.min, max: values.max, mean: values.sum.fdiv(values.size))
    end

    while (line = gets)
      values = line.split.map(&:to_i)
      s = stats(values)
      puts s ? format("min=%d max=%d mean=%.1f", s.min, s.max, s.mean) : "empty"
    end
    ''',
    ct('functions', 1),
    ('''
    **Theory.** Returning `nil` for "no statistics" is the Ruby way to say "no value", and the caller tests it with a simple truthiness check. `fdiv` divides as Float; `sum / size` would be integer division. `Data.define` gives a small immutable result type with named fields.

    **Practice.** `values.min` on an empty array returns `nil`, so the guard clause keeps the result honest.
    ''', '''
    **Teori.** Mengembalikan `nil` untuk "tidak ada statistik" adalah cara Ruby menyatakan "tidak ada nilai", dan pemanggil mengujinya dengan pemeriksaan truthy sederhana. `fdiv` membagi sebagai Float; `sum / size` akan menjadi pembagian bilangan bulat. `Data.define` memberi tipe hasil kecil yang immutable dengan field bernama.

    **Praktik.** `values.min` pada array kosong mengembalikan `nil`, jadi guard clause menjaga hasilnya tetap jujur.
    ''')),
])
