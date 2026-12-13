import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'javascript'

exam(L, 'errors', [
  Q(('What does `Number("abc")` do?', 'Apa yang dilakukan `Number("abc")`?'),
    [('Throws a `TypeError`', 'Melempar `TypeError`'), ('Returns `NaN`', 'Mengembalikan `NaN`'), ('Returns 0', 'Mengembalikan 0')], 1,
    ('Conversions and arithmetic do not throw in JavaScript; check with `Number.isNaN`.', 'Konversi dan aritmetika tidak melempar error di JavaScript; periksa dengan `Number.isNaN`.')),
  Q(('Which error does `JSON.parse("{bad}")` throw?', 'Error apa yang dilempar `JSON.parse("{bad}")`?'),
    [('`SyntaxError`', '`SyntaxError`'), ('`TypeError`', '`TypeError`'), ('`RangeError`', '`RangeError`')], 0,
    ('Invalid JSON text is a syntax problem.', 'Teks JSON yang tidak valid adalah masalah sintaks.')),
  Q(('What should a `catch` block do with errors it does not understand?', 'Apa yang sebaiknya dilakukan blok `catch` terhadap error yang tidak dipahaminya?'),
    [('Ignore them', 'Mengabaikannya'), ('Re-throw them', 'Melemparnya ulang'), ('Log "ok"', 'Mencetak "ok"')], 1,
    ('Swallowing unknown errors hides real bugs.', 'Menelan error yang tidak dikenal menyembunyikan bug sungguhan.')),
  Q(('What does the `cause` option of `new Error(msg, { cause })` store?', 'Apa yang disimpan opsi `cause` pada `new Error(msg, { cause })`?'),
    [('The line number', 'Nomor baris'), ('The original error that led to this one', 'Error asli yang menyebabkan error ini'), ('A retry count', 'Jumlah percobaan ulang')], 1,
    ('It chains errors so no information is lost.', 'Ini merangkai error sehingga tidak ada informasi yang hilang.')),
], [
  T(('Robust number parsing', 'Membaca angka dengan aman'),
    ('''
    Read lines until the input ends. Each should hold a whole number (spaces around it are allowed). Print the sum of the valid numbers, then the count of invalid lines (including blank ones). Write a `parseWhole(text)` that **throws** a `RangeError` for invalid text and catch it in the loop.
    ''', '''
    Baca baris sampai input habis. Setiap baris seharusnya berisi bilangan bulat (boleh ada spasi di sekitarnya). Cetak jumlah angka yang valid, lalu banyaknya baris tidak valid (termasuk baris kosong). Tulis `parseWhole(text)` yang **melempar** `RangeError` untuk teks tidak valid lalu tangkap di dalam loop.
    '''),
    '''
    function parseWhole(text) {
      @TODO@
      return Number(text);
    }

    let total = 0;
    let bad = 0;
    let line;
    while ((line = prompt()) !== null) {
      total += parseWhole(line);
    }
    console.log(total);
    console.log(bad);
    ''',
    '''
    function parseWhole(text) {
      const trimmed = text.trim();
      const n = Number(trimmed);
      if (trimmed === "" || !Number.isInteger(n)) throw new RangeError(`not a whole number: "${text}"`);
      return n;
    }

    let total = 0;
    let bad = 0;
    let line;
    while ((line = prompt()) !== null) {
      try {
        total += parseWhole(line);
      } catch (err) {
        if (!(err instanceof RangeError)) throw err;
        bad++;
      }
    }
    console.log(total);
    console.log(bad);
    ''',
    [('10\n20\nabc\n-5\n', '25\n1\n'), ('x\ny\n', '0\n2\n'), ('7\n\n3.5\n 8 \n', '15\n2\n'), ('100\n', '100\n0\n')],
    ('''
    **Theory.** Because `Number("")` is 0 and `Number("abc")` is `NaN`, JavaScript never complains on its own; you decide what is invalid and `throw`. `Number.isInteger` rejects `NaN`, `Infinity` and fractions in one test.

    **Practice.** Test the empty string explicitly, since it converts to 0. Catch only `RangeError` and re-throw the rest, so a typo in your code is not counted as bad input.
    ''', '''
    **Teori.** Karena `Number("")` bernilai 0 dan `Number("abc")` bernilai `NaN`, JavaScript tidak pernah mengeluh sendiri; kamulah yang menentukan apa yang tidak valid lalu `throw`. `Number.isInteger` menolak `NaN`, `Infinity`, dan pecahan dalam satu pemeriksaan.

    **Praktik.** Uji string kosong secara eksplisit, karena ia berubah menjadi 0. Tangkap hanya `RangeError` dan lempar ulang yang lain, agar salah ketik di kodemu tidak dihitung sebagai input yang salah.
    ''')),
  T(('Safe calculator', 'Kalkulator aman'),
    ('''
    Each line holds `a op b` with whole numbers and `op` one of `+ - * /`. Print each result (for `/` the result with two decimals). Print `error: division by zero`, `error: bad number` or `error: unknown operator` instead of crashing. Throw custom errors from `calc` and catch them in the loop.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan `op` salah satu dari `+ - * /`. Cetak setiap hasil (untuk `/` hasilnya dengan dua desimal). Cetak `error: division by zero`, `error: bad number`, atau `error: unknown operator` alih-alih crash. Lempar error buatan sendiri dari `calc` lalu tangkap di dalam loop.
    '''),
    '''
    class CalcError extends Error {}

    function calc(x, op, y) {
      @TODO@
      return "";
    }

    let line;
    while ((line = prompt()) !== null) {
      const [x, op, y] = line.split(" ");
      console.log(calc(x, op, y));
    }
    ''',
    '''
    class CalcError extends Error {}

    function calc(x, op, y) {
      const a = Number(x);
      const b = Number(y);
      if (!Number.isInteger(a) || !Number.isInteger(b)) throw new CalcError("bad number");
      switch (op) {
        case "+": return String(a + b);
        case "-": return String(a - b);
        case "*": return String(a * b);
        case "/":
          if (b === 0) throw new CalcError("division by zero");
          return (a / b).toFixed(2);
        default:
          throw new CalcError("unknown operator");
      }
    }

    let line;
    while ((line = prompt()) !== null) {
      const [x, op, y] = line.split(" ");
      try {
        console.log(calc(x, op, y));
      } catch (err) {
        if (!(err instanceof CalcError)) throw err;
        console.log(`error: ${err.message}`);
      }
    }
    ''',
    [('6 * 7\n7 / 2\n', '42\n3.50\n'), ('1 / 0\n', 'error: division by zero\n'), ('two + 2\n5 % 2\n9 - 12\n', 'error: bad number\nerror: unknown operator\n-3\n'), ('10 / 4\n0 - 0\n', '2.50\n0\n')],
    ('''
    **Theory.** `1 / 0` is `Infinity` and `Number("two")` is `NaN`, so you must detect both cases and throw yourself. A custom `CalcError` class lets the loop catch exactly the problems `calc` reports.

    **Practice.** Validate the numbers before the operator, matching the expected order of messages. In a `switch`, `return` ends each case, so no `break` is needed.
    ''', '''
    **Teori.** `1 / 0` bernilai `Infinity` dan `Number("two")` bernilai `NaN`, jadi kamu harus mendeteksi kedua kasus dan melempar error sendiri. Class `CalcError` buatan sendiri membuat loop bisa menangkap tepat masalah yang dilaporkan `calc`.

    **Praktik.** Validasi angka sebelum operator, sesuai urutan pesan yang diharapkan. Di dalam `switch`, `return` mengakhiri setiap case, jadi tidak perlu `break`.
    ''')),
])

