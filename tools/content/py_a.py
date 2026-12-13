from gen import *
L = 'python'

exam(L, 'intro', [
  Q(('What does `print("a", "b")` show?', 'Apa yang ditampilkan `print("a", "b")`?'),
    [('`ab`', '`ab`'), ('`a b`', '`a b`'), ('`a, b`', '`a, b`')], 1,
    ('`print` puts one space between its arguments by default (`sep=" "`) and ends with a newline.',
     '`print` menaruh satu spasi di antara argumennya secara bawaan (`sep=" "`) dan diakhiri baris baru.')),
  Q(('Which line is a comment in Python?', 'Baris mana yang merupakan komentar di Python?'),
    [('`// note`', '`// catatan`'), ('`# note`', '`# catatan`'), ('`<!-- note -->`', '`<!-- catatan -->`')], 1,
    ('Python comments start with `#` and run to the end of the line. `//` is integer division in Python.',
     'Komentar Python diawali `#` dan berlaku sampai akhir baris. `//` di Python adalah pembagian bulat.')),
  Q(('Python reads your program and runs it statement by statement. What is the program that does this called?', 'Python membaca programmu lalu menjalankannya pernyataan demi pernyataan. Apa nama program yang melakukan ini?'),
    [('An interpreter', 'Interpreter'), ('A linker', 'Linker'), ('A browser', 'Browser')], 0,
    ('CPython is an interpreter: it compiles your code to bytecode and runs it straight away, with no separate build step.',
     'CPython adalah interpreter: ia mengubah kodemu menjadi bytecode lalu langsung menjalankannya, tanpa langkah build terpisah.')),
  Q(('What does `print("x", end="")` change?', 'Apa yang diubah oleh `print("x", end="")`?'),
    [('Nothing is printed', 'Tidak ada yang dicetak'), ('No newline is added after `x`', 'Tidak ada baris baru setelah `x`'), ('`x` is printed twice', '`x` dicetak dua kali')], 1,
    ('`end` is what `print` writes after the last argument; the default is `"\\n"`.',
     '`end` adalah yang ditulis `print` setelah argumen terakhir; bawaannya `"\\n"`.')),
], [
  T(('Greeting', 'Salam'),
    ('''
    Read a name (one line) and print two lines:

    ```text
    Hello, <name>!
    Welcome to codepedia.
    ```

    Example: for the input `Sari` the output is `Hello, Sari!` and then `Welcome to codepedia.`
    ''', '''
    Baca sebuah nama (satu baris) lalu cetak dua baris:

    ```text
    Hello, <nama>!
    Welcome to codepedia.
    ```

    Contoh: untuk input `Sari` outputnya `Hello, Sari!` lalu `Welcome to codepedia.`
    '''),
    '''
    name = input()
    @TODO@
    ''',
    '''
    name = input()
    print(f"Hello, {name}!")
    print("Welcome to codepedia.")
    ''',
    [('Sari\n', 'Hello, Sari!\nWelcome to codepedia.\n'), ('Budi\n', 'Hello, Budi!\nWelcome to codepedia.\n'), ('Ada Lovelace\n', 'Hello, Ada Lovelace!\nWelcome to codepedia.\n')],
    ('''
    **Theory.** `input()` returns one line of text without its newline. An f-string (`f"...{name}..."`) inserts a value into text, and each `print` call writes one line.

    **Practice.** A common mistake is `print("Hello,", name, "!")`: commas add spaces, so the output becomes `Hello, Sari !`. Build the exact text with an f-string, or with `+` (`"Hello, " + name + "!"`). Do not print a prompt such as `input("Name: ")` in an exam: the prompt becomes part of your output and the test fails.
    ''', '''
    **Teori.** `input()` mengembalikan satu baris teks tanpa karakter baris barunya. f-string (`f"...{name}..."`) menyisipkan nilai ke dalam teks, dan setiap panggilan `print` menulis satu baris.

    **Praktik.** Kesalahan umum adalah `print("Hello,", name, "!")`: koma menambah spasi, sehingga outputnya menjadi `Hello, Sari !`. Susun teks persisnya dengan f-string, atau dengan `+` (`"Hello, " + name + "!"`). Jangan mencetak teks pertanyaan seperti `input("Nama: ")` dalam ujian: teks itu ikut menjadi output dan tesnya gagal.
    ''')),
  T(('Framed word', 'Kata berbingkai'),
    ('''
    Read one word and print it inside a frame of `*`, with one space on each side:

    ```text
    ********
    * code *
    ********
    ```

    The top and bottom lines are as long as the middle line.
    ''', '''
    Baca satu kata lalu cetak di dalam bingkai `*`, dengan satu spasi di kiri dan kanan:

    ```text
    ********
    * code *
    ********
    ```

    Baris atas dan bawah sama panjang dengan baris tengah.
    '''),
    '''
    word = input()
    @TODO@
    ''',
    '''
    word = input()
    middle = f"* {word} *"
    print("*" * len(middle))
    print(middle)
    print("*" * len(middle))
    ''',
    [('code\n', '********\n* code *\n********\n'), ('a\n', '*****\n* a *\n*****\n'), ('Python\n', '**********\n* Python *\n**********\n')],
    ('''
    **Theory.** A string times a number repeats it: `"*" * 5` is `*****`. `len(text)` counts characters.

    **Practice.** Build the middle line first and measure it; the border is `len(middle)` stars. Counting by hand (`len(word) + 4`) also works, but measuring the line you actually print cannot get out of step if you change the padding later.
    ''', '''
    **Teori.** String dikali angka akan diulang: `"*" * 5` menjadi `*****`. `len(teks)` menghitung jumlah karakter.

    **Praktik.** Susun baris tengah dulu lalu ukur panjangnya; bingkainya `len(middle)` bintang. Menghitung sendiri (`len(word) + 4`) juga bisa, tetapi mengukur baris yang benar-benar dicetak tidak akan meleset kalau nanti jarak spasinya kamu ubah.
    ''')),
])

