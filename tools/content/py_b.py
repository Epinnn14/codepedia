from gen import *
L = 'python'

exam(L, 'conditionals', [
  Q(('Which values count as false in an `if`?', 'Nilai mana yang dianggap salah dalam `if`?'),
    [('Only `False`', 'Hanya `False`'), ('`False`, `None`, `0`, `""` and empty collections', '`False`, `None`, `0`, `""`, dan koleksi kosong'), ('Every string', 'Semua string')], 1,
    ('Python treats zero, empty and `None` values as false; everything else is true. That is why `if items:` checks for a non-empty list.',
     'Python menganggap nol, kosong, dan `None` sebagai salah; selain itu benar. Itulah sebabnya `if items:` memeriksa list yang tidak kosong.')),
  Q(('In an `if` / `elif` chain, how many branches run?', 'Dalam rangkaian `if` / `elif`, berapa cabang yang dijalankan?'),
    [('Every branch whose condition is true', 'Setiap cabang yang kondisinya benar'), ('At most one: the first true one', 'Paling banyak satu: yang pertama benar'), ('Always exactly one', 'Selalu tepat satu')], 1,
    ('Python tests the conditions in order and runs only the first one that is true. With no `else`, possibly none runs.',
     'Python memeriksa kondisi berurutan dan hanya menjalankan yang pertama benar. Tanpa `else`, bisa saja tidak ada yang dijalankan.')),
  Q(('What does `"pass" if score >= 60 else "fail"` give for `score = 60`?', 'Apa hasil `"pass" if score >= 60 else "fail"` untuk `score = 60`?'),
    [('`"pass"`', '`"pass"`'), ('`"fail"`', '`"fail"`'), ('A syntax error', 'Error sintaks')], 0,
    ('A conditional expression picks the first value when the condition is true; 60 >= 60 is true.', 'Ekspresi kondisional memilih nilai pertama ketika kondisinya benar; 60 >= 60 bernilai benar.')),
  Q(('In `match command:`, what does `case _:` match?', 'Di `match command:`, apa yang dicocokkan `case _:`?'),
    [('Only an empty string', 'Hanya string kosong'), ('Anything not matched by an earlier case', 'Apa pun yang tidak cocok dengan case sebelumnya'), ('Only underscores', 'Hanya garis bawah')], 1,
    ('`_` is the wildcard pattern, like a final `else`.', '`_` adalah pola wildcard, seperti `else` terakhir.')),
], [
  T(('Grade', 'Nilai huruf'),
    ('''
    Read a score from 0 to 100 and print its grade: `A` for 85 and above, `B` for 70 to 84, `C` for 55 to 69, `D` for 40 to 54 and `E` below 40. If the number is outside 0 to 100, print `invalid`.
    ''', '''
    Baca skor dari 0 sampai 100 lalu cetak nilai hurufnya: `A` untuk 85 ke atas, `B` untuk 70 sampai 84, `C` untuk 55 sampai 69, `D` untuk 40 sampai 54, dan `E` di bawah 40. Jika angkanya di luar 0 sampai 100, cetak `invalid`.
    '''),
    '''
    score = int(input())
    @TODO@
    ''',
    '''
    score = int(input())
    if not 0 <= score <= 100:
        print("invalid")
    elif score >= 85:
        print("A")
    elif score >= 70:
        print("B")
    elif score >= 55:
        print("C")
    elif score >= 40:
        print("D")
    else:
        print("E")
    ''',
    [('85\n', 'A\n'), ('84\n', 'B\n'), ('55\n', 'C\n'), ('40\n', 'D\n'), ('0\n', 'E\n'), ('101\n', 'invalid\n'), ('-5\n', 'invalid\n')],
    ('''
    **Theory.** An `if`/`elif` chain stops at the first true condition, so after `score >= 85` fails you already know the score is below 85; the next test only needs `score >= 70`. Chained comparisons like `0 <= score <= 100` read like maths.

    **Practice.** Check the invalid case first (a guard), then go from the highest grade down. The boundaries are where mistakes hide: test 84, 85, 55 and 40, exactly what the hidden tests do.
    ''', '''
    **Teori.** Rangkaian `if`/`elif` berhenti di kondisi pertama yang benar, jadi setelah `score >= 85` gagal kamu sudah tahu skornya di bawah 85; tes berikutnya cukup `score >= 70`. Perbandingan berantai seperti `0 <= score <= 100` terbaca seperti matematika.

    **Praktik.** Periksa kasus tidak valid lebih dulu (guard), lalu mulai dari nilai tertinggi ke bawah. Batas-batasnya adalah tempat kesalahan bersembunyi: uji 84, 85, 55, dan 40, persis yang dilakukan tes.
    ''')),
  T(('Triangle type', 'Jenis segitiga'),
    ('''
    Read three side lengths (whole numbers) on one line. Print `not a triangle` if they cannot form a triangle (the sum of any two sides must be greater than the third), otherwise `equilateral` (all equal), `isosceles` (exactly two equal) or `scalene` (all different).
    ''', '''
    Baca tiga panjang sisi (bilangan bulat) dalam satu baris. Cetak `not a triangle` jika tidak bisa membentuk segitiga (jumlah dua sisi mana pun harus lebih besar dari sisi ketiga), selain itu `equilateral` (semua sama), `isosceles` (tepat dua sama), atau `scalene` (semua berbeda).
    '''),
    '''
    a, b, c = map(int, input().split())
    @TODO@
    ''',
    '''
    a, b, c = map(int, input().split())
    if a + b <= c or a + c <= b or b + c <= a:
        print("not a triangle")
    elif a == b == c:
        print("equilateral")
    elif a == b or b == c or a == c:
        print("isosceles")
    else:
        print("scalene")
    ''',
    [('3 3 3\n', 'equilateral\n'), ('5 5 8\n', 'isosceles\n'), ('3 4 5\n', 'scalene\n'), ('1 2 3\n', 'not a triangle\n'), ('8 5 5\n', 'isosceles\n'), ('10 1 1\n', 'not a triangle\n')],
    ('''
    **Theory.** Order matters in an `elif` chain: "equilateral" must be checked before "isosceles", because three equal sides also have two equal sides. `a == b == c` is a chained comparison meaning `a == b and b == c`.

    **Practice.** Reject impossible input first. `1 2 3` looks fine but is flat: 1 + 2 is not greater than 3. Sorting the sides (`a, b, c = sorted(...)`) lets you check just `a + b <= c`.
    ''', '''
    **Teori.** Urutan penting dalam rangkaian `elif`: "equilateral" harus diperiksa sebelum "isosceles", karena tiga sisi sama juga punya dua sisi sama. `a == b == c` adalah perbandingan berantai yang berarti `a == b and b == c`.

    **Praktik.** Tolak input yang mustahil lebih dulu. `1 2 3` tampak wajar tetapi rata: 1 + 2 tidak lebih besar dari 3. Mengurutkan sisi (`a, b, c = sorted(...)`) membuatmu cukup memeriksa `a + b <= c`.
    ''')),
])