exam(L, 'modules', [
  Q(('How do you import a named export `circleArea` from `./shapes.js`?', 'Bagaimana meng-import export bernama `circleArea` dari `./shapes.js`?'),
    [('`import circleArea from "./shapes.js"`', '`import circleArea from "./shapes.js"`'), ('`import { circleArea } from "./shapes.js"`', '`import { circleArea } from "./shapes.js"`'), ('`require circleArea`', '`require circleArea`')], 1,
    ('Named exports use braces; without braces you get the default export.', 'Export bernama memakai kurung kurawal; tanpa kurung kurawal kamu mendapat export default.')),
  Q(('What prefix marks Node.js built-in modules?', 'Awalan apa yang menandai modul bawaan Node.js?'),
    [('`node:`', '`node:`'), ('`std:`', '`std:`'), ('`@node/`', '`@node/`')], 0,
    ('For example `import { readFile } from "node:fs/promises"`.', 'Misalnya `import { readFile } from "node:fs/promises"`.')),
  Q(('What does `import()` return?', 'Apa yang dikembalikan `import()`?'),
    [('A promise of the module', 'Promise berisi modul'), ('The module object immediately', 'Objek modul secara langsung'), ('A string', 'String')], 0,
    ('Dynamic import loads on demand and must be awaited.', 'Import dinamis memuat sesuai kebutuhan dan harus di-await.')),
  Q(('Which built-in parses a URL and its query string?', 'Fitur bawaan mana yang mengurai URL dan query string-nya?'),
    [('`URL` with `searchParams`', '`URL` dengan `searchParams`'), ('`JSON.parse`', '`JSON.parse`'), ('`String.split` only', 'Hanya `String.split`')], 0,
    ('The `URL` class is standard in browsers and Node.js.', 'Class `URL` standar di browser dan Node.js.')),
], [
  T(('Query string', 'Query string'),
    ('''
    Each input line is a URL. Using the built-in `URL` class, print the host name, then each query parameter as `name=value` sorted by name and separated by spaces (or `-` when there are none).

    ```text
    input:  https://shop.example/search?q=tea&page=2      output: shop.example page=2 q=tea
    ```
    ''', '''
    Setiap baris input adalah sebuah URL. Dengan class bawaan `URL`, cetak nama host-nya, lalu setiap parameter query sebagai `nama=nilai` diurutkan menurut nama dan dipisah spasi (atau `-` jika tidak ada).

    ```text
    input:  https://shop.example/search?q=tea&page=2      output: shop.example page=2 q=tea
    ```
    '''),
    '''
    let line;
    while ((line = prompt()) !== null) {
      const url = new URL(line);
      @TODO@
    }
    ''',
    '''
    let line;
    while ((line = prompt()) !== null) {
      const url = new URL(line);
      const params = [...url.searchParams].sort((a, b) => a[0].localeCompare(b[0]));
      const query = params.map(([k, v]) => `${k}=${v}`).join(" ") || "-";
      console.log(url.hostname, query);
    }
    ''',
    [('https://shop.example/search?q=tea&page=2\n', 'shop.example page=2 q=tea\n'), ('http://localhost:5173/\n', 'localhost -\n'), ('https://a.b/c?x=1%202&lang=id\nhttps://x.y/?z=\n', 'a.b lang=id x=1 2\nx.y z=\n')],
    ('''
    **Theory.** Built-in modules and classes save you from writing parsers: `URL` splits a URL into parts and `searchParams` decodes `%20` into a space. Spreading `searchParams` gives `[name, value]` pairs.

    **Practice.** Splitting on `?` and `&` by hand breaks on encoded characters and edge cases. `|| "-"` replaces the empty string when there are no parameters.
    ''', '''
    **Teori.** Modul dan class bawaan membebaskanmu dari menulis parser: `URL` memecah URL menjadi bagian-bagian dan `searchParams` mendekode `%20` menjadi spasi. Menyebar `searchParams` memberi pasangan `[nama, nilai]`.

    **Praktik.** Memecah dengan `?` dan `&` secara manual gagal pada karakter yang di-encode dan kasus tepian. `|| "-"` mengganti string kosong ketika tidak ada parameter.
    ''')),
  T(('A module object', 'Objek modul'),
    ('''
    Build a small "module" as an object with private state using a function (an IIFE) that returns `{ add, total, count }`. `add(n)` stores a number, `total()` returns the sum, `count()` how many were added; nothing else may be reachable from outside. Read numbers until the input ends, add each, then print `count total`, and print `typeof counter.items` to show the list is private.
    ''', '''
    Buat "modul" kecil berupa objek dengan keadaan privat memakai fungsi (IIFE) yang mengembalikan `{ add, total, count }`. `add(n)` menyimpan angka, `total()` mengembalikan jumlahnya, `count()` berapa yang sudah ditambahkan; tidak ada hal lain yang boleh terjangkau dari luar. Baca angka sampai input habis, tambahkan masing-masing, lalu cetak `count total`, dan cetak `typeof counter.items` untuk menunjukkan list-nya privat.
    '''),
    '''
    const counter = (() => {
      @TODO@
      return {};
    })();

    let line;
    while ((line = prompt()) !== null) counter.add(Number(line));
    console.log(counter.count(), counter.total());
    console.log(typeof counter.items);
    ''',
    '''
    const counter = (() => {
      const items = [];
      const add = (n) => items.push(n);
      const total = () => items.reduce((a, b) => a + b, 0);
      const count = () => items.length;
      return { add, total, count };
    })();

    let line;
    while ((line = prompt()) !== null) counter.add(Number(line));
    console.log(counter.count(), counter.total());
    console.log(typeof counter.items);
    ''',
    [('1\n2\n3\n', '3 6\nundefined\n'), ('10\n', '1 10\nundefined\n'), ('-5\n5\n', '2 0\nundefined\n')],
    ('''
    **Theory.** Before ES modules existed, the "module pattern" used a function that runs at once (an IIFE) to create private variables and return only the public functions. ES modules give the same privacy per file: anything not exported is invisible.

    **Practice.** The returned functions are closures over `items`, so they share it while outside code cannot reach it; `counter.items` is `undefined`.
    ''', '''
    **Teori.** Sebelum ES module ada, "module pattern" memakai fungsi yang langsung dijalankan (IIFE) untuk membuat variabel privat dan hanya mengembalikan fungsi publiknya. ES module memberi privasi yang sama per file: apa pun yang tidak di-export tidak terlihat.

    **Praktik.** Fungsi-fungsi yang dikembalikan adalah closure atas `items`, sehingga mereka berbagi `items` sementara kode luar tidak bisa menjangkaunya; `counter.items` bernilai `undefined`.
    ''')),
])