exam(L, 'variables', [
  Q(('After `x = 5` and then `x = x + 2`, what is `x`?', 'Setelah `x = 5` lalu `x = x + 2`, berapa nilai `x`?'),
    [('5', '5'), ('7', '7'), ('An error: `x` cannot appear on both sides', 'Error: `x` tidak boleh ada di kedua sisi')], 1,
    ('The right side is evaluated first with the old value (5 + 2), then the name `x` is bound to the result.',
     'Sisi kanan dihitung dulu dengan nilai lama (5 + 2), lalu nama `x` diikat ke hasilnya.')),
  Q(('What is `type(input())` when the user types `42`?', 'Apa `type(input())` ketika pengguna mengetik `42`?'),
    [('`int`', '`int`'), ('`str`', '`str`'), ('`float`', '`float`')], 1,
    ('`input()` always returns a string. Convert it with `int(...)` or `float(...)` before doing arithmetic.',
     '`input()` selalu mengembalikan string. Ubah dengan `int(...)` atau `float(...)` sebelum berhitung.')),
  Q(('What does `int("3.7")` do?', 'Apa yang dilakukan `int("3.7")`?'),
    [('Returns 3', 'Mengembalikan 3'), ('Returns 4', 'Mengembalikan 4'), ('Raises `ValueError`', 'Memunculkan `ValueError`')], 2,
    ('`int()` on a string accepts only whole-number text. Use `int(float("3.7"))` to get 3, or `round(float(...))` to get 4.',
     '`int()` pada string hanya menerima teks bilangan bulat. Pakai `int(float("3.7"))` untuk mendapat 3, atau `round(float(...))` untuk 4.')),
  Q(('Which name follows Python style for a variable?', 'Nama mana yang mengikuti gaya Python untuk variabel?'),
    [('`TotalPrice`', '`TotalHarga`'), ('`total_price`', '`total_harga`'), ('`total-price`', '`total-harga`')], 1,
    ('Variables use `snake_case`. `CapWords` is for classes, and `-` is not allowed in names because it means minus.',
     'Variabel memakai `snake_case`. `CapWords` untuk class, dan `-` tidak boleh dipakai di nama karena artinya minus.')),
], [
  T(('Rectangle', 'Persegi panjang'),
    ('''
    Read the width and the height of a rectangle (two whole numbers, one per line). Print its area on the first line and its perimeter on the second.

    ```text
    input:  4      output: 12
            3              14
    ```
    ''', '''
    Baca lebar dan tinggi sebuah persegi panjang (dua bilangan bulat, satu per baris). Cetak luasnya di baris pertama dan kelilingnya di baris kedua.

    ```text
    input:  4      output: 12
            3              14
    ```
    '''),
    '''
    width = input()
    height = input()
    @TODO@
    ''',
    '''
    width = int(input())
    height = int(input())
    print(width * height)
    print(2 * (width + height))
    ''',
    [('4\n3\n', '12\n14\n'), ('10\n10\n', '100\n40\n'), ('1\n250\n', '250\n502\n'), ('0\n7\n', '0\n14\n')],
    ('''
    **Theory.** `input()` gives text, so `"4" * "3"` is an error and `"4" + "3"` is `"43"`. Converting with `int()` turns the text into a number you can calculate with.

    **Practice.** Convert as early as possible (`width = int(input())`), so every later line works with numbers. Brackets matter in the perimeter: `2 * width + height` is not the same as `2 * (width + height)`.
    ''', '''
    **Teori.** `input()` menghasilkan teks, jadi `"4" * "3"` error dan `"4" + "3"` menjadi `"43"`. Mengonversi dengan `int()` mengubah teks menjadi angka yang bisa dihitung.

    **Praktik.** Konversi sedini mungkin (`width = int(input())`), sehingga semua baris berikutnya bekerja dengan angka. Kurung penting pada keliling: `2 * width + height` tidak sama dengan `2 * (width + height)`.
    ''')),
  T(('Celsius to Fahrenheit', 'Celsius ke Fahrenheit'),
    ('''
    Read a temperature in degrees Celsius (it may have decimals) and print it in Fahrenheit with exactly one decimal place. The formula is `F = C × 9 / 5 + 32`.

    ```text
    input: 36.6     output: 97.9
    ```
    ''', '''
    Baca suhu dalam derajat Celsius (bisa berdesimal) lalu cetak dalam Fahrenheit dengan tepat satu angka desimal. Rumusnya `F = C × 9 / 5 + 32`.

    ```text
    input: 36.6     output: 97.9
    ```
    '''),
    '''
    celsius = input()
    @TODO@
    ''',
    '''
    celsius = float(input())
    fahrenheit = celsius * 9 / 5 + 32
    print(f"{fahrenheit:.1f}")
    ''',
    [('36.6\n', '97.9\n'), ('100\n', '212.0\n'), ('-40\n', '-40.0\n'), ('0\n', '32.0\n')],
    ('''
    **Theory.** `float()` accepts both `100` and `36.6`. Floats are stored in binary, so results can be like `97.88000000000001`; formatting with `:.1f` rounds to one decimal for display without changing the value.

    **Practice.** Use `float`, not `int`: `int("36.6")` raises `ValueError`. The test expects `212.0`, not `212`, which is exactly what `:.1f` produces.
    ''', '''
    **Teori.** `float()` menerima `100` maupun `36.6`. Float disimpan dalam biner, sehingga hasilnya bisa seperti `97.88000000000001`; format `:.1f` membulatkan ke satu desimal untuk tampilan tanpa mengubah nilainya.

    **Praktik.** Pakai `float`, bukan `int`: `int("36.6")` memunculkan `ValueError`. Tes mengharapkan `212.0`, bukan `212`, dan itulah yang dihasilkan `:.1f`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `17 // 5` and `17 % 5`?', 'Berapa `17 // 5` dan `17 % 5`?'),
    [('3 and 2', '3 dan 2'), ('3.4 and 2', '3.4 dan 2'), ('2 and 3', '2 dan 3')], 0,
    ('`//` is floor division (how many whole times), `%` is the remainder: 17 = 3 × 5 + 2.',
     '`//` adalah pembagian bulat ke bawah (berapa kali utuh), `%` adalah sisanya: 17 = 3 × 5 + 2.')),
  Q(('What does `0.1 + 0.2 == 0.3` give?', 'Apa hasil `0.1 + 0.2 == 0.3`?'),
    [('`True`', '`True`'), ('`False`', '`False`'), ('An error', 'Error')], 1,
    ('Binary floats cannot store 0.1 exactly, so the sum is 0.30000000000000004. Compare floats with `math.isclose`.',
     'Float biner tidak bisa menyimpan 0.1 dengan tepat, jadi jumlahnya 0.30000000000000004. Bandingkan float dengan `math.isclose`.')),
  Q(('What is `2 + 3 * 4 ** 2`?', 'Berapa `2 + 3 * 4 ** 2`?'),
    [('400', '400'), ('50', '50'), ('98', '98')], 1,
    ('`**` binds tightest (16), then `*` (48), then `+` (50).', '`**` paling kuat (16), lalu `*` (48), lalu `+` (50).')),
  Q(('Why is `x != 0 and 10 / x > 1` safe when `x` is 0?', 'Mengapa `x != 0 and 10 / x > 1` aman ketika `x` bernilai 0?'),
    [('`and` stops at the first false part, so the division never runs', '`and` berhenti di bagian pertama yang salah, jadi pembagian tidak pernah dijalankan'), ('Python ignores division by zero inside `and`', 'Python mengabaikan pembagian nol di dalam `and`'), ('It is not safe', 'Tidak aman')], 0,
    ('This is short-circuit evaluation: when the left side of `and` is false, the result is already known.',
     'Ini evaluasi short-circuit: ketika sisi kiri `and` salah, hasilnya sudah pasti.')),
], [
  T(('Minutes to hours', 'Menit ke jam'),
    ('''
    Read a number of minutes (a whole number, 0 or more) and print the hours and the remaining minutes, separated by a space.

    ```text
    input: 135     output: 2 15
    ```
    ''', '''
    Baca jumlah menit (bilangan bulat, 0 atau lebih) lalu cetak jumlah jam dan sisa menitnya, dipisah satu spasi.

    ```text
    input: 135     output: 2 15
    ```
    '''),
    '''
    minutes = int(input())
    @TODO@
    ''',
    '''
    minutes = int(input())
    print(minutes // 60, minutes % 60)
    ''',
    [('135\n', '2 15\n'), ('59\n', '0 59\n'), ('60\n', '1 0\n'), ('0\n', '0 0\n'), ('1441\n', '24 1\n')],
    ('''
    **Theory.** `//` and `%` always go together: `a == (a // b) * b + a % b`. Here `//` counts whole hours and `%` gives the minutes that are left.

    **Practice.** `minutes / 60` gives a float such as `2.25`, which is not what is asked. `divmod(minutes, 60)` returns both numbers at once: `h, m = divmod(minutes, 60)`.
    ''', '''
    **Teori.** `//` dan `%` selalu berpasangan: `a == (a // b) * b + a % b`. Di sini `//` menghitung jam utuh dan `%` memberi sisa menitnya.

    **Praktik.** `minutes / 60` menghasilkan float seperti `2.25`, bukan yang diminta. `divmod(minutes, 60)` mengembalikan keduanya sekaligus: `h, m = divmod(minutes, 60)`.
    ''')),
  T(('Leap year', 'Tahun kabisat'),
    ('''
    Read a year and print `True` if it is a leap year, otherwise `False`. A year is a leap year if it is divisible by 4, except years divisible by 100, which are leap years only when they are also divisible by 400.
    ''', '''
    Baca sebuah tahun lalu cetak `True` jika tahun kabisat, selain itu `False`. Tahun kabisat habis dibagi 4, kecuali tahun yang habis dibagi 100, yang hanya kabisat jika juga habis dibagi 400.
    '''),
    '''
    year = int(input())
    @TODO@
    ''',
    '''
    year = int(input())
    print(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))
    ''',
    [('2024\n', 'True\n'), ('1900\n', 'False\n'), ('2000\n', 'True\n'), ('2023\n', 'False\n'), ('2100\n', 'False\n')],
    ('''
    **Theory.** `n % k == 0` means "n is divisible by k". Comparisons give `True` or `False`, and `and`/`or` combine them; printing a boolean shows `True` or `False`.

    **Practice.** Write the rule exactly as stated and test the tricky years: 1900 (divisible by 100, not 400) is not a leap year, 2000 is. Without the brackets, `and` binds tighter than `or` and the meaning changes.
    ''', '''
    **Teori.** `n % k == 0` berarti "n habis dibagi k". Perbandingan menghasilkan `True` atau `False`, dan `and`/`or` menggabungkannya; mencetak boolean menampilkan `True` atau `False`.

    **Praktik.** Tulis aturannya persis seperti kalimatnya lalu uji tahun yang menjebak: 1900 (habis dibagi 100, tidak habis dibagi 400) bukan kabisat, 2000 kabisat. Tanpa kurung, `and` lebih kuat daripada `or` dan artinya berubah.
    ''')),
])

exam(L, 'strings', [
  Q(('What is `"python"[1:4]`?', 'Apa hasil `"python"[1:4]`?'),
    [('`"pyt"`', '`"pyt"`'), ('`"yth"`', '`"yth"`'), ('`"ytho"`', '`"ytho"`')], 1,
    ('Slices start at the first index and stop before the second: indexes 1, 2 and 3.', 'Slice dimulai dari indeks pertama dan berhenti sebelum indeks kedua: indeks 1, 2, dan 3.')),
  Q(('What happens with `s = "cat"; s[0] = "b"`?', 'Apa yang terjadi pada `s = "cat"; s[0] = "b"`?'),
    [('`s` becomes `"bat"`', '`s` menjadi `"bat"`'), ('A `TypeError`: strings cannot be changed', '`TypeError`: string tidak bisa diubah'), ('A new character is inserted', 'Karakter baru disisipkan')], 1,
    ('Strings are immutable. Build a new one instead: `"b" + s[1:]`.', 'String bersifat immutable. Buat string baru: `"b" + s[1:]`.')),
  Q(('What does `"a,b,,c".split(",")` return?', 'Apa hasil `"a,b,,c".split(",")`?'),
    [("`['a', 'b', 'c']`", "`['a', 'b', 'c']`"), ("`['a', 'b', '', 'c']`", "`['a', 'b', '', 'c']`"), ('`"abc"`', '`"abc"`')], 1,
    ('With a separator, `split` keeps empty pieces between two separators. Without an argument it splits on runs of whitespace and drops empty pieces.',
     'Dengan pemisah, `split` mempertahankan bagian kosong di antara dua pemisah. Tanpa argumen, ia memisah berdasarkan spasi berurutan dan membuang bagian kosong.')),
  Q(('Which call joins `["a", "b", "c"]` into `"a-b-c"`?', 'Panggilan mana yang menggabungkan `["a", "b", "c"]` menjadi `"a-b-c"`?'),
    [('`["a", "b", "c"].join("-")`', '`["a", "b", "c"].join("-")`'), ('`"-".join(["a", "b", "c"])`', '`"-".join(["a", "b", "c"])`'), ('`join("-", ["a", "b", "c"])`', '`join("-", ["a", "b", "c"])`')], 1,
    ('`join` is a method of the separator string and takes the list.', '`join` adalah method dari string pemisah dan menerima list-nya.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name in any mix of upper and lower case, with single spaces between the words. Print the name with each word capitalised on the first line, and the initials in upper case on the second.

    ```text
    input: budi SANTOSO     output: Budi Santoso
                                    BS
    ```
    ''', '''
    Baca nama lengkap dengan campuran huruf besar dan kecil, dengan satu spasi di antara kata. Cetak nama dengan setiap kata berhuruf kapital di awal pada baris pertama, dan inisialnya dalam huruf besar di baris kedua.

    ```text
    input: budi SANTOSO     output: Budi Santoso
                                    BS
    ```
    '''),
    '''
    name = input()
    @TODO@
    ''',
    '''
    name = input()
    words = name.split()
    print(" ".join(w.capitalize() for w in words))
    print("".join(w[0].upper() for w in words))
    ''',
    [('budi SANTOSO\n', 'Budi Santoso\nBS\n'), ('ada lovelace\n', 'Ada Lovelace\nAL\n'), ('guido van rossum\n', 'Guido Van Rossum\nGVR\n'), ('X\n', 'X\nX\n')],
    ('''
    **Theory.** `split()` breaks text into words, `capitalize()` gives one capital letter followed by lower case, and `"sep".join(items)` puts pieces back together. Indexing `w[0]` takes the first character.

    **Practice.** `name.title()` is tempting but also capitalises letters after apostrophes (`o'neil` → `O'Neil`) and does not lower the rest in every case you might expect; splitting into words keeps you in control. Generator expressions inside `join` avoid building temporary lists by hand.
    ''', '''
    **Teori.** `split()` memecah teks menjadi kata, `capitalize()` memberi satu huruf besar diikuti huruf kecil, dan `"pemisah".join(isi)` menyatukan kembali potongannya. Indeks `w[0]` mengambil karakter pertama.

    **Praktik.** `name.title()` menggoda, tetapi juga mengubah huruf setelah apostrof (`o'neil` → `O'Neil`) dan tidak selalu sesuai harapan; memecah menjadi kata membuatmu tetap memegang kendali. Ekspresi generator di dalam `join` menghindari membuat list sementara secara manual.
    ''')),
  T(('Palindrome', 'Palindrom'),
    ('''
    Read a line of text and print `YES` if it reads the same backwards when you ignore spaces and upper/lower case, otherwise `NO`.

    ```text
    input: Never odd or even     output: YES
    ```
    ''', '''
    Baca satu baris teks lalu cetak `YES` jika terbaca sama dari belakang ketika spasi dan huruf besar/kecil diabaikan, selain itu `NO`.

    ```text
    input: Never odd or even     output: YES
    ```
    '''),
    '''
    text = input()
    @TODO@
    ''',
    '''
    text = input()
    cleaned = text.replace(" ", "").lower()
    print("YES" if cleaned == cleaned[::-1] else "NO")
    ''',
    [('Never odd or even\n', 'YES\n'), ('kasur rusak\n', 'YES\n'), ('codepedia\n', 'NO\n'), ('A\n', 'YES\n'), ('ab ba c\n', 'NO\n')],
    ('''
    **Theory.** `[::-1]` is a slice with step -1: it walks the string backwards and builds a reversed copy. `lower()` makes the comparison ignore case.

    **Practice.** Clean the text first, then compare it with its reverse. Forgetting to remove spaces makes "Never odd or even" fail: reversed, its spaces land in different places ("neve ro ddo reven").
    ''', '''
    **Teori.** `[::-1]` adalah slice dengan langkah -1: ia berjalan mundur di string dan membuat salinan terbalik. `lower()` membuat perbandingan mengabaikan huruf besar/kecil.

    **Praktik.** Bersihkan teksnya dulu, lalu bandingkan dengan kebalikannya. Lupa menghapus spasi membuat "Never odd or even" gagal: setelah dibalik, spasinya berada di tempat lain ("neve ro ddo reven").
    ''')),
])

