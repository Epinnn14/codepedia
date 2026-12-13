import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'javascript'
READ_ALL = 'const lines = [];\nlet line;\nwhile ((line = prompt()) !== null) lines.push(line);'

def ex(en, id_): return (en, id_)

exam(L, 'intro', [
  Q(('Which runtime lets you run JavaScript outside a browser?', 'Runtime mana yang memungkinkan JavaScript berjalan di luar browser?'),
    [('Node.js', 'Node.js'), ('HTML', 'HTML'), ('CSS', 'CSS')], 0,
    ('Node.js (and Deno, Bun) run the same language on servers and in terminals.', 'Node.js (serta Deno, Bun) menjalankan bahasa yang sama di server dan terminal.')),
  Q(('What does `console.log("a" + "b", 1 + 2)` print?', 'Apa yang dicetak `console.log("a" + "b", 1 + 2)`?'),
    [('`ab 3`', '`ab 3`'), ('`a b 1 2`', '`a b 1 2`'), ('`ab3`', '`ab3`')], 0,
    ('`+` joins the strings, adds the numbers, and the two arguments are separated by a space.', '`+` menggabungkan string, menjumlahkan angka, dan kedua argumen dipisah spasi.')),
  Q(('Which starts a comment that runs to the end of the line?', 'Mana yang memulai komentar sampai akhir baris?'),
    [('`#`', '`#`'), ('`//`', '`//`'), ('`--`', '`--`')], 1,
    ('`//` for one line, `/* … */` for several.', '`//` untuk satu baris, `/* … */` untuk beberapa baris.')),
  Q(('What does `` `${2 * 3} apples` `` produce?', 'Apa hasil `` `${2 * 3} apples` ``?'),
    [('`"${2 * 3} apples"`', '`"${2 * 3} apples"`'), ('`"6 apples"`', '`"6 apples"`'), ('An error', 'Error')], 1,
    ('Template literals evaluate the expression inside `${}`.', 'Template literal mengevaluasi ekspresi di dalam `${}`.')),
], [
  T(('Greeting', 'Salam'),
    ('''
    Read a name (one line, with `prompt()`) and print two lines:

    ```text
    Hello, <name>!
    Welcome to codepedia.
    ```
    ''', '''
    Baca sebuah nama (satu baris, dengan `prompt()`) lalu cetak dua baris:

    ```text
    Hello, <nama>!
    Welcome to codepedia.
    ```
    '''),
    '''
    const name = prompt();
    @TODO@
    ''',
    '''
    const name = prompt();
    console.log(`Hello, ${name}!`);
    console.log("Welcome to codepedia.");
    ''',
    [('Sari\n', 'Hello, Sari!\nWelcome to codepedia.\n'), ('Budi\n', 'Hello, Budi!\nWelcome to codepedia.\n'), ('Ada Lovelace\n', 'Hello, Ada Lovelace!\nWelcome to codepedia.\n')],
    ('''
    **Theory.** On codepedia `prompt()` returns the next input line as a string. A template literal builds the exact text, and each `console.log` call prints one line.

    **Practice.** `console.log("Hello,", name, "!")` adds spaces between arguments and prints `Hello, Sari !`. Build the whole line as one string. Do not pass a question to `prompt("Name?")` in an exam: it would be printed as part of your output.
    ''', '''
    **Teori.** Di codepedia `prompt()` mengembalikan baris input berikutnya sebagai string. Template literal menyusun teks persisnya, dan setiap panggilan `console.log` mencetak satu baris.

    **Praktik.** `console.log("Hello,", name, "!")` menambah spasi di antara argumen dan mencetak `Hello, Sari !`. Susun seluruh baris sebagai satu string. Jangan memberi pertanyaan ke `prompt("Nama?")` dalam ujian: pertanyaan itu ikut tercetak sebagai output.
    ''')),
  T(('Framed word', 'Kata berbingkai'),
    ('''
    Read one word and print it inside a frame of `*` with one space on each side. The top and bottom lines are as long as the middle line.

    ```text
    ********
    * code *
    ********
    ```
    ''', '''
    Baca satu kata lalu cetak di dalam bingkai `*` dengan satu spasi di kiri dan kanan. Baris atas dan bawah sama panjang dengan baris tengah.

    ```text
    ********
    * code *
    ********
    ```
    '''),
    '''
    const word = prompt();
    @TODO@
    ''',
    '''
    const word = prompt();
    const middle = `* ${word} *`;
    const border = "*".repeat(middle.length);
    console.log(border);
    console.log(middle);
    console.log(border);
    ''',
    [('code\n', '********\n* code *\n********\n'), ('a\n', '*****\n* a *\n*****\n'), ('JavaScript\n', '**************\n* JavaScript *\n**************\n')],
    ('''
    **Theory.** `"*".repeat(n)` builds a string of `n` stars, and `length` counts the characters of a string.

    **Practice.** Build the middle line first and use its `length` for the border, so the frame always fits whatever the padding.
    ''', '''
    **Teori.** `"*".repeat(n)` membuat string berisi `n` bintang, dan `length` menghitung karakter sebuah string.

    **Praktik.** Susun baris tengah dulu lalu pakai `length`-nya untuk bingkai, sehingga bingkainya selalu pas apa pun jarak spasinya.
    ''')),
])

