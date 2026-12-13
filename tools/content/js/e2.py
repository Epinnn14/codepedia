import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'javascript'

exam(L, 'conditionals', [
  Q(('Which value is falsy?', 'Nilai mana yang falsy?'),
    [('`"0"`', '`"0"`'), ('`[]`', '`[]`'), ('`NaN`', '`NaN`')], 2,
    ('Falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN` (and `-0`, `0n`). Strings and arrays with any content, even `"0"` and `[]`, are truthy.', 'Falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN` (dan `-0`, `0n`). String dan array berisi apa pun, bahkan `"0"` dan `[]`, bersifat truthy.')),
  Q(('What is wrong with a `switch` case that has no `break`?', 'Apa salahnya case `switch` tanpa `break`?'),
    [('Nothing', 'Tidak ada'), ('Execution falls through into the next case', 'Eksekusi jatuh ke case berikutnya'), ('It is a syntax error', 'Error sintaks')], 1,
    ('Add `break` (or `return`) unless falling through is intended and commented.', 'Tambahkan `break` (atau `return`) kecuali fall-through memang disengaja dan diberi komentar.')),
  Q(('What does `score >= 60 ? "pass" : "fail"` give for 60?', 'Apa hasil `score >= 60 ? "pass" : "fail"` untuk 60?'),
    [('`"pass"`', '`"pass"`'), ('`"fail"`', '`"fail"`'), ('`true`', '`true`')], 0,
    ('The condition is true, so the first value is chosen.', 'Kondisinya benar, jadi nilai pertama yang dipilih.')),
  Q(('How do you test that an array `items` is empty?', 'Bagaimana menguji bahwa array `items` kosong?'),
    [('`if (!items)`', '`if (!items)`'), ('`if (items.length === 0)`', '`if (items.length === 0)`'), ('`if (items == [])`', '`if (items == [])`')], 1,
    ('An empty array is truthy, and `==` compares references, not contents.', 'Array kosong bersifat truthy, dan `==` membandingkan referensi, bukan isi.')),
], [
  T(('Grade', 'Nilai huruf'),
    ('''
    Read a score from 0 to 100 and print its grade: `A` for 85 and above, `B` for 70 to 84, `C` for 55 to 69, `D` for 40 to 54 and `E` below 40. Outside 0 to 100, print `invalid`.
    ''', '''
    Baca skor dari 0 sampai 100 lalu cetak nilai hurufnya: `A` untuk 85 ke atas, `B` untuk 70 sampai 84, `C` untuk 55 sampai 69, `D` untuk 40 sampai 54, dan `E` di bawah 40. Di luar 0 sampai 100, cetak `invalid`.
    '''),
    '''
    const score = Number(prompt());
    @TODO@
    ''',
    '''
    const score = Number(prompt());
    if (score < 0 || score > 100) console.log("invalid");
    else if (score >= 85) console.log("A");
    else if (score >= 70) console.log("B");
    else if (score >= 55) console.log("C");
    else if (score >= 40) console.log("D");
    else console.log("E");
    ''',
    [('85\n', 'A\n'), ('84\n', 'B\n'), ('55\n', 'C\n'), ('40\n', 'D\n'), ('0\n', 'E\n'), ('101\n', 'invalid\n'), ('-5\n', 'invalid\n')],
    ('''
    **Theory.** An `if`/`else if` chain stops at the first true condition, so each later test only needs the lower bound. JavaScript has no chained comparison: `0 <= score <= 100` does not mean what it says (it compares `true` or `false` with 100). Write `score >= 0 && score <= 100`.

    **Practice.** Reject invalid input first, then go from the highest grade down. Test the boundaries (84, 85, 55, 40), exactly as the tests do.
    ''', '''
    **Teori.** Rangkaian `if`/`else if` berhenti di kondisi pertama yang benar, jadi tes berikutnya cukup memeriksa batas bawah. JavaScript tidak punya perbandingan berantai: `0 <= score <= 100` tidak berarti seperti tulisannya (yang dibandingkan dengan 100 adalah `true` atau `false`). Tulis `score >= 0 && score <= 100`.

    **Praktik.** Tolak input tidak valid lebih dulu, lalu mulai dari nilai tertinggi ke bawah. Uji batas-batasnya (84, 85, 55, 40), persis seperti yang dilakukan tes.
    ''')),
  T(('Triangle type', 'Jenis segitiga'),
    ('''
    Read three side lengths on one line. Print `not a triangle` if any two sides together are not longer than the third, otherwise `equilateral`, `isosceles` (exactly two equal) or `scalene`.
    ''', '''
    Baca tiga panjang sisi dalam satu baris. Cetak `not a triangle` jika ada dua sisi yang jumlahnya tidak lebih panjang dari sisi ketiga, selain itu `equilateral`, `isosceles` (tepat dua sama), atau `scalene`.
    '''),
    '''
    const [a, b, c] = prompt().split(" ").map(Number);
    @TODO@
    ''',
    '''
    const [a, b, c] = prompt().split(" ").map(Number).sort((x, y) => x - y);
    if (a + b <= c) console.log("not a triangle");
    else if (a === c) console.log("equilateral");
    else if (a === b || b === c) console.log("isosceles");
    else console.log("scalene");
    ''',
    [('3 3 3\n', 'equilateral\n'), ('5 5 8\n', 'isosceles\n'), ('3 4 5\n', 'scalene\n'), ('1 2 3\n', 'not a triangle\n'), ('8 5 5\n', 'isosceles\n'), ('10 1 1\n', 'not a triangle\n')],
    ('''
    **Theory.** Sorting the sides means only the largest needs checking: `a + b <= c`. After sorting, "all equal" is simply `a === c`, and two equal sides must be neighbours.

    **Practice.** Sort numbers with a compare function (`(x, y) => x - y`); the default sort compares text and would order 10 before 5. Check "equilateral" before "isosceles", since three equal sides also have two equal sides.
    ''', '''
    **Teori.** Mengurutkan sisi membuat hanya sisi terbesar yang perlu diperiksa: `a + b <= c`. Setelah diurutkan, "semua sama" cukup `a === c`, dan dua sisi yang sama pasti bersebelahan.

    **Praktik.** Urutkan angka dengan fungsi pembanding (`(x, y) => x - y`); pengurutan bawaan membandingkan teks dan menaruh 10 sebelum 5. Periksa "equilateral" sebelum "isosceles", karena tiga sisi sama juga punya dua sisi sama.
    ''')),
])