exam(L, 'files', [
  Q(('What does `JSON.stringify({ d: new Date(0) })` produce for `d`?', 'Apa hasil `JSON.stringify({ d: new Date(0) })` untuk `d`?'),
    [('A date object', 'Objek tanggal'), ('An ISO date string', 'String tanggal ISO'), ('`{}`', '`{}`')], 1,
    ('Dates have a `toJSON` method; parse them back yourself or with a reviver.', 'Tanggal punya method `toJSON`; ubah kembali sendiri atau dengan reviver.')),
  Q(('How does a web page read a file from the user’s computer?', 'Bagaimana halaman web membaca file dari komputer pengguna?'),
    [('Through a `File` the user picks or drops, with `await file.text()`', 'Lewat `File` yang dipilih atau dijatuhkan pengguna, dengan `await file.text()`'), ('`fs.readFileSync("C:/...")`', '`fs.readFileSync("C:/...")`'), ('`fetch("file:///...")`', '`fetch("file:///...")`')], 0,
    ('Pages are sandboxed; only files handed over by the user are readable.', 'Halaman dikurung; hanya file yang diserahkan pengguna yang bisa dibaca.')),
  Q(('Which Node.js module reads and writes files with promises?', 'Modul Node.js mana yang membaca dan menulis file dengan promise?'),
    [('`node:fs/promises`', '`node:fs/promises`'), ('`node:path`', '`node:path`'), ('`node:url`', '`node:url`')], 0,
    ('`readFile`, `writeFile` and `appendFile` return promises.', '`readFile`, `writeFile`, dan `appendFile` mengembalikan promise.')),
  Q(('What is `new Blob(["é"]).size`?', 'Berapa `new Blob(["é"]).size`?'),
    [('1', '1'), ('2', '2'), ('0', '0')], 1,
    ('Blob size counts UTF-8 bytes, and `é` takes two.', 'Ukuran Blob menghitung byte UTF-8, dan `é` butuh dua.')),
], [
  T(('CSV to JSON', 'CSV ke JSON'),
    ('''
    The input is a CSV table with the header `name,city,score`; values may be in quotes and contain commas. Print one JSON array with an object per row and `score` as a number, using `JSON.stringify` with default settings.
    ''', '''
    Inputnya tabel CSV dengan header `name,city,score`; nilai bisa bertanda kutip dan berisi koma. Cetak satu array JSON dengan satu objek per baris dan `score` sebagai angka, memakai `JSON.stringify` dengan pengaturan bawaan.
    '''),
    '''
    function parseCsvLine(line) {
      @TODO@
      return line.split(",");
    }

    const lines = [];
    let line;
    while ((line = prompt()) !== null) lines.push(line);
    const [header, ...rows] = lines.map(parseCsvLine);
    const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
    console.log(JSON.stringify(records));
    ''',
    '''
    function parseCsvLine(line) {
      const fields = [];
      let field = "";
      let quoted = false;
      for (let i = 0; i < line.length; i++) {
        const ch = line[i];
        if (quoted) {
          if (ch === '"' && line[i + 1] === '"') { field += '"'; i++; }
          else if (ch === '"') quoted = false;
          else field += ch;
        } else if (ch === '"') quoted = true;
        else if (ch === ",") { fields.push(field); field = ""; }
        else field += ch;
      }
      fields.push(field);
      return fields;
    }

    const lines = [];
    let line;
    while ((line = prompt()) !== null) lines.push(line);
    const [header, ...rows] = lines.map(parseCsvLine);
    const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
    console.log(JSON.stringify(records));
    ''',
    [('name,city,score\nAna,Bandung,90\n', '[{"name":"Ana","city":"Bandung","score":90}]\n'), ('name,city,score\n"Lee, Jr.",Medan,75\nBudi,"Jakarta, Pusat",80\n', '[{"name":"Lee, Jr.","city":"Medan","score":75},{"name":"Budi","city":"Jakarta, Pusat","score":80}]\n'), ('name,city,score\n', '[]\n')],
    ('''
    **Theory.** A quoted CSV field can contain commas and doubled quotes, so the parser must track whether it is inside quotes. `JSON.stringify` writes numbers without quotes only if they are numbers in JavaScript.

    **Practice.** Read one character at a time, switching a `quoted` flag; `""` inside quotes is one literal quote. Convert `score` with `Number` while building each object. `Object.fromEntries` pairs header names with values.
    ''', '''
    **Teori.** Field CSV bertanda kutip bisa berisi koma dan tanda kutip ganda, jadi parser harus melacak apakah ia berada di dalam tanda kutip. `JSON.stringify` menulis angka tanpa tanda kutip hanya jika nilainya memang angka di JavaScript.

    **Praktik.** Baca satu karakter setiap kali, sambil mengubah flag `quoted`; `""` di dalam tanda kutip berarti satu tanda kutip. Ubah `score` dengan `Number` saat menyusun setiap objek. `Object.fromEntries` memasangkan nama header dengan nilainya.
    ''')),
  T(('Text statistics', 'Statistik teks'),
    ('''
    Read text until the input ends and put it in a `Blob` (lines joined with `\\n` plus a final `\\n`). Print the number of lines, the number of non-empty lines, the longest line (first on ties), and the size in bytes from `blob.size`.
    ''', '''
    Baca teks sampai input habis lalu masukkan ke `Blob` (baris digabung dengan `\\n` ditambah `\\n` di akhir). Cetak jumlah baris, jumlah baris yang tidak kosong, baris terpanjang (yang pertama jika seri), dan ukurannya dalam byte dari `blob.size`.
    '''),
    '''
    const lines = [];
    let line;
    while ((line = prompt()) !== null) lines.push(line);
    const blob = new Blob([lines.join("\\n") + "\\n"]);
    @TODO@
    ''',
    '''
    const lines = [];
    let line;
    while ((line = prompt()) !== null) lines.push(line);
    const blob = new Blob([lines.join("\\n") + "\\n"]);
    const text = await blob.text();
    const back = text.split("\\n").slice(0, -1);
    console.log(back.length);
    console.log(back.filter((l) => l.trim() !== "").length);
    console.log(back.reduce((a, b) => (b.length > a.length ? b : a), ""));
    console.log(blob.size);
    ''',
    [('first\n\nthe longest line\nend\n', '4\n3\nthe longest line\n28\n'), ('only\n', '1\n1\nonly\n5\n'), ('Café crème\n', '1\n1\nCafé crème\n13\n')],
    ('''
    **Theory.** A `Blob` holds file-like bytes in memory; `await blob.text()` decodes them as UTF-8. `size` counts **bytes**, so accented letters count twice.

    **Practice.** Splitting text that ends with `\\n` leaves an empty last item; drop it with `slice(0, -1)`. `reduce` with a strict `>` keeps the first longest line.
    ''', '''
    **Teori.** `Blob` menyimpan byte mirip file di memori; `await blob.text()` mendekodenya sebagai UTF-8. `size` menghitung **byte**, jadi huruf beraksen terhitung dua kali.

    **Praktik.** Memecah teks yang diakhiri `\\n` menyisakan item kosong di akhir; buang dengan `slice(0, -1)`. `reduce` dengan `>` yang ketat mempertahankan baris terpanjang yang pertama.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `[1, 2, 3, 4].filter((x) => x % 2).map((x) => x * 10)` return?', 'Apa hasil `[1, 2, 3, 4].filter((x) => x % 2).map((x) => x * 10)`?'),
    [('`[20, 40]`', '`[20, 40]`'), ('`[10, 30]`', '`[10, 30]`'), ('`[10, 20, 30, 40]`', '`[10, 20, 30, 40]`')], 1,
    ('`x % 2` is 1 (truthy) for odd numbers, which are kept and multiplied.', '`x % 2` bernilai 1 (truthy) untuk bilangan ganjil, yang disimpan lalu dikalikan.')),
  Q(('What does a closure capture?', 'Apa yang ditangkap sebuah closure?'),
    [('Copies of values', 'Salinan nilai'), ('The variables themselves', 'Variabel itu sendiri'), ('Only constants', 'Hanya konstanta')], 1,
    ('That is why a closure sees later changes to a captured `let`.', 'Itulah sebabnya closure melihat perubahan berikutnya pada `let` yang ditangkapnya.')),
  Q(('What does `function*` declare?', 'Apa yang dideklarasikan `function*`?'),
    [('An async function', 'Fungsi async'), ('A generator', 'Generator'), ('A pointer', 'Pointer')], 1,
    ('Generators yield values lazily.', 'Generator menghasilkan nilai secara malas.')),
  Q(('Why pass an initial value to `reduce`?', 'Mengapa memberi nilai awal ke `reduce`?'),
    [('It is optional decoration', 'Hanya hiasan'), ('Without it, an empty array throws a `TypeError`', 'Tanpanya, array kosong melempar `TypeError`'), ('It makes `reduce` lazy', 'Membuat `reduce` malas')], 1,
    ('`[].reduce((a, b) => a + b)` throws; with `, 0` it returns 0.', '`[].reduce((a, b) => a + b)` melempar error; dengan `, 0` hasilnya 0.')),
], [
  T(('Sort people', 'Mengurutkan orang'),
    ('''
    Each line holds `name age`. Print the people sorted by age from oldest to youngest (A to Z on ties) as `name (age)`, then the names of everyone under 18 in input order, separated by `, ` (or `-` if none). Use `toSorted`, `filter` and `map`.
    ''', '''
    Setiap baris berisi `nama umur`. Cetak orang-orangnya diurutkan menurut umur dari tertua ke termuda (A sampai Z jika seri) sebagai `nama (umur)`, lalu nama semua yang di bawah 18 tahun sesuai urutan input, dipisah `, ` (atau `-` jika tidak ada). Pakai `toSorted`, `filter`, dan `map`.
    '''),
    '''
    const people = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, age] = line.split(" ");
      people.push({ name, age: Number(age) });
    }
    @TODO@
    ''',
    '''
    const people = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, age] = line.split(" ");
      people.push({ name, age: Number(age) });
    }
    for (const p of people.toSorted((a, b) => b.age - a.age || a.name.localeCompare(b.name))) {
      console.log(`${p.name} (${p.age})`);
    }
    const young = people.filter((p) => p.age < 18).map((p) => p.name);
    console.log(young.join(", ") || "-");
    ''',
    [('Rina 17\nAndi 30\nBudi 30\nCici 9\n', 'Andi (30)\nBudi (30)\nRina (17)\nCici (9)\nRina, Cici\n'), ('Sam 40\n', 'Sam (40)\n-\n'), ('b 1\na 1\n', 'a (1)\nb (1)\nb, a\n')],
    ('''
    **Theory.** A compare function can combine keys: `b.age - a.age` sorts by age descending, and `|| a.name.localeCompare(b.name)` breaks ties by name. `filter` then `map` reads as "who, then what".

    **Practice.** `toSorted` leaves `people` in input order, so the under-18 list keeps the original order without extra work. `join` of an empty array is `""`, which `||` turns into `-`.
    ''', '''
    **Teori.** Fungsi pembanding bisa menggabungkan beberapa kunci: `b.age - a.age` mengurutkan umur menurun, dan `|| a.name.localeCompare(b.name)` memecah nilai seri menurut nama. `filter` lalu `map` terbaca sebagai "siapa, lalu apa".

    **Praktik.** `toSorted` membiarkan `people` dalam urutan input, sehingga daftar di bawah 18 tahun tetap pada urutan aslinya tanpa usaha tambahan. `join` pada array kosong menghasilkan `""`, yang diubah `||` menjadi `-`.
    ''')),
  T(('Fibonacci generator', 'Generator Fibonacci'),
    ('''
    Write a generator `fib()` that yields 0, 1, 1, 2, 3, 5, … forever, and a generator `take(it, n)` that yields the first `n` values. Read `n`, print the first `n` Fibonacci numbers on one line, then the sum of the even ones among them.
    ''', '''
    Tulis generator `fib()` yang menghasilkan 0, 1, 1, 2, 3, 5, … tanpa akhir, dan generator `take(it, n)` yang menghasilkan `n` nilai pertama. Baca `n`, cetak `n` bilangan Fibonacci pertama dalam satu baris, lalu jumlah bilangan genap di antaranya.
    '''),
    '''
    function* fib() {
      @TODO@
    }
    function* take(it, n) {
    }

    const n = Number(prompt());
    const first = [...take(fib(), n)];
    console.log(first.join(" "));
    console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
    ''',
    '''
    function* fib() {
      let [a, b] = [0, 1];
      while (true) {
        yield a;
        [a, b] = [b, a + b];
      }
    }
    function* take(it, n) {
      if (n <= 0) return;
      for (const x of it) {
        yield x;
        if (--n === 0) return;
      }
    }

    const n = Number(prompt());
    const first = [...take(fib(), n)];
    console.log(first.join(" "));
    console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
    ''',
    [('7\n', '0 1 1 2 3 5 8\n10\n'), ('1\n', '0\n0\n'), ('12\n', '0 1 1 2 3 5 8 13 21 34 55 89\n44\n'), ('0\n', '\n0\n')],
    ('''
    **Theory.** A generator pauses at each `yield`; an infinite one is safe because values are computed only on request. `take` stops asking after `n` values, and returning from `take` also closes the inner generator.

    **Practice.** Update both numbers at once with destructuring (`[a, b] = [b, a + b]`); two separate assignments would use the new `a`. Handle `n = 0` before the loop, or `take` would yield one value.
    ''', '''
    **Teori.** Generator berhenti sejenak di setiap `yield`; generator tak terbatas aman karena nilainya hanya dihitung saat diminta. `take` berhenti meminta setelah `n` nilai, dan keluar dari `take` juga menutup generator di dalamnya.

    **Praktik.** Perbarui kedua angka sekaligus dengan destructuring (`[a, b] = [b, a + b]`); dua penugasan terpisah akan memakai `a` yang baru. Tangani `n = 0` sebelum loop, atau `take` akan menghasilkan satu nilai.
    ''')),
])
