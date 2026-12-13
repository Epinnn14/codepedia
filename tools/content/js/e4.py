import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'javascript'

exam(L, 'memory', [
  Q(('After `const b = a` (an object), what does `b.x = 1` change?', 'Setelah `const b = a` (sebuah objek), apa yang diubah `b.x = 1`?'),
    [('Only `b`', 'Hanya `b`'), ('The object both names refer to', 'Objek yang dirujuk kedua nama'), ('Nothing: `const`', 'Tidak ada: `const`')], 1,
    ('Assignment copies the reference, not the object.', 'Penugasan menyalin referensinya, bukan objeknya.')),
  Q(('Which makes a deep copy?', 'Mana yang membuat salinan dalam?'),
    [('`{ ...obj }`', '`{ ...obj }`'), ('`structuredClone(obj)`', '`structuredClone(obj)`'), ('`Object.assign({}, obj)`', '`Object.assign({}, obj)`')], 1,
    ('Spread and `Object.assign` copy only the top level.', 'Spread dan `Object.assign` hanya menyalin tingkat teratas.')),
  Q(('What does `Object.freeze(obj)` protect?', 'Apa yang dilindungi `Object.freeze(obj)`?'),
    [('Every nested object', 'Setiap objek bersarang'), ('Only `obj`’s own properties', 'Hanya properti milik `obj` sendiri'), ('Nothing', 'Tidak ada')], 1,
    ('Freezing is shallow; nested objects stay changeable.', 'Pembekuan bersifat dangkal; objek bersarang tetap bisa diubah.')),
  Q(('What is wrong with `Array(3).fill([])`?', 'Apa salahnya `Array(3).fill([])`?'),
    [('It throws', 'Melempar error'), ('All three slots hold the same array', 'Ketiga slot berisi array yang sama'), ('Nothing', 'Tidak ada')], 1,
    ('Use `Array.from({ length: 3 }, () => [])` for separate arrays.', 'Pakai `Array.from({ length: 3 }, () => [])` untuk array-array terpisah.')),
], [
  T(('Update without mutating', 'Memperbarui tanpa mengubah'),
    ('''
    Write `addTag(user, tag)` that returns a **new** user object with `tag` added to a **new** `tags` array, leaving the original untouched. Read the starting tags on the first line and one new tag per line after it; build a new user for each tag from the **original** user, then print the original tags and every new user's tags, each joined with `,`.
    ''', '''
    Tulis `addTag(user, tag)` yang mengembalikan objek user **baru** dengan `tag` ditambahkan ke array `tags` yang **baru**, tanpa mengubah aslinya. Baca tag awal di baris pertama dan satu tag baru per baris sesudahnya; buat user baru untuk setiap tag dari user **asli**, lalu cetak tag asli dan tag setiap user baru, masing-masing digabung dengan `,`.
    '''),
    '''
    function addTag(user, tag) {
      @TODO@
      user.tags.push(tag);
      return user;
    }

    const original = { name: "Ana", tags: prompt().split(" ") };
    const updated = [];
    let line;
    while ((line = prompt()) !== null) updated.push(addTag(original, line));
    console.log(original.tags.join(","));
    for (const u of updated) console.log(u.tags.join(","));
    ''',
    '''
    function addTag(user, tag) {
      return { ...user, tags: [...user.tags, tag] };
    }

    const original = { name: "Ana", tags: prompt().split(" ") };
    const updated = [];
    let line;
    while ((line = prompt()) !== null) updated.push(addTag(original, line));
    console.log(original.tags.join(","));
    for (const u of updated) console.log(u.tags.join(","));
    ''',
    [('admin\neditor\nviewer\n', 'admin\nadmin,editor\nadmin,viewer\n'), ('a b\nc\n', 'a,b\na,b,c\n'), ('x\n', 'x\n')],
    ('''
    **Theory.** The starter mutates the shared object, so every "updated" user is the same object and the tags pile up. Spread creates a new object (`{ ...user }`) and a new array (`[...user.tags, tag]`), leaving the original intact.

    **Practice.** Spread is shallow: copying the object alone would still share the `tags` array, so copy the array you change as well. This "copy on update" style is what React state and many reducers rely on.
    ''', '''
    **Teori.** Kode awal mengubah objek bersama, sehingga setiap user yang "diperbarui" adalah objek yang sama dan tag-nya menumpuk. Spread membuat objek baru (`{ ...user }`) dan array baru (`[...user.tags, tag]`), sehingga aslinya tetap utuh.

    **Praktik.** Spread bersifat dangkal: menyalin objeknya saja masih berbagi array `tags`, jadi salin juga array yang kamu ubah. Gaya "salin saat memperbarui" ini diandalkan oleh state React dan banyak reducer.
    ''')),
  T(('Independent grids', 'Grid yang mandiri'),
    ('''
    The first line holds `rows cols`. Build a grid of zeros, make a deep copy with `structuredClone` and a shallow copy with spread, then set `deep[0][0] = 1`, `shallow[0][0] = 2` and push a row of 9s to `shallow`. Print the three grids as JSON, one per line.
    ''', '''
    Baris pertama berisi `baris kolom`. Buat grid berisi nol, buat salinan dalam dengan `structuredClone` dan salinan dangkal dengan spread, lalu set `deep[0][0] = 1`, `shallow[0][0] = 2`, dan tambahkan baris berisi angka 9 ke `shallow`. Cetak ketiga grid sebagai JSON, masing-masing satu baris.
    '''),
    '''
    const [rows, cols] = prompt().split(" ").map(Number);
    @TODO@
    ''',
    '''
    const [rows, cols] = prompt().split(" ").map(Number);
    const grid = Array.from({ length: rows }, () => Array(cols).fill(0));
    const deep = structuredClone(grid);
    const shallow = [...grid];
    deep[0][0] = 1;
    shallow[0][0] = 2;
    shallow.push(Array(cols).fill(9));
    console.log(JSON.stringify(grid));
    console.log(JSON.stringify(deep));
    console.log(JSON.stringify(shallow));
    ''',
    [('2 2\n', '[[2,0],[0,0]]\n[[1,0],[0,0]]\n[[2,0],[0,0],[9,9]]\n'), ('1 3\n', '[[2,0,0]]\n[[1,0,0]]\n[[2,0,0],[9,9,9]]\n'), ('3 1\n', '[[2],[0],[0]]\n[[1],[0],[0]]\n[[2],[0],[0],[9]]\n')],
    ('''
    **Theory.** `[...grid]` copies only the outer array, so its rows are the same objects as `grid`'s: `shallow[0][0] = 2` shows up in `grid`. `structuredClone` copies every level.

    **Practice.** Build rows with `Array.from` and a function; `Array(rows).fill(Array(cols).fill(0))` would make every row the same array. `Array(cols).fill(0)` is fine for numbers, because numbers are not shared objects.
    ''', '''
    **Teori.** `[...grid]` hanya menyalin array luar, sehingga baris-barisnya adalah objek yang sama dengan milik `grid`: `shallow[0][0] = 2` terlihat di `grid`. `structuredClone` menyalin setiap tingkat.

    **Praktik.** Bangun baris dengan `Array.from` dan sebuah fungsi; `Array(rows).fill(Array(cols).fill(0))` akan membuat setiap baris menjadi array yang sama. `Array(cols).fill(0)` aman untuk angka, karena angka bukan objek yang dipakai bersama.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What runs first: a resolved promise’s `.then` or a 0 ms `setTimeout`?', 'Mana yang berjalan lebih dulu: `.then` dari promise yang sudah resolved atau `setTimeout` 0 ms?'),
    [('The timer', 'Timer-nya'), ('The promise callback', 'Callback promise-nya'), ('Random', 'Acak')], 1,
    ('Microtasks (promise callbacks) run before the next task (timer).', 'Microtask (callback promise) berjalan sebelum task berikutnya (timer).')),
  Q(('What does `Promise.all` do when one promise rejects?', 'Apa yang dilakukan `Promise.all` ketika satu promise ditolak?'),
    [('Waits for the others and ignores it', 'Menunggu yang lain dan mengabaikannya'), ('Rejects immediately with that error', 'Langsung ditolak dengan error itu'), ('Retries it', 'Mencobanya lagi')], 1,
    ('Use `Promise.allSettled` to wait for all regardless.', 'Pakai `Promise.allSettled` untuk menunggu semuanya apa pun hasilnya.')),
  Q(('Does `async` make a function run on another thread?', 'Apakah `async` membuat fungsi berjalan di thread lain?'),
    [('Yes', 'Ya'), ('No; it returns a promise and can `await`, on the same thread', 'Tidak; ia mengembalikan promise dan bisa `await`, di thread yang sama'), ('Only in Node.js', 'Hanya di Node.js')], 1,
    ('Parallel work needs Web Workers or worker threads.', 'Pekerjaan paralel butuh Web Worker atau worker thread.')),
  Q(('What does a long synchronous loop do to timers?', 'Apa akibat loop sinkron yang panjang pada timer?'),
    [('Nothing', 'Tidak ada'), ('Delays them until the loop finishes', 'Menundanya sampai loop selesai'), ('Cancels them', 'Membatalkannya')], 1,
    ('The event loop cannot run callbacks while your code is running.', 'Event loop tidak bisa menjalankan callback selama kodemu sedang berjalan.')),
], [
  T(('Finish order', 'Urutan selesai'),
    ('''
    Each line holds a task name and a delay in milliseconds (delays differ by at least 30 ms). Start all tasks **concurrently**: each waits its delay with a promise around `setTimeout` and then prints `done <name>`. After all finish, print the names in input order on one line, as returned by `Promise.all`.
    ''', '''
    Setiap baris berisi nama task dan jeda dalam milidetik (semua jeda berbeda minimal 30 ms). Mulai semua task **bersamaan**: masing-masing menunggu jedanya dengan promise di sekitar `setTimeout` lalu mencetak `done <nama>`. Setelah semua selesai, cetak nama-namanya sesuai urutan input dalam satu baris, seperti yang dikembalikan `Promise.all`.
    '''),
    '''
    const jobs = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push({ name, ms: Number(ms) });
    }
    const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
    async function task(name, ms) {
      @TODO@
      return name;
    }
    const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
    console.log(results.join(" "));
    ''',
    '''
    const jobs = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push({ name, ms: Number(ms) });
    }
    const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
    async function task(name, ms) {
      await sleep(ms);
      console.log("done", name);
      return name;
    }
    const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
    console.log(results.join(" "));
    ''',
    [('slow 120\nfast 30\nmid 70\n', 'done fast\ndone mid\ndone slow\nslow fast mid\n'), ('a 40\nb 80\n', 'done a\ndone b\na b\n'), ('only 10\n', 'done only\nonly\n')],
    ('''
    **Theory.** `jobs.map((j) => task(...))` starts every task immediately; each one awaits its own timer, so "done" lines appear in order of delay. `Promise.all` keeps results in the order of its input array.

    **Practice.** Awaiting inside a `for` loop (`for (const j of jobs) await task(...)`) would run them one after another, in input order, and take the sum of the delays.
    ''', '''
    **Teori.** `jobs.map((j) => task(...))` langsung memulai setiap task; masing-masing menunggu timer-nya sendiri, sehingga baris "done" muncul sesuai urutan jeda. `Promise.all` menyimpan hasilnya sesuai urutan array input.

    **Praktik.** Melakukan await di dalam loop `for` (`for (const j of jobs) await task(...)`) akan menjalankannya satu per satu, sesuai urutan input, dan butuh waktu sebanyak jumlah semua jeda.
    ''')),
  T(('Limited concurrency', 'Konkurensi terbatas'),
    ('''
    The first line holds a limit `k`, the following lines `name ms` jobs. Run the jobs so that **at most `k` run at the same time**: start the first `k`; whenever one finishes, start the next in input order. Each job prints `start <name>` when it starts and `done <name>` when it finishes. Finally print `max <m>`, the largest number of jobs that ran at once.
    ''', '''
    Baris pertama berisi batas `k`, baris-baris berikutnya pekerjaan `nama ms`. Jalankan pekerjaannya sehingga **paling banyak `k` berjalan bersamaan**: mulai `k` yang pertama; setiap kali satu selesai, mulai yang berikutnya sesuai urutan input. Setiap pekerjaan mencetak `start <nama>` saat dimulai dan `done <nama>` saat selesai. Terakhir cetak `max <m>`, jumlah pekerjaan terbanyak yang pernah berjalan sekaligus.
    '''),
    '''
    const k = Number(prompt());
    const jobs = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push({ name, ms: Number(ms) });
    }
    const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
    let running = 0;
    let max = 0;
    @TODO@
    console.log("max", max);
    ''',
    '''
    const k = Number(prompt());
    const jobs = [];
    let line;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push({ name, ms: Number(ms) });
    }
    const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
    let running = 0;
    let max = 0;
    let next = 0;
    async function worker() {
      while (next < jobs.length) {
        const job = jobs[next++];
        running++;
        max = Math.max(max, running);
        console.log("start", job.name);
        await sleep(job.ms);
        console.log("done", job.name);
        running--;
      }
    }
    await Promise.all(Array.from({ length: k }, worker));
    console.log("max", max);
    ''',
    [('2\na 100\nb 40\nc 40\n', 'start a\nstart b\ndone b\nstart c\ndone c\ndone a\nmax 2\n'), ('1\nx 20\ny 20\n', 'start x\ndone x\nstart y\ndone y\nmax 1\n'), ('3\np 30\n', 'start p\ndone p\nmax 1\n')],
    ('''
    **Theory.** Starting `k` "worker" loops that each take the next job from a shared index is a simple way to limit concurrency (a pool). Only one piece of code runs at a time, so `next++` and `running` need no lock.

    **Practice.** If there are fewer jobs than `k`, extra workers find no work and finish at once, so `max` stays correct. Libraries such as `p-limit` package the same idea.
    ''', '''
    **Teori.** Memulai `k` loop "pekerja" yang masing-masing mengambil pekerjaan berikutnya dari indeks bersama adalah cara sederhana membatasi konkurensi (sebuah pool). Hanya satu potong kode yang berjalan pada satu waktu, jadi `next++` dan `running` tidak butuh lock.

    **Praktik.** Jika pekerjaannya lebih sedikit dari `k`, pekerja tambahan tidak menemukan pekerjaan dan langsung selesai, sehingga `max` tetap benar. Pustaka seperti `p-limit` mengemas ide yang sama.
    ''')),
])

exam(L, 'testing', [
  Q(('What does `console.assert(1 === 2, "math")` do?', 'Apa yang dilakukan `console.assert(1 === 2, "math")`?'),
    [('Throws', 'Melempar error'), ('Reports "Assertion failed: math" and continues', 'Melaporkan "Assertion failed: math" lalu lanjut'), ('Nothing', 'Tidak ada')], 1,
    ('It only reports; `assert` from `node:assert` throws.', 'Ia hanya melapor; `assert` dari `node:assert` melempar error.')),
  Q(('How do you run tests written with `node:test`?', 'Bagaimana menjalankan tes yang ditulis dengan `node:test`?'),
    [('`node --test`', '`node --test`'), ('`npm test-runner`', '`npm test-runner`'), ('`node test.js --assert`', '`node test.js --assert`')], 0,
    ('It finds test files and runs them.', 'Ia menemukan file tes lalu menjalankannya.')),
  Q(('Why pass dependencies such as the clock into a function?', 'Mengapa mengoper dependensi seperti jam ke dalam fungsi?'),
    [('Speed', 'Kecepatan'), ('So tests can control them and get repeatable results', 'Agar tes bisa mengendalikannya dan mendapat hasil yang bisa diulang'), ('It is required by JavaScript', 'Diwajibkan JavaScript')], 1,
    ('Fakes replace what you cannot control.', 'Tiruan menggantikan hal yang tidak bisa kamu kendalikan.')),
  Q(('Which framework is common in projects built with Vite?', 'Framework mana yang umum di proyek yang dibangun dengan Vite?'),
    [('Vitest', 'Vitest'), ('JUnit', 'JUnit'), ('pytest', 'pytest')], 0,
    ('Vitest shares Vite’s configuration; Jest is common in older projects.', 'Vitest berbagi konfigurasi dengan Vite; Jest umum di proyek lama.')),
], [
  T(('Make the tests pass', 'Buat tesnya lolos'),
    ('''
    The starter has a buggy `slugify(title)` and tests. A slug is the title in lower case, with every run of characters that are not `a`–`z` or `0`–`9` replaced by one `-`, and no `-` at either end. Fix it so the tests pass; the program then prints `all tests pass` and the slug of the input line.
    ''', '''
    Kode awal berisi `slugify(title)` yang punya bug beserta tesnya. Slug adalah judul dalam huruf kecil, dengan setiap rangkaian karakter yang bukan `a`–`z` atau `0`–`9` diganti satu `-`, dan tanpa `-` di kedua ujung. Perbaiki agar tesnya lolos; program lalu mencetak `all tests pass` dan slug dari baris input.
    '''),
    '''
    function slugify(title) {
      @TODO@
      return title.toLowerCase().replaceAll(" ", "-");
    }

    function check(actual, expected) {
      if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
    }
    check(slugify("Hello World"), "hello-world");
    check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
    check(slugify("a--b"), "a-b");
    check(slugify("!!!"), "");
    console.log("all tests pass");
    console.log(slugify(prompt()));
    ''',
    '''
    function slugify(title) {
      return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
    }

    function check(actual, expected) {
      if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
    }
    check(slugify("Hello World"), "hello-world");
    check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
    check(slugify("a--b"), "a-b");
    check(slugify("!!!"), "");
    console.log("all tests pass");
    console.log(slugify(prompt()));
    ''',
    [('Learn Rust in 2026!\n', 'all tests pass\nlearn-rust-in-2026\n'), ('?! ?!\n', 'all tests pass\n\n'), ('Café au lait\n', 'all tests pass\ncaf-au-lait\n')],
    ('''
    **Theory.** Each `check` line states one expected behaviour; when one throws, its message shows both values. The edge cases (leading spaces, punctuation, repeated separators, nothing left) are exactly where a one-line version breaks.

    **Practice.** `/[^a-z0-9]+/g` matches each run of unwanted characters and replaces it with one `-`; `/^-+|-+$/g` trims dashes at both ends. `é` is not in `a`–`z`, so it acts as a separator; supporting accents would be a new requirement with new tests.
    ''', '''
    **Teori.** Setiap baris `check` menyatakan satu perilaku yang diharapkan; ketika salah satunya melempar error, pesannya menampilkan kedua nilai. Kasus tepian (spasi di awal, tanda baca, pemisah berulang, tidak ada yang tersisa) adalah tempat versi satu baris gagal.

    **Praktik.** `/[^a-z0-9]+/g` mencocokkan setiap rangkaian karakter yang tidak diinginkan dan menggantinya dengan satu `-`; `/^-+|-+$/g` memangkas tanda strip di kedua ujung. `é` tidak termasuk `a`–`z`, jadi ia menjadi pemisah; mendukung huruf beraksen adalah kebutuhan baru dengan tes baru.
    ''')),
  T(('Test with a fake clock', 'Menguji dengan jam palsu'),
    ('''
    `greeting(hours, minutes)` must return `Good morning` from 05:00 to 11:59, `Good afternoon` from 12:00 to 17:59 and `Good evening` otherwise. It takes the time as parameters, so it can be tested without the real clock. Implement it; the program reads `HH:MM` lines and prints the greeting for each.
    ''', '''
    `greeting(hours, minutes)` harus mengembalikan `Good morning` dari 05:00 sampai 11:59, `Good afternoon` dari 12:00 sampai 17:59, dan `Good evening` selain itu. Fungsi ini menerima waktu sebagai parameter, sehingga bisa diuji tanpa jam sungguhan. Implementasikan; program membaca baris `HH:MM` lalu mencetak salam untuk masing-masing.
    '''),
    '''
    function greeting(hours, minutes) {
      @TODO@
      return "";
    }

    let line;
    while ((line = prompt()) !== null) {
      const [h, m] = line.split(":").map(Number);
      console.log(greeting(h, m));
    }
    ''',
    '''
    function greeting(hours, minutes) {
      const t = hours * 60 + minutes;
      if (t >= 5 * 60 && t < 12 * 60) return "Good morning";
      if (t >= 12 * 60 && t < 18 * 60) return "Good afternoon";
      return "Good evening";
    }

    let line;
    while ((line = prompt()) !== null) {
      const [h, m] = line.split(":").map(Number);
      console.log(greeting(h, m));
    }
    ''',
    [('07:30\n', 'Good morning\n'), ('11:59\n12:00\n17:59\n18:00\n', 'Good morning\nGood afternoon\nGood afternoon\nGood evening\n'), ('04:59\n05:00\n00:00\n', 'Good evening\nGood morning\nGood evening\n')],
    ('''
    **Theory.** A function that calls `new Date()` itself gives a different answer every run; taking the time as input makes it a pure function that tests can drive with any value.

    **Practice.** Convert to minutes since midnight and use half-open ranges (`start <= t < end`), so 11:59 and 12:00 land on the correct sides with no gap or overlap.
    ''', '''
    **Teori.** Fungsi yang memanggil `new Date()` sendiri memberi jawaban berbeda di setiap jalan; menerima waktu sebagai input menjadikannya fungsi murni yang bisa dijalankan tes dengan nilai apa pun.

    **Praktik.** Ubah ke menit sejak tengah malam dan pakai rentang setengah terbuka (`awal <= t < akhir`), sehingga 11:59 dan 12:00 berada di sisi yang benar tanpa celah atau tumpang tindih.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which is idiomatic for "name, or a default if missing"?', 'Mana yang idiomatik untuk "nama, atau nilai bawaan jika tidak ada"?'),
    [('`user.name ?? "guest"`', '`user.name ?? "guest"`'), ('`user.name == null ? "guest" : user.name`', '`user.name == null ? "guest" : user.name`'), ('`if (user.name === undefined) …`', '`if (user.name === undefined) …`')], 0,
    ('`??` says exactly that in one operator.', '`??` menyatakan persis hal itu dalam satu operator.')),
  Q(('What is wrong with `for (let i = 0; i < arr.length; i++) out.push(arr[i] * 2)`?', 'Apa salahnya `for (let i = 0; i < arr.length; i++) out.push(arr[i] * 2)`?'),
    [('It does not work', 'Tidak bekerja'), ('Nothing wrong, but `arr.map((x) => x * 2)` says it more directly', 'Tidak salah, tetapi `arr.map((x) => x * 2)` menyatakannya lebih langsung'), ('`push` is deprecated', '`push` sudah usang')], 1,
    ('Array methods name the intent (transform, filter, reduce).', 'Method array menamai maksudnya (ubah, saring, lipat).')),
  Q(('What does `{ ...a, ...b }` do when both have `x`?', 'Apa yang dilakukan `{ ...a, ...b }` ketika keduanya punya `x`?'),
    [('Keeps `a.x`', 'Mempertahankan `a.x`'), ('Keeps `b.x`', 'Mempertahankan `b.x`'), ('Throws', 'Melempar error')], 1,
    ('Later spreads override earlier ones.', 'Spread yang belakangan menimpa yang sebelumnya.')),
  Q(('Which tool finds likely bugs such as unused variables?', 'Alat mana yang menemukan kemungkinan bug seperti variabel yang tidak dipakai?'),
    [('ESLint', 'ESLint'), ('Prettier', 'Prettier'), ('npm', 'npm')], 0,
    ('Prettier only formats.', 'Prettier hanya memformat.')),
], [
  T(('Rewrite in idiomatic style', 'Tulis ulang dengan gaya idiomatik'),
    ('''
    The first line holds names, the second the matching scores. Print each as `rank. name score` from the highest score to the lowest (A to Z on ties), then `best: <name>` and `passed: <n>` (scores of 60 or more). Use destructuring, `map`, `toSorted`, `entries()` and `filter`; no index arithmetic.
    ''', '''
    Baris pertama berisi nama, baris kedua skor yang bersesuaian. Cetak masing-masing sebagai `peringkat. nama skor` dari skor tertinggi ke terendah (A sampai Z jika seri), lalu `best: <nama>` dan `passed: <n>` (skor 60 ke atas). Pakai destructuring, `map`, `toSorted`, `entries()`, dan `filter`; tanpa hitung-hitungan indeks.
    '''),
    '''
    const names = prompt().split(" ");
    const scores = prompt().split(" ").map(Number);
    @TODO@
    ''',
    '''
    const names = prompt().split(" ");
    const scores = prompt().split(" ").map(Number);
    const ranked = names
      .map((name, i) => ({ name, score: scores[i] }))
      .toSorted((a, b) => b.score - a.score || a.name.localeCompare(b.name));
    for (const [i, { name, score }] of ranked.entries()) console.log(`${i + 1}. ${name} ${score}`);
    console.log(`best: ${ranked[0].name}`);
    console.log(`passed: ${scores.filter((s) => s >= 60).length}`);
    ''',
    [('Ana Budi Cici\n95 58 95\n', '1. Ana 95\n2. Cici 95\n3. Budi 58\nbest: Ana\npassed: 2\n'), ('Solo\n60\n', '1. Solo 60\nbest: Solo\npassed: 1\n'), ('d c b a\n10 20 30 40\n', '1. a 40\n2. b 30\n3. c 20\n4. d 10\nbest: a\npassed: 0\n')],
    ('''
    **Theory.** Pairing names and scores into objects first (`map` with the index) keeps each score with its name through the sort. `entries()` yields `[index, value]` pairs, which destructure straight into names.

    **Practice.** Sorting the two arrays separately would break the pairing. `filter(...).length` counts matches clearly; template literals keep the output format readable.
    ''', '''
    **Teori.** Memasangkan nama dan skor menjadi objek lebih dulu (`map` dengan indeks) menjaga setiap skor tetap bersama namanya selama pengurutan. `entries()` menghasilkan pasangan `[indeks, nilai]`, yang langsung di-destructure menjadi nama-nama.

    **Praktik.** Mengurutkan kedua array secara terpisah akan merusak pasangannya. `filter(...).length` menghitung yang cocok dengan jelas; template literal menjaga format output tetap mudah dibaca.
    ''')),
  T(('Group words', 'Mengelompokkan kata'),
    ('''
    Read words until the input ends (any number per line). Group them by first letter (lower case) and print one line per letter in alphabetical order as `letter: words`, the words sorted, unique and separated by `, `. Use `Map` (or `Map.groupBy`) and `Set`.
    ''', '''
    Baca kata sampai input habis (berapa pun per baris). Kelompokkan menurut huruf pertama (huruf kecil) lalu cetak satu baris per huruf sesuai urutan abjad sebagai `huruf: kata-kata`, dengan kata diurutkan, unik, dan dipisah `, `. Pakai `Map` (atau `Map.groupBy`) dan `Set`.
    '''),
    '''
    const words = [];
    let line;
    while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
    @TODO@
    ''',
    '''
    const words = [];
    let line;
    while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
    const groups = Map.groupBy(new Set(words), (w) => w[0]);
    for (const letter of [...groups.keys()].sort()) {
      console.log(`${letter}: ${groups.get(letter).sort().join(", ")}`);
    }
    ''',
    [('apple Avocado banana\ncherry apple\n', 'a: apple, avocado\nb: banana\nc: cherry\n'), ('zeta\n', 'z: zeta\n'), ('b a b a\n', 'a: a\nb: b\n')],
    ('''
    **Theory.** A `Set` removes duplicate words; `Map.groupBy` builds a map from a key function, here the first letter. Maps keep insertion order, so sort the keys before printing.

    **Practice.** Lower-case once while reading, so `Avocado` and `apple` share a group. `filter(Boolean)` drops empty strings that `split(" ")` leaves for repeated spaces.
    ''', '''
    **Teori.** `Set` membuang kata duplikat; `Map.groupBy` membangun map dari fungsi kunci, di sini huruf pertama. Map menyimpan urutan penambahan, jadi urutkan kuncinya sebelum mencetak.

    **Praktik.** Ubah ke huruf kecil sekali saat membaca, agar `Avocado` dan `apple` masuk kelompok yang sama. `filter(Boolean)` membuang string kosong yang ditinggalkan `split(" ")` untuk spasi berulang.
    ''')),
])
