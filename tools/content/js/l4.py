import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'javascript'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('throw and try/catch/finally, the built-in error types, custom error classes, error causes, and errors in asynchronous code.',
   'throw dan try/catch/finally, jenis-jenis error bawaan, class error buatan sendiri, penyebab error, dan error di kode asinkron.'),
  30, [
  M('''
  ## Errors travel up the call stack

  `throw` stops the current function and the error travels to its callers until a `try`/`catch` handles it. If nothing does, the program ends with the error and its location.
  ''', '''
  ## Error merambat ke atas call stack

  `throw` menghentikan fungsi yang sedang berjalan dan error-nya merambat ke para pemanggil sampai ada `try`/`catch` yang menanganinya. Jika tidak ada, program berakhir dengan error dan lokasinya.
  '''),
  D('exception-flow'),
  R(('''
  function parseAge(text) {
    const n = Number(text);
    if (!Number.isInteger(n) || n < 0) {
      throw new RangeError(`not a valid age: "${text}"`);
    }
    return n;
  }
  for (const input of ["17", "abc", "-3", "42"]) {
    try {
      console.log("age", parseAge(input));
    } catch (err) {
      console.log(`${err.name}: ${err.message}`);
    } finally {
      console.log("  checked", input);
    }
  }
  ''', '''
  function parseAge(text) {
    const n = Number(text);
    if (!Number.isInteger(n) || n < 0) {
      throw new RangeError(`umur tidak valid: "${text}"`);
    }
    return n;
  }
  for (const input of ["17", "abc", "-3", "42"]) {
    try {
      console.log("umur", parseAge(input));
    } catch (err) {
      console.log(`${err.name}: ${err.message}`);
    } finally {
      console.log("  diperiksa", input);
    }
  }
  ''')),
  M('''
  `finally` always runs, error or not; it is the place for cleanup. You can throw any value, but always throw an `Error` (or a subclass): it records a stack trace and a `name`.

  ## The built-in types

  | Error | Typical cause |
  | --- | --- |
  | `TypeError` | calling something that is not a function, reading a property of `undefined` |
  | `ReferenceError` | using a name that does not exist |
  | `RangeError` | a number outside the allowed range |
  | `SyntaxError` | invalid code, or `JSON.parse` on bad text |

  Unlike many languages, arithmetic never throws: `1 / 0` is `Infinity` and `Number("x")` is `NaN`. Check for those values yourself.
  ''', '''
  `finally` selalu berjalan, ada error atau tidak; tempat untuk beres-beres. Kamu bisa melempar nilai apa pun, tetapi selalu lempar `Error` (atau subclass-nya): ia merekam stack trace dan sebuah `name`.

  ## Jenis-jenis bawaan

  | Error | Penyebab umum |
  | --- | --- |
  | `TypeError` | memanggil sesuatu yang bukan fungsi, membaca properti dari `undefined` |
  | `ReferenceError` | memakai nama yang tidak ada |
  | `RangeError` | angka di luar rentang yang diizinkan |
  | `SyntaxError` | kode tidak valid, atau `JSON.parse` pada teks yang salah |

  Berbeda dengan banyak bahasa, aritmetika tidak pernah melempar error: `1 / 0` adalah `Infinity` dan `Number("x")` adalah `NaN`. Periksa nilai-nilai itu sendiri.
  '''),
  R('''
  const attempts = [
    () => null.length,
    () => undefinedFunction(),
    () => JSON.parse("{bad json}"),
    () => new Array(-1),
    () => 1 / 0,
  ];
  for (const attempt of attempts) {
    try {
      console.log("result:", attempt());
    } catch (err) {
      console.log(err.constructor.name, err instanceof TypeError);
    }
  }
  '''),
  M('''
  ## Your own error classes

  Extend `Error` for errors that belong to your program, so callers can catch exactly those with `instanceof`. The `cause` option links a low-level error to the clearer one you throw.
  ''', '''
  ## Class error buatan sendiri

  Turunkan dari `Error` untuk error yang menjadi bagian dari programmu, sehingga pemanggil bisa menangkap tepat error itu dengan `instanceof`. Opsi `cause` menghubungkan error tingkat rendah dengan error yang lebih jelas yang kamu lempar.
  '''),
  R('''
  class ShopError extends Error {
    constructor(message, options) {
      super(message, options);
      this.name = this.constructor.name;
    }
  }
  class OutOfStock extends ShopError {}

  const stock = { tea: 0, coffee: 3 };
  function buy(item) {
    if (!(item in stock)) throw new ShopError(`unknown item ${item}`);
    if (stock[item] === 0) throw new OutOfStock(`${item} is out of stock`);
    stock[item]--;
    return `bought ${item}`;
  }
  for (const item of ["coffee", "tea", "juice"]) {
    try {
      console.log(buy(item));
    } catch (err) {
      if (err instanceof OutOfStock) console.log("sorry,", err.message);
      else if (err instanceof ShopError) console.log("error:", err.name, err.message);
      else throw err;
    }
  }
  function loadSettings(text) {
    try {
      return JSON.parse(text);
    } catch (err) {
      throw new ShopError("settings are broken", { cause: err });
    }
  }
  try {
    loadSettings("{oops");
  } catch (err) {
    console.log(err.message, "<-", err.cause.name);
  }
  '''),
  M('''
  Re-throw errors you do not know how to handle (`else throw err`), so real bugs are not swallowed.

  ## Errors in asynchronous code

  An error inside an `async` function rejects its promise. Catch it with `try`/`catch` around `await`, or with `.catch()` on the promise. A rejection nobody handles is reported as an error, just like an uncaught exception.
  ''', '''
  Lempar ulang error yang tidak kamu ketahui cara menanganinya (`else throw err`), agar bug sungguhan tidak tertelan.

  ## Error di kode asinkron

  Error di dalam fungsi `async` membuat promise-nya ditolak (rejected). Tangkap dengan `try`/`catch` di sekitar `await`, atau dengan `.catch()` pada promise. Penolakan yang tidak ditangani siapa pun dilaporkan sebagai error, sama seperti exception yang tidak tertangkap.
  '''),
  R('''
  const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
  async function fetchUser(id) {
    await wait(10);
    if (id < 0) throw new Error(`no user ${id}`);
    return { id, name: "Ana" };
  }
  async function main() {
    try {
      console.log(await fetchUser(1));
      console.log(await fetchUser(-1));
    } catch (err) {
      console.log("caught:", err.message);
    }
    fetchUser(-2).catch((err) => console.log("caught with .catch:", err.message));
  }
  main();
  '''),
], [
  Q(('What does `1 / 0` do in JavaScript?', 'Apa yang dilakukan `1 / 0` di JavaScript?'),
    [('Throws a `RangeError`', 'Melempar `RangeError`'), ('Gives `Infinity`', 'Menghasilkan `Infinity`'), ('Gives `0`', 'Menghasilkan `0`')], 1,
    ('Arithmetic does not throw; check for `Infinity` and `NaN` yourself.', 'Aritmetika tidak melempar error; periksa `Infinity` dan `NaN` sendiri.')),
  Q(('When does `finally` run?', 'Kapan `finally` berjalan?'),
    [('Only after an error', 'Hanya setelah error'), ('Only without an error', 'Hanya tanpa error'), ('Always', 'Selalu')], 2,
    ('Use it for cleanup that must happen either way.', 'Pakai untuk beres-beres yang harus terjadi dalam keadaan apa pun.')),
  Q(('Why set `this.name` in a custom error class?', 'Mengapa mengatur `this.name` di class error buatan sendiri?'),
    [('So messages and stack traces show the right type', 'Agar pesan dan stack trace menampilkan jenis yang benar'), ('It is required for `instanceof`', 'Wajib untuk `instanceof`'), ('To make it private', 'Agar menjadi privat')], 0,
    ('Otherwise `err.name` stays `"Error"`. `instanceof` works either way.', 'Jika tidak, `err.name` tetap `"Error"`. `instanceof` bekerja dalam keadaan apa pun.')),
  Q(('How do you catch an error from `await somePromise`?', 'Bagaimana menangkap error dari `await somePromise`?'),
    [('You cannot', 'Tidak bisa'), ('Wrap it in `try`/`catch` inside an async function', 'Bungkus dengan `try`/`catch` di dalam fungsi async'), ('Use `finally` only', 'Hanya dengan `finally`')], 1,
    ('`await` turns a rejection into a thrown error at that line.', '`await` mengubah penolakan menjadi error yang dilempar di baris itu.')),
])

