import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'typescript'

exam(L, 'input-output', [
  Q(('What does `prompt()` return when the input has no more lines?', 'Apa yang dikembalikan `prompt()` ketika input tidak punya baris lagi?'),
    [('`""`', '`""`'), ('`null`', '`null`'), ('It waits forever', 'Menunggu selamanya')], 1,
    ('That is why its type is `string | null`.', 'Itulah sebabnya tipenya `string | null`.')),
  Q(('Which pads `"7"` to `"007"`?', 'Mana yang mengisi `"7"` menjadi `"007"`?'),
    [('`"7".padEnd(3, "0")`', '`"7".padEnd(3, "0")`'), ('`"7".padStart(3, "0")`', '`"7".padStart(3, "0")`'), ('`"7".repeat(3)`', '`"7".repeat(3)`')], 1,
    ('`padStart` adds to the left.', '`padStart` menambah di kiri.')),
  Q(('What does `(2.5).toFixed(2)` return?', 'Apa yang dikembalikan `(2.5).toFixed(2)`?'),
    [('The number 2.5', 'Angka 2,5'), ('The string `"2.50"`', 'String `"2.50"`'), ('`2.50` as a number', '`2.50` sebagai angka')], 1,
    ('It formats; the result is text.', 'Ia memformat; hasilnya teks.')),
], [
  T(('Receipt', 'Struk'),
    ('''
    Each line is `item price qty`. Print one line per item: the name padded to 10 characters, then `qty x price` and the line total right-aligned in 10 characters. End with a line of 30 `-` and `TOTAL` padded to 20 characters followed by the grand total right-aligned in 10.
    ''', '''
    Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama diisi sampai 10 karakter, lalu `jumlah x harga` dan total baris rata kanan dalam 10 karakter. Akhiri dengan baris berisi 30 `-` dan `TOTAL` diisi sampai 20 karakter diikuti total keseluruhan rata kanan dalam 10.
    '''),
    '''
    let line: string | null;
    let total = 0;
    while ((line = prompt()) !== null) {
      @TODO@
    }
    ''',
    '''
    let line: string | null;
    let total = 0;
    while ((line = prompt()) !== null) {
      const [name, priceText, qtyText] = line.split(" ");
      const price = Number(priceText), qty = Number(qtyText);
      const sum = price * qty;
      total += sum;
      console.log(name.padEnd(10) + `${qty} x ${price}`.padEnd(10) + String(sum).padStart(10));
    }
    console.log("-".repeat(30));
    console.log("TOTAL".padEnd(20) + String(total).padStart(10));
    ''',
    [('tea 5000 2\ncake 18000 1\n', 'tea       2 x 5000       10000\ncake      1 x 18000      18000\n------------------------------\nTOTAL                    28000\n'),
     ('rice 12000 3\n', 'rice      3 x 12000      36000\n------------------------------\nTOTAL                    36000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1 x 1              1\nb         2 x 2              4\nc         3 x 3              9\n------------------------------\nTOTAL                       14\n')],
    ('''
    **Theory.** `padEnd` and `padStart` build fixed-width columns from strings; numbers must be turned into text first (`String(n)` or a template literal).

    **Practice.** Destructure the split line into named parts, convert with `Number`, and keep a running `total` declared outside the loop. The width of each column is fixed, so rows line up.
    ''', '''
    **Teori.** `padEnd` dan `padStart` membangun kolom dengan lebar tetap dari string; angka harus diubah menjadi teks dulu (`String(n)` atau template literal).

    **Praktik.** Destructure baris hasil pecahan menjadi bagian-bagian bernama, konversi dengan `Number`, dan simpan `total` berjalan yang dideklarasikan di luar loop. Lebar setiap kolom tetap, sehingga barisnya sejajar.
    ''')),
  T(('Statistics', 'Statistik'),
    ('''
    Read whole numbers separated by spaces over any number of lines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` with the mean to 2 decimals. If there are no numbers, print only `no data`.
    ''', '''
    Baca bilangan bulat yang dipisah spasi di sejumlah baris berapa pun. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` dengan rata-rata 2 desimal. Jika tidak ada angka, cetak hanya `no data`.
    '''),
    '''
    const numbers: number[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      @TODO@
    }
    ''',
    '''
    const numbers: number[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      for (const word of line.split(" ")) if (word !== "") numbers.push(Number(word));
    }
    if (numbers.length === 0) {
      console.log("no data");
    } else {
      const mean = numbers.reduce((a, b) => a + b, 0) / numbers.length;
      console.log(`count ${numbers.length}`);
      console.log(`min ${Math.min(...numbers)}`);
      console.log(`max ${Math.max(...numbers)}`);
      console.log(`mean ${mean.toFixed(2)}`);
    }
    ''',
    [('4 8 15\n16 23 42\n', 'count 6\nmin 4\nmax 42\nmean 18.00\n'), ('7\n', 'count 1\nmin 7\nmax 7\nmean 7.00\n'), ('', 'no data\n')],
    ('''
    **Theory.** An empty array needs a type (`number[]`) so `push` knows what it accepts. `Math.min(...numbers)` spreads the array into arguments.

    **Practice.** Skip empty words (two spaces in a row produce one) and handle the empty input before dividing, otherwise the mean would be `NaN` and `min` would be `Infinity`.
    ''', '''
    **Teori.** Array kosong butuh tipe (`number[]`) agar `push` tahu apa yang diterimanya. `Math.min(...numbers)` menyebarkan array menjadi argumen.

    **Praktik.** Lewati kata kosong (dua spasi berurutan menghasilkan satu) dan tangani input kosong sebelum membagi, kalau tidak rata-ratanya `NaN` dan `min` bernilai `Infinity`.
    ''')),
])

