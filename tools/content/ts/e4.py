import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'typescript'

exam(L, 'errors', [
  Q(('Why must you narrow `e` in `catch (e)` before reading `e.message`?', 'Mengapa kamu harus mempersempit `e` di `catch (e)` sebelum membaca `e.message`?'),
    [('`e` is `unknown`, because anything can be thrown', '`e` bertipe `unknown`, karena apa saja bisa dilempar'), ('`message` is private', '`message` privat'), ('Errors have no message', 'Error tidak punya pesan')], 0,
    ('Use `e instanceof Error`.', 'Pakai `e instanceof Error`.')),
  Q(('What does `new Error("x", { cause: e })` keep?', 'Apa yang disimpan `new Error("x", { cause: e })`?'),
    [('The original error, as `cause`', 'Error aslinya, sebagai `cause`'), ('Nothing extra', 'Tidak ada tambahan'), ('A stack of all errors ever thrown', 'Tumpukan semua error yang pernah dilempar')], 0,
    ('It helps when wrapping low-level errors.', 'Ia membantu ketika membungkus error tingkat rendah.')),
  Q(('When is returning a result union better than throwing?', 'Kapan mengembalikan union hasil lebih baik daripada melempar error?'),
    [('For expected failures the caller should handle', 'Untuk kegagalan yang memang diperkirakan dan harus ditangani pemanggil'), ('For programming bugs', 'Untuk bug pemrograman'), ('Never', 'Tidak pernah')], 0,
    ('The failure becomes part of the type.', 'Kegagalannya menjadi bagian dari tipe.')),
], [
  T(('Parse a date', 'Mengurai tanggal'),
    ('''
    Write `parseDate(text): Result<{ y: number; m: number; d: number }>` for `YYYY-MM-DD` text. Errors: `bad format` if it does not match, `bad month` if the month is not 1 to 12, `bad day` if the day is not valid for that month (use 29 days for February in leap years). Print `ok y/m/d` (no zero padding) or `error: <msg>` per line.
    ''', '''
    Tulis `parseDate(text): Result<{ y: number; m: number; d: number }>` untuk teks `YYYY-MM-DD`. Error: `bad format` jika tidak cocok, `bad month` jika bulannya bukan 1 sampai 12, `bad day` jika harinya tidak sah untuk bulan itu (pakai 29 hari untuk Februari di tahun kabisat). Cetak `ok y/m/d` (tanpa nol di depan) atau `error: <pesan>` per baris.
    '''),
    '''
    type Result<T> = { ok: true; value: T } | { ok: false; error: string };
    type Ymd = { y: number; m: number; d: number };

    function parseDate(text: string): Result<Ymd> {
      @TODO@
      return { ok: false, error: "bad format" };
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const r = parseDate(line);
      console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
    }
    ''',
    '''
    type Result<T> = { ok: true; value: T } | { ok: false; error: string };
    type Ymd = { y: number; m: number; d: number };

    function parseDate(text: string): Result<Ymd> {
      const match = /^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(text);
      if (!match) return { ok: false, error: "bad format" };
      const [y, m, d] = match.slice(1).map(Number);
      if (m < 1 || m > 12) return { ok: false, error: "bad month" };
      const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
      const days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
      if (d < 1 || d > days) return { ok: false, error: "bad day" };
      return { ok: true, value: { y, m, d } };
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const r = parseDate(line);
      console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
    }
    ''',
    [('2026-08-17\n', 'ok 2026/8/17\n'), ('2024-02-29\n2026-02-29\n2026-13-01\n', 'ok 2024/2/29\nerror: bad day\nerror: bad month\n'), ('17/08/2026\n1900-02-29\n2000-02-29\n', 'error: bad format\nerror: bad day\nok 2000/2/29\n')],
    ('''
    **Theory.** A discriminated `Result` makes failure an ordinary value: the caller checks `r.ok`, and inside each branch the checker allows only `value` or only `error`.

    **Practice.** Validate in order (shape, month, day) and return at the first problem. Leap years: divisible by 4, except centuries, unless divisible by 400; so 1900 is not leap and 2000 is.
    ''', '''
    **Teori.** `Result` yang terdiskriminasi menjadikan kegagalan sebagai nilai biasa: pemanggil memeriksa `r.ok`, dan di dalam setiap cabang pemeriksa hanya mengizinkan `value` atau hanya `error`.

    **Praktik.** Validasi berurutan (bentuk, bulan, hari) dan kembalikan di masalah pertama. Tahun kabisat: habis dibagi 4, kecuali tahun abad, kecuali habis dibagi 400; jadi 1900 bukan kabisat dan 2000 kabisat.
    ''')),
  T(('Custom errors', 'Error buatan sendiri'),
    ('''
    Define `class StockError extends Error` with a readonly `item`. `take(stock, item, n)` throws `StockError` with message `only <k> left` when there are fewer than `n`, and a plain `Error("unknown item")` when the item is missing. The first line is the stock as `item=qty` pairs; each later line is `item n`. Print `took n item`, `stock error (item): message` or `other error: message`.
    ''', '''
    Definisikan `class StockError extends Error` dengan `item` readonly. `take(stock, item, n)` melempar `StockError` dengan pesan `only <k> left` ketika jumlahnya kurang dari `n`, dan `Error("unknown item")` biasa ketika item-nya tidak ada. Baris pertama adalah stok berupa pasangan `item=jumlah`; setiap baris berikutnya `item n`. Cetak `took n item`, `stock error (item): pesan`, atau `other error: pesan`.
    '''),
    '''
    class StockError extends Error {
      readonly item: string = "";
    }

    function take(stock: Map<string, number>, item: string, n: number): void {
      @TODO@
    }

    const stock = new Map<string, number>();
    for (const pair of (prompt() ?? "").split(" ")) {
      const [item, qty] = pair.split("=");
      stock.set(item, Number(qty));
    }
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [item, n] = line.split(" ");
      try {
        take(stock, item, Number(n));
        console.log(`took ${n} ${item}`);
      } catch (e) {
        if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
        else if (e instanceof Error) console.log(`other error: ${e.message}`);
        else throw e;
      }
    }
    ''',
    '''
    class StockError extends Error {
      override name = "StockError";
      constructor(readonly item: string, message: string) {
        super(message);
      }
    }

    function take(stock: Map<string, number>, item: string, n: number): void {
      const have = stock.get(item);
      if (have === undefined) throw new Error("unknown item");
      if (have < n) throw new StockError(item, `only ${have} left`);
      stock.set(item, have - n);
    }

    const stock = new Map<string, number>();
    for (const pair of (prompt() ?? "").split(" ")) {
      const [item, qty] = pair.split("=");
      stock.set(item, Number(qty));
    }
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [item, n] = line.split(" ");
      try {
        take(stock, item, Number(n));
        console.log(`took ${n} ${item}`);
      } catch (e) {
        if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
        else if (e instanceof Error) console.log(`other error: ${e.message}`);
        else throw e;
      }
    }
    ''',
    [('tea=5 cake=1\ntea 3\ntea 3\n', 'took 3 tea\nstock error (tea): only 2 left\n'), ('rice=2\nmilk 1\nrice 2\n', 'other error: unknown item\ntook 2 rice\n'), ('a=0\na 1\n', 'stock error (a): only 0 left\n')],
    ('''
    **Theory.** A subclass of `Error` is a type the caller can test with `instanceof`, which also narrows `e` so `e.item` is available. Unrecognised values are rethrown rather than silenced.

    **Practice.** `stock.get` returns `number | undefined`; checking `undefined` first narrows `have` to `number` for the comparison. Change the stock only after every check has passed.
    ''', '''
    **Teori.** Subclass dari `Error` adalah tipe yang bisa diuji pemanggil dengan `instanceof`, yang sekaligus mempersempit `e` sehingga `e.item` tersedia. Nilai yang tidak dikenali dilempar ulang, bukan dibungkam.

    **Praktik.** `stock.get` mengembalikan `number | undefined`; memeriksa `undefined` lebih dulu mempersempit `have` menjadi `number` untuk perbandingan. Ubah stok hanya setelah semua pemeriksaan lolos.
    ''')),
])