exam(L, 'variables', [
  Q(('What happens on `const x = 1; x = 2;`?', 'Apa yang terjadi pada `const x = 1; x = 2;`?'),
    [('`x` becomes 2', '`x` menjadi 2'), ('A `TypeError`: assignment to a constant', '`TypeError`: penugasan ke konstanta'), ('Nothing', 'Tidak ada')], 1,
    ('`const` names cannot be rebound.', 'Nama `const` tidak bisa diikat ulang.')),
  Q(('What is `typeof prompt()` when the user types `42`?', 'Apa `typeof prompt()` ketika pengguna mengetik `42`?'),
    [('`"number"`', '`"number"`'), ('`"string"`', '`"string"`'), ('`"bigint"`', '`"bigint"`')], 1,
    ('Input is text; convert with `Number()`.', 'Input berupa teks; konversi dengan `Number()`.')),
  Q(('What does `Number("12px")` return?', 'Apa hasil `Number("12px")`?'),
    [('12', '12'), ('`NaN`', '`NaN`'), ('An error', 'Error')], 1,
    ('`Number` needs the whole string to be numeric; `parseInt("12px")` gives 12.', '`Number` butuh seluruh string berupa angka; `parseInt("12px")` memberi 12.')),
  Q(('Which value means "deliberately empty"?', 'Nilai mana yang berarti "sengaja dikosongkan"?'),
    [('`undefined`', '`undefined`'), ('`null`', '`null`'), ('`0`', '`0`')], 1,
    ('`undefined` means "not assigned yet"; `null` is set on purpose.', '`undefined` berarti "belum diberi nilai"; `null` diberikan dengan sengaja.')),
], [
  T(('Rectangle', 'Persegi panjang'),
    ('''
    Read the width and the height of a rectangle (two whole numbers, one per line). Print the area on the first line and the perimeter on the second.
    ''', '''
    Baca lebar dan tinggi persegi panjang (dua bilangan bulat, satu per baris). Cetak luasnya di baris pertama dan kelilingnya di baris kedua.
    '''),
    '''
    const width = prompt();
    const height = prompt();
    @TODO@
    ''',
    '''
    const width = Number(prompt());
    const height = Number(prompt());
    console.log(width * height);
    console.log(2 * (width + height));
    ''',
    [('4\n3\n', '12\n14\n'), ('10\n10\n', '100\n40\n'), ('1\n250\n', '250\n502\n'), ('0\n7\n', '0\n14\n')],
    ('''
    **Theory.** `prompt()` returns strings, and `+` on strings joins them: `"4" + "3"` is `"43"`. `Number()` converts text to a number.

    **Practice.** Convert right where you read (`Number(prompt())`). The multiplication happens to work on strings (`"4" * "3"` is 12, because `*` converts), but the perimeter would be wrong: `2 * ("4" + "3")` is 86.
    ''', '''
    **Teori.** `prompt()` mengembalikan string, dan `+` pada string menggabungkannya: `"4" + "3"` menjadi `"43"`. `Number()` mengubah teks menjadi angka.

    **Praktik.** Konversi langsung saat membaca (`Number(prompt())`). Perkalian kebetulan bekerja pada string (`"4" * "3"` bernilai 12, karena `*` mengonversi), tetapi kelilingnya akan salah: `2 * ("4" + "3")` bernilai 86.
    ''')),
  T(('Celsius to Fahrenheit', 'Celsius ke Fahrenheit'),
    ('''
    Read a temperature in degrees Celsius (it may have decimals) and print it in Fahrenheit with exactly one decimal. The formula is `F = C × 9 / 5 + 32`.
    ''', '''
    Baca suhu dalam derajat Celsius (bisa berdesimal) lalu cetak dalam Fahrenheit dengan tepat satu desimal. Rumusnya `F = C × 9 / 5 + 32`.
    '''),
    '''
    const celsius = prompt();
    @TODO@
    ''',
    '''
    const celsius = Number(prompt());
    const fahrenheit = celsius * 9 / 5 + 32;
    console.log(fahrenheit.toFixed(1));
    ''',
    [('36.6\n', '97.9\n'), ('100\n', '212.0\n'), ('-40\n', '-40.0\n'), ('0\n', '32.0\n')],
    ('''
    **Theory.** All numbers are floats, so results like `97.88000000000001` appear. `toFixed(1)` rounds for display and returns a string with exactly one decimal.

    **Practice.** The tests expect `212.0`, not `212`, which is what `toFixed(1)` gives. Round only when printing, never in the middle of a calculation.
    ''', '''
    **Teori.** Semua angka adalah float, jadi hasil seperti `97.88000000000001` bisa muncul. `toFixed(1)` membulatkan untuk tampilan dan mengembalikan string dengan tepat satu desimal.

    **Praktik.** Tes mengharapkan `212.0`, bukan `212`, dan itulah yang diberikan `toFixed(1)`. Bulatkan hanya saat mencetak, jangan di tengah perhitungan.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 % 3`?', 'Berapa `-7 % 3`?'),
    [('2', '2'), ('-1', '-1'), ('1', '1')], 1,
    ('The remainder takes the sign of the left operand.', 'Sisa bagi mengikuti tanda operand kiri.')),
  Q(('Which comparison should you use by default?', 'Perbandingan mana yang sebaiknya dipakai secara bawaan?'),
    [('`==`', '`==`'), ('`===`', '`===`'), ('`=`', '`=`')], 1,
    ('`===` does not convert types; `=` is assignment.', '`===` tidak mengonversi tipe; `=` adalah penugasan.')),
  Q(('What is `null ?? "x"` and `0 ?? "x"`?', 'Berapa `null ?? "x"` dan `0 ?? "x"`?'),
    [('`"x"` and `"x"`', '`"x"` dan `"x"`'), ('`"x"` and `0`', '`"x"` dan `0`'), ('`null` and `0`', '`null` dan `0`')], 1,
    ('`??` replaces only `null` and `undefined`.', '`??` hanya mengganti `null` dan `undefined`.')),
  Q(('How do you get whole hours from `minutes`?', 'Bagaimana mendapatkan jam utuh dari `minutes`?'),
    [('`minutes // 60`', '`minutes // 60`'), ('`Math.floor(minutes / 60)`', '`Math.floor(minutes / 60)`'), ('`minutes / 60`', '`minutes / 60`')], 1,
    ('`/` gives a fraction; `//` is a comment in JavaScript.', '`/` menghasilkan pecahan; `//` adalah komentar di JavaScript.')),
], [
  T(('Minutes to hours', 'Menit ke jam'),
    ('''
    Read a number of minutes (0 or more) and print the hours and the remaining minutes, separated by a space.

    ```text
    input: 135     output: 2 15
    ```
    ''', '''
    Baca jumlah menit (0 atau lebih) lalu cetak jumlah jam dan sisa menitnya, dipisah satu spasi.

    ```text
    input: 135     output: 2 15
    ```
    '''),
    '''
    const minutes = Number(prompt());
    @TODO@
    ''',
    '''
    const minutes = Number(prompt());
    console.log(Math.floor(minutes / 60), minutes % 60);
    ''',
    [('135\n', '2 15\n'), ('59\n', '0 59\n'), ('60\n', '1 0\n'), ('0\n', '0 0\n'), ('1441\n', '24 1\n')],
    ('''
    **Theory.** JavaScript has no integer division operator: divide with `/` and round down with `Math.floor`. `%` gives the minutes left over.

    **Practice.** `minutes / 60` alone prints `2.25`. For non-negative numbers `Math.floor` and `Math.trunc` agree; they differ for negatives.
    ''', '''
    **Teori.** JavaScript tidak punya operator pembagian bulat: bagi dengan `/` lalu bulatkan ke bawah dengan `Math.floor`. `%` memberi sisa menitnya.

    **Praktik.** `minutes / 60` saja mencetak `2.25`. Untuk bilangan tidak negatif `Math.floor` dan `Math.trunc` memberi hasil sama; keduanya berbeda untuk bilangan negatif.
    ''')),
  T(('Leap year', 'Tahun kabisat'),
    ('''
    Read a year and print `true` if it is a leap year, otherwise `false`: divisible by 4, except years divisible by 100, which must also be divisible by 400.
    ''', '''
    Baca sebuah tahun lalu cetak `true` jika tahun kabisat, selain itu `false`: habis dibagi 4, kecuali tahun yang habis dibagi 100, yang harus juga habis dibagi 400.
    '''),
    '''
    const year = Number(prompt());
    @TODO@
    ''',
    '''
    const year = Number(prompt());
    console.log(year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0));
    ''',
    [('2024\n', 'true\n'), ('1900\n', 'false\n'), ('2000\n', 'true\n'), ('2023\n', 'false\n'), ('2100\n', 'false\n')],
    ('''
    **Theory.** `n % k === 0` means "n is divisible by k". Comparisons give booleans, `&&` and `||` combine them, and `console.log` prints `true` or `false`.

    **Practice.** Keep the brackets: `&&` binds tighter than `||`, and without them 1900 would come out as a leap year.
    ''', '''
    **Teori.** `n % k === 0` berarti "n habis dibagi k". Perbandingan menghasilkan boolean, `&&` dan `||` menggabungkannya, dan `console.log` mencetak `true` atau `false`.

    **Praktik.** Pertahankan kurungnya: `&&` lebih kuat daripada `||`, dan tanpa kurung 1900 akan dianggap kabisat.
    ''')),
])

exam(L, 'strings', [
  Q(('What is `"script".slice(-3)`?', 'Apa hasil `"script".slice(-3)`?'),
    [('`"scr"`', '`"scr"`'), ('`"ipt"`', '`"ipt"`'), ('`"t"`', '`"t"`')], 1,
    ('Negative positions count from the end.', 'Posisi negatif dihitung dari belakang.')),
  Q(('After `let s = "a"; s.toUpperCase();`, what is `s`?', 'Setelah `let s = "a"; s.toUpperCase();`, apa isi `s`?'),
    [('`"A"`', '`"A"`'), ('`"a"`', '`"a"`'), ('`undefined`', '`undefined`')], 1,
    ('Strings are immutable; assign the result: `s = s.toUpperCase()`.', 'String bersifat immutable; simpan hasilnya: `s = s.toUpperCase()`.')),
  Q(('What does `"a,b,,c".split(",")` return?', 'Apa hasil `"a,b,,c".split(",")`?'),
    [("`['a', 'b', 'c']`", "`['a', 'b', 'c']`"), ("`['a', 'b', '', 'c']`", "`['a', 'b', '', 'c']`"), ('`"abc"`', '`"abc"`')], 1,
    ('Empty pieces between separators are kept.', 'Bagian kosong di antara pemisah tetap disimpan.')),
  Q(('How do you reverse a string?', 'Bagaimana membalik sebuah string?'),
    [('`s.reverse()`', '`s.reverse()`'), ('`[...s].reverse().join("")`', '`[...s].reverse().join("")`'), ('`s.slice(-1)`', '`s.slice(-1)`')], 1,
    ('Strings have no `reverse`; spread into an array, reverse, and join.', 'String tidak punya `reverse`; sebar menjadi array, balik, lalu gabungkan.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name in any mix of upper and lower case, single spaces between the words. Print the name with each word capitalised, then the initials in upper case.

    ```text
    input: budi SANTOSO     output: Budi Santoso
                                    BS
    ```
    ''', '''
    Baca nama lengkap dengan campuran huruf besar dan kecil, satu spasi di antara kata. Cetak nama dengan setiap kata berhuruf kapital di awal, lalu inisialnya dalam huruf besar.

    ```text
    input: budi SANTOSO     output: Budi Santoso
                                    BS
    ```
    '''),
    '''
    const name = prompt();
    @TODO@
    ''',
    '''
    const words = prompt().split(" ");
    console.log(words.map((w) => w[0].toUpperCase() + w.slice(1).toLowerCase()).join(" "));
    console.log(words.map((w) => w[0].toUpperCase()).join(""));
    ''',
    [('budi SANTOSO\n', 'Budi Santoso\nBS\n'), ('ada lovelace\n', 'Ada Lovelace\nAL\n'), ('guido van rossum\n', 'Guido Van Rossum\nGVR\n'), ('X\n', 'X\nX\n')],
    ('''
    **Theory.** `split(" ")` gives the words; `w[0]` is the first character and `w.slice(1)` the rest; `map` transforms each word and `join` puts them back together.

    **Practice.** Lower-case the rest (`slice(1).toLowerCase()`), otherwise `SANTOSO` stays shouty. Chaining `map` and `join` avoids a manual loop and an accumulator.
    ''', '''
    **Teori.** `split(" ")` memberi kata-katanya; `w[0]` adalah karakter pertama dan `w.slice(1)` sisanya; `map` mengubah setiap kata dan `join` menyatukannya kembali.

    **Praktik.** Ubah sisanya ke huruf kecil (`slice(1).toLowerCase()`), jika tidak `SANTOSO` tetap berteriak. Merangkai `map` dan `join` menghindari loop manual dan variabel penampung.
    ''')),
  T(('Palindrome', 'Palindrom'),
    ('''
    Read a line and print `YES` if it reads the same backwards when you ignore spaces and upper/lower case, otherwise `NO`.
    ''', '''
    Baca satu baris lalu cetak `YES` jika terbaca sama dari belakang ketika spasi dan huruf besar/kecil diabaikan, selain itu `NO`.
    '''),
    '''
    const text = prompt();
    @TODO@
    ''',
    '''
    const cleaned = prompt().replaceAll(" ", "").toLowerCase();
    const reversed = [...cleaned].reverse().join("");
    console.log(cleaned === reversed ? "YES" : "NO");
    ''',
    [('Never odd or even\n', 'YES\n'), ('kasur rusak\n', 'YES\n'), ('codepedia\n', 'NO\n'), ('A\n', 'YES\n'), ('ab ba c\n', 'NO\n')],
    ('''
    **Theory.** Strings have no `reverse` method, but arrays do: spread the string into characters, reverse, and `join("")`. `toLowerCase` makes the comparison ignore case.

    **Practice.** Remove spaces before comparing: reversed, "Never odd or even" puts its spaces elsewhere ("neve ro ddo reven"). `replaceAll(" ", "")` (or `split(" ").join("")`) does it.
    ''', '''
    **Teori.** String tidak punya method `reverse`, tetapi array punya: sebar string menjadi karakter, balik, lalu `join("")`. `toLowerCase` membuat perbandingan mengabaikan huruf besar/kecil.

    **Praktik.** Hapus spasi sebelum membandingkan: setelah dibalik, "Never odd or even" menaruh spasinya di tempat lain ("neve ro ddo reven"). `replaceAll(" ", "")` (atau `split(" ").join("")`) melakukannya.
    ''')),
])