exam(L, 'loops', [
  Q(('What does `for (const k in ["a", "b"])` give for `k`?', 'Apa nilai `k` pada `for (const k in ["a", "b"])`?'),
    [('`"a"`, `"b"`', '`"a"`, `"b"`'), ('`"0"`, `"1"`', '`"0"`, `"1"`'), ('`0`, `1`', '`0`, `1`')], 1,
    ('`for…in` gives keys as strings; use `for…of` for values.', '`for…in` memberi kunci sebagai string; pakai `for…of` untuk nilai.')),
  Q(('How many times does `for (let i = 0; i < 10; i += 3)` run?', 'Berapa kali `for (let i = 0; i < 10; i += 3)` berjalan?'),
    [('3', '3'), ('4', '4'), ('10', '10')], 1,
    ('i = 0, 3, 6, 9.', 'i = 0, 3, 6, 9.')),
  Q(('What does `continue` do?', 'Apa yang dilakukan `continue`?'),
    [('Leaves the loop', 'Keluar dari loop'), ('Skips to the next round', 'Melompat ke putaran berikutnya'), ('Restarts the loop from zero', 'Memulai ulang loop dari nol')], 1,
    ('`break` leaves; `continue` skips the rest of this round.', '`break` keluar; `continue` melewati sisa putaran ini.')),
  Q(('Why can you not `break` out of `forEach`?', 'Mengapa tidak bisa `break` dari `forEach`?'),
    [('`forEach` calls a function per item; `break` is not allowed inside a function body', '`forEach` memanggil fungsi untuk setiap item; `break` tidak boleh di dalam badan fungsi'), ('It can, with `return`', 'Bisa, dengan `return`'), ('`forEach` is asynchronous', '`forEach` bersifat asinkron')], 0,
    ('`return` only ends that one callback. Use `for…of`, `some` or `find` when you need to stop early.', '`return` hanya mengakhiri satu callback itu. Pakai `for…of`, `some`, atau `find` jika perlu berhenti lebih awal.')),
], [
  T(('Sum of digits', 'Jumlah digit'),
    ('''
    Read a non-negative whole number and print the sum of its digits, using a loop with `% 10` and `Math.floor(n / 10)`.
    ''', '''
    Baca bilangan bulat tidak negatif lalu cetak jumlah digitnya, memakai loop dengan `% 10` dan `Math.floor(n / 10)`.
    '''),
    '''
    let n = Number(prompt());
    let total = 0;
    @TODO@
    console.log(total);
    ''',
    '''
    let n = Number(prompt());
    let total = 0;
    while (n > 0) {
      total += n % 10;
      n = Math.floor(n / 10);
    }
    console.log(total);
    ''',
    [('9045\n', '18\n'), ('0\n', '0\n'), ('7\n', '7\n'), ('99999\n', '45\n'), ('1000000\n', '1\n')],
    ('''
    **Theory.** `n % 10` is the last digit and `Math.floor(n / 10)` removes it; a `while` loop fits because the number of rounds depends on the data.

    **Practice.** `n / 10` alone leaves a fraction (`904.5`), so the loop would never reach 0 cleanly; always floor. Declare `n` with `let` because it changes.
    ''', '''
    **Teori.** `n % 10` adalah digit terakhir dan `Math.floor(n / 10)` membuangnya; loop `while` cocok karena jumlah putarannya bergantung pada data.

    **Praktik.** `n / 10` saja menyisakan pecahan (`904.5`), sehingga loop tidak akan mencapai 0 dengan rapi; selalu bulatkan ke bawah. Deklarasikan `n` dengan `let` karena nilainya berubah.
    ''')),
  T(('FizzBuzz', 'FizzBuzz'),
    ('''
    Read `n` and print 1 to `n`, one per line, but `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for multiples of both.
    ''', '''
    Baca `n` lalu cetak 1 sampai `n`, satu per baris, tetapi `Fizz` untuk kelipatan 3, `Buzz` untuk kelipatan 5, dan `FizzBuzz` untuk kelipatan keduanya.
    '''),
    '''
    const n = Number(prompt());
    @TODO@
    ''',
    '''
    const n = Number(prompt());
    for (let i = 1; i <= n; i++) {
      if (i % 15 === 0) console.log("FizzBuzz");
      else if (i % 3 === 0) console.log("Fizz");
      else if (i % 5 === 0) console.log("Buzz");
      else console.log(i);
    }
    ''',
    [('5\n', '1\n2\nFizz\n4\nBuzz\n'), ('15\n', '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n'), ('1\n', '1\n'), ('0\n', '')],
    ('''
    **Theory.** A counting `for` with `i <= n` includes `n`. Divisible by 3 and 5 means divisible by 15.

    **Practice.** Test the combined case first, otherwise 15 prints `Fizz`. With `n = 0` the loop body never runs and nothing is printed.
    ''', '''
    **Teori.** `for` penghitung dengan `i <= n` ikut menyertakan `n`. Habis dibagi 3 dan 5 berarti habis dibagi 15.

    **Praktik.** Uji kasus gabungan lebih dulu, jika tidak 15 mencetak `Fizz`. Dengan `n = 0` isi loop tidak pernah berjalan dan tidak ada yang dicetak.
    ''')),
])