exam(L, 'modules', [
  Q(('What does `import type { Item } from "./cart.js"` leave in the JavaScript output?', 'Apa yang ditinggalkan `import type { Item } from "./cart.js"` di output JavaScript?'),
    [('Nothing', 'Tidak ada'), ('An import of cart.js', 'Import dari cart.js'), ('A copy of Item', 'Salinan Item')], 0,
    ('Type-only imports are erased.', 'Import khusus tipe dihapus.')),
  Q(('Which import gets a default export?', 'Import mana yang mendapatkan default export?'),
    [('`import Cart from "./cart.js"`', '`import Cart from "./cart.js"`'), ('`import { Cart } from "./cart.js"`', '`import { Cart } from "./cart.js"`'), ('`import type * from "./cart.js"`', '`import type * from "./cart.js"`')], 0,
    ('Braces import named exports.', 'Kurung kurawal mengimpor named export.')),
  Q(('What does `"strict": true` in tsconfig enable?', 'Apa yang diaktifkan `"strict": true` di tsconfig?'),
    [('Faster builds', 'Build lebih cepat'), ('A group of important checks such as null checks', 'Sekelompok pemeriksaan penting seperti pemeriksaan null'), ('Minified output', 'Output yang diperkecil')], 1,
    ('New projects should always use it.', 'Proyek baru sebaiknya selalu memakainya.')),
], [
  T(('Currency formatter', 'Format mata uang'),
    ('''
    Each line is `code amount` where code is `IDR`, `USD` or `EUR`. Format with the standard library's `Intl.NumberFormat` in locale `en-US` with style `currency`; use 0 fraction digits for IDR and 2 for the others. Print the formatted amount, or `unsupported <code>` for other codes.
    ''', '''
    Setiap baris berisi `kode nominal` dengan kode `IDR`, `USD`, atau `EUR`. Format dengan `Intl.NumberFormat` dari pustaka standar dalam locale `en-US` dengan style `currency`; pakai 0 digit pecahan untuk IDR dan 2 untuk lainnya. Cetak nominal yang terformat, atau `unsupported <kode>` untuk kode lain.
    '''),
    '''
    const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
    type Code = keyof typeof DIGITS;

    function format(code: Code, amount: number): string {
      @TODO@
      return String(amount);
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [code, amount] = line.split(" ");
      if (code in DIGITS) console.log(format(code as Code, Number(amount)));
      else console.log(`unsupported ${code}`);
    }
    ''',
    '''
    const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
    type Code = keyof typeof DIGITS;

    function format(code: Code, amount: number): string {
      const f = new Intl.NumberFormat("en-US", {
        style: "currency",
        currency: code,
        minimumFractionDigits: DIGITS[code],
        maximumFractionDigits: DIGITS[code],
      });
      return f.format(amount);
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [code, amount] = line.split(" ");
      if (code in DIGITS) console.log(format(code as Code, Number(amount)));
      else console.log(`unsupported ${code}`);
    }
    ''',
    [('USD 1234.5\n', '$1,234.50\n'), ('IDR 1500000\nEUR 9.999\n', 'IDR\u00a01,500,000\n€10.00\n'), ('JPY 100\n', 'unsupported JPY\n')],
    ('''
    **Theory.** `Intl` is part of the standard library, available everywhere without an import, and fully typed: misspelling an option such as `currency` is a compile error.

    **Practice.** An `as const` object doubles as a lookup table and a source for the `Code` type (`keyof typeof DIGITS`). Set both minimum and maximum fraction digits so amounts round consistently.
    ''', '''
    **Teori.** `Intl` adalah bagian dari pustaka standar, tersedia di mana saja tanpa import, dan bertipe lengkap: salah mengetik opsi seperti `currency` adalah error kompilasi.

    **Praktik.** Objek `as const` sekaligus menjadi tabel pencarian dan sumber tipe `Code` (`keyof typeof DIGITS`). Atur digit pecahan minimum dan maksimum agar pembulatan nominal konsisten.
    ''')),
  T(('A module in one file', 'Modul dalam satu file'),
    ('''
    Simulate a module: put the cart logic in a namespace-like object `Cart` created by an immediately-invoked function that exposes only `add(name, price, qty)`, `total()` and `count()`, keeping the item list private. Each line is `name price qty`; print `items <count>` and `total <sum>` with an 11% tax rounded to a whole number.
    ''', '''
    Simulasikan sebuah modul: taruh logika keranjang di objek seperti namespace bernama `Cart` yang dibuat oleh fungsi yang langsung dipanggil, yang hanya membuka `add(name, price, qty)`, `total()`, dan `count()`, sementara daftar item tetap privat. Setiap baris berisi `nama harga jumlah`; cetak `items <jumlah>` dan `total <total>` dengan pajak 11% dibulatkan ke bilangan bulat.
    '''),
    '''
    interface CartApi {
      add(name: string, price: number, qty: number): void;
      total(): number;
      count(): number;
    }

    const Cart: CartApi = (() => {
      @TODO@
      return { add: () => {}, total: () => 0, count: () => 0 };
    })();

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, price, qty] = line.split(" ");
      Cart.add(name, Number(price), Number(qty));
    }
    console.log(`items ${Cart.count()}`);
    console.log(`total ${Cart.total()}`);
    ''',
    '''
    interface CartApi {
      add(name: string, price: number, qty: number): void;
      total(): number;
      count(): number;
    }

    const Cart: CartApi = (() => {
      const TAX = 0.11;
      const items: { name: string; price: number; qty: number }[] = [];
      return {
        add(name, price, qty) {
          items.push({ name, price, qty });
        },
        total: () => Math.round(items.reduce((s, i) => s + i.price * i.qty, 0) * (1 + TAX)),
        count: () => items.reduce((s, i) => s + i.qty, 0),
      };
    })();

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, price, qty] = line.split(" ");
      Cart.add(name, Number(price), Number(qty));
    }
    console.log(`items ${Cart.count()}`);
    console.log(`total ${Cart.total()}`);
    ''',
    [('tea 5000 2\ncake 18000 1\n', 'items 3\ntotal 31080\n'), ('rice 12345 1\n', 'items 1\ntotal 13703\n'), ('', 'items 0\ntotal 0\n')],
    ('''
    **Theory.** A module's job is to hide details and expose a small surface. Before ES modules, JavaScript did this with a closure in an immediately-invoked function; the variables inside stay private just like unexported names.

    **Practice.** The `CartApi` interface is the "exports" list, and the checker makes sure the returned object provides it. In a real project the same code would be `cart.ts` with `export function add…`.
    ''', '''
    **Teori.** Tugas modul adalah menyembunyikan detail dan membuka permukaan yang kecil. Sebelum ada modul ES, JavaScript melakukannya dengan closure di dalam fungsi yang langsung dipanggil; variabel di dalamnya tetap privat seperti nama yang tidak diekspor.

    **Praktik.** Interface `CartApi` adalah daftar "export", dan pemeriksa memastikan objek yang dikembalikan menyediakannya. Di proyek sungguhan, kode yang sama menjadi `cart.ts` dengan `export function add…`.
    ''')),
])

