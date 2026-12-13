import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'typescript'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('throw, try, catch and finally, why the caught value is unknown, custom error classes, error causes, and returning results instead of throwing.',
   'throw, try, catch, dan finally, mengapa nilai yang ditangkap bertipe unknown, class error buatan sendiri, penyebab error, dan mengembalikan hasil alih-alih melempar.'),
  25, [
  M('''
  ## throw, try, catch, finally

  `throw` stops the current function and unwinds until a `try` block's `catch` handles the problem. `finally` runs either way, which suits clean-up. Without any `catch`, the program stops and prints the error.
  ''', '''
  ## throw, try, catch, finally

  `throw` menghentikan fungsi saat ini dan mundur sampai `catch` dari sebuah blok `try` menangani masalahnya. `finally` tetap berjalan apa pun yang terjadi, cocok untuk beres-beres. Tanpa `catch` sama sekali, program berhenti dan mencetak error-nya.
  '''),
  D('exception-flow'),
  R('''
  function withdraw(balance: number, amount: number): number {
    if (amount > balance) throw new Error(`only ${balance} available`);
    return balance - amount;
  }

  try {
    console.log(withdraw(100, 30));
    console.log(withdraw(100, 300));
    console.log("not reached");
  } catch (e) {
    console.log("caught:", e instanceof Error ? e.message : e);
  } finally {
    console.log("done");
  }
  '''),
  M('''
  ## The caught value is unknown

  JavaScript lets you `throw` anything, not just errors: a string, a number, an object. So in strict mode the `catch` variable has type `unknown`, and you must narrow it before reading `.message`. `instanceof Error` is the usual check.
  ''', '''
  ## Nilai yang ditangkap bertipe unknown

  JavaScript mengizinkanmu melempar (`throw`) apa saja, bukan hanya error: string, angka, objek. Jadi di mode strict variabel `catch` bertipe `unknown`, dan kamu harus mempersempitnya sebelum membaca `.message`. `instanceof Error` adalah pemeriksaan yang biasa.
  '''),
  R('''
  try {
    JSON.parse("{oops");
  } catch (e) {
    console.log(e.message);
  }
  '''),
  R('''
  function message(e: unknown): string {
    if (e instanceof Error) return `${e.name}: ${e.message}`;
    return `non-error thrown: ${String(e)}`;
  }
  for (const job of [() => JSON.parse("{oops"), () => { throw "plain text"; }, () => (1).toFixed(200)]) {
    try {
      job();
    } catch (e) {
      console.log(message(e));
    }
  }
  '''),
  M('''
  The third job type-checks (`toFixed` takes a number), but 200 digits is more than `toFixed` allows, which only shows up at run time as a `RangeError`. Types catch many mistakes, not all of them.
  ''', '''
  Pekerjaan ketiga lolos pemeriksaan tipe (`toFixed` menerima angka), tetapi 200 digit melebihi batas `toFixed`, yang baru terlihat saat berjalan sebagai `RangeError`. Tipe menangkap banyak kesalahan, tetapi tidak semuanya.
  '''),
  M('''
  ## Custom error classes

  Extend `Error` to give a family of problems its own type. Callers can then catch your errors with `instanceof` and let everything else (real bugs) continue upward. Pass `{ cause }` to keep the original error attached.
  ''', '''
  ## Class error buatan sendiri

  Warisi `Error` untuk memberi sekelompok masalah tipenya sendiri. Pemanggil lalu bisa menangkap error-mu dengan `instanceof` dan membiarkan yang lain (bug sungguhan) terus naik. Berikan `{ cause }` agar error aslinya tetap terlampir.
  '''),
  R('''
  class ValidationError extends Error {
    override name = "ValidationError";
    constructor(readonly field: string, message: string, options?: ErrorOptions) {
      super(message, options);
    }
  }

  function parseConfig(text: string): { port: number } {
    let data: unknown;
    try {
      data = JSON.parse(text);
    } catch (e) {
      throw new ValidationError("body", "config is not valid JSON", { cause: e });
    }
    if (typeof data !== "object" || data === null || !("port" in data) || typeof data.port !== "number") {
      throw new ValidationError("port", "port must be a number");
    }
    return { port: data.port };
  }

  for (const text of ['{"port": 8080}', '{"port": "80"}', "{bad"]) {
    try {
      console.log("ok", parseConfig(text));
    } catch (e) {
      if (!(e instanceof ValidationError)) throw e;
      const cause = e.cause instanceof Error ? ` (caused by ${e.cause.name})` : "";
      console.log(`${e.name} in ${e.field}: ${e.message}${cause}`);
    }
  }
  '''),
  M('''
  Notice how the checks on `data` narrow it step by step from `unknown` to "an object with a numeric `port`", so `data.port` is allowed at the end without any cast.

  ## Results instead of exceptions

  The type of a function does not show which errors it may throw. When failure is an ordinary outcome (bad user input, a missing record), returning a **result union** makes it part of the type, and the caller cannot forget to handle it.
  ''', '''
  Perhatikan bagaimana pemeriksaan pada `data` mempersempitnya langkah demi langkah dari `unknown` menjadi "objek dengan `port` berupa angka", sehingga `data.port` diizinkan di akhir tanpa cast apa pun.

  ## Hasil alih-alih exception

  Tipe sebuah fungsi tidak memperlihatkan error apa yang mungkin dilemparnya. Ketika kegagalan adalah hasil yang wajar (input pengguna yang salah, data yang tidak ada), mengembalikan **union hasil** menjadikannya bagian dari tipe, dan pemanggil tidak bisa lupa menanganinya.
  '''),
  R('''
  type Result<T, E = string> = { ok: true; value: T } | { ok: false; error: E };

  function divide(a: number, b: number): Result<number> {
    if (b === 0) return { ok: false, error: "division by zero" };
    return { ok: true, value: a / b };
  }

  for (const [a, b] of [[10, 4], [1, 0]]) {
    const r = divide(a, b);
    if (r.ok) console.log(`${a} / ${b} = ${r.value}`);
    else console.log(`${a} / ${b}: ${r.error}`);
  }
  '''),
  M('''
  A sensible split: throw for programming mistakes and situations the caller cannot fix right there; return results for expected failures the caller should decide about.
  ''', '''
  Pembagian yang masuk akal: lempar error untuk kesalahan pemrograman dan situasi yang tidak bisa diperbaiki pemanggil saat itu juga; kembalikan hasil untuk kegagalan yang memang diperkirakan dan perlu diputuskan pemanggil.
  '''),
], [
  Q(('What is the type of `e` in `catch (e)` in strict mode?', 'Apa tipe `e` di `catch (e)` dalam mode strict?'),
    [('`Error`', '`Error`'), ('`unknown`', '`unknown`'), ('`any`', '`any`')], 1,
    ('Anything can be thrown, so it must be narrowed.', 'Apa saja bisa dilempar, jadi harus dipersempit.')),
  Q(('When does `finally` run?', 'Kapan `finally` berjalan?'),
    [('Only if no error happened', 'Hanya jika tidak ada error'), ('Only after a `catch`', 'Hanya setelah `catch`'), ('Always, error or not', 'Selalu, ada error atau tidak')], 2,
    ('Use it for clean-up.', 'Pakai untuk beres-beres.')),
  Q(('Why rethrow errors that are not your own class?', 'Mengapa melempar ulang error yang bukan class milikmu?'),
    [('They are real bugs that should not be silenced', 'Itu bug sungguhan yang tidak boleh dibungkam'), ('TypeScript requires it', 'TypeScript mewajibkannya'), ('To make the program faster', 'Agar program lebih cepat')], 0,
    ('Catch only what you know how to handle.', 'Tangkap hanya yang kamu tahu cara menanganinya.')),
  Q(('What is an advantage of returning `Result<T>` over throwing?', 'Apa keuntungan mengembalikan `Result<T>` dibanding melempar error?'),
    [('It is shorter', 'Lebih pendek'), ('The failure is visible in the type and must be handled', 'Kegagalannya terlihat di tipe dan wajib ditangani'), ('It cannot fail', 'Tidak bisa gagal')], 1,
    ('Function types do not list what they throw.', 'Tipe fungsi tidak mendaftar apa yang dilemparnya.')),
])

