import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'typescript'

lesson(L, 'memory', ('Memory, references and mutability', 'Memori, referensi, dan mutabilitas'),
  ('Values versus references, shared objects, shallow and deep copies, readonly and as const, immutable updates, and what the garbage collector does.',
   'Nilai versus referensi, objek yang dipakai bersama, salinan dangkal dan dalam, readonly dan as const, pembaruan imutabel, dan apa yang dilakukan garbage collector.'),
  25, [
  M('''
  ## Values and references

  Numbers, strings, booleans, `null` and `undefined` are **primitives**: copying one copies the value. Objects, arrays, maps and class instances live in the **heap**, and a variable holds a **reference** to them. Assigning or passing an object copies the reference, so both names reach the same object.
  ''', '''
  ## Nilai dan referensi

  Number, string, boolean, `null`, dan `undefined` adalah **primitif**: menyalinnya berarti menyalin nilainya. Objek, array, map, dan instance class berada di **heap**, dan variabel menyimpan **referensi** ke sana. Memberikan atau mengoper objek menyalin referensinya, sehingga kedua nama menjangkau objek yang sama.
  '''),
  D('names-objects'),
  R('''
  let a = 5;
  let b = a;
  b++;
  console.log(a, b);

  const cart: string[] = ["tea"];
  const same = cart;
  same.push("cake");
  console.log(cart, cart === same);

  function addRice(list: string[]): void {
    list.push("rice");   // changes the caller's array
  }
  addRice(cart);
  console.log(cart);

  const x = [1, 2];
  const y = [1, 2];
  console.log(x === y, x === x, JSON.stringify(x) === JSON.stringify(y));
  '''),
  M('''
  `===` on objects compares references, not contents: two separate arrays with the same items are not `===`.

  ## Shallow and deep copies

  Spread (`[...arr]`, `{ ...obj }`) makes a **shallow** copy: a new outer container whose nested objects are still shared. `structuredClone` makes a **deep** copy of plain data (it does not copy functions or class methods).
  ''', '''
  `===` pada objek membandingkan referensi, bukan isi: dua array terpisah dengan item yang sama tidak `===`.

  ## Salinan dangkal dan dalam

  Spread (`[...arr]`, `{ ...obj }`) membuat salinan **dangkal**: wadah luar yang baru, sementara objek bersarangnya tetap dipakai bersama. `structuredClone` membuat salinan **dalam** dari data biasa (tidak menyalin fungsi atau method class).
  '''),
  D('shallow-copy'),
  R('''
  type User = { name: string; tags: string[] };
  const original: User = { name: "Ana", tags: ["admin"] };
  const shallow = { ...original };
  const deep = structuredClone(original);

  shallow.name = "Budi";        // own property: only the copy changes
  shallow.tags.push("editor");  // shared array: the original changes too
  deep.tags.push("viewer");
  console.log(original);
  console.log(shallow);
  console.log(deep);
  '''),
  M('''
  ## readonly and as const

  Types can forbid mutation: `readonly` properties, `readonly T[]` and `Readonly<T>`. `as const` turns a literal into a deeply readonly value with literal types. These checks happen at compile time only; at run time, `Object.freeze` prevents changes (shallowly).
  ''', '''
  ## readonly dan as const

  Tipe bisa melarang perubahan: properti `readonly`, `readonly T[]`, dan `Readonly<T>`. `as const` mengubah literal menjadi nilai readonly sampai ke dalam dengan tipe literal. Pemeriksaan ini hanya terjadi saat kompilasi; saat berjalan, `Object.freeze` mencegah perubahan (secara dangkal).
  '''),
  R('''
  const LEVELS = ["beginner", "intermediate", "advanced"] as const;
  type Level = (typeof LEVELS)[number];   // "beginner" | "intermediate" | "advanced"

  const config = { theme: "dark", sizes: [12, 14] } as const;
  const level: Level = LEVELS[1];
  console.log(level, config.theme, LEVELS.length);

  const frozen = Object.freeze({ count: 1, items: [1] });
  frozen.items.push(2);            // allowed: freeze is shallow
  console.log(frozen);
  '''),
  R('''
  const config = { theme: "dark", sizes: [12, 14] } as const;
  config.theme = "light";
  config.sizes.push(16);
  '''),
  M('''
  `(typeof LEVELS)[number]` turns the array of literals into a union type, so the list and the type stay in sync.

  ## Immutable updates

  Instead of changing shared objects, build new ones: spread the object and replace what changed, and use `map`, `filter`, `toSorted`, `with` and `toSpliced` for arrays. Code that receives a value can then rely on it not changing underneath it. React state, Redux and many libraries work this way.
  ''', '''
  `(typeof LEVELS)[number]` mengubah array berisi literal menjadi union type, sehingga daftar dan tipenya tetap selaras.

  ## Pembaruan imutabel

  Alih-alih mengubah objek yang dipakai bersama, bangun objek baru: sebar objeknya dan ganti bagian yang berubah, dan pakai `map`, `filter`, `toSorted`, `with`, dan `toSpliced` untuk array. Kode yang menerima sebuah nilai jadi bisa mengandalkan bahwa nilai itu tidak berubah diam-diam. State React, Redux, dan banyak pustaka bekerja dengan cara ini.
  '''),
  R('''
  type Todo = Readonly<{ id: number; title: string; done: boolean }>;
  const todos: readonly Todo[] = [
    { id: 1, title: "Buy rice", done: false },
    { id: 2, title: "Call grandma", done: false },
  ];

  const finished = todos.map((t) => (t.id === 2 ? { ...t, done: true } : t));
  const renamed = todos.with(0, { ...todos[0], title: "Buy rice and eggs" });
  const without = todos.toSpliced(0, 1);
  console.log(todos.map((t) => `${t.id}:${t.done}`), finished.map((t) => `${t.id}:${t.done}`));
  console.log(renamed[0].title, without.length, todos.length, finished[0] === todos[0]);
  '''),
  M('''
  `finished[0] === todos[0]` is `true`: unchanged items are reused, not copied, which keeps updates cheap.

  ## Garbage collection

  You never free memory yourself. The engine's **garbage collector** finds objects no longer reachable from your variables and reclaims them. Leaks happen when references stay reachable by accident: a growing cache, a forgotten timer or event listener, a closure holding a large object. `WeakMap` and `WeakSet` hold keys without keeping them alive.
  ''', '''
  `finished[0] === todos[0]` bernilai `true`: item yang tidak berubah dipakai ulang, bukan disalin, sehingga pembaruan tetap murah.

  ## Garbage collection

  Kamu tidak pernah membebaskan memori sendiri. **Garbage collector** milik mesin menemukan objek yang tidak lagi terjangkau dari variabel-variabelmu dan mengambil kembali memorinya. Kebocoran terjadi ketika referensi tanpa sengaja tetap terjangkau: cache yang terus membesar, timer atau event listener yang terlupa, closure yang memegang objek besar. `WeakMap` dan `WeakSet` menyimpan kunci tanpa membuatnya tetap hidup.
  '''),
  R('''
  const metadata = new WeakMap<object, { seen: number }>();
  function visit(obj: object): number {
    const entry = metadata.get(obj) ?? { seen: 0 };
    entry.seen++;
    metadata.set(obj, entry);
    return entry.seen;
  }
  let page: { url: string } | null = { url: "/home" };
  visit(page);
  console.log(visit(page));
  page = null;   // the WeakMap entry can now be collected with the object
  console.log("released");
  '''),
], [
  Q(('After `const b = a; b.push(1)` with `a` an array, what happened to `a`?', 'Setelah `const b = a; b.push(1)` dengan `a` sebuah array, apa yang terjadi pada `a`?'),
    [('Nothing', 'Tidak ada'), ('It has the new element: both names reference one array', 'Ia punya elemen baru: kedua nama merujuk satu array'), ('An error', 'Error')], 1,
    ('Assignment copies the reference.', 'Penugasan menyalin referensinya.')),
  Q(('What does `{ ...obj }` copy?', 'Apa yang disalin `{ ...obj }`?'),
    [('Everything, deeply', 'Semuanya, sampai ke dalam'), ('Only the top level; nested objects are shared', 'Hanya tingkat teratas; objek bersarang dipakai bersama'), ('Nothing, it is a reference', 'Tidak ada, itu referensi')], 1,
    ('Use `structuredClone` for a deep copy.', 'Pakai `structuredClone` untuk salinan dalam.')),
  Q(('When is `readonly` enforced?', 'Kapan `readonly` ditegakkan?'),
    [('At compile time only', 'Hanya saat kompilasi'), ('At run time only', 'Hanya saat berjalan'), ('Both', 'Keduanya')], 0,
    ('`Object.freeze` is the run-time counterpart.', '`Object.freeze` adalah padanannya saat berjalan.')),
  Q(('What does `todos.with(0, x)` return?', 'Apa yang dikembalikan `todos.with(0, x)`?'),
    [('Nothing; it changes `todos`', 'Tidak ada; ia mengubah `todos`'), ('A new array with element 0 replaced', 'Array baru dengan elemen 0 diganti'), ('A boolean', 'Sebuah boolean')], 1,
    ('It is the non-mutating version of `todos[0] = x`.', 'Ia versi tanpa-mengubah dari `todos[0] = x`.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('The event loop, Promise<T>, async and await, running work concurrently with Promise.all, allSettled and race, timeouts with AbortController, and Web Workers.',
   'Event loop, Promise<T>, async dan await, menjalankan pekerjaan secara konkuren dengan Promise.all, allSettled, dan race, timeout dengan AbortController, serta Web Worker.'),
  30, [
  M('''
  ## One thread, an event loop

  JavaScript runs your code on one thread. Slow operations (network, timers, files) do not block it: they are started, and a callback runs later when the result is ready. The **event loop** picks the next waiting callback whenever the current code finishes. Promise callbacks (**microtasks**) run before timers and I/O (**tasks**).
  ''', '''
  ## Satu thread, sebuah event loop

  JavaScript menjalankan kodemu di satu thread. Operasi yang lambat (jaringan, timer, file) tidak memblokirnya: operasi itu dimulai, lalu sebuah callback berjalan nanti ketika hasilnya siap. **Event loop** memilih callback berikutnya yang menunggu setiap kali kode saat ini selesai. Callback promise (**microtask**) berjalan sebelum timer dan I/O (**task**).
  '''),
  D('event-loop'),
  R('''
  console.log("1 start");
  setTimeout(() => console.log("4 timer"), 0);
  Promise.resolve().then(() => console.log("3 microtask"));
  console.log("2 end of script");
  '''),
  M('''
  ## Promise<T>, async and await

  A `Promise<T>` is a value that will be a `T` later (or fail). An `async` function always returns a promise: `async function f(): Promise<number>`. `await` pauses that function until the promise settles and gives you the `T`; other code runs meanwhile. Errors from awaited promises are thrown at the `await`, so `try`/`catch` works as usual.
  ''', '''
  ## Promise<T>, async, dan await

  `Promise<T>` adalah nilai yang nanti akan menjadi `T` (atau gagal). Fungsi `async` selalu mengembalikan promise: `async function f(): Promise<number>`. `await` menjeda fungsi itu sampai promise-nya selesai dan memberimu `T`; kode lain berjalan sementara itu. Error dari promise yang di-await dilempar di titik `await`, jadi `try`/`catch` bekerja seperti biasa.
  '''),
  R('''
  const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

  type User = { id: number; name: string };
  async function fetchUser(id: number): Promise<User> {
    await sleep(50);
    if (id <= 0) throw new Error(`no user ${id}`);
    return { id, name: ["", "Ana", "Budi", "Cici"][id] ?? `user${id}` };
  }

  const user = await fetchUser(1);
  console.log(user.name.toUpperCase());
  try {
    await fetchUser(0);
  } catch (e) {
    console.log("failed:", e instanceof Error ? e.message : e);
  }
  '''),
  M('''
  Top-level `await` works here and in ES modules; in older setups wrap the code in an `async function main()`.

  ## Running work concurrently

  Awaiting one call after another runs them in sequence. To run them at the same time, start them all and wait for the group:

  - `Promise.all` waits for all and gives a typed tuple or array of results; it rejects as soon as one fails.
  - `Promise.allSettled` waits for all and reports each outcome, success or failure.
  - `Promise.race` settles with the first to finish; `Promise.any` with the first to succeed.
  ''', '''
  `await` di tingkat atas bekerja di sini dan di modul ES; di susunan yang lebih lama, bungkus kodenya dalam `async function main()`.

  ## Menjalankan pekerjaan secara konkuren

  Melakukan await satu panggilan demi satu panggilan menjalankannya berurutan. Untuk menjalankannya bersamaan, mulai semuanya lalu tunggu kelompoknya:

  - `Promise.all` menunggu semuanya dan memberi tuple atau array hasil yang bertipe; ia ditolak begitu salah satunya gagal.
  - `Promise.allSettled` menunggu semuanya dan melaporkan setiap hasil, berhasil atau gagal.
  - `Promise.race` selesai dengan yang pertama selesai; `Promise.any` dengan yang pertama berhasil.
  '''),
  R('''
  const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
  async function task<T>(name: string, ms: number, value: T): Promise<T> {
    await sleep(ms);
    console.log(`  ${name} finished`);
    return value;
  }

  let t = Date.now();
  await task("a", 100, 1);
  await task("b", 100, 2);
  console.log("sequential ms ≥ 200:", Date.now() - t >= 200);

  t = Date.now();
  const [count, label] = await Promise.all([task("c", 100, 3), task("d", 100, "four")]);
  console.log("concurrent ms < 200:", Date.now() - t < 200, count + 1, label.toUpperCase());

  const outcomes = await Promise.allSettled([task("e", 10, "ok"), Promise.reject(new Error("boom"))]);
  for (const o of outcomes) console.log(o.status === "fulfilled" ? o.value : `rejected: ${(o.reason as Error).message}`);
  '''),
  M('''
  The tuple `[count, label]` keeps each position's own type (`number` and `string`).

  ## Timeouts and cancellation

  An `AbortController` produces a **signal** that long-running work can watch; `AbortSignal.timeout(ms)` aborts automatically. `fetch` accepts `{ signal }`, and your own functions can too. Racing a promise against a timer is the other common pattern.
  ''', '''
  Tuple `[count, label]` mempertahankan tipe masing-masing posisi (`number` dan `string`).

  ## Timeout dan pembatalan

  `AbortController` menghasilkan **signal** yang bisa dipantau pekerjaan yang berjalan lama; `AbortSignal.timeout(ms)` membatalkan secara otomatis. `fetch` menerima `{ signal }`, begitu juga fungsi buatanmu sendiri. Mengadu promise dengan timer adalah pola umum lainnya.
  '''),
  R('''
  const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

  function withTimeout<T>(work: Promise<T>, ms: number): Promise<T> {
    let timer: number | undefined;
    const timeout = new Promise<never>((_, reject) => {
      timer = setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms);
    });
    return Promise.race([work, timeout]).finally(() => clearTimeout(timer));
  }

  async function countSlowly(signal: AbortSignal): Promise<number> {
    let n = 0;
    while (!signal.aborted && n < 100) {
      await sleep(20);
      n++;
    }
    return n;
  }

  console.log(await withTimeout(sleep(30).then(() => "fast enough"), 200));
  try {
    await withTimeout(sleep(300), 50);
  } catch (e) {
    console.log((e as Error).message);
  }
  const controller = new AbortController();
  setTimeout(() => controller.abort(), 110);
  const counted = await countSlowly(controller.signal);
  console.log("stopped early:", counted < 100);
  '''),
  M('''
  `new Promise<never>` says this promise never resolves with a value (it can only reject), so `Promise.race` still has type `Promise<T>`.

  ## Real parallelism: workers

  `async` code shares one thread, so a long calculation still blocks everything. For CPU-heavy work, start a **Web Worker** (browsers, Deno, Bun) or a `worker_threads` Worker (Node.js): a separate thread with its own memory that talks through messages. This very page runs your code in a Web Worker so the editor stays responsive.
  ''', '''
  `new Promise<never>` menyatakan bahwa promise ini tidak pernah selesai dengan sebuah nilai (ia hanya bisa ditolak), sehingga `Promise.race` tetap bertipe `Promise<T>`.

  ## Paralelisme sungguhan: worker

  Kode `async` berbagi satu thread, jadi perhitungan panjang tetap memblokir semuanya. Untuk pekerjaan berat di CPU, jalankan **Web Worker** (browser, Deno, Bun) atau Worker dari `worker_threads` (Node.js): thread terpisah dengan memorinya sendiri yang berkomunikasi lewat pesan. Halaman ini sendiri menjalankan kodemu di dalam Web Worker agar editornya tetap responsif.
  '''),
  S('''
  // main.ts (browser)
  const worker = new Worker(new URL("./primes.worker.ts", import.meta.url), { type: "module" });
  worker.onmessage = (e: MessageEvent<number>) => console.log("primes below 10 million:", e.data);
  worker.postMessage(10_000_000);

  // primes.worker.ts
  self.onmessage = (e: MessageEvent<number>) => {
    const limit = e.data;
    const sieve = new Uint8Array(limit);
    let count = 0;
    for (let i = 2; i < limit; i++) {
      if (sieve[i]) continue;
      count++;
      for (let j = i * i; j < limit; j += i) sieve[j] = 1;
    }
    self.postMessage(count);
  };
  '''),
], [
  Q(('What runs first: a resolved promise’s `.then` callback or a 0 ms timer?', 'Mana yang berjalan lebih dulu: callback `.then` dari promise yang sudah resolved atau timer 0 ms?'),
    [('The timer', 'Timer-nya'), ('The promise callback (a microtask)', 'Callback promise (microtask)'), ('It is random', 'Acak')], 1,
    ('Microtasks run before the next task.', 'Microtask berjalan sebelum task berikutnya.')),
  Q(('What does an `async` function with return type `number` need to declare?', 'Apa yang perlu dideklarasikan fungsi `async` yang mengembalikan angka?'),
    [('`: number`', '`: number`'), ('`: Promise<number>`', '`: Promise<number>`'), ('`: async number`', '`: async number`')], 1,
    ('An async function always returns a promise.', 'Fungsi async selalu mengembalikan promise.')),
  Q(('Which waits for all promises and reports failures without rejecting?', 'Mana yang menunggu semua promise dan melaporkan kegagalan tanpa ditolak?'),
    [('`Promise.all`', '`Promise.all`'), ('`Promise.allSettled`', '`Promise.allSettled`'), ('`Promise.race`', '`Promise.race`')], 1,
    ('Each outcome has `status` "fulfilled" or "rejected".', 'Setiap hasil punya `status` "fulfilled" atau "rejected".')),
  Q(('How do you keep a heavy calculation from freezing a web page?', 'Bagaimana menjaga perhitungan berat agar tidak membekukan halaman web?'),
    [('Mark it `async`', 'Tandai dengan `async`'), ('Run it in a Web Worker', 'Jalankan di Web Worker'), ('Wrap it in `setTimeout(…, 0)`', 'Bungkus dengan `setTimeout(…, 0)`')], 1,
    ('async code still runs on the main thread.', 'Kode async tetap berjalan di thread utama.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('What the type checker already proves, writing tests with node:test and Vitest, testing type-level behaviour, and debugging with logs and the debugger.',
   'Apa yang sudah dibuktikan pemeriksa tipe, menulis tes dengan node:test dan Vitest, menguji perilaku di tingkat tipe, serta debugging dengan log dan debugger.'),
  25, [
  M('''
  ## Types are tests you do not have to write

  The checker proves a whole class of facts for every possible input: no method is called on `undefined`, every `switch` handles every case, every call passes the right kinds of values. Tests are still needed for **behaviour**: does the function compute the right answer? Together they cover far more than either alone.
  ''', '''
  ## Tipe adalah tes yang tidak perlu kamu tulis

  Pemeriksa membuktikan sekelompok fakta untuk setiap kemungkinan input: tidak ada method yang dipanggil pada `undefined`, setiap `switch` menangani setiap case, setiap pemanggilan mengoper jenis nilai yang tepat. Tes tetap dibutuhkan untuk **perilaku**: apakah fungsinya menghitung jawaban yang benar? Bersama-sama keduanya mencakup jauh lebih banyak daripada salah satunya saja.
  '''),
  M('''
  ## A test, by hand

  A test calls the code with a known input and compares the result with the expected output. The tiny helper below is what every test framework does at its core: run named cases, compare, and report failures without stopping at the first one.
  ''', '''
  ## Tes, dengan tangan

  Tes memanggil kode dengan input yang diketahui dan membandingkan hasilnya dengan output yang diharapkan. Helper kecil di bawah adalah inti dari setiap framework tes: menjalankan kasus bernama, membandingkan, dan melaporkan kegagalan tanpa berhenti di kegagalan pertama.
  '''),
  R('''
  function slugify(title: string): string {
    return title.toLowerCase().trim().replace(/[^a-z0-9]+/g, "-");
  }

  const results: string[] = [];
  function test(name: string, actual: unknown, expected: unknown): void {
    const ok = JSON.stringify(actual) === JSON.stringify(expected);
    results.push(`${ok ? "pass" : "FAIL"} ${name}${ok ? "" : `: expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`}`);
  }

  test("simple", slugify("Hello World"), "hello-world");
  test("punctuation", slugify("TypeScript: 2026!"), "typescript-2026");
  test("spaces", slugify("  a  b  "), "a-b");
  console.log(results.join("\\n"));
  '''),
  M('''
  One case fails: punctuation at the end leaves a trailing `-`. Tests found an edge case the happy path hid. The fix is one more replacement, `.replace(/^-+|-+$/g, "")`; add it and run again.

  ## Real test runners

  In a project you use a runner that finds test files, runs them and reports results:

  - **Vitest**: the usual choice with Vite; Jest-compatible `describe`, `it`, `expect`, runs `.ts` directly.
  - **node:test**: built into Node.js, no install; run with `node --test`.
  - **Jest**: long-established, needs a transform (`ts-jest` or SWC) for TypeScript.
  ''', '''
  Satu kasus gagal: tanda baca di akhir meninggalkan `-` di belakang. Tes menemukan kasus tepian yang tersembunyi di jalur normal. Perbaikannya satu penggantian lagi, `.replace(/^-+|-+$/g, "")`; tambahkan lalu jalankan lagi.

  ## Test runner sungguhan

  Dalam sebuah proyek kamu memakai runner yang menemukan file tes, menjalankannya, dan melaporkan hasilnya:

  - **Vitest**: pilihan biasa bersama Vite; `describe`, `it`, `expect` yang kompatibel dengan Jest, menjalankan `.ts` langsung.
  - **node:test**: bawaan Node.js, tanpa instalasi; jalankan dengan `node --test`.
  - **Jest**: sudah lama dipakai, butuh transformasi (`ts-jest` atau SWC) untuk TypeScript.
  '''),
  S('''
  // slugify.test.ts (Vitest)
  import { describe, expect, it } from "vitest";
  import { slugify } from "./slugify";

  describe("slugify", () => {
    it("joins words with dashes", () => {
      expect(slugify("Hello World")).toBe("hello-world");
    });
    it.each([
      ["TypeScript: 2026!", "typescript-2026"],
      ["  a  b  ", "a-b"],
    ])("cleans %j", (input, expected) => {
      expect(slugify(input)).toBe(expected);
    });
    it("rejects nothing, returns empty for symbols only", () => {
      expect(slugify("!!!")).toBe("");
    });
  });
  '''),
  M('''
  Run it with `npx vitest`. Note the tests do not need type annotations: `input` and `expected` are inferred from the table.

  ## Testing types

  Sometimes the types themselves are the product (a library's API). Vitest's `expectTypeOf` and the `@ts-expect-error` comment check them: `@ts-expect-error` makes compilation fail if the next line does **not** have an error, which proves that wrong usage is rejected.
  ''', '''
  Jalankan dengan `npx vitest`. Perhatikan bahwa tesnya tidak butuh anotasi tipe: `input` dan `expected` disimpulkan dari tabelnya.

  ## Menguji tipe

  Kadang tipe itu sendiri adalah produknya (API sebuah pustaka). `expectTypeOf` dari Vitest dan komentar `@ts-expect-error` memeriksanya: `@ts-expect-error` membuat kompilasi gagal jika baris berikutnya **tidak** punya error, yang membuktikan bahwa pemakaian yang salah ditolak.
  '''),
  R('''
  type Money = number & { readonly __brand: "Money" };
  const money = (n: number) => n as Money;
  function addTax(m: Money): Money {
    return money(Math.round(m * 1.11));
  }

  console.log(addTax(money(10_000)));
  // @ts-expect-error: a plain number is not Money
  addTax(10_000);
  console.log("wrong usage is rejected, as intended");
  '''),
  M('''
  `Money` is a **branded type**: at run time just a number, but the checker keeps it apart from other numbers, so you cannot pass a raw amount by mistake. Remove the `@ts-expect-error` line and see the error it was expecting.

  ## Debugging

  - `console.log` with labels, or `console.table` for arrays of objects.
  - `debugger;` pauses execution when developer tools are open (browser, or Node with `--inspect`).
  - VS Code debugs TypeScript directly with **source maps** (`"sourceMap": true`), so breakpoints sit on your `.ts` lines.
  - Read the type: hover over a name in the editor to see what the checker thinks it is. A surprising type is often the bug.
  ''', '''
  `Money` adalah **branded type**: saat berjalan hanya angka, tetapi pemeriksa memisahkannya dari angka lain, sehingga kamu tidak bisa mengoper nominal mentah secara tidak sengaja. Hapus baris `@ts-expect-error` dan lihat error yang memang diharapkannya.

  ## Debugging

  - `console.log` dengan label, atau `console.table` untuk array berisi objek.
  - `debugger;` menjeda eksekusi ketika developer tools terbuka (browser, atau Node dengan `--inspect`).
  - VS Code men-debug TypeScript secara langsung dengan **source map** (`"sourceMap": true`), sehingga breakpoint berada di baris `.ts` milikmu.
  - Baca tipenya: arahkan kursor ke sebuah nama di editor untuk melihat apa anggapan pemeriksa tentangnya. Tipe yang mengejutkan sering kali adalah bug-nya.
  '''),
], [
  Q(('What do tests check that the type checker cannot?', 'Apa yang diperiksa tes tetapi tidak bisa diperiksa pemeriksa tipe?'),
    [('That methods exist', 'Bahwa method-nya ada'), ('That the function computes the right values', 'Bahwa fungsinya menghitung nilai yang benar'), ('That parameters have types', 'Bahwa parameter punya tipe')], 1,
    ('Types prove consistency, not correctness of results.', 'Tipe membuktikan konsistensi, bukan kebenaran hasil.')),
  Q(('What does `// @ts-expect-error` do?', 'Apa yang dilakukan `// @ts-expect-error`?'),
    [('Hides any error on the next line, forever', 'Menyembunyikan error apa pun di baris berikutnya, selamanya'), ('Requires the next line to have a type error; compilation fails if it does not', 'Mewajibkan baris berikutnya punya error tipe; kompilasi gagal jika tidak'), ('Throws at run time', 'Melempar error saat berjalan')], 1,
    ('Unlike `@ts-ignore`, it reports when it becomes unnecessary.', 'Tidak seperti `@ts-ignore`, ia melapor ketika tidak lagi dibutuhkan.')),
  Q(('Which runner is built into Node.js?', 'Runner mana yang bawaan Node.js?'),
    [('Vitest', 'Vitest'), ('node:test', 'node:test'), ('Jest', 'Jest')], 1,
    ('Run it with `node --test`.', 'Jalankan dengan `node --test`.')),
  Q(('What does a branded type like `Money` add at run time?', 'Apa yang ditambahkan branded type seperti `Money` saat berjalan?'),
    [('A hidden property', 'Properti tersembunyi'), ('Nothing; it is still a number', 'Tidak ada; tetap angka'), ('A class wrapper', 'Pembungkus class')], 1,
    ('The brand exists only for the checker.', 'Brand-nya hanya ada untuk pemeriksa.')),
])

lesson(L, 'idioms', ('Idioms and good style', 'Idiom dan gaya penulisan yang baik'),
  ('Letting inference work, unions over enums, satisfies, discriminated unions for state, avoiding any and casts, and the tools that keep a codebase consistent.',
   'Membiarkan inferensi bekerja, union alih-alih enum, satisfies, discriminated union untuk state, menghindari any dan cast, serta alat yang menjaga basis kode tetap konsisten.'),
  25, [
  M('''
  ## Annotate the edges, infer the middle

  Write types where values enter and leave: function parameters, exported functions' return types, data from outside. Inside a function, let inference work: `const total = items.reduce(...)` needs no annotation, and extra annotations only add noise to keep in sync.
  ''', '''
  ## Beri anotasi di tepi, simpulkan di tengah

  Tulis tipe di tempat nilai masuk dan keluar: parameter fungsi, tipe kembali fungsi yang diekspor, data dari luar. Di dalam fungsi, biarkan inferensi bekerja: `const total = items.reduce(...)` tidak butuh anotasi, dan anotasi tambahan hanya menambah keramaian yang harus dijaga keselarasannya.
  '''),
  M('''
  ## Union types instead of enums

  `enum` is one of the few TypeScript features that generates JavaScript code, and numeric enums accept any number. A union of string literals gives the same safety, autocompletion and exhaustiveness checks with zero run-time cost; an `as const` object adds named constants when you want them.
  ''', '''
  ## Union type alih-alih enum

  `enum` adalah salah satu dari sedikit fitur TypeScript yang menghasilkan kode JavaScript, dan enum numerik menerima angka apa pun. Union dari literal string memberi keamanan, pelengkapan otomatis, dan pemeriksaan kelengkapan yang sama tanpa biaya saat berjalan; objek `as const` menambahkan konstanta bernama jika kamu menginginkannya.
  '''),
  R('''
  const Status = { Draft: "draft", Live: "live", Archived: "archived" } as const;
  type Status = (typeof Status)[keyof typeof Status];   // "draft" | "live" | "archived"

  function badge(s: Status): string {
    return s === Status.Live ? "🟢 live" : s;
  }
  console.log(badge(Status.Live), badge("draft"), Object.values(Status));
  '''),
  M('''
  ## satisfies

  `value satisfies Type` checks that a value fits a type **without** widening it to that type. You keep the precise inferred type (exact keys, literal values) and still get the check: misspelt keys and wrong values are caught.
  ''', '''
  ## satisfies

  `nilai satisfies Tipe` memeriksa bahwa sebuah nilai cocok dengan suatu tipe **tanpa** melebarkannya ke tipe itu. Kamu tetap mendapat tipe hasil inferensi yang tepat (kunci persis, nilai literal) sekaligus pemeriksaannya: kunci yang salah ketik dan nilai yang salah tertangkap.
  '''),
  R('''
  type Route = { path: string; auth: boolean };
  const routes = {
    home: { path: "/", auth: false },
    settings: { path: "/settings", auth: true },
  } satisfies Record<string, Route>;

  // the keys are still known exactly, so this autocompletes and is checked:
  console.log(routes.settings.path, Object.keys(routes));
  '''),
  R('''
  type Route = { path: string; auth: boolean };
  const routes = {
    home: { path: "/", auth: false },
    settings: { path: "/settings", auht: true },
  } satisfies Record<string, Route>;
  '''),
  M('''
  ## Make impossible states impossible

  A bag of optional fields (`loading?: boolean; data?: T; error?: string`) allows nonsense such as "loading with an error and data". A discriminated union lists only the real states, and narrowing gives each branch exactly the fields it has.
  ''', '''
  ## Buat keadaan mustahil benar-benar mustahil

  Sekumpulan field opsional (`loading?: boolean; data?: T; error?: string`) mengizinkan hal tak masuk akal seperti "sedang memuat sambil error dan punya data". Discriminated union hanya mendaftar keadaan yang nyata, dan penyempitan memberi setiap cabang tepat field yang dimilikinya.
  '''),
  R('''
  type Remote<T> =
    | { state: "idle" }
    | { state: "loading" }
    | { state: "error"; message: string }
    | { state: "ready"; data: T };

  function render(r: Remote<string[]>): string {
    switch (r.state) {
      case "idle": return "Press load";
      case "loading": return "Loading…";
      case "error": return `Error: ${r.message}`;
      case "ready": return r.data.length ? r.data.join(", ") : "(empty)";
    }
  }
  const states: Remote<string[]>[] = [
    { state: "idle" },
    { state: "loading" },
    { state: "error", message: "offline" },
    { state: "ready", data: ["tea", "cake"] },
  ];
  for (const s of states) console.log(render(s));
  '''),
  M('''
  ## Avoid any, casts and !

  `any`, `as SomeType` and `!` each tell the checker "trust me", and each is a spot where it can no longer protect you. Prefer `unknown` plus narrowing, type guards, and handling `undefined` explicitly. When a cast is unavoidable (an untyped library), keep it in one small, well-named function.

  ## Small habits that pay off

  - Use `const` by default; `readonly` for data you do not intend to change.
  - Prefer named exports and small modules with one purpose.
  - Return early instead of nesting `if`s; use `??` and `?.` instead of chains of checks.
  - Name types after what they mean (`OrderId`, `Money`), not after their structure.

  ## Tools

  - **tsc --noEmit** in CI, with `strict` on.
  - **ESLint** with `typescript-eslint` for bugs the compiler does not catch (floating promises, unused values).
  - **Prettier** (or Biome) for formatting, so reviews discuss logic, not spaces.
  ''', '''
  ## Hindari any, cast, dan !

  `any`, `as SuatuTipe`, dan `!` masing-masing berkata kepada pemeriksa "percayalah padaku", dan masing-masing adalah titik tempat pemeriksa tidak bisa lagi melindungimu. Utamakan `unknown` ditambah penyempitan, type guard, dan menangani `undefined` secara eksplisit. Ketika cast tidak terhindarkan (pustaka tanpa tipe), simpan di satu fungsi kecil dengan nama yang jelas.

  ## Kebiasaan kecil yang berbuah

  - Pakai `const` secara bawaan; `readonly` untuk data yang tidak ingin kamu ubah.
  - Utamakan named export dan modul kecil dengan satu tujuan.
  - Kembali lebih awal alih-alih menumpuk `if`; pakai `??` dan `?.` alih-alih rangkaian pemeriksaan.
  - Namai tipe menurut artinya (`OrderId`, `Money`), bukan menurut strukturnya.

  ## Alat

  - **tsc --noEmit** di CI, dengan `strict` aktif.
  - **ESLint** dengan `typescript-eslint` untuk bug yang tidak ditangkap compiler (promise yang mengambang, nilai yang tidak dipakai).
  - **Prettier** (atau Biome) untuk format, agar review membahas logika, bukan spasi.
  '''),
  R('''
  type Item = { name: string; qty: number; price: number };

  function summary(items: readonly Item[], minQty = 1): string {
    const kept = items.filter((i) => i.qty >= minQty);
    if (kept.length === 0) return "nothing to show";
    const total = kept.reduce((sum, i) => sum + i.qty * i.price, 0);
    const names = kept.map((i) => `${i.name}×${i.qty}`).join(", ");
    return `${names} = ${total.toLocaleString("id-ID")}`;
  }

  const items: Item[] = [
    { name: "tea", qty: 2, price: 5000 },
    { name: "cake", qty: 0, price: 18000 },
    { name: "rice", qty: 1, price: 12000 },
  ];
  console.log(summary(items));
  console.log(summary(items, 5));
  '''),
], [
  Q(('Where are explicit types most valuable?', 'Di mana tipe eksplisit paling berharga?'),
    [('On every local variable', 'Di setiap variabel lokal'), ('At the edges: parameters, exported return types, outside data', 'Di tepi: parameter, tipe kembali yang diekspor, data dari luar'), ('Nowhere', 'Tidak di mana pun')], 1,
    ('Inference handles the rest.', 'Inferensi menangani sisanya.')),
  Q(('What does `satisfies` do that an annotation does not?', 'Apa yang dilakukan `satisfies` tetapi tidak dilakukan anotasi?'),
    [('Checks the value but keeps its precise inferred type', 'Memeriksa nilainya tetapi mempertahankan tipe hasil inferensi yang tepat'), ('Converts the value', 'Mengonversi nilainya'), ('Disables checking', 'Mematikan pemeriksaan')], 0,
    ('An annotation widens the value to the declared type.', 'Anotasi melebarkan nilai ke tipe yang dideklarasikan.')),
  Q(('Why model loading state as a discriminated union?', 'Mengapa memodelkan keadaan pemuatan sebagai discriminated union?'),
    [('It uses less memory', 'Memakai lebih sedikit memori'), ('Impossible combinations cannot be represented', 'Kombinasi yang mustahil tidak bisa direpresentasikan'), ('It is required by React', 'Diwajibkan React')], 1,
    ('Each state carries exactly the fields it has.', 'Setiap keadaan membawa tepat field yang dimilikinya.')),
  Q(('Which tool reports floating (un-awaited) promises?', 'Alat mana yang melaporkan promise mengambang (tidak di-await)?'),
    [('Prettier', 'Prettier'), ('typescript-eslint', 'typescript-eslint'), ('tsc --init', 'tsc --init')], 1,
    ('Its `no-floating-promises` rule uses type information.', 'Aturan `no-floating-promises`-nya memakai informasi tipe.')),
])
