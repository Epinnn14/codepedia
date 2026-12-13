import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'ruby'

exam(L, 'intro', [
  Q(('Which line prints `Hi` followed by a newline?', 'Baris mana yang mencetak `Hi` diikuti baris baru?'),
    [('`puts "Hi"`', '`puts "Hi"`'), ('`print "Hi"`', '`print "Hi"`'), ('`echo "Hi"`', '`echo "Hi"`')], 0,
    ('print does not add a newline.', 'print tidak menambahkan baris baru.')),
  Q(('What does `"#{1 + 2}"` evaluate to?', 'Apa hasil evaluasi `"#{1 + 2}"`?'),
    [('"3"', '"3"'), ('"#{1 + 2}"', '"#{1 + 2}"'), ('3 as an Integer', '3 sebagai Integer')], 0,
    ('Interpolation always produces a String.', 'Interpolasi selalu menghasilkan String.')),
  Q(('A program prints two lines, then raises an exception nobody rescues. What do you see?', 'Sebuah program mencetak dua baris, lalu me-raise exception yang tidak di-rescue. Apa yang terlihat?'),
    [('The two lines, then the error message and class', 'Dua baris itu, lalu pesan error dan class-nya'), ('Only the error', 'Hanya error-nya'), ('Nothing', 'Tidak ada')], 0,
    ('A syntax error, by contrast, stops everything before it runs.', 'Sebaliknya, syntax error menghentikan semuanya sebelum berjalan.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to Ruby.` and `<name> has <n> characters.` where `n` is the name's length.
    ''', '''
    Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Ruby.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    '''
    name = gets.chomp
    @TODO@
    puts name
    ''',
    '''
    name = gets.chomp
    puts "Hello, #{name}!"
    puts "Welcome to Ruby."
    puts "#{name} has #{name.length} characters."
    ''',
    ct('intro', 0, fix=lambda o: o.replace('C++', 'Ruby')),
    ('''
    **Theory.** `gets` returns the whole line including the newline, and `chomp` removes it, so names with spaces stay intact and the length is right. Interpolation evaluates any expression inside `#{ }`, including a method call such as `name.length`.

    **Practice.** `puts` adds the newline, so no `\\n` is needed.
    ''', '''
    **Teori.** `gets` mengembalikan seluruh baris beserta baris barunya, dan `chomp` membuangnya, jadi nama berspasi tetap utuh dan panjangnya benar. Interpolasi mengevaluasi ekspresi apa pun di dalam `#{ }`, termasuk pemanggilan method seperti `name.length`.

    **Praktik.** `puts` menambahkan baris baru, jadi tidak butuh `\\n`.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    '''
    name = gets.chomp
    @TODO@
    puts "| #{name} |"
    ''',
    '''
    name = gets.chomp
    edge = "+#{'-' * (name.length + 2)}+"
    puts edge, "| #{name} |", edge
    ''',
    ct('intro', 1),
    ('''
    **Theory.** `'-' * n` repeats a string n times, and interpolation builds the edge in one expression. Building it once and printing it twice keeps the top and bottom identical.

    **Practice.** `puts` with several arguments prints each on its own line.
    ''', '''
    **Teori.** `'-' * n` mengulang string sebanyak n kali, dan interpolasi membangun garis tepinya dalam satu ekspresi. Membangunnya sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

    **Praktik.** `puts` dengan beberapa argumen mencetak masing-masing di barisnya sendiri.
    ''')),
])

exam(L, 'variables', [
  Q(('What is `(2**70).class`?', 'Apa `(2**70).class`?'),
    [('Integer', 'Integer'), ('Float', 'Float'), ('An overflow error', 'Error luapan')], 0,
    ('Integers grow as needed.', 'Integer membesar sesuai kebutuhan.')),
  Q(('What does `Integer("3.5")` do?', 'Apa yang dilakukan `Integer("3.5")`?'),
    [('Raises ArgumentError', 'Me-raise ArgumentError'), ('Returns 3', 'Mengembalikan 3'), ('Returns 4', 'Mengembalikan 4')], 0,
    ('"3.5".to_i would return 3.', '"3.5".to_i akan mengembalikan 3.')),
  Q(('What is `:paid`?', 'Apa itu `:paid`?'),
    [('A Symbol, an immutable name', 'Symbol, sebuah nama yang immutable'), ('A String', 'String'), ('A constant', 'Konstanta')], 0,
    ('Symbols are common hash keys.', 'Symbol sering dipakai sebagai key hash.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion. Keep every value an Integer.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar. Jaga setiap nilai tetap Integer.
    '''),
    '''
    price = gets.to_i
    qty = gets.to_i
    @TODO@
    ''',
    '''
    price = gets.to_i
    qty = gets.to_i
    subtotal = price * qty
    tax = subtotal * 11 / 100
    puts "subtotal #{subtotal}", "tax #{tax}", "total #{subtotal + tax}"
    ''',
    ct('variables', 0),
    ('''
    **Theory.** Ruby integers have no size limit, so 12 billion is exact. `subtotal * 0.11` would be a Float and could print as `1320000000.0000002`; `subtotal * 11 / 100` stays an Integer, and integer `/` rounds down.

    **Practice.** `gets.to_i` ignores the trailing newline, so no `chomp` is needed for numbers.
    ''', '''
    **Teori.** Integer Ruby tidak punya batas ukuran, jadi 12 miliar tetap tepat. `subtotal * 0.11` akan menjadi Float dan bisa tercetak sebagai `1320000000.0000002`; `subtotal * 11 / 100` tetap Integer, dan `/` pada bilangan bulat membulatkan ke bawah.

    **Praktik.** `gets.to_i` mengabaikan baris baru di akhir, jadi tidak butuh `chomp` untuk bilangan.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative). Swap them with parallel assignment and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan parallel assignment lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.
    '''),
    '''
    a = gets.to_i
    b = gets.to_i
    @TODO@
    puts "a=#{a} b=#{b}"
    ''',
    '''
    a = gets.to_i
    b = gets.to_i
    a, b = b, a
    puts "a=#{a} b=#{b}"
    puts format("sum=%d average=%.1f", a + b, (a + b) / 2.0)
    ''',
    ct('variables', 1),
    ('''
    **Theory.** `a, b = b, a` evaluates the right side first and then assigns both, so no temporary variable is needed. Dividing by `2.0` makes it a Float division; `(a + b) / 2` would be integer division, which also rounds **down** for negatives.

    **Practice.** `%.1f` prints exactly one digit after the point, so `3` becomes `3.0`.
    ''', '''
    **Teori.** `a, b = b, a` mengevaluasi sisi kanan lebih dulu lalu mengisi keduanya, jadi tidak butuh variabel sementara. Membagi dengan `2.0` membuatnya pembagian Float; `(a + b) / 2` akan menjadi pembagian bilangan bulat, yang juga membulatkan **ke bawah** untuk bilangan negatif.

    **Praktik.** `%.1f` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 % 3` in Ruby?', 'Berapa `-7 % 3` di Ruby?'),
    [('2', '2'), ('-1', '-1'), ('1', '1')], 0,
    ('% takes the sign of the right side; remainder takes the left.', '% mengikuti tanda sisi kanan; remainder mengikuti sisi kiri.')),
  Q(('What does `7.divmod(2)` return?', 'Apa yang dikembalikan `7.divmod(2)`?'),
    [('[3, 1]', '[3, 1]'), ('3.5', '3.5'), ('[1, 3]', '[1, 3]')], 0,
    ('Quotient and remainder at once.', 'Hasil bagi dan sisa sekaligus.')),
  Q(('What does `1 == 1.0` return?', 'Apa yang dikembalikan `1 == 1.0`?'),
    [('true', 'true'), ('false', 'false'), ('An error', 'Error')], 0,
    ('1.eql?(1.0) is false.', '1.eql?(1.0) bernilai false.')),
], [
  T(('Time split', 'Memecah waktu'),
    ('''
    Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    '''
    total = gets.to_i
    @TODO@
    ''',
    '''
    total = gets.to_i
    hours, rest = total.divmod(3600)
    minutes, seconds = rest.divmod(60)
    puts format("%d:%02d:%02d", hours, minutes, seconds)
    ''',
    ct('operators', 0),
    ('''
    **Theory.** `divmod` returns the whole quotient and the remainder in one call, and parallel assignment unpacks them. Splitting off hours first leaves the rest for minutes and seconds.

    **Practice.** `%02d` pads to two digits with a leading zero.
    ''', '''
    **Teori.** `divmod` mengembalikan hasil bagi bulat dan sisanya dalam satu panggilan, dan parallel assignment membongkarnya. Memisahkan jam lebih dulu menyisakan sisanya untuk menit dan detik.

    **Praktik.** `%02d` melengkapi menjadi dua digit dengan nol di depan.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in one byte (at most 255), otherwise `a+b=overflow`.
    ''', '''
    Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di satu byte (paling banyak 255), selain itu `a+b=overflow`.
    '''),
    '''
    BYTE_MAX = 255

    while (line = gets)
      a, b = line.split.map(&:to_i)
      @TODO@
    end
    ''',
    '''
    BYTE_MAX = 255

    while (line = gets)
      a, b = line.split.map(&:to_i)
      sum = a + b
      if sum > BYTE_MAX
        puts "#{a}+#{b}=overflow"
      else
        puts "#{a}+#{b}=#{sum} #{sum.even? ? 'even' : 'odd'}"
      end
    end
    ''',
    ct('operators', 1),
    ('''
    **Theory.** Ruby integers never overflow, so the one-byte limit is checked explicitly against a named constant. `even?` is a method on every Integer and reads more clearly than `sum % 2 == 0`.

    **Practice.** `a, b = line.split.map(&:to_i)` converts both words and unpacks them in one line.
    ''', '''
    **Teori.** Integer Ruby tidak pernah meluap, jadi batas satu byte diperiksa secara eksplisit terhadap konstanta bernama. `even?` adalah method pada setiap Integer dan lebih jelas dibaca daripada `sum % 2 == 0`.

    **Praktik.** `a, b = line.split.map(&:to_i)` mengubah kedua kata dan membongkarnya dalam satu baris.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `"abc".upcase!` return when the string is already upper case, like `"ABC".upcase!`?', 'Apa yang dikembalikan `"ABC".upcase!` ketika string-nya sudah kapital?'),
    [('nil, because nothing changed', 'nil, karena tidak ada yang berubah'), ('"ABC"', '"ABC"'), ('An error', 'Error')], 0,
    ('Do not chain bang methods for that reason.', 'Karena itu jangan merangkai method bang.')),
  Q(('What does `"a  b".split` return?', 'Apa yang dikembalikan `"a  b".split`?'),
    [('["a", "b"]', '["a", "b"]'), ('["a", "", "b"]', '["a", "", "b"]'), ('"a b"', '"a b"')], 0,
    ('With no argument it splits on runs of whitespace.', 'Tanpa argumen ia memecah pada deretan spasi.')),
  Q(('What is `"budi".capitalize`?', 'Apa hasil `"budi".capitalize`?'),
    [('"Budi"', '"Budi"'), ('"BUDI"', '"BUDI"'), ('"budI"', '"budI"')], 0,
    ('It also lowers the rest: "bUDI".capitalize is "Budi".', 'Ia juga mengecilkan sisanya: "bUDI".capitalize adalah "Budi".')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    '''
    words = gets.split
    @TODO@
    ''',
    '''
    words = gets.split
    puts words.map(&:capitalize).join(" ")
    puts words.map { |w| "#{w[0].upcase}." }.join
    ''',
    ct('strings', 0),
    ('''
    **Theory.** `split` with no argument ignores leading, trailing and repeated spaces, so there are never empty words. `capitalize` upper-cases the first letter and lower-cases the rest, which turns `NURHALIZA` into `Nurhaliza`.

    **Practice.** Two `map` calls describe the two outputs directly; `join` without an argument puts nothing between the initials.
    ''', '''
    **Teori.** `split` tanpa argumen mengabaikan spasi di depan, di belakang, dan yang berulang, jadi tidak pernah ada kata kosong. `capitalize` membesarkan huruf pertama dan mengecilkan sisanya, yang mengubah `NURHALIZA` menjadi `Nurhaliza`.

    **Praktik.** Dua panggilan `map` menggambarkan kedua output secara langsung; `join` tanpa argumen tidak menaruh apa pun di antara inisial.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    '''
    while (line = gets)
      @TODO@
    end
    ''',
    '''
    while (line = gets)
      kept = line.downcase.gsub(/[^a-z0-9]/, "")
      puts kept == kept.reverse ? "yes" : "no"
    end
    ''',
    ct('strings', 1),
    ('''
    **Theory.** `gsub(/[^a-z0-9]/, "")` removes every character that is not a lower-case letter or digit after `downcase`, including the newline from `gets`. Comparing the text with its `reverse` answers the question in one expression.

    **Practice.** `==` on strings compares their contents, so no special method is needed.
    ''', '''
    **Teori.** `gsub(/[^a-z0-9]/, "")` membuang setiap karakter yang bukan huruf kecil atau angka setelah `downcase`, termasuk baris baru dari `gets`. Membandingkan teks dengan `reverse`-nya menjawab pertanyaan dalam satu ekspresi.

    **Praktik.** `==` pada string membandingkan isinya, jadi tidak butuh method khusus.
    ''')),
])