exam(L, 'conditionals', [
  Q(('After `if (x === null) return;` with `x: string | null`, what is `x`?', 'Setelah `if (x === null) return;` dengan `x: string | null`, apa `x`?'),
    [('`string | null`', '`string | null`'), ('`string`', '`string`'), ('`null`', '`null`')], 1,
    ('The null branch returned.', 'Cabang null sudah return.')),
  Q(('What is the `kind` property in `{ kind: "circle"; r: number } | { kind: "square"; side: number }`?', 'Apa peran properti `kind` di `{ kind: "circle"; r: number } | { kind: "square"; side: number }`?'),
    [('A comment', 'Komentar'), ('The discriminant that narrows the union', 'Diskriminan yang mempersempit union'), ('A method', 'Method')], 1,
    ('Checking it tells the checker which member you have.', 'Memeriksanya memberi tahu pemeriksa anggota mana yang kamu pegang.')),
  Q(('What happens when a `switch` forgets a case and the `default` assigns to `never`?', 'Apa yang terjadi ketika sebuah `switch` melupakan satu case dan `default` memberikan nilai ke `never`?'),
    [('It runs normally', 'Berjalan normal'), ('A compile error names the missing case', 'Error kompilasi menyebut case yang terlewat'), ('It throws at run time', 'Melempar error saat berjalan')], 1,
    ('That is exhaustiveness checking.', 'Itu pemeriksaan kelengkapan.')),
], [
  T(('Ticket price', 'Harga tiket'),
    ('''
    Each line is `age day` where day is `weekday` or `weekend`. Price: under 3 free (`0`), 3 to 12 is 20000, 60 and over is 25000, otherwise 40000. On weekends add 10000 to any non-free ticket. Print the price, or `invalid` for an age that is not a whole number from 0 to 130 or an unknown day.
    ''', '''
    Setiap baris berisi `umur hari` dengan hari `weekday` atau `weekend`. Harga: di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000. Di akhir pekan tambahkan 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` untuk umur yang bukan bilangan bulat 0 sampai 130 atau hari yang tidak dikenal.
    '''),
    '''
    type Day = "weekday" | "weekend";

    function price(age: number, day: Day): number {
      @TODO@
      return 0;
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [ageText, day] = line.split(" ");
      const age = Number(ageText);
      if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
      else console.log(price(age, day));
    }
    ''',
    '''
    type Day = "weekday" | "weekend";

    function price(age: number, day: Day): number {
      let base: number;
      if (age < 3) return 0;
      else if (age <= 12) base = 20000;
      else if (age >= 60) base = 25000;
      else base = 40000;
      return day === "weekend" ? base + 10000 : base;
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [ageText, day] = line.split(" ");
      const age = Number(ageText);
      if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
      else console.log(price(age, day));
    }
    ''',
    [('2 weekend\n', '0\n'), ('12 weekday\n13 weekend\n60 weekday\n', '20000\n50000\n25000\n'), ('30 holiday\n-1 weekday\n7.5 weekday\n', 'invalid\ninvalid\ninvalid\n')],
    ('''
    **Theory.** The checks in the main loop narrow `day` from `string` to `"weekday" | "weekend"`, which is why it can be passed to `price` without a cast.

    **Practice.** Order the conditions so each range is decided once: free first (returning early), then children, then seniors, then everyone else. Apply the weekend surcharge at one place at the end.
    ''', '''
    **Teori.** Pemeriksaan di loop utama mempersempit `day` dari `string` menjadi `"weekday" | "weekend"`, itulah sebabnya ia bisa dioper ke `price` tanpa cast.

    **Praktik.** Urutkan kondisinya agar setiap rentang diputuskan sekali: gratis lebih dulu (return lebih awal), lalu anak-anak, lalu lansia, lalu yang lainnya. Terapkan biaya tambahan akhir pekan di satu tempat di akhir.
    ''')),
  T(('Shapes', 'Bangun datar'),
    ('''
    Each line describes a shape: `circle r`, `rect w h` or `triangle b h`. Parse it into a discriminated union `Shape` and print the area to 2 decimals with a `switch` on `kind`. For anything else print `unknown shape`.
    ''', '''
    Setiap baris menggambarkan bangun datar: `circle r`, `rect w h`, atau `triangle b h`. Urai menjadi discriminated union `Shape` lalu cetak luasnya dengan 2 desimal memakai `switch` pada `kind`. Untuk lainnya cetak `unknown shape`.
    '''),
    '''
    type Shape =
      | { kind: "circle"; r: number }
      | { kind: "rect"; w: number; h: number }
      | { kind: "triangle"; b: number; h: number };

    function parse(line: string): Shape | null {
      const [kind, x, y] = line.split(" ");
      @TODO@
      return null;
    }

    function area(s: Shape): number {
      @TODO@
      return 0;
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const s = parse(line);
      console.log(s ? area(s).toFixed(2) : "unknown shape");
    }
    ''',
    '''
    type Shape =
      | { kind: "circle"; r: number }
      | { kind: "rect"; w: number; h: number }
      | { kind: "triangle"; b: number; h: number };

    function parse(line: string): Shape | null {
      const [kind, x, y] = line.split(" ");
      if (kind === "circle") return { kind, r: Number(x) };
      if (kind === "rect") return { kind, w: Number(x), h: Number(y) };
      if (kind === "triangle") return { kind, b: Number(x), h: Number(y) };
      return null;
    }

    function area(s: Shape): number {
      switch (s.kind) {
        case "circle": return Math.PI * s.r ** 2;
        case "rect": return s.w * s.h;
        case "triangle": return (s.b * s.h) / 2;
      }
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const s = parse(line);
      console.log(s ? area(s).toFixed(2) : "unknown shape");
    }
    ''',
    [('circle 1\n', '3.14\n'), ('rect 2 3\ntriangle 4 5\n', '6.00\n10.00\n'), ('hexagon 2\ncircle 2\n', 'unknown shape\n12.57\n')],
    ('''
    **Theory.** In each `case`, the checker knows exactly which member `s` is, so `s.r` is only allowed for circles. Because every `kind` is handled, the function needs no final `return`.

    **Practice.** In `parse`, comparing `kind` with a literal narrows it, so `{ kind, r }` has the literal type the union needs. Returning `Shape | null` makes the caller handle unknown input.
    ''', '''
    **Teori.** Di setiap `case`, pemeriksa tahu persis anggota mana `s` itu, sehingga `s.r` hanya diizinkan untuk lingkaran. Karena setiap `kind` ditangani, fungsinya tidak butuh `return` di akhir.

    **Praktik.** Di `parse`, membandingkan `kind` dengan literal mempersempitnya, sehingga `{ kind, r }` punya tipe literal yang dibutuhkan union. Mengembalikan `Shape | null` memaksa pemanggil menangani input yang tidak dikenal.
    ''')),
])