exam(L, 'functions', [
  Q(('What does a function without `return` give?', 'Apa yang dikembalikan fungsi tanpa `return`?'),
    [('`null`', '`null`'), ('`undefined`', '`undefined`'), ('`0`', '`0`')], 1,
    ('The result of calling it is `undefined`.', 'Hasil memanggilnya adalah `undefined`.')),
  Q(('What is `x => { value: x }` returning?', 'Apa yang dikembalikan `x => { value: x }`?'),
    [('An object `{ value: x }`', 'Objek `{ value: x }`'), ('`undefined`: the braces are a block with a label', '`undefined`: kurung kurawalnya adalah blok dengan label'), ('An error', 'Error')], 1,
    ('Wrap an object literal in brackets: `x => ({ value: x })`.', 'Bungkus objek literal dengan kurung: `x => ({ value: x })`.')),
  Q(('In `function f(a, b = a * 2)`, what is `b` for `f(3)`?', 'Pada `function f(a, b = a * 2)`, berapa `b` untuk `f(3)`?'),
    [('`undefined`', '`undefined`'), ('6', '6'), ('2', '2')], 1,
    ('Defaults are evaluated at call time and can use earlier parameters.', 'Nilai bawaan dihitung saat dipanggil dan boleh memakai parameter sebelumnya.')),
  Q(('What does every recursive function need?', 'Apa yang dibutuhkan setiap fungsi rekursif?'),
    [('A base case', 'Kasus dasar'), ('A loop', 'Loop'), ('`async`', '`async`')], 0,
    ('Without one, the stack overflows with a `RangeError`.', 'Tanpanya, stack meluap dengan `RangeError`.')),
], [
  T(('Primes up to n', 'Bilangan prima sampai n'),
    ('''
    Write `isPrime(n)` returning `true` for prime numbers. Read `n` and print all primes from 2 to `n` on one line, separated by spaces (an empty line if there are none).
    ''', '''
    Tulis `isPrime(n)` yang mengembalikan `true` untuk bilangan prima. Baca `n` lalu cetak semua bilangan prima dari 2 sampai `n` dalam satu baris, dipisah spasi (baris kosong jika tidak ada).
    '''),
    '''
    function isPrime(n) {
      @TODO@
      return false;
    }

    const n = Number(prompt());
    const primes = [];
    for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
    console.log(primes.join(" "));
    ''',
    '''
    function isPrime(n) {
      if (n < 2) return false;
      for (let d = 2; d * d <= n; d++) {
        if (n % d === 0) return false;
      }
      return true;
    }

    const n = Number(prompt());
    const primes = [];
    for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
    console.log(primes.join(" "));
    ''',
    [('10\n', '2 3 5 7\n'), ('2\n', '2\n'), ('1\n', '\n'), ('30\n', '2 3 5 7 11 13 17 19 23 29\n'), ('97\n', '2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97\n')],
    ('''
    **Theory.** A function gives one job a name and a clear input and output. `return` ends the function at once, which makes early exits natural.

    **Practice.** Trying divisors up to the square root (`d * d <= n`) is enough. Handle `n < 2` first. `primes.join(" ")` prints an empty line when the array is empty, which matches the test.
    ''', '''
    **Teori.** Fungsi memberi satu tugas sebuah nama serta input dan output yang jelas. `return` langsung mengakhiri fungsi, sehingga keluar lebih awal terasa wajar.

    **Praktik.** Mencoba pembagi sampai akar kuadrat (`d * d <= n`) sudah cukup. Tangani `n < 2` lebih dulu. `primes.join(" ")` mencetak baris kosong ketika array-nya kosong, sesuai dengan tes.
    ''')),
  T(('Greatest common divisor', 'Faktor persekutuan terbesar'),
    ('''
    Write a **recursive** `gcd(a, b)` with Euclid's rule: `gcd(a, 0) = a`, otherwise `gcd(b, a % b)`. Read two non-negative whole numbers on one line and print their gcd.
    ''', '''
    Tulis `gcd(a, b)` yang **rekursif** dengan aturan Euclid: `gcd(a, 0) = a`, selain itu `gcd(b, a % b)`. Baca dua bilangan bulat tidak negatif dalam satu baris lalu cetak FPB-nya.
    '''),
    '''
    function gcd(a, b) {
      @TODO@
      return a;
    }

    const [a, b] = prompt().split(" ").map(Number);
    console.log(gcd(a, b));
    ''',
    '''
    function gcd(a, b) {
      if (b === 0) return a;
      return gcd(b, a % b);
    }

    const [a, b] = prompt().split(" ").map(Number);
    console.log(gcd(a, b));
    ''',
    [('48 18\n', '6\n'), ('17 5\n', '1\n'), ('0 9\n', '9\n'), ('100 0\n', '100\n'), ('1071 462\n', '21\n')],
    ('''
    **Theory.** Each recursive call gets its own frame with its own `a` and `b`; `a % b` shrinks the numbers quickly, so few calls are needed.

    **Practice.** Put the base case first and `return` the recursive result; forgetting `return` makes the function give `undefined`.
    ''', '''
    **Teori.** Setiap panggilan rekursif mendapat frame sendiri dengan `a` dan `b` miliknya; `a % b` mengecilkan angkanya dengan cepat, sehingga hanya butuh sedikit panggilan.

    **Praktik.** Letakkan kasus dasar di awal dan `return` hasil rekursifnya; lupa `return` membuat fungsi menghasilkan `undefined`.
    ''')),
])