exam(L, 'files', [
  Q(('Which module reads files in Node.js with promises?', 'Modul mana yang membaca file di Node.js dengan promise?'),
    [('`node:fs/promises`', '`node:fs/promises`'), ('`node:path`', '`node:path`'), ('`fetch`', '`fetch`')], 0,
    ('`readFile(path, "utf8")` returns a `Promise<string>`.', '`readFile(path, "utf8")` mengembalikan `Promise<string>`.')),
  Q(('What does a type guard `function isUser(v: unknown): v is User` do when it returns true?', 'Apa yang dilakukan type guard `function isUser(v: unknown): v is User` ketika mengembalikan true?'),
    [('Converts v', 'Mengonversi v'), ('Narrows v to `User` for the checker', 'Mempersempit v menjadi `User` bagi pemeriksa'), ('Throws', 'Melempar error')], 1,
    ('Nothing changes at run time.', 'Tidak ada yang berubah saat berjalan.')),
  Q(('What does `JSON.stringify({ a: undefined, b: 1 })` give?', 'Apa hasil `JSON.stringify({ a: undefined, b: 1 })`?'),
    [('`{"a":null,"b":1}`', '`{"a":null,"b":1}`'), ('`{"b":1}`', '`{"b":1}`'), ('`{"a":undefined,"b":1}`', '`{"a":undefined,"b":1}`')], 1,
    ('`undefined` properties are dropped.', 'Properti `undefined` dibuang.')),
], [
  T(('Validate JSON records', 'Memvalidasi record JSON'),
    ('''
    The input is one JSON array. Keep the elements that are objects with a string `name` and a number `score` between 0 and 100, and print `<name>: <score>` for each; then `<k> valid, <r> rejected`. If the input is not valid JSON or not an array, print `invalid input`.
    ''', '''
    Input berupa satu array JSON. Simpan elemen yang berupa objek dengan `name` bertipe string dan `score` bertipe angka antara 0 dan 100, lalu cetak `<name>: <score>` untuk masing-masing; kemudian `<k> valid, <r> rejected`. Jika input bukan JSON yang sah atau bukan array, cetak `invalid input`.
    '''),
    '''
    interface Entry {
      name: string;
      score: number;
    }

    function isEntry(v: unknown): v is Entry {
      @TODO@
      return false;
    }

    const text = prompt() ?? "";
    ''',
    '''
    interface Entry {
      name: string;
      score: number;
    }

    function isEntry(v: unknown): v is Entry {
      if (typeof v !== "object" || v === null) return false;
      const o = v as Record<string, unknown>;
      return typeof o.name === "string" && typeof o.score === "number" && o.score >= 0 && o.score <= 100;
    }

    const text = prompt() ?? "";
    let data: unknown;
    try {
      data = JSON.parse(text);
    } catch {
      data = null;
    }
    if (!Array.isArray(data)) {
      console.log("invalid input");
    } else {
      const valid = data.filter(isEntry);
      for (const e of valid) console.log(`${e.name}: ${e.score}`);
      console.log(`${valid.length} valid, ${data.length - valid.length} rejected`);
    }
    ''',
    [('[{"name":"Ana","score":90},{"name":"Budi","score":"80"},{"name":"Cici","score":101}]\n', 'Ana: 90\n1 valid, 2 rejected\n'),
     ('{"name":"Ana"}\n', 'invalid input\n'), ('[1, null, {"name":"X","score":0}]\n', 'X: 0\n1 valid, 2 rejected\n')],
    ('''
    **Theory.** Parsed JSON is `unknown` until proven otherwise. A type guard combines run-time checks with a compile-time promise: after `filter(isEntry)`, the array is `Entry[]`.

    **Practice.** Catch the parse error separately from validation; `catch` without a variable is allowed when you do not need the error. Count rejections as the difference in length.
    ''', '''
    **Teori.** JSON hasil urai bertipe `unknown` sampai terbukti sebaliknya. Type guard menggabungkan pemeriksaan saat berjalan dengan janji saat kompilasi: setelah `filter(isEntry)`, array-nya bertipe `Entry[]`.

    **Praktik.** Tangkap error penguraian secara terpisah dari validasi; `catch` tanpa variabel diizinkan ketika kamu tidak butuh error-nya. Hitung yang ditolak sebagai selisih panjangnya.
    ''')),
  T(('CSV totals', 'Total CSV'),
    ('''
    The input is CSV with the header `item,qty,price`. Parse each row into `{ item: string; qty: number; price: number }`, skipping rows with a wrong field count or non-numeric values (print `skip line <n>` with the 1-based line number in the input). Then print one JSON object per line with `item` and `total`, sorted by total from high to low.
    ''', '''
    Input berupa CSV dengan header `item,qty,price`. Urai setiap baris menjadi `{ item: string; qty: number; price: number }`, lewati baris dengan jumlah field yang salah atau nilai yang bukan angka (cetak `skip line <n>` dengan nomor baris di input, mulai 1). Lalu cetak satu objek JSON per baris berisi `item` dan `total`, diurutkan menurut total dari tinggi ke rendah.
    '''),
    '''
    type Row = { item: string; qty: number; price: number };
    const rows: Row[] = [];
    prompt(); // header
    let n = 1;
    let line: string | null;
    while ((line = prompt()) !== null) {
      n++;
      @TODO@
    }
    ''',
    '''
    type Row = { item: string; qty: number; price: number };
    const rows: Row[] = [];
    prompt(); // header
    let n = 1;
    let line: string | null;
    while ((line = prompt()) !== null) {
      n++;
      const fields = line.split(",");
      const [item, qty, price] = [fields[0], Number(fields[1]), Number(fields[2])];
      if (fields.length !== 3 || Number.isNaN(qty) || Number.isNaN(price)) {
        console.log(`skip line ${n}`);
        continue;
      }
      rows.push({ item, qty, price });
    }
    const totals = rows.map((r) => ({ item: r.item, total: r.qty * r.price })).toSorted((a, b) => b.total - a.total);
    for (const t of totals) console.log(JSON.stringify(t));
    ''',
    [('item,qty,price\ntea,2,5000\ncake,1,18000\n', '{"item":"cake","total":18000}\n{"item":"tea","total":10000}\n'),
     ('item,qty,price\nrice,x,12000\nmilk,1\nsalt,3,1000\n', 'skip line 2\nskip line 3\n{"item":"salt","total":3000}\n'), ('item,qty,price\n', '')],
    ('''
    **Theory.** Typing each row as `Row` makes the rest of the program trust its fields; the parsing loop is the one place that must check. `Number` returns `NaN` for bad text.

    **Practice.** Keep a line counter that includes the header, so reported numbers match what a person sees in the file. `JSON.stringify` of a small object prints it on one line.
    ''', '''
    **Teori.** Memberi tipe `Row` pada setiap baris membuat bagian program lainnya memercayai field-nya; loop penguraian adalah satu-satunya tempat yang wajib memeriksa. `Number` mengembalikan `NaN` untuk teks yang salah.

    **Praktik.** Simpan penghitung baris yang ikut menghitung header, agar nomor yang dilaporkan sesuai dengan yang dilihat orang di file. `JSON.stringify` dari objek kecil mencetaknya dalam satu baris.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `[1, 2, 3].map((n) => n * 2)` return?', 'Apa yang dikembalikan `[1, 2, 3].map((n) => n * 2)`?'),
    [('`[2, 4, 6]` as a new array', '`[2, 4, 6]` sebagai array baru'), ('Nothing; it changes the array', 'Tidak ada; ia mengubah array'), ('`12`', '`12`')], 0,
    ('`map` never changes the original.', '`map` tidak pernah mengubah aslinya.')),
  Q(('What type is `function* gen(): Generator<number>`’s output when spread: `[...gen()]`?', 'Apa tipe hasil `function* gen(): Generator<number>` ketika disebar: `[...gen()]`?'),
    [('`number[]`', '`number[]`'), ('`Generator[]`', '`Generator[]`'), ('`any[]`', '`any[]`')], 0,
    ('Spreading collects the yielded values.', 'Menyebar mengumpulkan nilai-nilai yang di-yield.')),
  Q(('Why can `naturals().map(…).take(3)` work on an endless generator?', 'Mengapa `naturals().map(…).take(3)` bisa bekerja pada generator tanpa akhir?'),
    [('It computes everything first', 'Menghitung semuanya dulu'), ('Iterator helpers are lazy and stop after 3 results', 'Iterator helper bersifat malas dan berhenti setelah 3 hasil'), ('It cannot', 'Tidak bisa')], 1,
    ('Values are produced on demand.', 'Nilai diproduksi sesuai permintaan.')),
], [
  T(('Sales pipeline', 'Pipeline penjualan'),
    ('''
    Each line is `region product amount`. Without loops, compute per region the total of amounts of at least 100, and print `region total` for regions with a positive total, highest first (A to Z on ties). Use `filter`, `reduce` and `toSorted`.
    ''', '''
    Setiap baris berisi `wilayah produk nominal`. Tanpa loop, hitung per wilayah total nominal yang minimal 100, lalu cetak `wilayah total` untuk wilayah dengan total positif, dari yang tertinggi (A sampai Z jika seri). Pakai `filter`, `reduce`, dan `toSorted`.
    '''),
    '''
    type Sale = { region: string; product: string; amount: number };
    const sales: Sale[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [region, product, amount] = line.split(" ");
      sales.push({ region, product, amount: Number(amount) });
    }
    @TODO@
    ''',
    '''
    type Sale = { region: string; product: string; amount: number };
    const sales: Sale[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [region, product, amount] = line.split(" ");
      sales.push({ region, product, amount: Number(amount) });
    }
    const totals = sales
      .filter((s) => s.amount >= 100)
      .reduce<Record<string, number>>((acc, s) => ({ ...acc, [s.region]: (acc[s.region] ?? 0) + s.amount }), {});
    Object.entries(totals)
      .toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
      .forEach(([region, total]) => console.log(region, total));
    ''',
    [('west tea 150\neast cake 90\nwest rice 200\neast tea 300\n', 'west 350\neast 300\n'), ('north a 50\n', ''), ('b x 100\na y 100\n', 'a 100\nb 100\n')],
    ('''
    **Theory.** A pipeline states what to compute rather than how to loop: keep the big sales, sum them per region, sort. `reduce<Record<string, number>>` gives the empty accumulator a type.

    **Practice.** Filtering first means regions with only small sales never appear, so no extra "positive total" check is needed. `Object.entries` turns the record into `[region, total]` tuples for sorting.
    ''', '''
    **Teori.** Pipeline menyatakan apa yang dihitung, bukan cara mengulangnya: simpan penjualan besar, jumlahkan per wilayah, urutkan. `reduce<Record<string, number>>` memberi tipe pada akumulator yang kosong.

    **Praktik.** Menyaring lebih dulu berarti wilayah yang hanya punya penjualan kecil tidak pernah muncul, sehingga pemeriksaan "total positif" tidak diperlukan lagi. `Object.entries` mengubah record menjadi tuple `[wilayah, total]` untuk diurutkan.
    ''')),
  T(('Lazy primes', 'Bilangan prima yang malas'),
    ('''
    Write a generator `primes(): Generator<number>` yielding 2, 3, 5, 7, … forever. The input line holds `skip take`: print the primes after skipping the first `skip`, taking `take` of them, on one line separated by spaces. Use iterator helpers (`drop`, `take`, `toArray`).
    ''', '''
    Tulis generator `primes(): Generator<number>` yang menghasilkan 2, 3, 5, 7, … tanpa akhir. Baris input berisi `skip take`: cetak bilangan prima setelah melewati `skip` yang pertama, ambil sebanyak `take`, dalam satu baris dipisah spasi. Pakai iterator helper (`drop`, `take`, `toArray`).
    '''),
    '''
    function* primes(): Generator<number> {
      @TODO@
    }

    const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
    console.log(primes().drop(skip).take(take).toArray().join(" "));
    ''',
    '''
    function* primes(): Generator<number> {
      const found: number[] = [];
      for (let n = 2; ; n++) {
        if (found.every((p) => p * p > n || n % p !== 0)) {
          found.push(n);
          yield n;
        }
      }
    }

    const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
    console.log(primes().drop(skip).take(take).toArray().join(" "));
    ''',
    [('0 5\n', '2 3 5 7 11\n'), ('10 3\n', '31 37 41\n'), ('99 1\n', '541\n')],
    ('''
    **Theory.** A generator yields values only when asked, so an endless loop inside it is fine. Iterator helpers are lazy too: `drop` and `take` pull exactly the values they need.

    **Practice.** Test `n` against the primes found so far, stopping once `p * p > n` (no larger divisor can exist). `every` stops at the first failing prime.
    ''', '''
    **Teori.** Generator hanya menghasilkan nilai ketika diminta, sehingga loop tanpa akhir di dalamnya tidak masalah. Iterator helper juga malas: `drop` dan `take` hanya menarik nilai yang mereka butuhkan.

    **Praktik.** Uji `n` terhadap bilangan prima yang sudah ditemukan, berhenti begitu `p * p > n` (tidak mungkin ada pembagi yang lebih besar). `every` berhenti di bilangan prima pertama yang gagal.
    ''')),
])