exam(L, 'loops', [
  Q(('How many times does `for (let i = 10; i > 0; i -= 3)` run?', 'Berapa kali `for (let i = 10; i > 0; i -= 3)` berjalan?'),
    [('3', '3'), ('4', '4'), ('10', '10')], 1,
    ('i is 10, 7, 4, 1.', 'i bernilai 10, 7, 4, 1.')),
  Q(('What does `continue` do?', 'Apa yang dilakukan `continue`?'),
    [('Leaves the loop', 'Keluar dari loop'), ('Skips to the next round', 'Melompat ke putaran berikutnya'), ('Restarts the loop from the beginning', 'Memulai ulang loop dari awal')], 1,
    ('`break` leaves the loop.', '`break` keluar dari loop.')),
  Q(('What does `for (const [i, x] of arr.entries())` give you?', 'Apa yang kamu dapat dari `for (const [i, x] of arr.entries())`?'),
    [('Index and element', 'Indeks dan elemen'), ('Key and value of an object', 'Kunci dan nilai objek'), ('Two elements at a time', 'Dua elemen sekaligus')], 0,
    ('`entries()` yields `[index, value]` pairs.', '`entries()` menghasilkan pasangan `[indeks, nilai]`.')),
], [
  T(('FizzBuzz range', 'FizzBuzz dalam rentang'),
    ('''
    The input holds two whole numbers `from to`. For each number in that range (inclusive, counting up), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. If `from` is greater than `to`, print nothing.
    ''', '''
    Input berisi dua bilangan bulat `dari sampai`. Untuk setiap angka dalam rentang itu (inklusif, menghitung naik), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jika `dari` lebih besar dari `sampai`, jangan cetak apa pun.
    '''),
    '''
    const [from, to] = (prompt() ?? "").split(" ").map(Number);
    @TODO@
    ''',
    '''
    const [from, to] = (prompt() ?? "").split(" ").map(Number);
    for (let n = from; n <= to; n++) {
      if (n % 15 === 0) console.log("FizzBuzz");
      else if (n % 3 === 0) console.log("Fizz");
      else if (n % 5 === 0) console.log("Buzz");
      else console.log(n);
    }
    ''',
    [('9 15\n', 'Fizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n'), ('1 2\n', '1\n2\n'), ('5 3\n', '')],
    ('''
    **Theory.** A counting `for` loop whose condition is false at the start runs zero times, which handles `from > to` without an extra `if`.

    **Practice.** Test 15 before 3 and 5, since a multiple of 15 is also a multiple of both. Negative numbers and 0 work too: `0 % 15` is `0`.
    ''', '''
    **Teori.** Loop `for` menghitung yang kondisinya salah sejak awal berjalan nol kali, sehingga `dari > sampai` tertangani tanpa `if` tambahan.

    **Praktik.** Uji 15 sebelum 3 dan 5, karena kelipatan 15 juga kelipatan keduanya. Angka negatif dan 0 juga berjalan: `0 % 15` bernilai `0`.
    ''')),
  T(('First repeated word', 'Kata pertama yang berulang'),
    ('''
    Read words separated by spaces across all lines. Print the first word (case-insensitive, printed in lower case) that appears a second time, together with the position (1-based) of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.
    ''', '''
    Baca kata-kata yang dipisah spasi di semua baris. Cetak kata pertama (tanpa membedakan huruf besar kecil, dicetak huruf kecil) yang muncul untuk kedua kalinya, bersama posisi (mulai 1) dari kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada kata yang berulang, cetak `no repeats`.
    '''),
    '''
    const seen = new Set<string>();
    let position = 0;
    let answer: string | null = null;
    let line: string | null;
    @TODO@
    console.log(answer ?? "no repeats");
    ''',
    '''
    const seen = new Set<string>();
    let position = 0;
    let answer: string | null = null;
    let line: string | null;
    reading: while ((line = prompt()) !== null) {
      for (const raw of line.split(" ")) {
        if (raw === "") continue;
        position++;
        const word = raw.toLowerCase();
        if (seen.has(word)) {
          answer = `${word} at ${position}`;
          break reading;
        }
        seen.add(word);
      }
    }
    console.log(answer ?? "no repeats");
    ''',
    [('the cat saw The dog\n', 'the at 4\n'), ('one two\nthree two one\n', 'two at 4\n'), ('all different words\n', 'no repeats\n')],
    ('''
    **Theory.** A label on the outer `while` lets `break reading` leave both loops at once. A `Set` answers "seen before?" in constant time.

    **Practice.** Count positions across lines, skip empty strings from repeated spaces, and compare in lower case. Stopping at the first repeat avoids reading the rest of the input.
    ''', '''
    **Teori.** Label pada `while` luar memungkinkan `break reading` keluar dari kedua loop sekaligus. `Set` menjawab "sudah pernah terlihat?" dalam waktu konstan.

    **Praktik.** Hitung posisi lintas baris, lewati string kosong dari spasi berulang, dan bandingkan dalam huruf kecil. Berhenti di pengulangan pertama menghindari membaca sisa input.
    ''')),
])