exam(L, 'collections', [
  Q(('What does `[1, 2, 3].at(-1)` return?', 'Apa hasil `[1, 2, 3].at(-1)`?'),
    [('1', '1'), ('3', '3'), ('`undefined`', '`undefined`')], 1,
    ('`at` accepts negative positions counted from the end.', '`at` menerima posisi negatif yang dihitung dari belakang.')),
  Q(('How do you sort numbers ascending?', 'Bagaimana mengurutkan angka menaik?'),
    [('`nums.sort()`', '`nums.sort()`'), ('`nums.sort((a, b) => a - b)`', '`nums.sort((a, b) => a - b)`'), ('`nums.order()`', '`nums.order()`')], 1,
    ('Without a compare function the items are compared as text.', 'Tanpa fungsi pembanding, item dibandingkan sebagai teks.')),
  Q(('What does `const [first, ...rest] = [1, 2, 3]` give for `rest`?', 'Apa nilai `rest` dari `const [first, ...rest] = [1, 2, 3]`?'),
    [('`[2, 3]`', '`[2, 3]`'), ('`2`', '`2`'), ('`[1, 2, 3]`', '`[1, 2, 3]`')], 0,
    ('The rest element collects the remaining items into a new array.', 'Elemen rest mengumpulkan sisa item ke array baru.')),
  Q(('Which method changes the array in place?', 'Method mana yang mengubah array di tempat?'),
    [('`slice`', '`slice`'), ('`splice`', '`splice`'), ('`toSorted`', '`toSorted`')], 1,
    ('`slice` and `toSorted` return copies.', '`slice` dan `toSorted` mengembalikan salinan.')),
], [
  T(('Second largest', 'Terbesar kedua'),
    ('''
    Read whole numbers on one line and print the second largest **distinct** value, or `none` if there is none.
    ''', '''
    Baca bilangan bulat dalam satu baris lalu cetak nilai terbesar kedua yang **berbeda**, atau `none` jika tidak ada.
    '''),
    '''
    const nums = prompt().split(" ").map(Number);
    @TODO@
    ''',
    '''
    const nums = prompt().split(" ").map(Number);
    const distinct = [...new Set(nums)].sort((a, b) => b - a);
    console.log(distinct.length >= 2 ? distinct[1] : "none");
    ''',
    [('3 9 4 9 7\n', '7\n'), ('5 5 5\n', 'none\n'), ('42\n', 'none\n'), ('-1 -5 -3\n', '-3\n'), ('1 2\n', '1\n')],
    ('''
    **Theory.** A `Set` keeps one copy of each value; spreading it back into an array lets you sort with a numeric compare function, largest first.

    **Practice.** Sorting without removing duplicates returns 9 again for `3 9 4 9 7`. Check the length before reading index 1, because reading past the end gives `undefined` silently.
    ''', '''
    **Teori.** `Set` menyimpan satu salinan setiap nilai; menyebarnya kembali menjadi array membuatmu bisa mengurutkan dengan fungsi pembanding angka, terbesar lebih dulu.

    **Praktik.** Mengurutkan tanpa membuang duplikat menghasilkan 9 lagi untuk `3 9 4 9 7`. Periksa panjangnya sebelum membaca indeks 1, karena membaca melewati akhir diam-diam menghasilkan `undefined`.
    ''')),
  T(('Rotate a list', 'Memutar list'),
    ('''
    The first line holds the items (words separated by spaces), the second a whole number `k`. Rotate the list `k` steps to the right and print it separated by spaces. `k` can be larger than the list or 0.
    ''', '''
    Baris pertama berisi item (kata dipisah spasi), baris kedua bilangan bulat `k`. Putar list sebanyak `k` langkah ke kanan lalu cetak dipisah spasi. `k` bisa lebih besar dari panjang list atau 0.
    '''),
    '''
    const items = prompt().split(" ");
    let k = Number(prompt());
    @TODO@
    ''',
    '''
    const items = prompt().split(" ");
    let k = Number(prompt());
    k %= items.length;
    const rotated = [...items.slice(items.length - k), ...items.slice(0, items.length - k)];
    console.log(rotated.join(" "));
    ''',
    [('a b c d e\n2\n', 'd e a b c\n'), ('a b c\n0\n', 'a b c\n'), ('a b c\n3\n', 'a b c\n'), ('1 2 3 4\n5\n', '4 1 2 3\n'), ('x\n7\n', 'x\n')],
    ('''
    **Theory.** `slice(start, end)` copies a range; two slices joined with spread give the rotated array. `k % length` reduces any `k` to a rotation shorter than the list.

    **Practice.** Use `items.length - k` as the cut point instead of `-k`: `slice(-0)` would return the whole array and break the case `k = 0`. Reduce `k` first, or rotating 4 items by 5 would do nothing.
    ''', '''
    **Teori.** `slice(awal, akhir)` menyalin sebuah rentang; dua potongan yang digabung dengan spread menghasilkan array yang sudah diputar. `k % length` memperkecil `k` berapa pun menjadi putaran yang lebih pendek dari list-nya.

    **Praktik.** Pakai `items.length - k` sebagai titik potong alih-alih `-k`: `slice(-0)` mengembalikan seluruh array dan merusak kasus `k = 0`. Perkecil `k` lebih dulu, atau memutar 4 item sebanyak 5 tidak akan mengubah apa pun.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('Why use `Map` instead of a plain object for word counts?', 'Mengapa memakai `Map` alih-alih objek biasa untuk menghitung kata?'),
    [('Objects cannot store numbers', 'Objek tidak bisa menyimpan angka'), ('A word like `constructor` or `toString` would clash with inherited properties', 'Kata seperti `constructor` atau `toString` akan bentrok dengan properti warisan'), ('`Map` is required by `for…of`', '`Map` diwajibkan oleh `for…of`')], 1,
    ('`Map` has no inherited keys and keeps any key type.', '`Map` tidak punya kunci warisan dan menyimpan tipe kunci apa pun.')),
  Q(('What is `new Set([1, 1, 2]).size`?', 'Berapa `new Set([1, 1, 2]).size`?'),
    [('3', '3'), ('2', '2'), ('1', '1')], 1,
    ('Duplicates are stored once.', 'Duplikat disimpan sekali saja.')),
  Q(('What does `map.get("missing") ?? 0` give?', 'Apa hasil `map.get("missing") ?? 0`?'),
    [('`undefined`', '`undefined`'), ('`0`', '`0`'), ('It throws', 'Melempar error')], 1,
    ('`get` returns `undefined` for a missing key and `??` supplies 0.', '`get` mengembalikan `undefined` untuk kunci yang tidak ada dan `??` memberi 0.')),
  Q(('In what order does a `Map` iterate?', 'Dalam urutan apa `Map` diiterasi?'),
    [('Sorted by key', 'Diurutkan menurut kunci'), ('Insertion order', 'Urutan penambahan'), ('Random', 'Acak')], 1,
    ('Maps and Sets remember the order keys were first added.', 'Map dan Set mengingat urutan kunci pertama kali ditambahkan.')),
], [
  T(('Top words', 'Kata terbanyak'),
    ('''
    Read text until the input ends. Count the words (split on whitespace, compare in lower case) and print the 3 most common as `word count`, most common first, alphabetical on ties. Print fewer lines if there are fewer than 3 different words.
    ''', '''
    Baca teks sampai input habis. Hitung kata-katanya (pisah berdasarkan spasi, bandingkan dalam huruf kecil) lalu cetak 3 kata terbanyak sebagai `kata jumlah`, terbanyak lebih dulu, urut abjad jika seri. Cetak lebih sedikit baris jika kata berbedanya kurang dari 3.
    '''),
    '''
    const words = [];
    let line;
    while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\\s+/).filter(Boolean));
    @TODO@
    ''',
    '''
    const words = [];
    let line;
    while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\\s+/).filter(Boolean));
    const counts = new Map();
    for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
    const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
    for (const [word, n] of top) console.log(word, n);
    ''',
    [('the cat and the hat\nthe end\n', 'the 3\nand 1\ncat 1\n'), ('B a b A c\n', 'a 2\nb 2\nc 1\n'), ('one\n', 'one 1\n'), ('x y x y x z z z\n', 'x 3\nz 3\ny 2\n')],
    ('''
    **Theory.** A `Map` from word to count is the classic counting structure: `(counts.get(w) ?? 0) + 1` starts missing words at zero. Spreading a map gives `[key, value]` pairs you can sort.

    **Practice.** Sort by count descending (`b[1] - a[1]`), then alphabetically for ties with `||`. `split(/\\s+/)` splits on any run of whitespace; `filter(Boolean)` drops the empty strings it can leave.
    ''', '''
    **Teori.** `Map` dari kata ke jumlah adalah struktur penghitung klasik: `(counts.get(w) ?? 0) + 1` memulai kata yang belum ada dari nol. Menyebar map memberi pasangan `[kunci, nilai]` yang bisa diurutkan.

    **Praktik.** Urutkan menurut jumlah menurun (`b[1] - a[1]`), lalu abjad untuk yang seri dengan `||`. `split(/\\s+/)` memisah berdasarkan rangkaian spasi apa pun; `filter(Boolean)` membuang string kosong yang bisa tersisa.
    ''')),
  T(('Common and only in one', 'Sama dan hanya di satu'),
    ('''
    Read two lines of words. Print three lines: the words in both lines, the words only in the first, and the words only in the second, each sorted alphabetically and separated by spaces (an empty line if there are none).
    ''', '''
    Baca dua baris kata. Cetak tiga baris: kata yang ada di kedua baris, kata yang hanya ada di baris pertama, dan kata yang hanya ada di baris kedua, masing-masing diurutkan menurut abjad dan dipisah spasi (baris kosong jika tidak ada).
    '''),
    '''
    const a = new Set(prompt().split(" "));
    const b = new Set(prompt().split(" "));
    @TODO@
    ''',
    '''
    const a = new Set(prompt().split(" "));
    const b = new Set(prompt().split(" "));
    const both = [...a].filter((w) => b.has(w));
    const onlyA = [...a].filter((w) => !b.has(w));
    const onlyB = [...b].filter((w) => !a.has(w));
    for (const group of [both, onlyA, onlyB]) console.log(group.sort().join(" "));
    ''',
    [('tea coffee milk\nmilk juice tea\n', 'milk tea\ncoffee\njuice\n'), ('a b\na b\n', 'a b\n\n\n'), ('x\ny\n', '\nx\ny\n'), ('a a b\nb b c c\n', 'b\na\nc\n')],
    ('''
    **Theory.** `Set.has` answers membership in about constant time, so filtering one set by the other is fast. Intersection keeps words in both; difference keeps words in one but not the other.

    **Practice.** Recent engines also offer `a.intersection(b)` and `a.difference(b)`; filtering works everywhere. Sort before joining, because sets keep insertion order.
    ''', '''
    **Teori.** `Set.has` menjawab keanggotaan dalam waktu hampir konstan, sehingga memfilter satu set dengan set lain berlangsung cepat. Irisan menyimpan kata yang ada di keduanya; selisih menyimpan kata yang ada di satu tetapi tidak di yang lain.

    **Praktik.** Mesin terbaru juga menyediakan `a.intersection(b)` dan `a.difference(b)`; cara filter bekerja di mana saja. Urutkan sebelum digabung, karena set menyimpan urutan penambahan.
    ''')),
])

exam(L, 'oop', [
  Q(('What does `new` do?', 'Apa yang dilakukan `new`?'),
    [('Copies a class', 'Menyalin class'), ('Creates an object and runs the constructor with `this` bound to it', 'Membuat objek lalu menjalankan constructor dengan `this` terikat padanya'), ('Imports a module', 'Meng-import modul')], 1,
    ('Calling a class without `new` throws a `TypeError`.', 'Memanggil class tanpa `new` melempar `TypeError`.')),
  Q(('Where do methods of a class live?', 'Di mana method sebuah class disimpan?'),
    [('On the prototype, shared by all instances', 'Di prototype, dipakai bersama semua instance'), ('Copied into each instance', 'Disalin ke setiap instance'), ('In a global table', 'Di tabel global')], 0,
    ('That is why `a.deposit === b.deposit` is true.', 'Itulah sebabnya `a.deposit === b.deposit` bernilai true.')),
  Q(('Which field is truly private?', 'Field mana yang benar-benar privat?'),
    [('`this._balance`', '`this._balance`'), ('`this.#balance`', '`this.#balance`'), ('`private balance`', '`private balance`')], 1,
    ('`#` fields are enforced by the language; `_` is only a convention.', 'Field `#` ditegakkan oleh bahasa; `_` hanya kebiasaan.')),
  Q(('What does `super.speak()` call?', 'Apa yang dipanggil `super.speak()`?'),
    [('The parent class’s `speak`', '`speak` milik class induk'), ('The same method again', 'Method yang sama lagi'), ('A static method', 'Method static')], 0,
    ('It lets an overriding method extend the parent behaviour.', 'Ini membuat method yang menimpa bisa memperluas perilaku induknya.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Complete the class `Account`: `deposit(amount)` adds money; `withdraw(amount)` removes it but must throw an `Error` if the balance is too small. The program reads commands until the input ends (`deposit 100`, `withdraw 30`, `balance`) and prints the balance for `balance` and `refused` when a withdrawal fails.
    ''', '''
    Lengkapi class `Account`: `deposit(amount)` menambah uang; `withdraw(amount)` menguranginya tetapi harus melempar `Error` jika saldo tidak cukup. Program membaca perintah sampai input habis (`deposit 100`, `withdraw 30`, `balance`) lalu mencetak saldo untuk `balance` dan `refused` ketika penarikan gagal.
    '''),
    '''
    class Account {
      #balance = 0;
      get balance() {
        return this.#balance;
      }
      deposit(amount) {
        @TODO@
      }
      withdraw(amount) {}
    }

    const acc = new Account();
    let line;
    while ((line = prompt()) !== null) {
      const [cmd, arg] = line.split(" ");
      if (cmd === "deposit") acc.deposit(Number(arg));
      else if (cmd === "withdraw") {
        try {
          acc.withdraw(Number(arg));
        } catch {
          console.log("refused");
        }
      } else if (cmd === "balance") console.log(acc.balance);
    }
    ''',
    '''
    class Account {
      #balance = 0;
      get balance() {
        return this.#balance;
      }
      deposit(amount) {
        this.#balance += amount;
      }
      withdraw(amount) {
        if (amount > this.#balance) throw new Error("insufficient funds");
        this.#balance -= amount;
      }
    }

    const acc = new Account();
    let line;
    while ((line = prompt()) !== null) {
      const [cmd, arg] = line.split(" ");
      if (cmd === "deposit") acc.deposit(Number(arg));
      else if (cmd === "withdraw") {
        try {
          acc.withdraw(Number(arg));
        } catch {
          console.log("refused");
        }
      } else if (cmd === "balance") console.log(acc.balance);
    }
    ''',
    [('deposit 100\nwithdraw 30\nbalance\n', '70\n'), ('withdraw 5\nbalance\n', 'refused\n0\n'), ('deposit 50\nwithdraw 50\nbalance\nwithdraw 1\n', '0\nrefused\n'), ('balance\ndeposit 7\ndeposit 8\nbalance\n', '0\n15\n')],
    ('''
    **Theory.** A private field (`#balance`) can only be changed through the class's methods, so the rule "never below zero" lives in one place. The getter exposes the value read-only.

    **Practice.** Check before subtracting, so a refused withdrawal leaves the balance unchanged. Throwing lets the caller decide how to report the problem.
    ''', '''
    **Teori.** Field privat (`#balance`) hanya bisa diubah lewat method class, sehingga aturan "tidak pernah di bawah nol" berada di satu tempat. Getter memperlihatkan nilainya secara hanya-baca.

    **Praktik.** Periksa sebelum mengurangi, agar penarikan yang ditolak tidak mengubah saldo. Melempar error membuat pemanggil yang memutuskan cara melaporkan masalahnya.
    ''')),
  T(('Rectangles', 'Persegi-persegi panjang'),
    ('''
    Write a class `Rectangle` with `width`, `height`, `area()`, `perimeter()` and `toString()` returning `Rectangle(WxH)`. Read `width height` lines until the input ends and print each rectangle as `Rectangle(WxH) area=A perimeter=P`, sorted by area from largest to smallest (input order on ties).
    ''', '''
    Tulis class `Rectangle` dengan `width`, `height`, `area()`, `perimeter()`, dan `toString()` yang mengembalikan `Rectangle(WxH)`. Baca baris `lebar tinggi` sampai input habis lalu cetak setiap persegi panjang sebagai `Rectangle(WxH) area=A perimeter=P`, diurutkan menurut luas dari terbesar ke terkecil (urutan input jika seri).
    '''),
    '''
    class Rectangle {
      @TODO@
    }

    const shapes = [];
    let line;
    while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
    for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
      console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
    }
    ''',
    '''
    class Rectangle {
      constructor(width, height) {
        this.width = width;
        this.height = height;
      }
      area() {
        return this.width * this.height;
      }
      perimeter() {
        return 2 * (this.width + this.height);
      }
      toString() {
        return `Rectangle(${this.width}x${this.height})`;
      }
    }

    const shapes = [];
    let line;
    while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
    for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
      console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
    }
    ''',
    [('2 3\n5 5\n', 'Rectangle(5x5) area=25 perimeter=20\nRectangle(2x3) area=6 perimeter=10\n'), ('1 1\n', 'Rectangle(1x1) area=1 perimeter=4\n'), ('2 6\n3 4\n10 1\n', 'Rectangle(2x6) area=12 perimeter=16\nRectangle(3x4) area=12 perimeter=14\nRectangle(10x1) area=10 perimeter=22\n')],
    ('''
    **Theory.** A template literal calls `toString()` on an object, so `${r}` prints `Rectangle(5x5)`. Sorting in JavaScript is stable: equal areas keep their input order.

    **Practice.** Compute `area()` from the fields rather than storing it, so it is never stale. `new Rectangle(...nums)` spreads the two numbers into the constructor's parameters.
    ''', '''
    **Teori.** Template literal memanggil `toString()` pada objek, jadi `${r}` mencetak `Rectangle(5x5)`. Pengurutan di JavaScript stabil: luas yang sama tetap pada urutan input.

    **Praktik.** Hitung `area()` dari field alih-alih menyimpannya, agar tidak pernah basi. `new Rectangle(...nums)` menyebar kedua angka ke parameter constructor.
    ''')),
])