exam(L, 'input-output', [
  Q(('How do you read three numbers given on one line, like `3 8 1`?', 'Bagaimana membaca tiga angka yang diberikan dalam satu baris, seperti `3 8 1`?'),
    [('`a, b, c = int(input())`', '`a, b, c = int(input())`'), ('`a, b, c = map(int, input().split())`', '`a, b, c = map(int, input().split())`'), ('`a = input(); b = input(); c = input()`', '`a = input(); b = input(); c = input()`')], 1,
    ('`split()` cuts the line into pieces and `map(int, ...)` converts each one; unpacking assigns them.', '`split()` memotong baris menjadi bagian dan `map(int, ...)` mengonversi masing-masing; unpacking membagikannya.')),
  Q(('What does `f"{3.14159:.2f}"` produce?', 'Apa hasil `f"{3.14159:.2f}"`?'),
    [('`3.14`', '`3.14`'), ('`3.15`', '`3.15`'), ('`3.1`', '`3.1`')], 0,
    ('`.2f` means fixed-point with two decimals, rounded.', '`.2f` berarti format desimal tetap dengan dua angka di belakang koma, dibulatkan.')),
  Q(('How do you read every line until the input ends?', 'Bagaimana membaca setiap baris sampai input habis?'),
    [('`while True: input()` and nothing else', '`while True: input()` saja'), ('`for line in sys.stdin:`', '`for line in sys.stdin:`'), ('`input(all=True)`', '`input(all=True)`')], 1,
    ('Looping over `sys.stdin` stops at the end of the input. `input()` raises `EOFError` there instead.', 'Loop atas `sys.stdin` berhenti di akhir input. `input()` justru memunculkan `EOFError` di sana.')),
  Q(('What is the result of `print("a", "b", sep="-", end="!\\n")`?', 'Apa hasil `print("a", "b", sep="-", end="!\\n")`?'),
    [('`a b!`', '`a b!`'), ('`a-b!`', '`a-b!`'), ('`a-b-!`', '`a-b-!`')], 1,
    ('`sep` goes between the arguments and `end` after the last one.', '`sep` ada di antara argumen dan `end` setelah argumen terakhir.')),
], [
  T(('Sum and average', 'Jumlah dan rata-rata'),
    ('''
    The first line holds `n`, the second line `n` whole numbers separated by spaces (n ≥ 1). Print their sum on the first line and their average with two decimals on the second.

    ```text
    input: 4             output: 20
           2 9 4 5               5.00
    ```
    ''', '''
    Baris pertama berisi `n`, baris kedua berisi `n` bilangan bulat dipisah spasi (n ≥ 1). Cetak jumlahnya di baris pertama dan rata-ratanya dengan dua desimal di baris kedua.

    ```text
    input: 4             output: 20
           2 9 4 5               5.00
    ```
    '''),
    '''
    n = int(input())
    @TODO@
    ''',
    '''
    n = int(input())
    numbers = list(map(int, input().split()))
    total = sum(numbers)
    print(total)
    print(f"{total / n:.2f}")
    ''',
    [('4\n2 9 4 5\n', '20\n5.00\n'), ('1\n7\n', '7\n7.00\n'), ('3\n1 2 2\n', '5\n1.67\n'), ('5\n-3 0 3 10 -10\n', '0\n0.00\n')],
    ('''
    **Theory.** One `input()` reads one line, however many numbers it holds. `split()` turns it into a list of strings and `map(int, ...)` converts each one. Dividing with `/` always gives a float, which `:.2f` shows with two decimals.

    **Practice.** Reading the numbers with `n` separate `input()` calls fails here, because all numbers are on the same line. Use `sum()` instead of a manual loop, and format only when printing.
    ''', '''
    **Teori.** Satu `input()` membaca satu baris, berapa pun angka di dalamnya. `split()` mengubahnya menjadi list string dan `map(int, ...)` mengonversi masing-masing. Pembagian `/` selalu menghasilkan float, yang ditampilkan `:.2f` dengan dua desimal.

    **Praktik.** Membaca angka dengan `n` kali `input()` gagal di sini, karena semua angka ada di baris yang sama. Pakai `sum()` alih-alih loop manual, dan format hanya saat mencetak.
    ''')),
  T(('Receipt', 'Struk'),
    ('''
    Each input line holds an item name (one word) and a price (a whole number), separated by a space, until the input ends. Print each item as a row with the name left-aligned in 10 characters and the price right-aligned in 8, then a line of 18 `-`, then `TOTAL` aligned the same way.

    ```text
    input:  tea 4500        output: tea           4500
            bread 12000             bread        12000
                                    ------------------
                                    TOTAL        16500
    ```
    ''', '''
    Setiap baris input berisi nama barang (satu kata) dan harga (bilangan bulat), dipisah spasi, sampai input habis. Cetak setiap barang sebagai satu baris dengan nama rata kiri dalam 10 karakter dan harga rata kanan dalam 8, lalu satu baris berisi 18 `-`, lalu `TOTAL` dengan perataan yang sama.

    ```text
    input:  tea 4500        output: tea           4500
            bread 12000             bread        12000
                                    ------------------
                                    TOTAL        16500
    ```
    '''),
    '''
    import sys

    total = 0
    for line in sys.stdin:
        @TODO@
        pass
    ''',
    '''
    import sys

    total = 0
    for line in sys.stdin:
        name, price = line.split()
        price = int(price)
        total += price
        print(f"{name:<10}{price:>8}")
    print("-" * 18)
    print(f"{'TOTAL':<10}{total:>8}")
    ''',
    [('tea 4500\nbread 12000\n', 'tea           4500\nbread        12000\n------------------\nTOTAL        16500\n'),
     ('rice 72000\n', 'rice         72000\n------------------\nTOTAL        72000\n'),
     ('a 1\nb 2\nc 3\n', 'a                1\nb                2\nc                3\n------------------\nTOTAL            6\n')],
    ('''
    **Theory.** Format specs set width and alignment: `:<10` pads on the right to 10 characters, `:>8` pads on the left to 8. Looping over `sys.stdin` reads lines until the input ends.

    **Practice.** Keep a running total while printing each row, and print the total after the loop, not inside it. Aligning `TOTAL` with the same `:<10` keeps the column straight.
    ''', '''
    **Teori.** Spesifikasi format mengatur lebar dan perataan: `:<10` mengisi spasi di kanan sampai 10 karakter, `:>8` mengisi di kiri sampai 8. Loop atas `sys.stdin` membaca baris sampai input habis.

    **Praktik.** Simpan total berjalan sambil mencetak tiap baris, dan cetak totalnya setelah loop, bukan di dalamnya. Meratakan `TOTAL` dengan `:<10` yang sama menjaga kolom tetap lurus.
    ''')),
])