exam(L, 'functions', [
  Q(('Which signature has an optional second parameter?', 'Signature mana yang punya parameter kedua opsional?'),
    [('`f(a: number, b: number)`', '`f(a: number, b: number)`'), ('`f(a: number, b?: number)`', '`f(a: number, b?: number)`'), ('`f(a?: number, b: number)`', '`f(a?: number, b: number)`')], 1,
    ('Optional parameters must come after required ones.', 'Parameter opsional harus setelah parameter wajib.')),
  Q(('What is the type `(n: number) => string`?', 'Apa itu tipe `(n: number) => string`?'),
    [('An arrow function call', 'Pemanggilan arrow function'), ('The type of a function from number to string', 'Tipe fungsi dari number ke string'), ('A generic', 'Sebuah generic')], 1,
    ('Function types use arrow notation.', 'Tipe fungsi memakai notasi panah.')),
  Q(('What keeps `count` alive after `makeCounter()` returns?', 'Apa yang membuat `count` tetap hidup setelah `makeCounter()` selesai?'),
    [('A global variable', 'Variabel global'), ('The closure of the returned function', 'Closure dari fungsi yang dikembalikan'), ('`static`', '`static`')], 1,
    ('Inner functions keep their surrounding variables.', 'Fungsi dalam menyimpan variabel di sekitarnya.')),
], [
  T(('Format with a function', 'Memformat dengan fungsi'),
    ('''
    The first line names a format (`rupiah`, `percent` or `plain`), the following lines hold numbers. Write three functions of type `Formatter = (n: number) => string` and `formatAll(values, f)`. Rupiah: `Rp` + the number with dots for thousands (`id-ID`), percent: the number × 100 with no decimals plus `%`, plain: the number as is. Print one formatted value per line.
    ''', '''
    Baris pertama menyebut format (`rupiah`, `percent`, atau `plain`), baris-baris berikutnya berisi angka. Tulis tiga fungsi bertipe `Formatter = (n: number) => string` dan `formatAll(values, f)`. Rupiah: `Rp` + angka dengan titik ribuan (`id-ID`), percent: angka × 100 tanpa desimal ditambah `%`, plain: angka apa adanya. Cetak satu nilai terformat per baris.
    '''),
    '''
    type Formatter = (n: number) => string;

    const formats: Record<string, Formatter> = {
      @TODO@
    };

    function formatAll(values: number[], f: Formatter): string[] {
      return [];
    }

    const name = prompt() ?? "plain";
    const values: number[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) values.push(Number(line));
    for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
    ''',
    '''
    type Formatter = (n: number) => string;

    const formats: Record<string, Formatter> = {
      rupiah: (n) => "Rp" + n.toLocaleString("id-ID"),
      percent: (n) => `${(n * 100).toFixed(0)}%`,
      plain: (n) => String(n),
    };

    function formatAll(values: number[], f: Formatter): string[] {
      return values.map((v) => f(v));
    }

    const name = prompt() ?? "plain";
    const values: number[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) values.push(Number(line));
    for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
    ''',
    [('rupiah\n15000\n1250000\n', 'Rp15.000\nRp1.250.000\n'), ('percent\n0.25\n1\n', '25%\n100%\n'), ('plain\n3.5\n', '3.5\n')],
    ('''
    **Theory.** A function type names a "shape" of function; any function with that shape fits. Inside the object, the arrows get their parameter types from `Formatter`, so `n` needs no annotation.

    **Practice.** `formatAll` takes the formatter as a parameter, which keeps it reusable. Write `values.map((v) => f(v))` rather than `values.map(f)`, because `map` also passes an index and the array.
    ''', '''
    **Teori.** Tipe fungsi menamai sebuah "bentuk" fungsi; fungsi apa pun dengan bentuk itu cocok. Di dalam objek, arrow mendapat tipe parameternya dari `Formatter`, jadi `n` tidak butuh anotasi.

    **Praktik.** `formatAll` menerima formatter sebagai parameter, sehingga tetap bisa dipakai ulang. Tulis `values.map((v) => f(v))` daripada `values.map(f)`, karena `map` juga mengoper indeks dan array-nya.
    ''')),
  T(('Running totals', 'Total berjalan'),
    ('''
    Write `makeAccount(start = 0)` returning an object with `deposit(n)`, `withdraw(n)` and `balance()`. `withdraw` returns `false` (and changes nothing) when the balance is too small. The first input line is the starting balance; each further line is `d <n>` or `w <n>`. After each command print the balance, or `refused` for a refused withdrawal.
    ''', '''
    Tulis `makeAccount(start = 0)` yang mengembalikan objek dengan `deposit(n)`, `withdraw(n)`, dan `balance()`. `withdraw` mengembalikan `false` (dan tidak mengubah apa pun) ketika saldonya kurang. Baris input pertama adalah saldo awal; setiap baris berikutnya `d <n>` atau `w <n>`. Setelah setiap perintah cetak saldonya, atau `refused` untuk penarikan yang ditolak.
    '''),
    '''
    type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

    function makeAccount(start = 0): Account {
      @TODO@
      return { deposit: () => {}, withdraw: () => false, balance: () => 0 };
    }

    const account = makeAccount(Number(prompt()));
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, amount] = line.split(" ");
      if (cmd === "d") {
        account.deposit(Number(amount));
        console.log(account.balance());
      } else if (!account.withdraw(Number(amount))) console.log("refused");
      else console.log(account.balance());
    }
    ''',
    '''
    type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

    function makeAccount(start = 0): Account {
      let balance = start;
      return {
        deposit(n) { balance += n; },
        withdraw(n) {
          if (n > balance) return false;
          balance -= n;
          return true;
        },
        balance: () => balance,
      };
    }

    const account = makeAccount(Number(prompt()));
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, amount] = line.split(" ");
      if (cmd === "d") {
        account.deposit(Number(amount));
        console.log(account.balance());
      } else if (!account.withdraw(Number(amount))) console.log("refused");
      else console.log(account.balance());
    }
    ''',
    [('100\nd 50\nw 30\n', '150\n120\n'), ('0\nw 1\nd 5\nw 5\n', 'refused\n5\n0\n'), ('10\nw 10\nw 1\n', '0\nrefused\n')],
    ('''
    **Theory.** `balance` lives in the closure of the returned methods: nothing outside can change it except through `deposit` and `withdraw`, which is real encapsulation without a class.

    **Practice.** Check before changing state, so a refused withdrawal leaves the balance untouched. The `Account` type documents the object's shape and checks every method you return.
    ''', '''
    **Teori.** `balance` hidup di dalam closure dari method-method yang dikembalikan: tidak ada yang di luar bisa mengubahnya kecuali lewat `deposit` dan `withdraw`, yang merupakan enkapsulasi sungguhan tanpa class.

    **Praktik.** Periksa sebelum mengubah keadaan, agar penarikan yang ditolak tidak mengubah saldo. Tipe `Account` mendokumentasikan bentuk objeknya dan memeriksa setiap method yang kamu kembalikan.
    ''')),
])