exam(L, 'interfaces', [
  Q(('How does JavaScript decide whether an object can be used as a "shape"?', 'Bagaimana JavaScript memutuskan apakah sebuah objek bisa dipakai sebagai "bentuk"?'),
    [('It checks an `implements` clause', 'Memeriksa klausa `implements`'), ('It does not check: calling `area()` works if the method exists', 'Tidak memeriksa: memanggil `area()` berhasil jika method-nya ada'), ('By the class name', 'Dari nama class-nya')], 1,
    ('That is duck typing; TypeScript adds compile-time checks.', 'Itu duck typing; TypeScript menambahkan pemeriksaan saat kompilasi.')),
  Q(('What makes an object iterable?', 'Apa yang membuat objek bersifat iterable?'),
    [('A method under `Symbol.iterator`', 'Method dengan kunci `Symbol.iterator`'), ('A `forEach` method', 'Method `forEach`'), ('Extending `Array`', 'Mewarisi `Array`')], 0,
    ('Then `for…of`, spread and destructuring work with it.', 'Maka `for…of`, spread, dan destructuring bisa dipakai dengannya.')),
  Q(('How do you safely check that `x` has an `area` method?', 'Bagaimana memeriksa dengan aman bahwa `x` punya method `area`?'),
    [('`x instanceof Shape`', '`x instanceof Shape`'), ('`typeof x?.area === "function"`', '`typeof x?.area === "function"`'), ('`"area" == x`', '`"area" == x`')], 1,
    ('Check the capability, not the ancestry; `?.` also handles `null`.', 'Periksa kemampuannya, bukan asal-usulnya; `?.` juga menangani `null`.')),
  Q(('What do JSDoc type comments change at run time?', 'Apa yang diubah komentar tipe JSDoc saat program berjalan?'),
    [('They add checks', 'Menambah pemeriksaan'), ('Nothing; editors and tools read them', 'Tidak ada; editor dan alat-alat membacanya'), ('They make code faster', 'Membuat kode lebih cepat')], 1,
    ('They are comments to the engine.', 'Bagi mesin, itu hanya komentar.')),
], [
  T(('Shapes by area', 'Bentuk menurut luas'),
    ('''
    Each line describes a shape: `circle r`, `square s` or `rect w h`. Complete the three classes so each has `area()` and `name()`, then print `name: area` with two decimals, from the largest area to the smallest. Use `Math.PI`.
    ''', '''
    Setiap baris menjelaskan sebuah bentuk: `circle r`, `square s`, atau `rect w h`. Lengkapi ketiga class sehingga masing-masing punya `area()` dan `name()`, lalu cetak `nama: luas` dengan dua desimal, dari luas terbesar ke terkecil. Pakai `Math.PI`.
    '''),
    '''
    class Circle {
      constructor(r) { this.r = r; }
      @TODO@
    }
    class Square {
      constructor(s) { this.s = s; }
    }
    class Rect {
      constructor(w, h) { this.w = w; this.h = h; }
    }

    const kinds = { circle: Circle, square: Square, rect: Rect };
    const shapes = [];
    let line;
    while ((line = prompt()) !== null) {
      const [kind, ...nums] = line.split(" ");
      shapes.push(new kinds[kind](...nums.map(Number)));
    }
    for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
    ''',
    '''
    class Circle {
      constructor(r) { this.r = r; }
      area() { return Math.PI * this.r ** 2; }
      name() { return "circle"; }
    }
    class Square {
      constructor(s) { this.s = s; }
      area() { return this.s ** 2; }
      name() { return "square"; }
    }
    class Rect {
      constructor(w, h) { this.w = w; this.h = h; }
      area() { return this.w * this.h; }
      name() { return "rect"; }
    }

    const kinds = { circle: Circle, square: Square, rect: Rect };
    const shapes = [];
    let line;
    while ((line = prompt()) !== null) {
      const [kind, ...nums] = line.split(" ");
      shapes.push(new kinds[kind](...nums.map(Number)));
    }
    for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
    ''',
    [('circle 1\nsquare 2\nrect 2 3\n', 'rect: 6.00\nsquare: 4.00\ncircle: 3.14\n'), ('square 1.5\n', 'square: 2.25\n'), ('rect 10 0.5\ncircle 2\n', 'circle: 12.57\nrect: 5.00\n')],
    ('''
    **Theory.** The three classes share no parent, yet the sorting loop treats them alike because each has `area()` and `name()`: duck typing. A lookup object maps a word to a class, and `new kinds[kind](...)` creates the right one.

    **Practice.** Keep each class small and give every class both methods; a missing `name()` would only fail when that shape is printed. TypeScript or JSDoc can enforce the shared contract.
    ''', '''
    **Teori.** Ketiga class tidak punya induk yang sama, tetapi loop pengurutan memperlakukannya sama karena masing-masing punya `area()` dan `name()`: duck typing. Objek pencarian memetakan kata ke class, dan `new kinds[kind](...)` membuat yang sesuai.

    **Praktik.** Buat setiap class tetap kecil dan beri setiap class kedua method; `name()` yang hilang baru gagal saat bentuk itu dicetak. TypeScript atau JSDoc bisa menegakkan kontrak bersama itu.
    ''')),
  T(('A generic largest', 'Fungsi largest generik'),
    ('''
    Write `largest(items, key)` returning the item with the largest `key(item)`, keeping the **first** on ties, without `Math.max` or sorting. Read words on one line and print the longest; then numbers on the next line and print the one with the largest absolute value.
    ''', '''
    Tulis `largest(items, key)` yang mengembalikan item dengan `key(item)` terbesar, mempertahankan yang **pertama** jika seri, tanpa `Math.max` atau pengurutan. Baca kata-kata dalam satu baris lalu cetak yang terpanjang; lalu angka di baris berikutnya dan cetak yang nilai mutlaknya terbesar.
    '''),
    '''
    function largest(items, key) {
      @TODO@
      return items[0];
    }

    const words = prompt().split(" ");
    const numbers = prompt().split(" ").map(Number);
    console.log(largest(words, (w) => w.length));
    console.log(largest(numbers, Math.abs));
    ''',
    '''
    function largest(items, key) {
      let best = items[0];
      for (const item of items.slice(1)) {
        if (key(item) > key(best)) best = item;
      }
      return best;
    }

    const words = prompt().split(" ");
    const numbers = prompt().split(" ").map(Number);
    console.log(largest(words, (w) => w.length));
    console.log(largest(numbers, Math.abs));
    ''',
    [('kiwi banana fig cherry\n3 -7 5\n', 'banana\n-7\n'), ('a bb cc\n-4 4\n', 'bb\n-4\n'), ('solo\n0\n', 'solo\n0\n')],
    ('''
    **Theory.** Passing a function as `key` makes one algorithm work for any type: words by length, numbers by absolute value, objects by a field. `Math.abs` can be passed directly because functions are values.

    **Practice.** Use a strict `>` so later ties do not replace the first item. In TypeScript the same function would be `largest<T>(items: T[], key: (t: T) => number): T`.
    ''', '''
    **Teori.** Mengoper fungsi sebagai `key` membuat satu algoritma bekerja untuk tipe apa pun: kata menurut panjang, angka menurut nilai mutlak, objek menurut sebuah field. `Math.abs` bisa langsung dioper karena fungsi adalah nilai.

    **Praktik.** Pakai `>` yang ketat agar nilai seri berikutnya tidak menggantikan item pertama. Di TypeScript fungsi yang sama ditulis `largest<T>(items: T[], key: (t: T) => number): T`.
    ''')),
])