exam(L, 'loops', [
  Q(('What does `range(2, 10, 3)` produce?', 'Apa yang dihasilkan `range(2, 10, 3)`?'),
    [('2, 5, 8', '2, 5, 8'), ('2, 5, 8, 11', '2, 5, 8, 11'), ('3, 6, 9', '3, 6, 9')], 0,
    ('Start at 2, step 3, stop before 10.', 'Mulai dari 2, langkah 3, berhenti sebelum 10.')),
  Q(('What does `break` do inside a nested loop?', 'Apa yang dilakukan `break` di dalam loop bersarang?'),
    [('Leaves all loops', 'Keluar dari semua loop'), ('Leaves only the innermost loop', 'Keluar hanya dari loop paling dalam'), ('Skips to the next iteration', 'Melompat ke iterasi berikutnya')], 1,
    ('`break` exits the loop it is directly in. `continue` skips to the next iteration.', '`break` keluar dari loop tempat ia berada langsung. `continue` melompat ke iterasi berikutnya.')),
  Q(('When does the `else` of a `for` loop run?', 'Kapan `else` dari loop `for` dijalankan?'),
    [('When the loop body raised an error', 'Ketika isi loop memunculkan error'), ('When the loop finished without `break`', 'Ketika loop selesai tanpa `break`'), ('Never', 'Tidak pernah')], 1,
    ('A loop `else` is for "searched everything and did not find it", the case where no `break` happened.', '`else` pada loop dipakai untuk kasus "sudah mencari semuanya dan tidak ketemu", yaitu ketika tidak ada `break`.')),
  Q(('Why can `while n != 0: n -= 2` run forever?', 'Mengapa `while n != 0: n -= 2` bisa berjalan selamanya?'),
    [('If `n` starts odd, it skips over 0', 'Jika `n` awalnya ganjil, ia melompati 0'), ('`-=` is not allowed in loops', '`-=` tidak boleh dipakai dalam loop'), ('It cannot: `while` stops after 1000 rounds', 'Tidak bisa: `while` berhenti setelah 1000 putaran')], 0,
    ('Starting at 5: 3, 1, -1, … never equals 0. Prefer conditions like `n > 0`.', 'Mulai dari 5: 3, 1, -1, … tidak pernah sama dengan 0. Utamakan kondisi seperti `n > 0`.')),
], [
  T(('Sum of digits', 'Jumlah digit'),
    ('''
    Read a non-negative whole number and print the sum of its digits. Use a loop with `% 10` and `// 10`, not string conversion (both pass the tests, but the arithmetic way is the point of this task).

    ```text
    input: 9045     output: 18
    ```
    ''', '''
    Baca bilangan bulat tidak negatif lalu cetak jumlah digitnya. Pakai loop dengan `% 10` dan `// 10`, bukan konversi string (keduanya lolos tes, tetapi cara aritmetika adalah inti soal ini).

    ```text
    input: 9045     output: 18
    ```
    '''),
    '''
    n = int(input())
    total = 0
    @TODO@
    print(total)
    ''',
    '''
    n = int(input())
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    print(total)
    ''',
    [('9045\n', '18\n'), ('0\n', '0\n'), ('7\n', '7\n'), ('99999\n', '45\n'), ('1000000\n', '1\n')],
    ('''
    **Theory.** `n % 10` is the last digit and `n // 10` removes it. Repeating while `n > 0` visits every digit, right to left. A `while` loop fits because the number of rounds depends on the data.

    **Practice.** Use `n > 0`, not `n != 0`, as the condition; it also ends safely for negative input. For 0 the loop never runs and the sum stays 0, which is correct.
    ''', '''
    **Teori.** `n % 10` adalah digit terakhir dan `n // 10` membuangnya. Mengulang selama `n > 0` mengunjungi setiap digit dari kanan ke kiri. Loop `while` cocok karena jumlah putarannya bergantung pada data.

    **Praktik.** Pakai `n > 0`, bukan `n != 0`, sebagai kondisi; ini juga aman untuk input negatif. Untuk 0 loop tidak berjalan dan jumlahnya tetap 0, dan itu benar.
    ''')),
  T(('FizzBuzz', 'FizzBuzz'),
    ('''
    Read `n` and print the numbers from 1 to `n`, one per line, but print `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for multiples of both.
    ''', '''
    Baca `n` lalu cetak angka dari 1 sampai `n`, satu per baris, tetapi cetak `Fizz` untuk kelipatan 3, `Buzz` untuk kelipatan 5, dan `FizzBuzz` untuk kelipatan keduanya.
    '''),
    '''
    n = int(input())
    @TODO@
    ''',
    '''
    n = int(input())
    for i in range(1, n + 1):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
    ''',
    [('5\n', '1\n2\nFizz\n4\nBuzz\n'), ('15\n', '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n'), ('1\n', '1\n'), ('0\n', '')],
    ('''
    **Theory.** `range(1, n + 1)` counts from 1 to n inclusive, because the stop value is excluded. Divisible by both 3 and 5 means divisible by 15.

    **Practice.** Check the combined case first; if `% 3` came first, 15 would print `Fizz`. For `n = 0` the range is empty and nothing is printed.
    ''', '''
    **Teori.** `range(1, n + 1)` menghitung dari 1 sampai n, karena nilai berhentinya tidak ikut. Habis dibagi 3 dan 5 berarti habis dibagi 15.

    **Praktik.** Periksa kasus gabungan lebih dulu; jika `% 3` lebih dulu, 15 akan mencetak `Fizz`. Untuk `n = 0` range-nya kosong dan tidak ada yang dicetak.
    ''')),
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12) and print an `n × n` multiplication table. Each number takes 4 characters, right-aligned, with no space before the first column.

    ```text
    input: 3     output:    1   2   3
                            2   4   6
                            3   6   9
    ```
    ''', '''
    Baca `n` (1 sampai 12) lalu cetak tabel perkalian `n × n`. Setiap angka memakai 4 karakter, rata kanan, tanpa spasi tambahan sebelum kolom pertama.

    ```text
    input: 3     output:    1   2   3
                            2   4   6
                            3   6   9
    ```
    '''),
    '''
    n = int(input())
    @TODO@
    ''',
    '''
    n = int(input())
    for row in range(1, n + 1):
        print("".join(f"{row * col:4}" for col in range(1, n + 1)))
    ''',
    [('3\n', '   1   2   3\n   2   4   6\n   3   6   9\n'), ('1\n', '   1\n'), ('4\n', '   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16\n')],
    ('''
    **Theory.** A nested loop visits every (row, column) pair: the inner loop runs completely for each round of the outer one. `f"{x:4}"` pads a number to width 4, aligned right.

    **Practice.** Build each row as one string (with `join`) and print it once. Printing with `end=""` inside the inner loop also works, but then you must remember a `print()` after it to end the line.
    ''', '''
    **Teori.** Loop bersarang mengunjungi setiap pasangan (baris, kolom): loop dalam berjalan sampai habis untuk setiap putaran loop luar. `f"{x:4}"` mengisi angka sampai lebar 4, rata kanan.

    **Praktik.** Susun setiap baris sebagai satu string (dengan `join`) lalu cetak sekali. Mencetak dengan `end=""` di loop dalam juga bisa, tetapi kamu harus ingat `print()` setelahnya untuk mengakhiri baris.
    ''')),
])

exam(L, 'functions', [
  Q(('What does a function without `return` give back?', 'Apa yang dikembalikan fungsi tanpa `return`?'),
    [('`0`', '`0`'), ('`None`', '`None`'), ('An error', 'Error')], 1,
    ('Every function returns something; without `return`, it is `None`.', 'Setiap fungsi mengembalikan sesuatu; tanpa `return`, nilainya `None`.')),
  Q(('In `def f(a, b=2)`, what does `f(5)` set `b` to?', 'Pada `def f(a, b=2)`, `f(5)` membuat `b` bernilai berapa?'),
    [('5', '5'), ('2', '2'), ('`None`', '`None`')], 1,
    ('`b` keeps its default 2 because only `a` was passed.', '`b` tetap bernilai bawaan 2 karena hanya `a` yang dioper.')),
  Q(('A variable assigned inside a function is…', 'Variabel yang diberi nilai di dalam fungsi adalah…'),
    [('Global everywhere', 'Global di mana-mana'), ('Local to that call', 'Lokal untuk panggilan itu'), ('Shared by all functions', 'Dipakai bersama semua fungsi')], 1,
    ('Assignment inside a function creates a local name that disappears when the call ends.', 'Penugasan di dalam fungsi membuat nama lokal yang hilang ketika panggilan selesai.')),
  Q(('What must every recursive function have?', 'Apa yang wajib dimiliki setiap fungsi rekursif?'),
    [('A loop', 'Loop'), ('A base case that stops the calls', 'Kasus dasar yang menghentikan panggilan'), ('A global variable', 'Variabel global')], 1,
    ('Without a base case the calls never stop and Python raises `RecursionError`.', 'Tanpa kasus dasar panggilan tidak pernah berhenti dan Python memunculkan `RecursionError`.')),
], [
  T(('Primes up to n', 'Bilangan prima sampai n'),
    ('''
    Write a function `is_prime(n)` that returns `True` when `n` is prime. Then read `n` and print all primes from 2 to `n` on one line, separated by spaces (print an empty line if there are none).
    ''', '''
    Tulis fungsi `is_prime(n)` yang mengembalikan `True` jika `n` prima. Lalu baca `n` dan cetak semua bilangan prima dari 2 sampai `n` dalam satu baris, dipisah spasi (cetak baris kosong jika tidak ada).
    '''),
    '''
    def is_prime(n):
        @TODO@
        return False


    n = int(input())
    print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
    ''',
    '''
    def is_prime(n):
        if n < 2:
            return False
        d = 2
        while d * d <= n:
            if n % d == 0:
                return False
            d += 1
        return True


    n = int(input())
    print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
    ''',
    [('10\n', '2 3 5 7\n'), ('2\n', '2\n'), ('1\n', '\n'), ('30\n', '2 3 5 7 11 13 17 19 23 29\n'), ('97\n', '2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97\n')],
    ('''
    **Theory.** A function packs one job behind a name, so the main code reads as a sentence. `return` ends the function immediately, which makes early exits (`return False` on the first divisor) natural.

    **Practice.** You only need to try divisors up to the square root (`d * d <= n`): if `n` had a factor larger than that, it would also have one smaller. Handle 0 and 1 first, because they are not prime.
    ''', '''
    **Teori.** Fungsi membungkus satu tugas di balik sebuah nama, sehingga kode utama terbaca seperti kalimat. `return` langsung mengakhiri fungsi, sehingga keluar lebih awal (`return False` pada pembagi pertama) terasa wajar.

    **Praktik.** Cukup coba pembagi sampai akar kuadrat (`d * d <= n`): jika `n` punya faktor lebih besar dari itu, ia pasti juga punya faktor yang lebih kecil. Tangani 0 dan 1 lebih dulu, karena keduanya bukan prima.
    ''')),
  T(('Greatest common divisor', 'Faktor persekutuan terbesar'),
    ('''
    Write a **recursive** function `gcd(a, b)` using Euclid's rule: `gcd(a, 0) = a` and `gcd(a, b) = gcd(b, a % b)`. Read two non-negative whole numbers on one line and print their greatest common divisor.
    ''', '''
    Tulis fungsi **rekursif** `gcd(a, b)` dengan aturan Euclid: `gcd(a, 0) = a` dan `gcd(a, b) = gcd(b, a % b)`. Baca dua bilangan bulat tidak negatif dalam satu baris lalu cetak faktor persekutuan terbesarnya.
    '''),
    '''
    def gcd(a, b):
        @TODO@
        return a


    a, b = map(int, input().split())
    print(gcd(a, b))
    ''',
    '''
    def gcd(a, b):
        if b == 0:
            return a
        return gcd(b, a % b)


    a, b = map(int, input().split())
    print(gcd(a, b))
    ''',
    [('48 18\n', '6\n'), ('17 5\n', '1\n'), ('0 9\n', '9\n'), ('100 0\n', '100\n'), ('1071 462\n', '21\n')],
    ('''
    **Theory.** A recursive function calls itself on a smaller problem and needs a base case. Each call gets its own frame with its own `a` and `b`; `a % b` shrinks the numbers quickly, so even large inputs need few calls.

    **Practice.** Put the base case (`b == 0`) first. Return the recursive call's result (`return gcd(...)`); calling it without `return` throws the answer away and the function returns `None`.
    ''', '''
    **Teori.** Fungsi rekursif memanggil dirinya sendiri pada masalah yang lebih kecil dan butuh kasus dasar. Setiap panggilan punya frame sendiri dengan `a` dan `b` miliknya; `a % b` mengecilkan angkanya dengan cepat, sehingga input besar pun hanya butuh sedikit panggilan.

    **Praktik.** Letakkan kasus dasar (`b == 0`) di awal. Kembalikan hasil panggilan rekursifnya (`return gcd(...)`); memanggil tanpa `return` membuang jawabannya dan fungsi mengembalikan `None`.
    ''')),
])

exam(L, 'collections', [
  Q(('What is `nums[-1]` for `nums = [4, 8, 15]`?', 'Berapa `nums[-1]` untuk `nums = [4, 8, 15]`?'),
    [('4', '4'), ('15', '15'), ('An `IndexError`', '`IndexError`')], 1,
    ('Negative indexes count from the end; -1 is the last item.', 'Indeks negatif dihitung dari belakang; -1 adalah item terakhir.')),
  Q(('What is the difference between `sorted(nums)` and `nums.sort()`?', 'Apa beda `sorted(nums)` dan `nums.sort()`?'),
    [('None', 'Tidak ada'), ('`sorted` returns a new list; `.sort()` changes the list and returns `None`', '`sorted` mengembalikan list baru; `.sort()` mengubah list itu dan mengembalikan `None`'), ('`.sort()` is only for strings', '`.sort()` hanya untuk string')], 1,
    ('Writing `nums = nums.sort()` is a classic bug: `nums` becomes `None`.', 'Menulis `nums = nums.sort()` adalah bug klasik: `nums` menjadi `None`.')),
  Q(('Why use a tuple instead of a list for a point `(x, y)`?', 'Mengapa memakai tuple alih-alih list untuk titik `(x, y)`?'),
    [('Tuples are faster to sort', 'Tuple lebih cepat diurutkan'), ('A fixed record that should not change, and it can be a dict key', 'Rekaman tetap yang tidak boleh berubah, dan bisa menjadi kunci dict'), ('Lists cannot hold numbers', 'List tidak bisa menyimpan angka')], 1,
    ('Tuples are immutable and hashable, so they suit fixed records and dictionary keys.', 'Tuple bersifat immutable dan hashable, jadi cocok untuk rekaman tetap dan kunci dictionary.')),
  Q(('What does `[x * 2 for x in range(4) if x % 2]` give?', 'Apa hasil `[x * 2 for x in range(4) if x % 2]`?'),
    [('`[0, 4]`', '`[0, 4]`'), ('`[2, 6]`', '`[2, 6]`'), ('`[0, 2, 4, 6]`', '`[0, 2, 4, 6]`')], 1,
    ('The filter keeps odd `x` (1 and 3) and doubles them.', 'Filternya menyimpan `x` ganjil (1 dan 3) lalu menggandakannya.')),
], [
  T(('Second largest', 'Terbesar kedua'),
    ('''
    Read whole numbers on one line and print the second largest **distinct** value. If there is no such value (all numbers equal, or only one number), print `none`.
    ''', '''
    Baca bilangan bulat dalam satu baris lalu cetak nilai terbesar kedua yang **berbeda**. Jika tidak ada nilai seperti itu (semua angka sama, atau hanya satu angka), cetak `none`.
    '''),
    '''
    nums = list(map(int, input().split()))
    @TODO@
    ''',
    '''
    nums = list(map(int, input().split()))
    distinct = sorted(set(nums), reverse=True)
    print(distinct[1] if len(distinct) >= 2 else "none")
    ''',
    [('3 9 4 9 7\n', '7\n'), ('5 5 5\n', 'none\n'), ('42\n', 'none\n'), ('-1 -5 -3\n', '-3\n'), ('1 2\n', '1\n')],
    ('''
    **Theory.** `set(...)` removes duplicates, and `sorted(..., reverse=True)` orders from largest to smallest, so index 1 is the second largest distinct value. `len` tells you whether that index exists.

    **Practice.** `sorted(nums)[-2]` fails on `3 9 4 9 7`: it returns 9 again because of the duplicate. Always check the length before indexing, or you get `IndexError` on short input.
    ''', '''
    **Teori.** `set(...)` membuang duplikat, dan `sorted(..., reverse=True)` mengurutkan dari terbesar ke terkecil, sehingga indeks 1 adalah nilai berbeda terbesar kedua. `len` memberi tahu apakah indeks itu ada.

    **Praktik.** `sorted(nums)[-2]` gagal pada `3 9 4 9 7`: hasilnya 9 lagi karena ada duplikat. Selalu periksa panjangnya sebelum mengakses indeks, atau kamu mendapat `IndexError` untuk input pendek.
    ''')),
  T(('Rotate a list', 'Memutar list'),
    ('''
    The first line holds the items (words separated by spaces), the second line a whole number `k`. Rotate the list `k` steps to the right (the last item moves to the front) and print it, separated by spaces. `k` can be larger than the list or 0.
    ''', '''
    Baris pertama berisi item (kata dipisah spasi), baris kedua bilangan bulat `k`. Putar list sebanyak `k` langkah ke kanan (item terakhir pindah ke depan) lalu cetak, dipisah spasi. `k` bisa lebih besar dari panjang list atau 0.
    '''),
    '''
    items = input().split()
    k = int(input())
    @TODO@
    ''',
    '''
    items = input().split()
    k = int(input())
    k %= len(items)
    rotated = items[-k:] + items[:-k]
    print(" ".join(rotated))
    ''',
    [('a b c d e\n2\n', 'd e a b c\n'), ('a b c\n0\n', 'a b c\n'), ('a b c\n3\n', 'a b c\n'), ('1 2 3 4\n5\n', '4 1 2 3\n'), ('x\n7\n', 'x\n')],
    ('''
    **Theory.** Slicing builds new lists: `items[-k:]` is the last `k` items and `items[:-k]` everything before them. `k % len(items)` reduces any `k` to a rotation between 0 and the length minus one.

    **Practice.** Reduce `k` first. Without `k %= len(items)`, rotating 4 items by 5 gives `items[-5:]` (the whole list) plus `items[:-5]` (empty): no rotation at all instead of one step. With `k = 0` the formula still works, because `items[-0:]` is the whole list and `items[:-0]` is empty. `collections.deque.rotate(k)` does the same job in place.
    ''', '''
    **Teori.** Slicing membuat list baru: `items[-k:]` adalah `k` item terakhir dan `items[:-k]` semua sebelumnya. `k % len(items)` memperkecil `k` berapa pun menjadi putaran antara 0 dan panjang list dikurangi satu.

    **Praktik.** Perkecil `k` lebih dulu. Tanpa `k %= len(items)`, memutar 4 item sebanyak 5 menghasilkan `items[-5:]` (seluruh list) ditambah `items[:-5]` (kosong): tidak berputar sama sekali, padahal seharusnya satu langkah. Dengan `k = 0` rumusnya tetap benar, karena `items[-0:]` adalah seluruh list dan `items[:-0]` kosong. `collections.deque.rotate(k)` melakukan hal yang sama secara langsung.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `d.get("x", 0)` return when `"x"` is not a key?', 'Apa hasil `d.get("x", 0)` ketika `"x"` bukan kunci?'),
    [('Raises `KeyError`', 'Memunculkan `KeyError`'), ('`0`', '`0`'), ('`None`', '`None`')], 1,
    ('`get` returns the default you give instead of raising `KeyError`.', '`get` mengembalikan nilai bawaan yang kamu berikan alih-alih memunculkan `KeyError`.')),
  Q(('Why can a list not be a dictionary key?', 'Mengapa list tidak bisa menjadi kunci dictionary?'),
    [('Lists are too slow', 'List terlalu lambat'), ('Lists are mutable, so their hash could change', 'List bersifat mutable, sehingga hash-nya bisa berubah'), ('Keys must be strings', 'Kunci harus string')], 1,
    ('A dict finds keys by their hash; a key whose content could change would get lost. Use a tuple instead.', 'Dict menemukan kunci lewat hash-nya; kunci yang isinya bisa berubah akan hilang. Pakai tuple sebagai gantinya.')),
  Q(('What is `{1, 2, 3} & {2, 3, 4}`?', 'Apa hasil `{1, 2, 3} & {2, 3, 4}`?'),
    [('`{1, 2, 3, 4}`', '`{1, 2, 3, 4}`'), ('`{2, 3}`', '`{2, 3}`'), ('`{1, 4}`', '`{1, 4}`')], 1,
    ('`&` is intersection (in both), `|` union, `-` difference, `^` symmetric difference.', '`&` adalah irisan (ada di keduanya), `|` gabungan, `-` selisih, `^` selisih simetris.')),
  Q(('How fast is `x in some_set` for a large set?', 'Seberapa cepat `x in sebuah_set` untuk set yang besar?'),
    [('About the same for any size', 'Kira-kira sama untuk ukuran berapa pun'), ('Slower the bigger the set, like a list', 'Makin lambat makin besar set-nya, seperti list'), ('It always scans every item', 'Selalu memeriksa setiap item')], 0,
    ('Sets and dicts use hashing, so membership takes about constant time. A list has to scan.', 'Set dan dict memakai hashing, jadi pemeriksaan keanggotaan butuh waktu hampir konstan. List harus memeriksa satu per satu.')),
], [
  T(('Top words', 'Kata terbanyak'),
    ('''
    Read text until the input ends. Count the words (split on whitespace, compare in lower case) and print the 3 most common as `word count`, one per line, from most to least common; when counts are equal, order alphabetically. Print fewer lines if there are fewer than 3 different words.
    ''', '''
    Baca teks sampai input habis. Hitung kata-katanya (pisah berdasarkan spasi, bandingkan dalam huruf kecil) lalu cetak 3 kata terbanyak sebagai `kata jumlah`, satu per baris, dari terbanyak ke tersedikit; jika jumlahnya sama, urutkan menurut abjad. Cetak lebih sedikit baris jika kata berbedanya kurang dari 3.
    '''),
    '''
    import sys

    words = sys.stdin.read().lower().split()
    @TODO@
    ''',
    '''
    import sys
    from collections import Counter

    words = sys.stdin.read().lower().split()
    counts = Counter(words)
    for word, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]:
        print(word, n)
    ''',
    [('the cat and the hat\nthe end\n', 'the 3\nand 1\ncat 1\n'), ('B a b A c\n', 'a 2\nb 2\nc 1\n'), ('one\n', 'one 1\n'), ('x y x y x z z z\n', 'x 3\nz 3\ny 2\n')],
    ('''
    **Theory.** A dictionary maps each word to its count; `Counter` does the counting for you. Sorting by a tuple key `(-count, word)` orders by count descending, then by word ascending.

    **Practice.** `Counter.most_common(3)` keeps ties in first-seen order, not alphabetical, so it fails the tie tests here. Sort explicitly when the order of ties matters, and slice `[:3]` so short inputs still work.
    ''', '''
    **Teori.** Dictionary memetakan setiap kata ke jumlahnya; `Counter` melakukan penghitungan untukmu. Mengurutkan dengan kunci tuple `(-jumlah, kata)` mengurutkan jumlah menurun, lalu kata menaik.

    **Praktik.** `Counter.most_common(3)` mempertahankan urutan kemunculan pertama untuk nilai yang sama, bukan urutan abjad, sehingga gagal pada tes seri di sini. Urutkan secara eksplisit ketika urutan nilai seri penting, dan potong `[:3]` agar input pendek tetap aman.
    ''')),
  T(('Common and only in one', 'Sama dan hanya di satu'),
    ('''
    Read two lines of words. Print three lines: the words that appear in both lines, the words only in the first line, and the words only in the second line. Each line lists its words sorted alphabetically and separated by spaces (an empty line if there are none).
    ''', '''
    Baca dua baris kata. Cetak tiga baris: kata yang muncul di kedua baris, kata yang hanya ada di baris pertama, dan kata yang hanya ada di baris kedua. Setiap baris berisi kata yang diurutkan menurut abjad dan dipisah spasi (baris kosong jika tidak ada).
    '''),
    '''
    a = set(input().split())
    b = set(input().split())
    @TODO@
    ''',
    '''
    a = set(input().split())
    b = set(input().split())
    for group in (a & b, a - b, b - a):
        print(" ".join(sorted(group)))
    ''',
    [('tea coffee milk\nmilk juice tea\n', 'milk tea\ncoffee\njuice\n'), ('a b\na b\n', 'a b\n\n\n'), ('x\ny\n', '\nx\ny\n'), ('a a b\nb b c c\n', 'b\na\nc\n')],
    ('''
    **Theory.** Sets store each value once and support set algebra: `&` (in both), `-` (in the first but not the second). Sets have no order, so sort before printing.

    **Practice.** Duplicates disappear automatically (`a a b` becomes `{a, b}`). Looping over a tuple of the three sets avoids writing three nearly identical `print` lines.
    ''', '''
    **Teori.** Set menyimpan setiap nilai sekali dan mendukung aljabar himpunan: `&` (ada di keduanya), `-` (ada di yang pertama tetapi tidak di yang kedua). Set tidak berurutan, jadi urutkan sebelum mencetak.

    **Praktik.** Duplikat hilang dengan sendirinya (`a a b` menjadi `{a, b}`). Loop atas tuple berisi tiga set menghindari menulis tiga baris `print` yang hampir sama.
    ''')),
])