lesson(L, 'modules', ('Modules and the standard library', 'Modul dan pustaka standar'),
  ('ES module import and export, type-only imports, npm packages and @types, tsconfig.json essentials, and the built-in objects every program can use.',
   'import dan export modul ES, import khusus tipe, paket npm dan @types, hal penting di tsconfig.json, serta objek bawaan yang bisa dipakai setiap program.'),
  25, [
  M('''
  ## Modules

  Every `.ts` file with an `import` or `export` is a **module**: its names are private unless exported. TypeScript uses standard ES module syntax. Examples on this page are a single file, so the snippets below are for reading; they work as written in a project with two files.
  ''', '''
  ## Modul

  Setiap file `.ts` yang punya `import` atau `export` adalah **modul**: nama-namanya privat kecuali diekspor. TypeScript memakai sintaks modul ES standar. Contoh di halaman ini hanya satu file, jadi potongan kode di bawah untuk dibaca; kode itu bekerja apa adanya di proyek dengan dua file.
  '''),
  S('''
  // cart.ts
  export const TAX_RATE = 0.11;

  export interface Item {
    name: string;
    price: number;
    qty: number;
  }

  export function total(items: readonly Item[]): number {
    const sub = items.reduce((sum, i) => sum + i.price * i.qty, 0);
    return Math.round(sub * (1 + TAX_RATE));
  }

  export default class Cart {
    items: Item[] = [];
  }
  '''),
  S('''
  // main.ts
  import Cart, { total, TAX_RATE } from "./cart.js";
  import type { Item } from "./cart.js";       // erased from the output
  import * as cart from "./cart.js";           // everything as one object

  const tea: Item = { name: "tea", price: 5000, qty: 2 };
  console.log(total([tea]), TAX_RATE, cart.TAX_RATE, new Cart().items);
  '''),
  M('''
  - **Named exports** (`export function total`) are imported by name in braces; prefer them, because renaming and auto-import work better.
  - A **default export** is imported with any name you like.
  - `import type` imports only types; it disappears from the JavaScript output, which avoids loading a module just for its types.
  - With `"module": "nodenext"` you write the `.js` extension in imports, even though the file on disk is `.ts`, because the import must name the file that will exist at run time. Bundlers such as Vite accept extensionless imports.

  ## Packages and @types

  Install packages with `npm install name`. Many ship their own type declarations (`.d.ts` files). For older JavaScript packages, the community publishes types separately: `npm install --save-dev @types/name`. Node's own APIs come from `@types/node`.
  ''', '''
  - **Named export** (`export function total`) diimpor dengan namanya di dalam kurung kurawal; utamakan ini, karena mengganti nama dan auto-import bekerja lebih baik.
  - **Default export** diimpor dengan nama apa pun yang kamu suka.
  - `import type` hanya mengimpor tipe; ia hilang dari output JavaScript, sehingga tidak perlu memuat modul hanya demi tipenya.
  - Dengan `"module": "nodenext"` kamu menulis ekstensi `.js` di import, meskipun file di disk berekstensi `.ts`, karena import harus menyebut file yang akan ada saat berjalan. Bundler seperti Vite menerima import tanpa ekstensi.

  ## Paket dan @types

  Pasang paket dengan `npm install nama`. Banyak paket menyertakan deklarasi tipenya sendiri (file `.d.ts`). Untuk paket JavaScript lama, komunitas menerbitkan tipe secara terpisah: `npm install --save-dev @types/nama`. API milik Node sendiri berasal dari `@types/node`.
  '''),
  M('''
  ## tsconfig.json

  `npx tsc --init` creates a `tsconfig.json`. The settings that matter most:
  ''', '''
  ## tsconfig.json

  `npx tsc --init` membuat `tsconfig.json`. Pengaturan yang paling penting:
  '''),
  S('''
  {
    "compilerOptions": {
      "target": "es2022",              // which JavaScript to produce
      "module": "nodenext",            // how imports work (Node); "esnext" + "bundler" for Vite
      "strict": true,                  // all the important checks; always on
      "noUncheckedIndexedAccess": true,// arr[i] and obj[key] may be undefined
      "outDir": "dist",                // where tsc writes .js files
      "skipLibCheck": true             // do not re-check every package's .d.ts
    },
    "include": ["src"]
  }
  ''', 'json'),
  M('''
  This page compiles with `strict` on, which is what new projects should use.

  ## The standard library

  No import is needed for JavaScript's built-in objects, and every one is fully typed: `Math`, `JSON`, `Date`, `Intl`, `Map`, `Set`, `Promise`, `structuredClone`, and more. Runtimes add their own APIs: `fetch` and the DOM in browsers; `fs`, `path` and `process` in Node.js (imported from `node:fs` and so on).
  ''', '''
  Halaman ini mengompilasi dengan `strict` aktif, yang memang seharusnya dipakai proyek baru.

  ## Pustaka standar

  Tidak perlu import untuk objek bawaan JavaScript, dan semuanya bertipe lengkap: `Math`, `JSON`, `Date`, `Intl`, `Map`, `Set`, `Promise`, `structuredClone`, dan lainnya. Runtime menambahkan API-nya sendiri: `fetch` dan DOM di browser; `fs`, `path`, dan `process` di Node.js (diimpor dari `node:fs` dan seterusnya).
  '''),
  R('''
  console.log(Math.max(3, 9, 4), Math.sqrt(2).toFixed(4), Math.PI.toFixed(2));

  const money = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
  console.log(money.format(1_250_000));

  const day = new Date(Date.UTC(2026, 7, 17));
  console.log(day.toISOString().slice(0, 10), day.getUTCDay());
  const long = new Intl.DateTimeFormat("en-GB", { dateStyle: "full", timeZone: "UTC" });
  console.log(long.format(day));

  const list = new Intl.ListFormat("en", { type: "conjunction" });
  console.log(list.format(["tea", "coffee", "milk"]));
  '''),
  M('''
  ## Declaring what you did not write

  When code comes from outside TypeScript (a script tag, a global set by the page), `declare` tells the checker it exists without producing any code. This page itself declares `prompt` and `console` that way. `.d.ts` files are collections of such declarations.
  ''', '''
  ## Mendeklarasikan yang tidak kamu tulis

  Ketika kode berasal dari luar TypeScript (tag script, variabel global yang diatur halaman), `declare` memberi tahu pemeriksa bahwa ia ada tanpa menghasilkan kode apa pun. Halaman ini sendiri mendeklarasikan `prompt` dan `console` dengan cara itu. File `.d.ts` adalah kumpulan deklarasi seperti itu.
  '''),
  S('''
  // globals.d.ts
  declare const APP_VERSION: string;
  declare function track(event: string, data?: Record<string, unknown>): void;

  // a package without types
  declare module "tiny-slugify" {
    export default function slugify(text: string): string;
  }
  '''),
], [
  Q(('How do you import a named export `total` from `./cart.js`?', 'Bagaimana mengimpor named export `total` dari `./cart.js`?'),
    [('`import total from "./cart.js"`', '`import total from "./cart.js"`'), ('`import { total } from "./cart.js"`', '`import { total } from "./cart.js"`'), ('`require total`', '`require total`')], 1,
    ('Without braces you get the default export.', 'Tanpa kurung kurawal kamu mendapat default export.')),
  Q(('What happens to `import type { Item }` in the JavaScript output?', 'Apa yang terjadi pada `import type { Item }` di output JavaScript?'),
    [('It is removed', 'Dihapus'), ('It loads the module twice', 'Memuat modulnya dua kali'), ('It becomes a variable', 'Menjadi variabel')], 0,
    ('Types do not exist at run time.', 'Tipe tidak ada saat berjalan.')),
  Q(('Where do types for an untyped npm package usually come from?', 'Dari mana tipe untuk paket npm tanpa tipe biasanya berasal?'),
    [('`@types/<name>`', '`@types/<nama>`'), ('They are generated at run time', 'Dibuat saat berjalan'), ('`tsconfig.json`', '`tsconfig.json`')], 0,
    ('The DefinitelyTyped project publishes them.', 'Proyek DefinitelyTyped menerbitkannya.')),
  Q(('Which tsconfig option should every new project turn on?', 'Opsi tsconfig mana yang sebaiknya diaktifkan setiap proyek baru?'),
    [('`"strict": true`', '`"strict": true`'), ('`"allowJs": true`', '`"allowJs": true`'), ('`"noEmit": false`', '`"noEmit": false`')], 0,
    ('It enables null checks, `unknown` in catch and more.', 'Ia mengaktifkan pemeriksaan null, `unknown` di catch, dan lainnya.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Reading and writing files with Node.js, why parsed JSON is unknown, validating data with type guards, and CSV into typed records.',
   'Membaca dan menulis file dengan Node.js, mengapa JSON hasil urai bertipe unknown, memvalidasi data dengan type guard, dan CSV menjadi record bertipe.'),
  25, [
  M('''
  ## Files in Node.js

  The language has no file API of its own; the runtime provides one. In Node.js, `node:fs/promises` reads and writes files asynchronously. The page you are on runs in a browser, which cannot touch your disk, so the file snippet is for reading; the data handling after it runs here.
  ''', '''
  ## File di Node.js

  Bahasanya sendiri tidak punya API file; runtime yang menyediakannya. Di Node.js, `node:fs/promises` membaca dan menulis file secara asinkron. Halaman ini berjalan di browser, yang tidak bisa menyentuh disk-mu, jadi potongan kode file hanya untuk dibaca; pengolahan data sesudahnya berjalan di sini.
  '''),
  S('''
  import { readFile, writeFile, appendFile } from "node:fs/promises";

  await writeFile("notes.txt", "first line\\nsecond line\\n", "utf8");
  await appendFile("notes.txt", "third line\\n", "utf8");

  const text: string = await readFile("notes.txt", "utf8");
  for (const line of text.split("\\n").filter(Boolean)) console.log(line);

  try {
    await readFile("missing.txt", "utf8");
  } catch (e) {
    if (e instanceof Error && "code" in e && e.code === "ENOENT") console.log("no such file");
    else throw e;
  }
  '''),
  M('''
  ## JSON is unknown until checked

  `JSON.parse` returns `any`, which silently trusts whatever the file contained. Assign it to `unknown` instead and check the shape before use. A **type guard** is a function returning `value is T`: when it returns true, the checker treats the value as `T`.
  ''', '''
  ## JSON bertipe unknown sampai diperiksa

  `JSON.parse` mengembalikan `any`, yang diam-diam memercayai apa pun isi file-nya. Berikan ke `unknown` saja dan periksa bentuknya sebelum dipakai. **Type guard** adalah fungsi yang mengembalikan `value is T`: ketika ia mengembalikan true, pemeriksa memperlakukan nilainya sebagai `T`.
  '''),
  R('''
  interface Book {
    title: string;
    year: number;
    tags: string[];
  }

  function isBook(v: unknown): v is Book {
    if (typeof v !== "object" || v === null) return false;
    const b = v as Record<string, unknown>;
    return typeof b.title === "string" && typeof b.year === "number" &&
      Array.isArray(b.tags) && b.tags.every((t) => typeof t === "string");
  }

  const text = '[{"title":"Laskar Pelangi","year":2005,"tags":["novel"]},{"title":"Bumi","year":"2014"}]';
  const data: unknown = JSON.parse(text);
  const books: Book[] = Array.isArray(data) ? data.filter(isBook) : [];
  const rejected = Array.isArray(data) ? data.length - books.length : 0;
  for (const b of books) console.log(`${b.title} (${b.year}) ${b.tags.join(", ")}`);
  console.log(`${rejected} record(s) rejected`);
  console.log(JSON.stringify(books, null, 2));
  '''),
  M('''
  Writing guards by hand gets long. Libraries such as **Zod** or **Valibot** let you describe the shape once and get both the check and the type from it, for example `const Book = z.object({ title: z.string(), year: z.number() })` and `type Book = z.infer<typeof Book>`.

  ## CSV into typed records

  CSV is text in rows and columns. For simple files (no quoted commas), split lines and fields, then convert each field to the right type. Validate as you go and report the line number of bad rows.
  ''', '''
  Menulis guard dengan tangan jadi panjang. Pustaka seperti **Zod** atau **Valibot** memungkinkanmu menggambarkan bentuknya sekali lalu mendapatkan pemeriksaan sekaligus tipenya, misalnya `const Book = z.object({ title: z.string(), year: z.number() })` dan `type Book = z.infer<typeof Book>`.

  ## CSV menjadi record bertipe

  CSV adalah teks dalam baris dan kolom. Untuk file sederhana (tanpa koma di dalam tanda kutip), pecah baris dan field-nya, lalu ubah setiap field ke tipe yang tepat. Validasi sambil jalan dan laporkan nomor baris dari baris yang salah.
  '''),
  R('''
  type Row = { date: string; item: string; qty: number; price: number };

  const csv = `date,item,qty,price
  2026-08-01,tea,3,5000
  2026-08-01,cake,1,18000
  2026-08-02,tea,two,5000
  2026-08-02,rice,2,12000`;

  const [header, ...lines] = csv.split("\\n");
  console.log("columns:", header.split(","));
  const rows: Row[] = [];
  for (const [i, line] of lines.entries()) {
    const [date, item, qtyText, priceText] = line.split(",");
    const qty = Number(qtyText), price = Number(priceText);
    if (!Number.isInteger(qty) || !Number.isFinite(price)) {
      console.log(`line ${i + 2}: bad number in "${line}"`);
      continue;
    }
    rows.push({ date, item, qty, price });
  }
  const revenue = rows.reduce((sum, r) => sum + r.qty * r.price, 0);
  console.log(rows.length, "rows, revenue", revenue.toLocaleString("id-ID"));
  '''),
  M('''
  For real CSV (quoted fields, commas inside values, different line endings) use a library such as `csv-parse` or Papa Parse.

  ## Writing JSON

  `JSON.stringify(value, null, 2)` produces readable JSON with two-space indentation. Dates become ISO strings, `undefined` properties are dropped, and Maps and Sets become `{}`, so convert those first.
  ''', '''
  Untuk CSV sungguhan (field berkutip, koma di dalam nilai, akhir baris yang berbeda), pakai pustaka seperti `csv-parse` atau Papa Parse.

  ## Menulis JSON

  `JSON.stringify(value, null, 2)` menghasilkan JSON yang mudah dibaca dengan indentasi dua spasi. Tanggal menjadi string ISO, properti `undefined` dibuang, dan Map serta Set menjadi `{}`, jadi konversi dulu.
  '''),
  R('''
  const report = {
    created: new Date(Date.UTC(2026, 0, 2)),
    note: undefined,
    tags: new Set(["a", "b"]),
    totals: Object.fromEntries(new Map([["tea", 15000]])),
  };
  console.log(JSON.stringify(report));
  console.log(JSON.stringify({ ...report, tags: [...report.tags] }, null, 2));
  '''),
], [
  Q(('Why assign `JSON.parse(text)` to `unknown`?', 'Mengapa memberikan `JSON.parse(text)` ke `unknown`?'),
    [('`any` would trust any shape without checking', '`any` akan memercayai bentuk apa pun tanpa pemeriksaan'), ('`JSON.parse` requires it', '`JSON.parse` mewajibkannya'), ('It parses faster', 'Mengurai lebih cepat')], 0,
    ('Then the checker forces you to validate.', 'Lalu pemeriksa memaksamu memvalidasi.')),
  Q(('What does a return type of `v is Book` mean?', 'Apa arti tipe kembali `v is Book`?'),
    [('The function returns a Book', 'Fungsi mengembalikan Book'), ('When it returns true, `v` is treated as a `Book`', 'Ketika ia mengembalikan true, `v` diperlakukan sebagai `Book`'), ('It converts `v` to a Book', 'Ia mengubah `v` menjadi Book')], 1,
    ('It is a type guard.', 'Itu adalah type guard.')),
  Q(('Can code on this page read files from your disk?', 'Bisakah kode di halaman ini membaca file dari disk-mu?'),
    [('Yes, with `node:fs`', 'Ya, dengan `node:fs`'), ('No, it runs in a browser', 'Tidak, kode berjalan di browser'), ('Only JSON files', 'Hanya file JSON')], 1,
    ('File APIs come from the runtime, such as Node.js.', 'API file berasal dari runtime, seperti Node.js.')),
  Q(('What does `JSON.stringify` do with a `Set`?', 'Apa yang dilakukan `JSON.stringify` terhadap `Set`?'),
    [('Writes an array', 'Menulis array'), ('Writes `{}`', 'Menulis `{}`'), ('Throws', 'Melempar error')], 1,
    ('Spread it into an array first.', 'Sebar dulu menjadi array.')),
])

lesson(L, 'functional', ('Functional style and iterators', 'Gaya fungsional dan iterator'),
  ('map, filter and reduce with inferred types, higher-order and generic helpers, composing functions, generators, and iterator helpers.',
   'map, filter, dan reduce dengan tipe yang disimpulkan, helper tingkat tinggi dan generic, menyusun fungsi, generator, dan iterator helper.'),
  25, [
  M('''
  ## map, filter, reduce

  Array methods take functions and return new values, so data flows through a pipeline without loops or temporary variables. Every step's type is inferred: after `map((p) => p.price)` the checker knows you have a `number[]`.
  ''', '''
  ## map, filter, reduce

  Method array menerima fungsi dan mengembalikan nilai baru, sehingga data mengalir melalui pipeline tanpa loop atau variabel sementara. Tipe setiap langkah disimpulkan: setelah `map((p) => p.price)` pemeriksa tahu kamu memegang `number[]`.
  '''),
  D('pipeline'),
  R('''
  type Order = { customer: string; total: number; paid: boolean };
  const orders: Order[] = [
    { customer: "Ana", total: 120_000, paid: true },
    { customer: "Budi", total: 45_000, paid: false },
    { customer: "Ana", total: 80_000, paid: true },
    { customer: "Cici", total: 200_000, paid: true },
  ];

  const paidTotals = orders.filter((o) => o.paid).map((o) => o.total);
  const revenue = paidTotals.reduce((sum, t) => sum + t, 0);
  const perCustomer = orders.reduce<Record<string, number>>((acc, o) => {
    acc[o.customer] = (acc[o.customer] ?? 0) + o.total;
    return acc;
  }, {});
  console.log(paidTotals, revenue);
  console.log(perCustomer);
  console.log(orders.some((o) => !o.paid), orders.every((o) => o.total > 0));
  '''),
  M('''
  `reduce<Record<string, number>>` tells `reduce` the type of the accumulator, because an empty `{}` gives the checker nothing to infer from. `flatMap` maps and flattens one level in a single step.

  ## Narrowing filters

  `filter` with an ordinary condition keeps the element type as it was. Since TypeScript 5.5 a simple check such as `(x) => x !== null` is understood as a type guard, so `filter` removes `null` from the type as well.
  ''', '''
  `reduce<Record<string, number>>` memberi tahu `reduce` tipe akumulatornya, karena `{}` yang kosong tidak memberi pemeriksa apa pun untuk disimpulkan. `flatMap` memetakan dan meratakan satu tingkat dalam satu langkah.

  ## Filter yang mempersempit

  `filter` dengan kondisi biasa mempertahankan tipe elemen seperti semula. Sejak TypeScript 5.5, pemeriksaan sederhana seperti `(x) => x !== null` dipahami sebagai type guard, sehingga `filter` juga membuang `null` dari tipenya.
  '''),
  R('''
  const raw: (string | null)[] = ["12", null, "7", "x", null];
  const present = raw.filter((s) => s !== null);         // string[]
  const numbers = present.map(Number).filter((n) => !Number.isNaN(n));
  console.log(present.map((s) => s.padStart(3, "0")), numbers);

  const sentences = ["the cat sat", "on the mat"];
  console.log(sentences.flatMap((s) => s.split(" ")));
  '''),
  M('''
  ## Higher-order and generic helpers

  Functions that take or return functions are **higher-order**. With generics they stay fully typed: `memoize` below works for any function of one string argument and returns a function of the same type.
  ''', '''
  ## Helper tingkat tinggi dan generic

  Fungsi yang menerima atau mengembalikan fungsi disebut **tingkat tinggi** (higher-order). Dengan generic, ia tetap bertipe penuh: `memoize` di bawah bekerja untuk fungsi apa pun dengan satu argumen string dan mengembalikan fungsi bertipe sama.
  '''),
  R('''
  function memoize<R>(fn: (key: string) => R): (key: string) => R {
    const cache = new Map<string, R>();
    return (key) => {
      if (!cache.has(key)) cache.set(key, fn(key));
      return cache.get(key)!;
    };
  }

  let calls = 0;
  const slowLength = (s: string): number => { calls++; return s.length; };
  const fastLength = memoize(slowLength);
  console.log(fastLength("hello"), fastLength("hello"), fastLength("hi"), "calls:", calls);

  const compose = <A, B, C>(f: (a: A) => B, g: (b: B) => C) => (a: A): C => g(f(a));
  const shout = compose((s: string) => s.trim(), (s) => s.toUpperCase() + "!");
  console.log(shout("  hai  "));
  '''),
  M('''
  `cache.get(key)!` uses the **non-null assertion** `!`: "I know this is not undefined". Here it is safe because the line above guarantees the key exists; use `!` sparingly, because a wrong assertion is a bug the checker can no longer catch.

  ## Generators

  A generator function (`function*`) produces values one at a time with `yield`, only when asked. Its type is `Generator<T>`. Generators can describe endless sequences, because nothing is computed until it is consumed.
  ''', '''
  `cache.get(key)!` memakai **non-null assertion** `!`: "aku tahu ini bukan undefined". Di sini aman karena baris di atasnya menjamin kuncinya ada; pakai `!` seperlunya, karena asersi yang salah adalah bug yang tidak bisa lagi ditangkap pemeriksa.

  ## Generator

  Fungsi generator (`function*`) menghasilkan nilai satu per satu dengan `yield`, hanya ketika diminta. Tipenya `Generator<T>`. Generator bisa menggambarkan barisan tanpa akhir, karena tidak ada yang dihitung sampai ia dipakai.
  '''),
  R('''
  function* fibonacci(): Generator<number> {
    let [a, b] = [0, 1];
    while (true) {
      yield a;
      [a, b] = [b, a + b];
    }
  }

  function* take<T>(items: Iterable<T>, n: number): Generator<T> {
    if (n <= 0) return;
    for (const item of items) {
      yield item;
      if (--n === 0) return;
    }
  }

  console.log([...take(fibonacci(), 10)]);
  '''),
  M('''
  ## Iterator helpers

  Iterators now have their own `map`, `filter`, `take`, `drop`, `flatMap`, `reduce` and `toArray`, so lazy pipelines no longer need hand-written generators. They process one item at a time and stop as soon as enough results exist.
  ''', '''
  ## Iterator helper

  Iterator kini punya `map`, `filter`, `take`, `drop`, `flatMap`, `reduce`, dan `toArray` sendiri, jadi pipeline malas tidak lagi butuh generator yang ditulis tangan. Ia memproses satu item pada satu waktu dan berhenti begitu hasilnya cukup.
  '''),
  R('''
  function* naturals(): Generator<number> {
    for (let n = 1; ; n++) yield n;
  }
  const firstSquaresOver50 = naturals()
    .map((n) => n * n)
    .filter((sq) => sq > 50)
    .take(4)
    .toArray();
  console.log(firstSquaresOver50);
  '''),
], [
  Q(('Why write `reduce<Record<string, number>>(…, {})`?', 'Mengapa menulis `reduce<Record<string, number>>(…, {})`?'),
    [('To give the accumulator a type the empty `{}` cannot provide', 'Untuk memberi akumulator tipe yang tidak bisa diberikan `{}` kosong'), ('It is faster', 'Lebih cepat'), ('`reduce` needs two type arguments', '`reduce` butuh dua argumen tipe')], 0,
    ('Otherwise the accumulator would be typed `{}`.', 'Kalau tidak, akumulatornya bertipe `{}`.')),
  Q(('What does `x!` mean?', 'Apa arti `x!`?'),
    [('Negate x', 'Negasi x'), ('Assert that x is not null or undefined', 'Menegaskan bahwa x bukan null atau undefined'), ('Convert x to boolean', 'Mengubah x menjadi boolean')], 1,
    ('It removes null and undefined from the type without any check at run time.', 'Ia membuang null dan undefined dari tipe tanpa pemeriksaan apa pun saat berjalan.')),
  Q(('When does a generator compute its next value?', 'Kapan generator menghitung nilai berikutnya?'),
    [('All values are computed at the start', 'Semua nilai dihitung di awal'), ('Only when the next value is requested', 'Hanya ketika nilai berikutnya diminta'), ('In a background thread', 'Di thread latar belakang')], 1,
    ('That makes endless sequences possible.', 'Itulah yang membuat barisan tanpa akhir menjadi mungkin.')),
  Q(('What is the type of `[1, null, 2].filter((x) => x !== null)` in TypeScript 5.5+?', 'Apa tipe `[1, null, 2].filter((x) => x !== null)` di TypeScript 5.5+?'),
    [('`(number | null)[]`', '`(number | null)[]`'), ('`number[]`', '`number[]`'), ('`null[]`', '`null[]`')], 1,
    ('Simple checks are inferred as type guards.', 'Pemeriksaan sederhana disimpulkan sebagai type guard.')),
])