exam(L, 'input-output', [
  Q(('How do you read every input line on codepedia?', 'Bagaimana membaca setiap baris input di codepedia?'),
    [('`while ((line = prompt()) !== null)`', '`while ((line = prompt()) !== null)`'), ('`prompt(all)`', '`prompt(all)`'), ('`for (line of input)`', '`for (line of input)`')], 0,
    ('`prompt()` returns `null` when the lines are used up.', '`prompt()` mengembalikan `null` ketika baris sudah habis.')),
  Q(('What does `(3.14159).toFixed(2)` return?', 'Apa hasil `(3.14159).toFixed(2)`?'),
    [('`3.14` (a number)', '`3.14` (angka)'), ('`"3.14"` (a string)', '`"3.14"` (string)'), ('`"3.15"`', '`"3.15"`')], 1,
    ('`toFixed` rounds and returns text for display.', '`toFixed` membulatkan dan mengembalikan teks untuk tampilan.')),
  Q(('Which call left-aligns `"tea"` in 8 characters?', 'Panggilan mana yang meratakan `"tea"` ke kiri dalam 8 karakter?'),
    [('`"tea".padStart(8)`', '`"tea".padStart(8)`'), ('`"tea".padEnd(8)`', '`"tea".padEnd(8)`'), ('`"tea".repeat(8)`', '`"tea".repeat(8)`')], 1,
    ('`padEnd` adds spaces after the text, keeping it on the left.', '`padEnd` menambah spasi setelah teks, sehingga teks tetap di kiri.')),
  Q(('How do you read input in Node.js?', 'Bagaimana membaca input di Node.js?'),
    [('`prompt()`', '`prompt()`'), ('From `process.stdin`, e.g. with `readline` or `readFileSync(0)`', 'Dari `process.stdin`, misalnya dengan `readline` atau `readFileSync(0)`'), ('`input()`', '`input()`')], 1,
    ('Node.js has no `prompt`; standard input is a stream.', 'Node.js tidak punya `prompt`; input standar berupa stream.')),
], [
  T(('Sum and average', 'Jumlah dan rata-rata'),
    ('''
    The first line holds `n`, the second `n` whole numbers separated by spaces (n ≥ 1). Print their sum, then their average with two decimals.
    ''', '''
    Baris pertama berisi `n`, baris kedua `n` bilangan bulat dipisah spasi (n ≥ 1). Cetak jumlahnya, lalu rata-ratanya dengan dua desimal.
    '''),
    '''
    const n = Number(prompt());
    @TODO@
    ''',
    '''
    const n = Number(prompt());
    const numbers = prompt().split(" ").map(Number);
    const total = numbers.reduce((a, b) => a + b, 0);
    console.log(total);
    console.log((total / n).toFixed(2));
    ''',
    [('4\n2 9 4 5\n', '20\n5.00\n'), ('1\n7\n', '7\n7.00\n'), ('3\n1 2 2\n', '5\n1.67\n'), ('5\n-3 0 3 10 -10\n', '0\n0.00\n')],
    ('''
    **Theory.** One `prompt()` reads one whole line. `split(" ").map(Number)` turns it into numbers, and `reduce` adds them up.

    **Practice.** Calling `prompt()` once per number fails here, because all numbers share one line. Format only when printing with `toFixed(2)`; `0` prints as `0.00`.
    ''', '''
    **Teori.** Satu `prompt()` membaca satu baris utuh. `split(" ").map(Number)` mengubahnya menjadi angka, dan `reduce` menjumlahkannya.

    **Praktik.** Memanggil `prompt()` sekali per angka gagal di sini, karena semua angka berada di satu baris. Format hanya saat mencetak dengan `toFixed(2)`; `0` tercetak sebagai `0.00`.
    ''')),
  T(('Receipt', 'Struk'),
    ('''
    Each input line holds an item (one word) and a price (whole number), until the input ends. Print each item with the name left-aligned in 10 characters and the price right-aligned in 8, then a line of 18 `-`, then `TOTAL` aligned the same way.
    ''', '''
    Setiap baris input berisi nama barang (satu kata) dan harga (bilangan bulat), sampai input habis. Cetak setiap barang dengan nama rata kiri dalam 10 karakter dan harga rata kanan dalam 8, lalu baris berisi 18 `-`, lalu `TOTAL` dengan perataan yang sama.
    '''),
    '''
    let line;
    let total = 0;
    while ((line = prompt()) !== null) {
      @TODO@
    }
    ''',
    '''
    let line;
    let total = 0;
    while ((line = prompt()) !== null) {
      const [name, price] = line.split(" ");
      total += Number(price);
      console.log(name.padEnd(10) + price.padStart(8));
    }
    console.log("-".repeat(18));
    console.log("TOTAL".padEnd(10) + String(total).padStart(8));
    ''',
    [('tea 4500\nbread 12000\n', 'tea           4500\nbread        12000\n------------------\nTOTAL        16500\n'), ('rice 72000\n', 'rice         72000\n------------------\nTOTAL        72000\n'), ('a 1\nb 2\nc 3\n', 'a                1\nb                2\nc                3\n------------------\nTOTAL            6\n')],
    ('''
    **Theory.** `padEnd(10)` fills with spaces on the right up to 10 characters; `padStart(8)` fills on the left. Both work on strings, so convert the total with `String()` first.

    **Practice.** Keep a running total in the loop and print the summary after it. Destructuring `const [name, price] = line.split(" ")` names both parts in one step.
    ''', '''
    **Teori.** `padEnd(10)` mengisi spasi di kanan sampai 10 karakter; `padStart(8)` mengisi di kiri. Keduanya bekerja pada string, jadi ubah totalnya dengan `String()` lebih dulu.

    **Praktik.** Simpan total berjalan di dalam loop lalu cetak ringkasannya setelah loop. Destructuring `const [name, price] = line.split(" ")` menamai kedua bagian dalam satu langkah.
    ''')),
])