lesson(L, 'modules', ('Modules and packages', 'Modul dan package'),
  ('ES modules with import and export, named versus default exports, dynamic import, Node.js built-in modules, and installing packages with npm.',
   'ES module dengan import dan export, export bernama dibanding default, import dinamis, modul bawaan Node.js, dan memasang package dengan npm.'),
  25, [
  M('''
  ## One file, one module

  An ES module is a file with its own scope: names inside are private unless you `export` them, and other files `import` what they need. This keeps a large program organised and avoids name clashes.
  ''', '''
  ## Satu file, satu modul

  ES module adalah file dengan scope sendiri: nama di dalamnya privat kecuali kamu meng-`export`-nya, dan file lain meng-`import` yang mereka butuhkan. Ini menjaga program besar tetap rapi dan menghindari nama yang bentrok.
  '''),
  S('''
  // shapes.js
  export const PI = 3.14159;
  export function circleArea(r) {
    return PI * r * r;
  }
  export default function square(side) {
    return side * side;
  }
  '''),
  S('''
  // main.js
  import square, { circleArea, PI as pi } from "./shapes.js";
  import * as shapes from "./shapes.js";

  console.log(square(3), circleArea(2).toFixed(2), pi);
  console.log(Object.keys(shapes)); // [ 'PI', 'circleArea', 'default' ]
  '''),
  M('''
  - **Named exports** (`export function circleArea`) are imported by name in braces and can be renamed with `as`.
  - A **default export** is imported without braces under any name you choose. Many teams prefer named exports only, because names stay consistent across files.
  - `import * as shapes` gives one namespace object with every export.

  In the browser, load the entry file with `<script type="module" src="main.js">`. In Node.js, use the `.mjs` extension or `"type": "module"` in `package.json`.

  ## Modules run once

  However many files import a module, its top-level code runs **once** and every importer shares the same exported values. A module is therefore a natural place for shared state, such as a cache.

  This page runs a single file, but `import()` (dynamic import) can load a module from a URL at run time, and it returns a promise. The example builds a tiny module as a data URL to show the mechanics.
  ''', '''
  - **Export bernama** (`export function circleArea`) di-import dengan namanya di dalam kurung kurawal dan bisa diganti namanya dengan `as`.
  - **Export default** di-import tanpa kurung kurawal dengan nama apa pun yang kamu pilih. Banyak tim hanya memakai export bernama, karena namanya tetap konsisten di semua file.
  - `import * as shapes` memberi satu objek namespace berisi semua export.

  Di browser, muat file utama dengan `<script type="module" src="main.js">`. Di Node.js, pakai ekstensi `.mjs` atau `"type": "module"` di `package.json`.

  ## Modul hanya berjalan sekali

  Berapa pun file yang meng-import sebuah modul, kode tingkat atasnya berjalan **sekali** dan semua pengimpor berbagi nilai export yang sama. Karena itu modul adalah tempat alami untuk keadaan bersama, misalnya cache.

  Halaman ini menjalankan satu file saja, tetapi `import()` (import dinamis) bisa memuat modul dari URL saat program berjalan, dan mengembalikan promise. Contoh berikut membuat modul kecil sebagai data URL untuk menunjukkan cara kerjanya.
  '''),
  R('''
  const source = `
    console.log("module code runs");
    export const greet = (name) => "Hello, " + name;
    export default 42;
  `;
  const url = "data:text/javascript," + encodeURIComponent(source);
  const mod = await import(url);
  const again = await import(url);
  console.log(mod.greet("Sari"), mod.default, mod === again);
  '''),
  M('''
  The message prints once and both imports return the same module object. Top-level `await` like this works in modules (and on this page).

  ## Built-in modules in Node.js

  Node.js ships modules for files, paths, processes and more. Import them with the `node:` prefix.
  ''', '''
  Pesannya hanya tercetak sekali dan kedua import mengembalikan objek modul yang sama. `await` di tingkat atas seperti ini bekerja di modul (dan di halaman ini).

  ## Modul bawaan di Node.js

  Node.js menyertakan modul untuk file, path, proses, dan lainnya. Import dengan awalan `node:`.
  '''),
  S('''
  import { readFile } from "node:fs/promises";
  import path from "node:path";
  import { randomUUID } from "node:crypto";

  const text = await readFile(path.join("data", "notes.txt"), "utf8");
  console.log(text.length, randomUUID());
  '''),
  M('''
  ## Packages with npm

  Third-party code comes from the npm registry. `npm install` records dependencies in `package.json` and the exact versions in `package-lock.json`; commit both and never edit `node_modules` by hand.
  ''', '''
  ## Package dengan npm

  Kode pihak ketiga berasal dari registry npm. `npm install` mencatat dependensi di `package.json` dan versi persisnya di `package-lock.json`; commit keduanya dan jangan pernah mengubah `node_modules` secara manual.
  '''),
  S('''
  npm init -y                 # create package.json
  npm install date-fns        # a dependency
  npm install -D vitest       # a development-only dependency
  npm run test                # run a script from package.json
  ''', 'text'),
  M('''
  The standard library of the browser and Node.js covers a lot (`Intl`, `URL`, `crypto.randomUUID`, `structuredClone`, `fetch`); check there before adding a package.
  ''', '''
  Pustaka standar browser dan Node.js sudah mencakup banyak hal (`Intl`, `URL`, `crypto.randomUUID`, `structuredClone`, `fetch`); periksa di sana sebelum menambah package.
  '''),
  R('''
  const url = new URL("https://example.com/search?q=codepedia&page=2");
  console.log(url.hostname, url.searchParams.get("q"), Number(url.searchParams.get("page")) + 1);
  const copy = structuredClone({ when: new Date(0), tags: new Set(["a"]) });
  console.log(copy.when.toISOString(), copy.tags.has("a"));
  console.log(typeof crypto.randomUUID(), crypto.randomUUID().length);
  '''),
], [
  Q(('How do you import a default export?', 'Bagaimana meng-import export default?'),
    [('`import { default } from "./m.js"`', '`import { default } from "./m.js"`'), ('`import anyName from "./m.js"`', '`import namaApaSaja from "./m.js"`'), ('`require.default("./m.js")`', '`require.default("./m.js")`')], 1,
    ('Default imports have no braces and take any name.', 'Import default tidak memakai kurung kurawal dan boleh diberi nama apa pun.')),
  Q(('How many times does a module’s top-level code run when three files import it?', 'Berapa kali kode tingkat atas sebuah modul berjalan ketika tiga file meng-import-nya?'),
    [('Three', 'Tiga'), ('Once', 'Sekali'), ('Never', 'Tidak pernah')], 1,
    ('Modules are evaluated once and cached; importers share the same instance.', 'Modul dievaluasi sekali lalu disimpan; para pengimpor berbagi instance yang sama.')),
  Q(('What does `import("./m.js")` return?', 'Apa yang dikembalikan `import("./m.js")`?'),
    [('The module object directly', 'Objek modul secara langsung'), ('A promise of the module object', 'Promise berisi objek modul'), ('A string', 'Sebuah string')], 1,
    ('Dynamic import loads on demand and is awaited.', 'Import dinamis memuat sesuai kebutuhan dan di-await.')),
  Q(('Which file records the exact installed versions of npm packages?', 'File mana yang mencatat versi persis package npm yang terpasang?'),
    [('`package.json`', '`package.json`'), ('`package-lock.json`', '`package-lock.json`'), ('`node_modules/.versions`', '`node_modules/.versions`')], 1,
    ('`package.json` holds the allowed ranges; the lock file pins exact versions for repeatable installs.', '`package.json` berisi rentang yang diizinkan; file lock mengunci versi persis agar instalasi bisa diulang.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('JSON with parse and stringify, reading CSV correctly, text as Blobs in the browser, and the fs module in Node.js.',
   'JSON dengan parse dan stringify, membaca CSV dengan benar, teks sebagai Blob di browser, dan modul fs di Node.js.'),
  30, [
  M('''
  ## Where files live

  A web page cannot open files on your disk by itself: the user picks a file (`<input type="file">`) or drops one, and the page receives a `File` object. Node.js, Deno and Bun read and write files directly with their file-system modules. In both places the **formats** are the same, and that is what this lesson focuses on, with runnable examples for the formats and the Node.js file code shown alongside.

  ## JSON

  `JSON.stringify` turns objects, arrays, strings, numbers, booleans and `null` into text; `JSON.parse` reads it back. The third argument of `stringify` indents the output.
  ''', '''
  ## Tempat file berada

  Halaman web tidak bisa membuka file di disk dengan sendirinya: pengguna memilih file (`<input type="file">`) atau menjatuhkannya, lalu halaman menerima objek `File`. Node.js, Deno, dan Bun membaca dan menulis file secara langsung dengan modul file system masing-masing. Di kedua tempat itu **format**-nya sama, dan itulah fokus pelajaran ini, dengan contoh yang bisa dijalankan untuk format-formatnya dan kode file Node.js ditampilkan berdampingan.

  ## JSON

  `JSON.stringify` mengubah objek, array, string, angka, boolean, dan `null` menjadi teks; `JSON.parse` membacanya kembali. Argumen ketiga `stringify` mengatur indentasi output.
  '''),
  R(('''
  const settings = { theme: "dark", fontSize: 14, recent: ["a.js", "b.js"], beta: false, token: null };
  const text = JSON.stringify(settings, null, 2);
  console.log(text);
  const back = JSON.parse(text);
  console.log(back.recent[1], back.beta === false);
  console.log(JSON.stringify({ when: new Date(0), set: new Set([1]), skip: undefined, n: NaN }));
  ''', '''
  const settings = { tema: "gelap", ukuranFont: 14, terakhir: ["a.js", "b.js"], beta: false, token: null };
  const text = JSON.stringify(settings, null, 2);
  console.log(text);
  const back = JSON.parse(text);
  console.log(back.terakhir[1], back.beta === false);
  console.log(JSON.stringify({ when: new Date(0), set: new Set([1]), skip: undefined, n: NaN }));
  ''')),
  M('''
  JSON has no dates, sets, maps or `undefined`: a date becomes an ISO string, a `Set` becomes `{}`, `undefined` properties disappear and `NaN` becomes `null`. Convert those yourself, or pass a *replacer* to `stringify` and a *reviver* to `parse`.
  ''', '''
  JSON tidak punya tanggal, set, map, atau `undefined`: tanggal menjadi string ISO, `Set` menjadi `{}`, properti `undefined` hilang, dan `NaN` menjadi `null`. Konversi sendiri, atau berikan *replacer* ke `stringify` dan *reviver* ke `parse`.
  '''),
  R('''
  const data = { name: "launch", at: new Date(Date.UTC(2026, 7, 17, 9, 0)), tags: new Set(["a", "b"]) };
  const json = JSON.stringify(data, (key, value) => (value instanceof Set ? [...value] : value));
  console.log(json);
  const restored = JSON.parse(json, (key, value) => (key === "at" ? new Date(value) : key === "tags" ? new Set(value) : value));
  console.log(restored.at.getUTCHours(), restored.tags.has("b"));
  try {
    JSON.parse("{'single': 'quotes'}");
  } catch (err) {
    console.log(err.name);
  }
  '''),
  M('''
  ## CSV

  CSV looks simple, but a value can contain a comma inside quotes (`"Rice, 5 kg"`) and a quote is written twice (`""`). Splitting on commas breaks such rows. A small character-by-character parser handles the rules; in real projects use a library such as `papaparse` or Node's `csv-parse`.
  ''', '''
  ## CSV

  CSV tampak sederhana, tetapi sebuah nilai bisa berisi koma di dalam tanda kutip (`"Beras, 5 kg"`) dan tanda kutip ditulis dua kali (`""`). Memecah berdasarkan koma merusak baris seperti itu. Parser kecil yang membaca karakter demi karakter menangani aturannya; di proyek sungguhan pakai pustaka seperti `papaparse` atau `csv-parse` milik Node.
  '''),
  R(('''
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
  const csv = `item,price,qty
  "Rice, 5 kg",72000,1
  "Tea ""Gold""",4500,10`;
  const [header, ...rows] = csv.split("\\n").map(parseCsvLine);
  const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, r[i]])));
  console.log(records);
  console.log("naive split:", csv.split("\\n")[1].split(","));
  console.log("total:", records.reduce((sum, r) => sum + Number(r.price) * Number(r.qty), 0));
  ''', '''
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
  const csv = `barang,harga,jumlah
  "Beras, 5 kg",72000,1
  "Teh ""Emas""",4500,10`;
  const [header, ...rows] = csv.split("\\n").map(parseCsvLine);
  const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, r[i]])));
  console.log(records);
  console.log("split biasa:", csv.split("\\n")[1].split(","));
  console.log("total:", records.reduce((sum, r) => sum + Number(r.harga) * Number(r.jumlah), 0));
  ''')),
  M('''
  ## Text as a file in the browser

  A `Blob` is file-like data in memory; a `File` (what an `<input type="file">` gives you) is a `Blob` with a name. Both have `text()`, `arrayBuffer()` and `size`. To let users download text you created, you make a `Blob` and link to `URL.createObjectURL(blob)`.
  ''', '''
  ## Teks sebagai file di browser

  `Blob` adalah data mirip file di memori; `File` (yang diberikan `<input type="file">`) adalah `Blob` yang punya nama. Keduanya punya `text()`, `arrayBuffer()`, dan `size`. Agar pengguna bisa mengunduh teks yang kamu buat, buat sebuah `Blob` lalu tautkan ke `URL.createObjectURL(blob)`.
  '''),
  R('''
  const file = new File(["first line\\nsecond line\\nCafé ☕\\n"], "notes.txt", { type: "text/plain" });
  console.log(file.name, file.size, "bytes", file.type);
  const text = await file.text();
  const lines = text.trimEnd().split("\\n");
  console.log(lines.length, "lines, longest:", lines.reduce((a, b) => (b.length > a.length ? b : a)));
  const bytes = new Uint8Array(await file.arrayBuffer());
  console.log(bytes.slice(-7));
  '''),
  M('''
  `size` is in **bytes** of UTF-8, so `é` and `☕` count as 2 and 3 bytes.

  ## Files in Node.js

  The `fs/promises` module reads and writes whole files; streams (`fs.createReadStream` with `readline`) process big files line by line without loading them into memory.
  ''', '''
  `size` dihitung dalam **byte** UTF-8, jadi `é` dan `☕` terhitung 2 dan 3 byte.

  ## File di Node.js

  Modul `fs/promises` membaca dan menulis seluruh file; stream (`fs.createReadStream` dengan `readline`) memproses file besar baris demi baris tanpa memuat semuanya ke memori.
  '''),
  S('''
  import { readFile, writeFile, appendFile } from "node:fs/promises";
  import { createReadStream } from "node:fs";
  import * as readline from "node:readline";

  await writeFile("diary.txt", "Monday: started JavaScript\\n", "utf8");
  await appendFile("diary.txt", "Tuesday: wrote a loop\\n", "utf8");
  console.log(await readFile("diary.txt", "utf8"));

  try {
    await readFile("missing.txt", "utf8");
  } catch (err) {
    if (err.code === "ENOENT") console.log("no such file, starting empty");
    else throw err;
  }

  const rl = readline.createInterface({ input: createReadStream("big.log") });
  let errors = 0;
  for await (const line of rl) if (line.includes("ERROR")) errors++;
  console.log(errors);
  '''),
], [
  Q(('What does `JSON.stringify({ a: undefined, b: 1 })` produce?', 'Apa hasil `JSON.stringify({ a: undefined, b: 1 })`?'),
    [('`{"a":undefined,"b":1}`', '`{"a":undefined,"b":1}`'), ('`{"b":1}`', '`{"b":1}`'), ('`{"a":null,"b":1}`', '`{"a":null,"b":1}`')], 1,
    ('JSON has no `undefined`; such properties are left out.', 'JSON tidak punya `undefined`; properti seperti itu dihilangkan.')),
  Q(('Why not parse CSV with `line.split(",")`?', 'Mengapa tidak mengurai CSV dengan `line.split(",")`?'),
    [('Quoted values may contain commas', 'Nilai bertanda kutip bisa berisi koma'), ('`split` is slow', '`split` lambat'), ('CSV uses tabs', 'CSV memakai tab')], 0,
    ('The quoting rules need a real parser.', 'Aturan tanda kutip butuh parser sungguhan.')),
  Q(('How does a web page get a file from the user’s disk?', 'Bagaimana halaman web mendapatkan file dari disk pengguna?'),
    [('`fs.readFile`', '`fs.readFile`'), ('The user picks or drops it and the page receives a `File`', 'Pengguna memilih atau menjatuhkannya dan halaman menerima `File`'), ('Any path can be opened', 'Path apa pun bisa dibuka')], 1,
    ('Browsers sandbox pages; only files the user hands over are readable.', 'Browser mengurung halaman; hanya file yang diserahkan pengguna yang bisa dibaca.')),
  Q(('What does `err.code === "ENOENT"` mean in Node.js?', 'Apa arti `err.code === "ENOENT"` di Node.js?'),
    [('Permission denied', 'Akses ditolak'), ('No such file or directory', 'File atau direktori tidak ada'), ('Disk full', 'Disk penuh')], 1,
    ('Check the code to handle a missing file and re-throw anything else.', 'Periksa kodenya untuk menangani file yang tidak ada dan lempar ulang yang lain.')),
])

lesson(L, 'functional', ('Functional tools', 'Alat fungsional'),
  ('Functions as values, closures, map, filter and reduce, chaining, generators and lazy iteration, and composing small functions.',
   'Fungsi sebagai nilai, closure, map, filter, dan reduce, rangkaian method, generator dan iterasi malas, serta menyusun fungsi-fungsi kecil.'),
  35, [
  M('''
  ## Functions are values

  A function can be stored, passed and returned like any value. Functions that take or return functions are **higher-order**; `sort`, `map` and `setTimeout` are examples you already used.
  ''', '''
  ## Fungsi adalah nilai

  Fungsi bisa disimpan, dioper, dan dikembalikan seperti nilai lainnya. Fungsi yang menerima atau mengembalikan fungsi disebut **higher-order**; `sort`, `map`, dan `setTimeout` adalah contoh yang sudah kamu pakai.
  '''),
  R('''
  const shout = (s) => s.toUpperCase() + "!";
  const whisper = (s) => s.toLowerCase() + "...";
  const styles = { loud: shout, quiet: whisper };
  for (const [name, style] of Object.entries(styles)) console.log(name, style("Hello"));
  const twice = (f) => (x) => f(f(x));
  const addThree = (x) => x + 3;
  console.log(twice(addThree)(10), twice(shout)("hi"));
  '''),
  M('''
  ## Closures

  An inner function remembers the variables of the call that created it, even after that call returned. Each call creates a separate set of variables.
  ''', '''
  ## Closure

  Fungsi di dalam mengingat variabel dari panggilan yang membuatnya, bahkan setelah panggilan itu selesai. Setiap panggilan membuat himpunan variabel yang terpisah.
  '''),
  R('''
  function makeCounter(step = 1) {
    let count = 0;
    return () => (count += step);
  }
  const byOne = makeCounter();
  const byTen = makeCounter(10);
  console.log(byOne(), byOne(), byOne(), byTen(), byTen(), byOne());
  const callbacks = [];
  for (var i = 0; i < 3; i++) callbacks.push(() => i);
  const fixed = [];
  for (let j = 0; j < 3; j++) fixed.push(() => j);
  console.log(callbacks.map((f) => f()), fixed.map((f) => f()));
  '''),
  M('''
  The `var` loop has one shared `i`, so every callback sees its final value 3; `let` gives each round its own binding.

  ## map, filter, reduce

  `map` transforms every item, `filter` keeps the items that pass a test, and `reduce` folds the array into one value. They return new arrays and chain naturally.
  ''', '''
  Loop `var` hanya punya satu `i` bersama, sehingga setiap callback melihat nilai akhirnya 3; `let` memberi setiap putaran ikatannya sendiri.

  ## map, filter, reduce

  `map` mengubah setiap item, `filter` menyimpan item yang lolos uji, dan `reduce` melipat array menjadi satu nilai. Semuanya mengembalikan array baru dan mudah dirangkai.
  '''),
  R(('''
  const orders = [
    { item: "tea", price: 4500, qty: 3 },
    { item: "rice", price: 72000, qty: 1 },
    { item: "eggs", price: 2500, qty: 12 },
    { item: "salt", price: 3000, qty: 0 },
  ];
  const lines = orders
    .filter((o) => o.qty > 0)
    .map((o) => ({ ...o, total: o.price * o.qty }))
    .toSorted((a, b) => b.total - a.total);
  console.log(lines.map((o) => `${o.item}: ${o.total}`));
  const grand = lines.reduce((sum, o) => sum + o.total, 0);
  const byFirstLetter = orders.reduce((acc, o) => ({ ...acc, [o.item[0]]: (acc[o.item[0]] ?? 0) + 1 }), {});
  console.log(grand, byFirstLetter);
  ''', '''
  const orders = [
    { item: "teh", price: 4500, qty: 3 },
    { item: "beras", price: 72000, qty: 1 },
    { item: "telur", price: 2500, qty: 12 },
    { item: "garam", price: 3000, qty: 0 },
  ];
  const lines = orders
    .filter((o) => o.qty > 0)
    .map((o) => ({ ...o, total: o.price * o.qty }))
    .toSorted((a, b) => b.total - a.total);
  console.log(lines.map((o) => `${o.item}: ${o.total}`));
  const grand = lines.reduce((sum, o) => sum + o.total, 0);
  const byFirstLetter = orders.reduce((acc, o) => ({ ...acc, [o.item[0]]: (acc[o.item[0]] ?? 0) + 1 }), {});
  console.log(grand, byFirstLetter);
  ''')),
  M('''
  Each step creates a whole new array. That is fine for most data; for huge or endless sequences, generators process one item at a time.

  ## Generators and lazy pipelines

  A function declared with `function*` is a **generator**: calling it returns an iterator, and the body runs only as far as the next `yield` each time a value is requested. Chained generators form a lazy pipeline.
  ''', '''
  Setiap langkah membuat array baru. Itu wajar untuk sebagian besar data; untuk urutan yang sangat besar atau tanpa akhir, generator memproses satu item setiap kali.

  ## Generator dan pipeline malas

  Fungsi yang dideklarasikan dengan `function*` adalah **generator**: memanggilnya mengembalikan iterator, dan isinya hanya berjalan sampai `yield` berikutnya setiap kali sebuah nilai diminta. Generator yang dirangkai membentuk pipeline malas.
  '''),
  D('pipeline'),
  R('''
  function* naturals() {
    let n = 1;
    while (true) yield n++;
  }
  function* filter(it, test) {
    for (const x of it) if (test(x)) yield x;
  }
  function* map(it, f) {
    for (const x of it) yield f(x);
  }
  function* take(it, count) {
    if (count <= 0) return;
    for (const x of it) {
      yield x;
      if (--count === 0) return;
    }
  }
  const evenSquares = take(map(filter(naturals(), (n) => n % 2 === 0), (n) => n * n), 5);
  console.log([...evenSquares]);
  console.log([...evenSquares]);
  const gen = naturals();
  console.log(gen.next(), gen.next().value);
  '''),
  M('''
  `naturals()` is infinite, yet the pipeline computes only five values. A generator is used up after one pass: the second spread gives an empty array. (Recent engines also have iterator helpers: `naturals().filter(...).map(...).take(5)`.)

  ## Composing small functions

  Small pure functions (same input, same output, no side effects) can be combined into bigger ones. A `pipe` helper applies functions from left to right.
  ''', '''
  `naturals()` tidak berujung, tetapi pipeline-nya hanya menghitung lima nilai. Generator habis setelah satu kali jalan: spread kedua menghasilkan array kosong. (Mesin terbaru juga punya iterator helper: `naturals().filter(...).map(...).take(5)`.)

  ## Menyusun fungsi-fungsi kecil

  Fungsi murni yang kecil (input sama, output sama, tanpa efek samping) bisa digabung menjadi fungsi yang lebih besar. Fungsi bantu `pipe` menerapkan fungsi dari kiri ke kanan.
  '''),
  R('''
  const pipe = (...fns) => (x) => fns.reduce((acc, f) => f(acc), x);
  const trim = (s) => s.trim();
  const lower = (s) => s.toLowerCase();
  const dashes = (s) => s.replace(/[^a-z0-9]+/g, "-");
  const tidyEnds = (s) => s.replace(/^-+|-+$/g, "");
  const slugify = pipe(trim, lower, dashes, tidyEnds);
  console.log(slugify("  Learn JavaScript in 2026!  "));
  function memoize(f) {
    const cache = new Map();
    return (n) => {
      if (!cache.has(n)) cache.set(n, f(n));
      return cache.get(n);
    };
  }
  let calls = 0;
  const fib = memoize((n) => (calls++, n < 2 ? n : fib(n - 1) + fib(n - 2)));
  console.log(fib(70), "with", calls, "calls");
  '''),
], [
  Q(('What does `[1, 2, 3].map((x) => x * 2)` return?', 'Apa hasil `[1, 2, 3].map((x) => x * 2)`?'),
    [('`12`', '`12`'), ('`[2, 4, 6]`', '`[2, 4, 6]`'), ('`undefined`', '`undefined`')], 1,
    ('`map` returns a new array with each item transformed.', '`map` mengembalikan array baru dengan setiap item diubah.')),
  Q(('Why do callbacks created in `for (var i …)` all see 3?', 'Mengapa callback yang dibuat di `for (var i …)` semuanya melihat 3?'),
    [('`var` has one binding for the whole loop', '`var` hanya punya satu ikatan untuk seluruh loop'), ('Callbacks copy the value', 'Callback menyalin nilainya'), ('It is random', 'Acak')], 0,
    ('Closures capture variables, not values; `let` creates a fresh binding per round.', 'Closure menangkap variabel, bukan nilai; `let` membuat ikatan baru di setiap putaran.')),
  Q(('What does `reduce((a, b) => a + b, 0)` do on an empty array?', 'Apa yang dilakukan `reduce((a, b) => a + b, 0)` pada array kosong?'),
    [('Returns 0, the initial value', 'Mengembalikan 0, nilai awalnya'), ('Throws a `TypeError`', 'Melempar `TypeError`'), ('Returns `undefined`', 'Mengembalikan `undefined`')], 0,
    ('Without the initial value, `reduce` on an empty array throws.', 'Tanpa nilai awal, `reduce` pada array kosong melempar error.')),
  Q(('When does the body of a generator run?', 'Kapan isi sebuah generator dijalankan?'),
    [('Immediately when called', 'Langsung saat dipanggil'), ('Step by step, as values are requested', 'Selangkah demi selangkah, saat nilai diminta'), ('Only once at load time', 'Hanya sekali saat dimuat')], 1,
    ('Each `next()` resumes it until the following `yield`.', 'Setiap `next()` melanjutkannya sampai `yield` berikutnya.')),
])
