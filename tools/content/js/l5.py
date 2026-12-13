import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'javascript'

lesson(L, 'memory', ('Memory, references and mutability', 'Memori, referensi, dan mutabilitas'),
  ('Primitives versus objects, references and aliasing, const is not frozen, shallow and deep copies, equality of objects, and garbage collection.',
   'Primitif dibanding objek, referensi dan aliasing, const tidak berarti beku, salinan dangkal dan dalam, kesamaan objek, dan garbage collection.'),
  30, [
  M('''
  ## Primitives are copied, objects are shared

  Primitive values (numbers, strings, booleans, `null`, `undefined`, bigints, symbols) are immutable, so assigning one to another variable behaves like a copy. Objects, arrays and functions are reached through a **reference**: assignment copies the reference, and both names point at one object.
  ''', '''
  ## Primitif disalin, objek dipakai bersama

  Nilai primitif (angka, string, boolean, `null`, `undefined`, bigint, symbol) bersifat immutable, sehingga memberikannya ke variabel lain berperilaku seperti salinan. Objek, array, dan fungsi dijangkau lewat **referensi**: penugasan menyalin referensinya, dan kedua nama menunjuk ke satu objek.
  '''),
  D('names-objects'),
  R('''
  let a = 5;
  let b = a;
  b += 1;
  console.log(a, b);
  const list = [1, 2, 3];
  const alias = list;
  alias.push(4);
  console.log(list, list === alias);
  function addItem(cart, item) {
    cart.push(item);
  }
  function replaceCart(cart) {
    cart = ["new"];
  }
  const shopping = ["milk"];
  addItem(shopping, "bread");
  replaceCart(shopping);
  console.log(shopping);
  '''),
  M('''
  A function receives a copy of the reference: changing the object inside is visible outside, reassigning the parameter is not.

  ## const does not freeze

  `const` stops the **name** from being rebound; the object itself can still change. `Object.freeze` makes an object's own properties read-only, but only one level deep.
  ''', '''
  Fungsi menerima salinan referensinya: mengubah isi objek di dalam terlihat di luar, mengikat ulang parameternya tidak.

  ## const tidak membekukan

  `const` mencegah **nama** diikat ulang; objeknya sendiri tetap bisa berubah. `Object.freeze` membuat properti milik objek hanya-baca, tetapi hanya satu tingkat.
  '''),
  R('''
  const config = { theme: "dark", sizes: [12, 14] };
  config.theme = "light";
  config.sizes.push(16);
  console.log(config);
  const frozen = Object.freeze({ theme: "dark", sizes: [12] });
  try {
    frozen.theme = "light";
  } catch (err) {
    console.log(err.name);
  }
  frozen.sizes.push(99);
  console.log(frozen, Object.isFrozen(frozen), Object.isFrozen(frozen.sizes));
  '''),
  M('''
  In strict mode (every module, and this page) writing to a frozen property throws a `TypeError`; nested objects stay changeable.

  ## Shallow and deep copies

  Spread (`[...arr]`, `{...obj}`), `Array.from`, `slice` and `Object.assign` make **shallow** copies: a new outer container that still shares the inner objects. `structuredClone` makes a **deep** copy, including dates, maps and sets (but not functions).
  ''', '''
  Dalam strict mode (setiap modul, dan halaman ini) menulis ke properti yang dibekukan melempar `TypeError`; objek bersarang tetap bisa diubah.

  ## Salinan dangkal dan dalam

  Spread (`[...arr]`, `{...obj}`), `Array.from`, `slice`, dan `Object.assign` membuat salinan **dangkal**: wadah luar yang baru, tetapi tetap berbagi objek di dalamnya. `structuredClone` membuat salinan **dalam**, termasuk tanggal, map, dan set (tetapi bukan fungsi).
  '''),
  D('shallow-copy'),
  R(('''
  const grid = [[0, 0], [0, 0]];
  const shallow = [...grid];
  const deep = structuredClone(grid);
  shallow[0][0] = 1;
  shallow.push([7, 7]);
  deep[1][1] = 9;
  console.log("grid   ", grid);
  console.log("shallow", shallow);
  console.log("deep   ", deep);
  const bad = Array(2).fill([0, 0, 0]);
  const good = Array.from({ length: 2 }, () => [0, 0, 0]);
  bad[0][0] = 5;
  good[0][0] = 5;
  console.log(bad, good);
  ''', '''
  const grid = [[0, 0], [0, 0]];
  const dangkal = [...grid];
  const dalam = structuredClone(grid);
  dangkal[0][0] = 1;
  dangkal.push([7, 7]);
  dalam[1][1] = 9;
  console.log("grid   ", grid);
  console.log("dangkal", dangkal);
  console.log("dalam  ", dalam);
  const salah = Array(2).fill([0, 0, 0]);
  const benar = Array.from({ length: 2 }, () => [0, 0, 0]);
  salah[0][0] = 5;
  benar[0][0] = 5;
  console.log(salah, benar);
  ''')),
  M('''
  `Array(2).fill([0, 0, 0])` evaluates the inner array once and puts that one object in every slot.

  ## Equality of objects

  `===` on objects asks "same object?", never "same content?". Compare content yourself: field by field, or with `JSON.stringify` for simple data (key order must match).
  ''', '''
  `Array(2).fill([0, 0, 0])` mengevaluasi array dalam sekali dan menaruh objek yang sama itu di setiap slot.

  ## Kesamaan objek

  `===` pada objek bertanya "objek yang sama?", tidak pernah "isinya sama?". Bandingkan isinya sendiri: field demi field, atau dengan `JSON.stringify` untuk data sederhana (urutan kuncinya harus sama).
  '''),
  R('''
  const p = { x: 1, y: 2 };
  const q = { x: 1, y: 2 };
  const r = p;
  console.log(p === q, p === r);
  const sameShape = (a, b) => Object.keys(a).length === Object.keys(b).length && Object.keys(a).every((k) => a[k] === b[k]);
  console.log(sameShape(p, q), JSON.stringify(p) === JSON.stringify(q));
  console.log(new Set([p, q, r]).size, [p, q].includes({ x: 1, y: 2 }));
  '''),
  M('''
  ## Garbage collection

  You never free memory yourself. The engine's garbage collector finds objects that can no longer be reached from your code and reclaims them, including groups that refer to each other. Memory "leaks" in JavaScript are objects you still reach by accident: a growing cache, a forgotten timer, an event listener that is never removed.

  `WeakMap` and `WeakSet` hold their keys weakly: an entry does not keep its key object alive, which makes them right for attaching data to objects you do not own.
  ''', '''
  ## Garbage collection

  Kamu tidak pernah membebaskan memori sendiri. Garbage collector milik mesin menemukan objek yang tidak lagi bisa dijangkau dari kodemu lalu mengambil kembali memorinya, termasuk kelompok objek yang saling merujuk. "Kebocoran" memori di JavaScript adalah objek yang tanpa sengaja masih kamu jangkau: cache yang terus membesar, timer yang terlupa, event listener yang tidak pernah dilepas.

  `WeakMap` dan `WeakSet` memegang kuncinya secara lemah: sebuah entri tidak membuat objek kuncinya tetap hidup, sehingga cocok untuk menempelkan data ke objek yang bukan milikmu.
  '''),
  R('''
  const visits = new WeakMap();
  function track(user) {
    visits.set(user, (visits.get(user) ?? 0) + 1);
    return visits.get(user);
  }
  let ana = { name: "Ana" };
  track(ana);
  console.log(track(ana), visits.has(ana));
  ana = null;
  console.log("the entry can now be collected; a WeakMap has no size to check:", "size" in visits);
  '''),
], [
  Q(('After `const b = a` where `a` is an array, what does `b.push(1)` change?', 'Setelah `const b = a` dengan `a` sebuah array, apa yang diubah `b.push(1)`?'),
    [('Only `b`', 'Hanya `b`'), ('The one array both names refer to', 'Satu array yang dirujuk kedua nama'), ('Nothing, `const` prevents it', 'Tidak ada, `const` mencegahnya')], 1,
    ('Assignment copies the reference; `const` only stops rebinding the name.', 'Penugasan menyalin referensinya; `const` hanya mencegah nama diikat ulang.')),
  Q(('What does `[...grid]` copy for an array of arrays?', 'Apa yang disalin `[...grid]` untuk array berisi array?'),
    [('Only the outer array', 'Hanya array luarnya'), ('Every level', 'Setiap tingkat'), ('Nothing', 'Tidak ada')], 0,
    ('Spread is shallow; use `structuredClone` for a deep copy.', 'Spread bersifat dangkal; pakai `structuredClone` untuk salinan dalam.')),
  Q(('What is `{ a: 1 } === { a: 1 }`?', 'Berapa nilai `{ a: 1 } === { a: 1 }`?'),
    [('`true`', '`true`'), ('`false`', '`false`'), ('An error', 'Error')], 1,
    ('Two separate objects are never `===`, whatever their content.', 'Dua objek terpisah tidak pernah `===`, apa pun isinya.')),
  Q(('When is an object freed?', 'Kapan sebuah objek dibebaskan?'),
    [('When you call `delete` on it', 'Saat kamu memanggil `delete` padanya'), ('When nothing reachable refers to it any more', 'Saat tidak ada lagi yang terjangkau yang merujuk kepadanya'), ('When the function that made it returns', 'Saat fungsi yang membuatnya selesai')], 1,
    ('The garbage collector reclaims unreachable objects; `delete` only removes a property.', 'Garbage collector mengambil kembali objek yang tidak terjangkau; `delete` hanya menghapus sebuah properti.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('The event loop, callbacks and timers, promises, async and await, running work together with Promise.all, timeouts and cancellation, and Web Workers for heavy work.',
   'Event loop, callback dan timer, promise, async dan await, menjalankan pekerjaan bersamaan dengan Promise.all, batas waktu dan pembatalan, serta Web Worker untuk pekerjaan berat.'),
  40, [
  M('''
  ## One thread, an event loop

  JavaScript runs your code on one thread. Slow operations (timers, network, files) are started and then **handed off**; when they finish, their callbacks wait in a queue, and the **event loop** runs them one at a time whenever the current code has finished. While one task waits, others run.
  ''', '''
  ## Satu thread, sebuah event loop

  JavaScript menjalankan kodemu di satu thread. Operasi yang lambat (timer, jaringan, file) dimulai lalu **diserahkan**; ketika selesai, callback-nya menunggu di antrean, dan **event loop** menjalankannya satu per satu setiap kali kode yang sedang berjalan selesai. Selagi satu tugas menunggu, yang lain berjalan.
  '''),
  D('event-loop'),
  R('''
  console.log("1: start");
  setTimeout(() => console.log("4: timer after 0 ms"), 0);
  Promise.resolve().then(() => console.log("3: promise callback"));
  console.log("2: end of the script");
  '''),
  M('''
  Even a 0 ms timer runs after the current code. Promise callbacks (**microtasks**) run before timers (**tasks**), which is why line 3 beats line 4.

  ## Promises and async/await

  A **promise** stands for a value that will arrive later (or an error). An `async` function always returns a promise, and inside it `await` pauses that function, not the whole program, until the promise settles.
  ''', '''
  Bahkan timer 0 ms berjalan setelah kode yang sedang berjalan. Callback promise (**microtask**) berjalan sebelum timer (**task**), itulah sebabnya baris 3 mendahului baris 4.

  ## Promise dan async/await

  **Promise** mewakili nilai yang akan datang nanti (atau error). Fungsi `async` selalu mengembalikan promise, dan di dalamnya `await` menjeda fungsi itu, bukan seluruh program, sampai promise-nya selesai.
  '''),
  R(('''
  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
  async function fetchData(name, ms) {
    console.log("start", name);
    await sleep(ms);
    console.log("done ", name);
    return `${name} data`;
  }
  async function oneByOne() {
    const t = performance.now();
    for (const name of ["users", "orders", "stock"]) await fetchData(name, 300);
    console.log(`one by one: ${((performance.now() - t) / 1000).toFixed(1)} s\\n`);
  }
  async function together() {
    const t = performance.now();
    const results = await Promise.all([fetchData("users", 300), fetchData("orders", 300), fetchData("stock", 300)]);
    console.log(results, `together: ${((performance.now() - t) / 1000).toFixed(1)} s`);
  }
  await oneByOne();
  await together();
  ''', '''
  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
  async function fetchData(name, ms) {
    console.log("mulai  ", name);
    await sleep(ms);
    console.log("selesai", name);
    return `data ${name}`;
  }
  async function oneByOne() {
    const t = performance.now();
    for (const name of ["pengguna", "pesanan", "stok"]) await fetchData(name, 300);
    console.log(`satu per satu: ${((performance.now() - t) / 1000).toFixed(1)} detik\\n`);
  }
  async function together() {
    const t = performance.now();
    const results = await Promise.all([fetchData("pengguna", 300), fetchData("pesanan", 300), fetchData("stok", 300)]);
    console.log(results, `bersamaan: ${((performance.now() - t) / 1000).toFixed(1)} detik`);
  }
  await oneByOne();
  await together();
  ''')),
  M('''
  `Promise.all` starts nothing by itself: the three calls already started when they were written, and `all` waits for every one and keeps the results **in the order given**. If any rejects, `all` rejects at once.

  ## The other combinators

  | Function | Settles when | Result |
  | --- | --- | --- |
  | `Promise.all` | all fulfil, or the first rejects | array of values |
  | `Promise.allSettled` | all settle | array of `{ status, value / reason }` |
  | `Promise.race` | the first settles | that value or error |
  | `Promise.any` | the first fulfils | that value (rejects only if all fail) |
  ''', '''
  `Promise.all` tidak memulai apa pun: ketiga panggilan sudah dimulai saat ditulis, dan `all` menunggu semuanya lalu menyimpan hasilnya **sesuai urutan yang diberikan**. Jika salah satu ditolak, `all` langsung ditolak.

  ## Kombinator lainnya

  | Fungsi | Selesai ketika | Hasil |
  | --- | --- | --- |
  | `Promise.all` | semua berhasil, atau yang pertama ditolak | array nilai |
  | `Promise.allSettled` | semua selesai | array `{ status, value / reason }` |
  | `Promise.race` | yang pertama selesai | nilai atau error itu |
  | `Promise.any` | yang pertama berhasil | nilai itu (hanya ditolak jika semua gagal) |
  '''),
  R('''
  const sleep = (ms, value, fail = false) =>
    new Promise((resolve, reject) => setTimeout(() => (fail ? reject(new Error(value)) : resolve(value)), ms));
  const results = await Promise.allSettled([sleep(30, "a"), sleep(10, "b failed", true), sleep(20, "c")]);
  console.log(results.map((r) => (r.status === "fulfilled" ? r.value : `error: ${r.reason.message}`)));
  console.log(await Promise.race([sleep(50, "slow"), sleep(10, "fast")]));
  console.log(await Promise.any([sleep(10, "x", true), sleep(30, "first success")]));
  function withTimeout(promise, ms) {
    const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms));
    return Promise.race([promise, timeout]);
  }
  try {
    await withTimeout(sleep(500, "too late"), 100);
  } catch (err) {
    console.log(err.message);
  }
  '''),
  M('''
  The timeout example does not stop the slow work, it only stops waiting for it. Real APIs such as `fetch` accept an `AbortSignal` (`AbortSignal.timeout(100)`) that actually cancels the request.

  ## Do not block the thread

  A long calculation blocks everything: no timer fires and, in a browser, the page freezes. Split heavy work into chunks, or move it to a **Web Worker** (a separate thread with its own event loop that talks to the page by messages; this page runs your code in one).
  ''', '''
  Contoh batas waktu itu tidak menghentikan pekerjaan yang lambat, ia hanya berhenti menunggunya. API sungguhan seperti `fetch` menerima `AbortSignal` (`AbortSignal.timeout(100)`) yang benar-benar membatalkan permintaannya.

  ## Jangan memblokir thread

  Perhitungan yang panjang memblokir segalanya: tidak ada timer yang berjalan dan, di browser, halamannya membeku. Pecah pekerjaan berat menjadi potongan, atau pindahkan ke **Web Worker** (thread terpisah dengan event loop sendiri yang berkomunikasi dengan halaman lewat pesan; halaman ini menjalankan kodemu di dalam worker).
  '''),
  R('''
  const start = performance.now();
  const elapsed = () => Math.round((performance.now() - start) / 100) * 100;
  setTimeout(() => console.log("timer wanted 100 ms, ran at about", elapsed(), "ms"), 100);
  let x = 0;
  while (performance.now() - start < 500) x++;
  console.log("busy loop finished at about", elapsed(), "ms");
  '''),
  S('''
  // main.js: hand heavy work to a worker
  const worker = new Worker(new URL("./primes.js", import.meta.url), { type: "module" });
  worker.postMessage(10_000_000);
  worker.onmessage = (e) => console.log("primes below 10 million:", e.data);

  // primes.js
  self.onmessage = (e) => {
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
  Q(('In what order do these print: a log, a 0 ms `setTimeout`, and a `Promise.resolve().then`?', 'Dalam urutan apa ini tercetak: sebuah log, `setTimeout` 0 ms, dan `Promise.resolve().then`?'),
    [('Timer, promise, log', 'Timer, promise, log'), ('Log, promise, timer', 'Log, promise, timer'), ('Log, timer, promise', 'Log, timer, promise')], 1,
    ('Synchronous code first, then microtasks (promises), then tasks (timers).', 'Kode sinkron lebih dulu, lalu microtask (promise), lalu task (timer).')),
  Q(('What does `await` pause?', 'Apa yang dijeda oleh `await`?'),
    [('The whole program', 'Seluruh program'), ('Only the async function it is in', 'Hanya fungsi async tempat ia berada'), ('All timers', 'Semua timer')], 1,
    ('Other code keeps running on the event loop meanwhile.', 'Kode lain tetap berjalan di event loop selama itu.')),
  Q(('In what order does `Promise.all` return results?', 'Dalam urutan apa `Promise.all` mengembalikan hasil?'),
    [('Finishing order', 'Urutan selesai'), ('The order of the input array', 'Urutan array input'), ('Random', 'Acak')], 1,
    ('The result array lines up with the promises you passed.', 'Array hasilnya sejajar dengan promise yang kamu berikan.')),
  Q(('How do you keep a 10-second calculation from freezing a web page?', 'Bagaimana menjaga perhitungan 10 detik agar tidak membekukan halaman web?'),
    [('Wrap it in `async`', 'Bungkus dengan `async`'), ('Run it in a Web Worker', 'Jalankan di Web Worker'), ('Use `setTimeout(fn, 0)` once', 'Pakai `setTimeout(fn, 0)` sekali')], 1,
    ('`async` does not create a thread; a worker runs the calculation in parallel.', '`async` tidak membuat thread; worker menjalankan perhitungan secara paralel.')),
])

lesson(L, 'testing', ('Testing', 'Pengujian'),
  ('console.assert and a tiny test runner, choosing test cases, node:test and Vitest, testing async code, and replacing dependencies with fakes.',
   'console.assert dan runner tes kecil, memilih kasus uji, node:test dan Vitest, menguji kode async, dan mengganti dependensi dengan tiruan.'),
  35, [
  M('''
  ## Why test

  A test runs your code with known input and checks the result. Tests catch mistakes when you make them, let you change code safely, and document what a function is meant to do.

  ## console.assert and a tiny runner

  `console.assert(condition, message)` reports only when the condition is false, and keeps going. A small runner that collects named tests and counts results is the idea behind every test framework.
  ''', '''
  ## Mengapa menguji

  Tes menjalankan kodemu dengan input yang diketahui lalu memeriksa hasilnya. Tes menangkap kesalahan saat kamu membuatnya, membuatmu aman mengubah kode, dan mendokumentasikan maksud sebuah fungsi.

  ## console.assert dan runner kecil

  `console.assert(kondisi, pesan)` hanya melapor ketika kondisinya salah, lalu tetap berjalan. Runner kecil yang mengumpulkan tes bernama lalu menghitung hasilnya adalah ide di balik setiap framework tes.
  '''),
  R('''
  function discount(price, percent) {
    if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
    return Math.trunc(price * (100 - percent) / 100);
  }
  console.assert(discount(200000, 25) === 150000, "typical case");
  console.assert(discount(999, 50) === 500, "rounds half up");
  const tests = [];
  const test = (name, fn) => tests.push({ name, fn });
  const expectEqual = (actual, expected) => {
    if (actual !== expected) throw new Error(`expected ${expected}, got ${actual}`);
  };
  test("typical", () => expectEqual(discount(200000, 25), 150000));
  test("no discount", () => expectEqual(discount(200000, 0), 200000));
  test("rounds half up", () => expectEqual(discount(999, 50), 500));
  test("rejects 120%", () => {
    try {
      discount(100, 120);
    } catch (err) {
      if (err instanceof RangeError) return;
    }
    throw new Error("expected RangeError");
  });
  let failed = 0;
  for (const t of tests) {
    try {
      t.fn();
      console.log("PASS", t.name);
    } catch (err) {
      failed++;
      console.log("FAIL", t.name, "-", err.message);
    }
  }
  console.log(`${tests.length - failed} passed, ${failed} failed`);
  '''),
  M('''
  The failing test found a real bug: `Math.trunc` cuts `499.5` down to 499. Rounding half up in integer arithmetic fixes it.
  ''', '''
  Tes yang gagal menemukan bug sungguhan: `Math.trunc` memotong `499.5` menjadi 499. Membulatkan setengah ke atas dengan aritmetika bilangan bulat memperbaikinya.
  '''),
  R('''
  function discount(price, percent) {
    if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
    return Math.floor((price * (100 - percent) + 50) / 100);
  }
  console.log(discount(999, 50), discount(200000, 25), discount(1, 50), discount(1, 51));
  '''),
  M('''
  Why not `Math.round`? It rounds halves **up** towards +∞ (`Math.round(-2.5)` is −2), which differs from other languages; spell the rule out and test it.

  ## Choosing test cases

  Test the typical case, then the edges: zero, empty input, one item, the largest and smallest values, values that need rounding, and invalid input that should throw.

  ## Real test frameworks

  Node.js has a built-in runner, `node:test`, with `assert`; projects built with Vite usually use **Vitest**, and many older projects use **Jest**. They find files named `*.test.js`, run each test in isolation and print both values when an assertion fails.
  ''', '''
  Mengapa bukan `Math.round`? Ia membulatkan nilai setengah **ke atas** menuju +∞ (`Math.round(-2.5)` adalah −2), yang berbeda dari bahasa lain; tuliskan aturannya secara eksplisit lalu uji.

  ## Memilih kasus uji

  Uji kasus yang umum, lalu tepiannya: nol, input kosong, satu item, nilai terbesar dan terkecil, nilai yang perlu dibulatkan, dan input tidak valid yang seharusnya melempar error.

  ## Framework tes sungguhan

  Node.js punya runner bawaan, `node:test`, dengan `assert`; proyek yang dibangun dengan Vite biasanya memakai **Vitest**, dan banyak proyek lama memakai **Jest**. Semuanya menemukan file bernama `*.test.js`, menjalankan setiap tes secara terpisah, dan mencetak kedua nilai ketika sebuah assertion gagal.
  '''),
  S('''
  // shop.test.js, run with: node --test
  import { test } from "node:test";
  import assert from "node:assert/strict";
  import { discount } from "./shop.js";

  test("typical case", () => {
    assert.equal(discount(200000, 25), 150000);
  });

  test("rejects an invalid percent", () => {
    assert.throws(() => discount(100, 120), RangeError);
  });

  for (const [price, percent, expected] of [[999, 50, 500], [1, 50, 1], [0, 30, 0]]) {
    test(`discount(${price}, ${percent}) is ${expected}`, () => {
      assert.equal(discount(price, percent), expected);
    });
  }
  '''),
  S('''
  $ node --test
  ✔ typical case (0.4ms)
  ✔ rejects an invalid percent (0.2ms)
  ✔ discount(999, 50) is 500 (0.1ms)
  ✔ discount(1, 50) is 1 (0.1ms)
  ✔ discount(0, 30) is 0 (0.1ms)
  ℹ tests 5
  ℹ pass 5
  ℹ fail 0
  ''', 'text'),
  M('''
  ## Testing async code and replacing dependencies

  Test functions can be `async`: the runner waits for the promise. Code that talks to the network, reads the clock or uses randomness is easiest to test when those things are **passed in**, so a test can pass a fake.
  ''', '''
  ## Menguji kode async dan mengganti dependensi

  Fungsi tes boleh `async`: runner menunggu promise-nya. Kode yang berbicara dengan jaringan, membaca jam, atau memakai keacakan paling mudah diuji ketika hal-hal itu **dioper masuk**, sehingga tes bisa memberikan tiruannya.
  '''),
  R(('''
  async function priceInRupiah(dollars, getRate) {
    const rate = await getRate("USD", "IDR");
    return `Rp ${Math.round(dollars * rate).toLocaleString("en-US")}`;
  }
  function greeting(now = new Date()) {
    const h = now.getHours();
    return h >= 5 && h < 12 ? "Good morning" : h < 18 && h >= 12 ? "Good afternoon" : "Good evening";
  }
  const calls = [];
  const fakeRate = async (from, to) => {
    calls.push([from, to]);
    return 16250;
  };
  console.log(await priceInRupiah(10, fakeRate), calls);
  for (const hour of [4, 5, 11, 12, 17, 18]) {
    console.log(hour, greeting(new Date(2026, 0, 1, hour)));
  }
  ''', '''
  async function priceInRupiah(dollars, getRate) {
    const rate = await getRate("USD", "IDR");
    return `Rp ${Math.round(dollars * rate).toLocaleString("en-US")}`;
  }
  function greeting(now = new Date()) {
    const h = now.getHours();
    return h >= 5 && h < 12 ? "Selamat pagi" : h < 18 && h >= 12 ? "Selamat siang" : "Selamat malam";
  }
  const calls = [];
  const fakeRate = async (from, to) => {
    calls.push([from, to]);
    return 16250;
  };
  console.log(await priceInRupiah(10, fakeRate), calls);
  for (const hour of [4, 5, 11, 12, 17, 18]) {
    console.log(hour, greeting(new Date(2026, 0, 1, hour)));
  }
  ''')),
  M('''
  Frameworks also offer mocks (`vi.fn()`, `mock.fn()`) and fake timers. Mock only the boundaries you cannot control; if a test mocks everything, it no longer tests your code.

  A habit worth keeping: before fixing a bug, write a test that fails because of it; fix the code until it passes; keep the test so the bug cannot return.
  ''', '''
  Framework juga menyediakan mock (`vi.fn()`, `mock.fn()`) dan timer palsu. Mock hanya batas-batas yang tidak bisa kamu kendalikan; jika sebuah tes me-mock semuanya, tes itu tidak lagi menguji kodemu.

  Kebiasaan yang layak dijaga: sebelum memperbaiki bug, tulis tes yang gagal karena bug itu; perbaiki kode sampai lolos; simpan tesnya agar bug itu tidak kembali.
  '''),
], [
  Q(('What does `console.assert(false, "msg")` do?', 'Apa yang dilakukan `console.assert(false, "msg")`?'),
    [('Stops the program', 'Menghentikan program'), ('Reports the message and continues', 'Melaporkan pesannya lalu lanjut'), ('Nothing', 'Tidak ada')], 1,
    ('Unlike `assert` in Node.js, `console.assert` never throws.', 'Berbeda dengan `assert` di Node.js, `console.assert` tidak pernah melempar error.')),
  Q(('What is `Math.round(-2.5)`?', 'Berapa `Math.round(-2.5)`?'),
    [('-3', '-3'), ('-2', '-2'), ('-2.5', '-2.5')], 1,
    ('Halves round towards +∞ in JavaScript, which is why rounding rules deserve tests.', 'Nilai setengah dibulatkan menuju +∞ di JavaScript, itulah sebabnya aturan pembulatan layak diuji.')),
  Q(('Which built-in Node.js module runs tests?', 'Modul bawaan Node.js mana yang menjalankan tes?'),
    [('`node:test`', '`node:test`'), ('`node:jest`', '`node:jest`'), ('`node:spec`', '`node:spec`')], 0,
    ('Run it with `node --test`; pair it with `node:assert/strict`.', 'Jalankan dengan `node --test`; pasangkan dengan `node:assert/strict`.')),
  Q(('Why does `greeting(now = new Date())` take the time as a parameter?', 'Mengapa `greeting(now = new Date())` menerima waktu sebagai parameter?'),
    [('To be faster', 'Agar lebih cepat'), ('So tests can pass any time and get repeatable results', 'Agar tes bisa memberi waktu apa pun dan mendapat hasil yang bisa diulang'), ('Dates cannot be created inside functions', 'Tanggal tidak bisa dibuat di dalam fungsi')], 1,
    ('Passing dependencies in (here the clock) makes code testable.', 'Mengoper dependensi (di sini jam) membuat kode bisa diuji.')),
])

lesson(L, 'idioms', ('Idiomatic JavaScript', 'Idiom JavaScript'),
  ('The habits of modern JavaScript: const and ===, destructuring and spread, optional chaining and ??, array methods over index loops, guard clauses, and a style checklist.',
   'Kebiasaan JavaScript modern: const dan ===, destructuring dan spread, optional chaining dan ??, method array alih-alih loop indeks, guard clause, dan daftar periksa gaya.'),
  30, [
  M('''
  ## Modern JavaScript in one sentence

  Use `const` by default, `===` always, template literals for text, destructuring and spread for data, `?.` and `??` for missing values, array methods for transformations, and small functions that return early. Formatters (Prettier) and linters (ESLint) enforce most of this automatically.

  ## Before and after: data handling
  ''', '''
  ## JavaScript modern dalam satu kalimat

  Pakai `const` secara bawaan, selalu `===`, template literal untuk teks, destructuring dan spread untuk data, `?.` dan `??` untuk nilai yang hilang, method array untuk transformasi, dan fungsi kecil yang kembali lebih awal. Formatter (Prettier) dan linter (ESLint) menegakkan sebagian besar hal ini secara otomatis.

  ## Sebelum dan sesudah: mengolah data
  '''),
  R(('''
  const user = { name: "Ana", address: { city: "Solo" }, tags: ["admin"] };
  // before
  var city = user && user.address && user.address.city ? user.address.city : "unknown";
  var zip = user && user.address && user.address.zip !== undefined ? user.address.zip : "-";
  console.log("Name: " + user.name + ", city: " + city + ", zip: " + zip);
  // after
  const { name, address: { city: town = "unknown", zip: postcode = "-" } = {} } = user;
  console.log(`Name: ${name}, city: ${town}, zip: ${postcode}`);
  console.log(user.address?.zip ?? "-", user.phone?.mobile ?? "no phone");
  const updated = { ...user, tags: [...user.tags, "editor"], name: "Ana S." };
  console.log(updated.tags, user.tags, updated.name);
  ''', '''
  const user = { name: "Ana", address: { city: "Solo" }, tags: ["admin"] };
  // sebelum
  var city = user && user.address && user.address.city ? user.address.city : "tidak diketahui";
  var zip = user && user.address && user.address.zip !== undefined ? user.address.zip : "-";
  console.log("Nama: " + user.name + ", kota: " + city + ", kode pos: " + zip);
  // sesudah
  const { name, address: { city: town = "tidak diketahui", zip: postcode = "-" } = {} } = user;
  console.log(`Nama: ${name}, kota: ${town}, kode pos: ${postcode}`);
  console.log(user.address?.zip ?? "-", user.phone?.mobile ?? "tidak ada telepon");
  const updated = { ...user, tags: [...user.tags, "editor"], name: "Ana S." };
  console.log(updated.tags, user.tags, updated.name);
  ''')),
  M('''
  Spreading into a new object or array ("update by copying") keeps the original intact, which makes state changes easy to follow; frameworks such as React depend on it.

  ## Before and after: loops
  ''', '''
  Menyebar ke objek atau array baru ("memperbarui dengan menyalin") menjaga aslinya tetap utuh, sehingga perubahan keadaan mudah diikuti; framework seperti React bergantung pada cara ini.

  ## Sebelum dan sesudah: loop
  '''),
  R(('''
  const products = [
    { name: "tea", price: 4500, stock: 10 },
    { name: "rice", price: 72000, stock: 0 },
    { name: "eggs", price: 2500, stock: 30 },
  ];
  // before
  const names1 = [];
  for (let i = 0; i < products.length; i++) {
    if (products[i].stock > 0) names1.push(products[i].name.toUpperCase());
  }
  // after
  const names2 = products.filter((p) => p.stock > 0).map((p) => p.name.toUpperCase());
  console.log(names1, names2);
  const total = products.reduce((sum, { price, stock }) => sum + price * stock, 0);
  const cheapest = products.toSorted((a, b) => a.price - b.price)[0];
  const byName = Object.fromEntries(products.map((p) => [p.name, p]));
  console.log(total, cheapest.name, byName.rice.price, products.some((p) => p.stock === 0));
  for (const [i, { name }] of products.entries()) console.log(`${i + 1}. ${name}`);
  ''', '''
  const products = [
    { name: "teh", price: 4500, stock: 10 },
    { name: "beras", price: 72000, stock: 0 },
    { name: "telur", price: 2500, stock: 30 },
  ];
  // sebelum
  const names1 = [];
  for (let i = 0; i < products.length; i++) {
    if (products[i].stock > 0) names1.push(products[i].name.toUpperCase());
  }
  // sesudah
  const names2 = products.filter((p) => p.stock > 0).map((p) => p.name.toUpperCase());
  console.log(names1, names2);
  const total = products.reduce((sum, { price, stock }) => sum + price * stock, 0);
  const cheapest = products.toSorted((a, b) => a.price - b.price)[0];
  const byName = Object.fromEntries(products.map((p) => [p.name, p]));
  console.log(total, cheapest.name, byName.beras.price, products.some((p) => p.stock === 0));
  for (const [i, { name }] of products.entries()) console.log(`${i + 1}. ${name}`);
  ''')),
  M('''
  ## Guard clauses

  Handle the special cases first and return early; the main path then reads straight down.
  ''', '''
  ## Guard clause

  Tangani kasus khusus lebih dulu lalu kembali lebih awal; jalur utamanya lalu terbaca lurus ke bawah.
  '''),
  R('''
  function shippingCost(order) {
    if (!order) throw new Error("no order");
    if (order.items.length === 0) throw new Error("empty order");
    if (order.total >= 100000) return 0;
    return 15000;
  }
  for (const total of [50000, 250000]) console.log(total, shippingCost({ items: ["book"], total }));
  try {
    shippingCost({ items: [], total: 0 });
  } catch (err) {
    console.log(err.message);
  }
  '''),
  M('''
  ## Small things that add up

  - Name booleans as questions (`isPaid`, `hasStock`) and functions as actions (`loadUser`).
  - Prefer `Number()` over unary `+`, and `String()` over `"" + x`, for readability.
  - Use `Object.entries` / `Object.fromEntries` to transform objects.
  - Avoid `==`, `var`, `for…in` on arrays, and modifying objects you received as arguments.
  - Keep functions short; extract a named helper when a block needs a comment to explain it.
  - Let a formatter decide spacing and quotes, so reviews discuss logic.
  ''', '''
  ## Hal kecil yang berpengaruh

  - Namai boolean seperti pertanyaan (`isPaid`, `hasStock`) dan fungsi seperti tindakan (`loadUser`).
  - Utamakan `Number()` daripada `+` unary, dan `String()` daripada `"" + x`, agar mudah dibaca.
  - Pakai `Object.entries` / `Object.fromEntries` untuk mengubah objek.
  - Hindari `==`, `var`, `for…in` pada array, dan mengubah objek yang kamu terima sebagai argumen.
  - Buat fungsi tetap pendek; pisahkan menjadi fungsi bantu bernama ketika sebuah blok butuh komentar untuk menjelaskannya.
  - Biarkan formatter mengatur spasi dan tanda kutip, agar review membahas logika.
  '''),
  R('''
  const prices = { tea: 4500, rice: 72000, eggs: 2500 };
  const withTax = Object.fromEntries(Object.entries(prices).map(([k, v]) => [k, Math.round(v * 1.11)]));
  console.log(withTax);
  const isExpensive = (price) => price > 10000;
  const expensive = Object.keys(prices).filter((k) => isExpensive(prices[k]));
  console.log(expensive, Number("42") === +"42", String(7) === "" + 7);
  '''),
], [
  Q(('Which is the idiomatic way to read `user.address.city` when `address` may be missing?', 'Mana cara idiomatik membaca `user.address.city` ketika `address` mungkin tidak ada?'),
    [('`user.address.city || "-"`', '`user.address.city || "-"`'), ('`user.address?.city ?? "-"`', '`user.address?.city ?? "-"`'), ('`try { user.address.city } catch {}`', '`try { user.address.city } catch {}`')], 1,
    ('`?.` avoids the `TypeError`; `??` supplies a default only for `null`/`undefined`.', '`?.` menghindari `TypeError`; `??` memberi nilai bawaan hanya untuk `null`/`undefined`.')),
  Q(('What does `{ ...user, name: "X" }` do?', 'Apa yang dilakukan `{ ...user, name: "X" }`?'),
    [('Changes `user`', 'Mengubah `user`'), ('Creates a new object with a different name and the rest copied', 'Membuat objek baru dengan nama berbeda dan sisanya disalin'), ('Throws', 'Melempar error')], 1,
    ('Later properties override earlier ones; the original is untouched (shallow copy).', 'Properti yang belakangan menimpa yang sebelumnya; aslinya tidak tersentuh (salinan dangkal).')),
  Q(('What is a guard clause?', 'Apa itu guard clause?'),
    [('An early return or throw for a special case', 'Return atau throw lebih awal untuk kasus khusus'), ('A security feature', 'Fitur keamanan'), ('A `try` block', 'Blok `try`')], 0,
    ('It keeps the main path flat instead of nested.', 'Ini menjaga jalur utama tetap rata, tidak bersarang.')),
  Q(('Which tool enforces formatting automatically?', 'Alat mana yang menegakkan format secara otomatis?'),
    [('Prettier', 'Prettier'), ('Node.js', 'Node.js'), ('npm audit', 'npm audit')], 0,
    ('Prettier formats; ESLint finds likely bugs and style problems.', 'Prettier memformat; ESLint menemukan kemungkinan bug dan masalah gaya.')),
])
