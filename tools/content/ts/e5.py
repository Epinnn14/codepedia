import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'typescript'

exam(L, 'memory', [
  Q(('Which makes a fully independent copy of `{ a: [1, 2] }`?', 'Mana yang membuat salinan yang sepenuhnya mandiri dari `{ a: [1, 2] }`?'),
    [('`{ ...obj }`', '`{ ...obj }`'), ('`structuredClone(obj)`', '`structuredClone(obj)`'), ('`Object.freeze(obj)`', '`Object.freeze(obj)`')], 1,
    ('Spread is shallow; freeze copies nothing.', 'Spread bersifat dangkal; freeze tidak menyalin apa pun.')),
  Q(('What does `as const` do to `["a", "b"]`?', 'Apa yang dilakukan `as const` pada `["a", "b"]`?'),
    [('Makes it a readonly tuple of the literals', 'Menjadikannya tuple readonly berisi literal'), ('Freezes it at run time', 'Membekukannya saat berjalan'), ('Nothing', 'Tidak ada')], 0,
    ('Type `readonly ["a", "b"]`.', 'Tipenya `readonly ["a", "b"]`.')),
  Q(('Why can a growing `Map` used as a cache leak memory?', 'Mengapa `Map` yang terus membesar sebagai cache bisa membocorkan memori?'),
    [('Maps are slow', 'Map lambat'), ('It keeps every key and value reachable', 'Ia membuat setiap kunci dan nilai tetap terjangkau'), ('Maps cannot be garbage collected', 'Map tidak bisa di-garbage collect')], 1,
    ('Reachable objects are never collected.', 'Objek yang terjangkau tidak pernah dikumpulkan.')),
], [
  T(('Immutable update', 'Pembaruan imutabel'),
    ('''
    The first line is a JSON array of todos `{ id, title, done }`. Each later line is `done <id>`, `rename <id> <title…>` or `remove <id>`. Apply each with a function that returns a **new** array (unknown ids change nothing). Finally print the original JSON unchanged, then the final array as JSON.
    ''', '''
    Baris pertama adalah array JSON berisi todo `{ id, title, done }`. Setiap baris berikutnya berisi `done <id>`, `rename <id> <judul…>`, atau `remove <id>`. Terapkan masing-masing dengan fungsi yang mengembalikan array **baru** (id yang tidak dikenal tidak mengubah apa pun). Terakhir cetak JSON aslinya tanpa perubahan, lalu array akhirnya sebagai JSON.
    '''),
    '''
    type Todo = Readonly<{ id: number; title: string; done: boolean }>;

    function apply(todos: readonly Todo[], command: string): readonly Todo[] {
      const [cmd, idText, ...rest] = command.split(" ");
      const id = Number(idText);
      @TODO@
      return todos;
    }

    const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
    let todos = original;
    let line: string | null;
    while ((line = prompt()) !== null) todos = apply(todos, line);
    console.log(JSON.stringify(original));
    console.log(JSON.stringify(todos));
    ''',
    '''
    type Todo = Readonly<{ id: number; title: string; done: boolean }>;

    function apply(todos: readonly Todo[], command: string): readonly Todo[] {
      const [cmd, idText, ...rest] = command.split(" ");
      const id = Number(idText);
      switch (cmd) {
        case "done":
          return todos.map((t) => (t.id === id ? { ...t, done: true } : t));
        case "rename":
          return todos.map((t) => (t.id === id ? { ...t, title: rest.join(" ") } : t));
        case "remove":
          return todos.filter((t) => t.id !== id);
        default:
          return todos;
      }
    }

    const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
    let todos = original;
    let line: string | null;
    while ((line = prompt()) !== null) todos = apply(todos, line);
    console.log(JSON.stringify(original));
    console.log(JSON.stringify(todos));
    ''',
    [('[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]\ndone 2\nrename 1 buy rice\n',
      '[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]\n[{"id":1,"title":"buy rice","done":false},{"id":2,"title":"b","done":true}]\n'),
     ('[{"id":1,"title":"x","done":true}]\nremove 1\n', '[{"id":1,"title":"x","done":true}]\n[]\n'),
     ('[{"id":5,"title":"y","done":false}]\ndone 9\nremove 7\n', '[{"id":5,"title":"y","done":false}]\n[{"id":5,"title":"y","done":false}]\n')],
    ('''
    **Theory.** `readonly Todo[]` and `Readonly<…>` forbid mutation at compile time, so the only way to "change" the list is to build a new one. Unchanged items are reused, not copied.

    **Practice.** `map` with a spread replaces one item, `filter` removes one; both leave the input alone, which is why printing `original` at the end still shows the first state.
    ''', '''
    **Teori.** `readonly Todo[]` dan `Readonly<…>` melarang perubahan saat kompilasi, sehingga satu-satunya cara "mengubah" daftarnya adalah membangun daftar baru. Item yang tidak berubah dipakai ulang, bukan disalin.

    **Praktik.** `map` dengan spread mengganti satu item, `filter` membuang satu; keduanya membiarkan input apa adanya, itulah sebabnya mencetak `original` di akhir tetap memperlihatkan keadaan pertama.
    ''')),
  T(('Copies and sharing', 'Salinan dan berbagi'),
    ('''
    The input line holds numbers for a grid size `rows cols`. Create `grid` filled with 0 using `Array.from`, then `alias = grid`, `shallow = [...grid]` and `deep = structuredClone(grid)`. Set `alias[0][0] = 1`, `shallow[0][1] = 2` (if cols > 1), `deep[0][0] = 9`, and push `[7]` onto `shallow`. Print `grid`, `shallow` and `deep` as JSON, then `grid === alias`, `grid === shallow` and `grid[0] === shallow[0]`.
    ''', '''
    Baris input berisi ukuran grid `baris kolom`. Buat `grid` berisi 0 dengan `Array.from`, lalu `alias = grid`, `shallow = [...grid]`, dan `deep = structuredClone(grid)`. Set `alias[0][0] = 1`, `shallow[0][1] = 2` (jika kolom > 1), `deep[0][0] = 9`, dan dorong `[7]` ke `shallow`. Cetak `grid`, `shallow`, dan `deep` sebagai JSON, lalu `grid === alias`, `grid === shallow`, dan `grid[0] === shallow[0]`.
    '''),
    '''
    const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
    @TODO@
    ''',
    '''
    const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
    const grid: number[][] = Array.from({ length: rows }, () => Array<number>(cols).fill(0));
    const alias = grid;
    const shallow = [...grid];
    const deep = structuredClone(grid);
    alias[0][0] = 1;
    if (cols > 1) shallow[0][1] = 2;
    deep[0][0] = 9;
    shallow.push([7]);
    console.log(JSON.stringify(grid));
    console.log(JSON.stringify(shallow));
    console.log(JSON.stringify(deep));
    console.log(grid === alias, grid === shallow, grid[0] === shallow[0]);
    ''',
    [('2 2\n', '[[1,2],[0,0]]\n[[1,2],[0,0],[7]]\n[[9,0],[0,0]]\ntrue false true\n'), ('1 1\n', '[[1]]\n[[1],[7]]\n[[9]]\ntrue false true\n'), ('2 3\n', '[[1,2,0],[0,0,0]]\n[[1,2,0],[0,0,0],[7]]\n[[9,0,0],[0,0,0]]\ntrue false true\n')],
    ('''
    **Theory.** `alias` is the same array; `shallow` is a new outer array holding the same row arrays; `deep` copies every level. So changes through `alias` and `shallow[0]` reach `grid`, but `deep` and the pushed row do not.

    **Practice.** `Array.from` with a function creates a separate row each time; `fill` with an array would share one row. `===` compares references, which makes the sharing visible.
    ''', '''
    **Teori.** `alias` adalah array yang sama; `shallow` adalah array luar baru yang memuat array baris yang sama; `deep` menyalin setiap tingkat. Jadi perubahan lewat `alias` dan `shallow[0]` sampai ke `grid`, tetapi `deep` dan baris yang didorong tidak.

    **Praktik.** `Array.from` dengan fungsi membuat baris terpisah setiap kali; `fill` dengan sebuah array akan membuat satu baris dipakai bersama. `===` membandingkan referensi, sehingga pembagiannya terlihat.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What does `await Promise.all([a(), b()])` do if `b()` rejects?', 'Apa yang dilakukan `await Promise.all([a(), b()])` jika `b()` ditolak?'),
    [('Returns `[result, undefined]`', 'Mengembalikan `[hasil, undefined]`'), ('Throws b’s error at the await', 'Melempar error dari b di titik await'), ('Waits forever', 'Menunggu selamanya')], 1,
    ('Use `allSettled` to get every outcome.', 'Pakai `allSettled` untuk mendapat setiap hasil.')),
  Q(('What is the return type of `async function f() { return 1; }`?', 'Apa tipe kembali `async function f() { return 1; }`?'),
    [('`number`', '`number`'), ('`Promise<number>`', '`Promise<number>`'), ('`void`', '`void`')], 1,
    ('async functions always return promises.', 'Fungsi async selalu mengembalikan promise.')),
  Q(('Two `await sleep(100)` in a row take about…', 'Dua `await sleep(100)` berturut-turut butuh sekitar…'),
    [('100 ms', '100 ms'), ('200 ms', '200 ms'), ('0 ms', '0 ms')], 1,
    ('Sequential awaits add up.', 'Await yang berurutan dijumlahkan.')),
], [
  T(('Concurrent fetches', 'Pengambilan konkuren'),
    ('''
    Each line is `name delay` (milliseconds, all different). Simulate fetching each with `fetchItem(name, ms): Promise<string>` that waits `ms` and resolves to `<name>:ok`, or rejects with `Error("<name> failed")` when the name starts with `x`. Start all at once, print `done <name>` as each finishes successfully, then print the `allSettled` results in input order as `ok <value>` or `failed <message>`.
    ''', '''
    Setiap baris berisi `nama jeda` (milidetik, semuanya berbeda). Simulasikan pengambilan masing-masing dengan `fetchItem(name, ms): Promise<string>` yang menunggu `ms` lalu selesai dengan `<nama>:ok`, atau ditolak dengan `Error("<nama> failed")` ketika namanya diawali `x`. Mulai semuanya sekaligus, cetak `done <nama>` setiap kali satu selesai dengan sukses, lalu cetak hasil `allSettled` sesuai urutan input sebagai `ok <nilai>` atau `failed <pesan>`.
    '''),
    '''
    const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

    async function fetchItem(name: string, ms: number): Promise<string> {
      @TODO@
      return "";
    }

    const jobs: [string, number][] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push([name, Number(ms)]);
    }
    ''',
    '''
    const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

    async function fetchItem(name: string, ms: number): Promise<string> {
      await sleep(ms);
      if (name.startsWith("x")) throw new Error(`${name} failed`);
      console.log(`done ${name}`);
      return `${name}:ok`;
    }

    const jobs: [string, number][] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, ms] = line.split(" ");
      jobs.push([name, Number(ms)]);
    }
    const results = await Promise.allSettled(jobs.map(([name, ms]) => fetchItem(name, ms)));
    for (const r of results) {
      console.log(r.status === "fulfilled" ? `ok ${r.value}` : `failed ${(r.reason as Error).message}`);
    }
    ''',
    [('slow 90\nfast 10\nmid 50\n', 'done fast\ndone mid\ndone slow\nok slow:ok\nok fast:ok\nok mid:ok\n'), ('a 40\nxb 10\n', 'done a\nok a:ok\nfailed xb failed\n'), ('xonly 5\n', 'failed xonly failed\n')],
    ('''
    **Theory.** Calling `fetchItem` for every job before awaiting starts them all; each finishes after its own delay. `allSettled` waits for all and keeps input order, reporting each outcome without rejecting.

    **Practice.** Narrow each settled result with `r.status`: `value` exists only on fulfilled results and `reason` (typed `any`) only on rejected ones. Top-level `await` keeps the code flat.
    ''', '''
    **Teori.** Memanggil `fetchItem` untuk setiap pekerjaan sebelum melakukan await akan memulai semuanya; masing-masing selesai setelah jedanya sendiri. `allSettled` menunggu semuanya dan menjaga urutan input, melaporkan setiap hasil tanpa ditolak.

    **Praktik.** Persempit setiap hasil dengan `r.status`: `value` hanya ada pada hasil fulfilled dan `reason` (bertipe `any`) hanya pada yang rejected. `await` di tingkat atas menjaga kode tetap datar.
    ''')),
  T(('Retry with backoff', 'Mencoba ulang dengan jeda'),
    ('''
    The first line holds `failures maxTries`. An operation fails (throws `Error("busy")`) the first `failures` times it is called and then returns `"done"`. Write `retry<T>(op: () => Promise<T>, maxTries: number): Promise<T>` that waits 10, 20, 40 … ms between attempts and prints `attempt <n> failed: busy` after each failure. Print the final result, or `gave up after <maxTries>` when every attempt failed.
    ''', '''
    Baris pertama berisi `kegagalan maksCoba`. Sebuah operasi gagal (melempar `Error("busy")`) pada `kegagalan` panggilan pertama lalu mengembalikan `"done"`. Tulis `retry<T>(op: () => Promise<T>, maxTries: number): Promise<T>` yang menunggu 10, 20, 40 … ms di antara percobaan dan mencetak `attempt <n> failed: busy` setelah setiap kegagalan. Cetak hasil akhirnya, atau `gave up after <maksCoba>` jika semua percobaan gagal.
    '''),
    '''
    const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
    const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
    let calls = 0;
    const op = async (): Promise<string> => {
      calls++;
      if (calls <= failures) throw new Error("busy");
      return "done";
    };

    async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
      @TODO@
      return fn();
    }

    try {
      console.log(await retry(op, maxTries));
    } catch {
      console.log(`gave up after ${maxTries}`);
    }
    ''',
    '''
    const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
    const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
    let calls = 0;
    const op = async (): Promise<string> => {
      calls++;
      if (calls <= failures) throw new Error("busy");
      return "done";
    };

    async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
      let delay = 10;
      for (let attempt = 1; ; attempt++) {
        try {
          return await fn();
        } catch (e) {
          console.log(`attempt ${attempt} failed: ${(e as Error).message}`);
          if (attempt >= tries) throw e;
          await sleep(delay);
          delay *= 2;
        }
      }
    }

    try {
      console.log(await retry(op, maxTries));
    } catch {
      console.log(`gave up after ${maxTries}`);
    }
    ''',
    [('2 5\n', 'attempt 1 failed: busy\nattempt 2 failed: busy\ndone\n'), ('0 3\n', 'done\n'), ('3 3\n', 'attempt 1 failed: busy\nattempt 2 failed: busy\nattempt 3 failed: busy\ngave up after 3\n')],
    ('''
    **Theory.** `return await fn()` inside `try` is needed: without `await`, a rejected promise would be returned unhandled and the `catch` would never see it. The generic `T` passes the operation's result type through.

    **Practice.** Double the delay after each failure (exponential backoff) and rethrow after the last attempt, so the caller decides what "giving up" means.
    ''', '''
    **Teori.** `return await fn()` di dalam `try` itu perlu: tanpa `await`, promise yang ditolak akan dikembalikan tanpa ditangani dan `catch` tidak pernah melihatnya. Generic `T` meneruskan tipe hasil operasinya.

    **Praktik.** Gandakan jeda setelah setiap kegagalan (exponential backoff) dan lempar ulang setelah percobaan terakhir, agar pemanggil yang memutuskan arti "menyerah".
    ''')),
])

exam(L, 'testing', [
  Q(('What does `@ts-expect-error` do when the next line has no error?', 'Apa yang dilakukan `@ts-expect-error` ketika baris berikutnya tidak punya error?'),
    [('Nothing', 'Tidak ada'), ('Reports an unused directive error', 'Melaporkan error direktif yang tidak terpakai'), ('Deletes the line', 'Menghapus barisnya')], 1,
    ('That is how it tests that wrong code is rejected.', 'Begitulah cara ia menguji bahwa kode yang salah ditolak.')),
  Q(('Which runner is the usual choice in a Vite project?', 'Runner mana yang biasa dipilih di proyek Vite?'),
    [('Vitest', 'Vitest'), ('JUnit', 'JUnit'), ('pytest', 'pytest')], 0,
    ('It shares Vite’s configuration.', 'Ia berbagi konfigurasi dengan Vite.')),
  Q(('Why pass the current time into a function instead of calling `new Date()` inside?', 'Mengapa mengoper waktu sekarang ke dalam fungsi alih-alih memanggil `new Date()` di dalamnya?'),
    [('Dates are slow', 'Tanggal itu lambat'), ('Tests can supply fixed times and get repeatable results', 'Tes bisa memberikan waktu tetap dan mendapat hasil yang bisa diulang'), ('TypeScript requires it', 'TypeScript mewajibkannya')], 1,
    ('Pure functions are easy to test.', 'Fungsi murni mudah diuji.')),
], [
  T(('Make the tests pass', 'Buat tesnya lolos'),
    ('''
    The starter contains a small test harness and a buggy `slugify`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `slugify`; the program prints the harness results, then the slug of each input line.
    ''', '''
    Kode awal berisi harness tes kecil dan `slugify` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `slugify`; program mencetak hasil harness, lalu slug dari setiap baris input.
    '''),
    '''
    function slugify(title: string): string {
      @TODO@
      return title.toLowerCase().replaceAll(" ", "-");
    }

    const cases: [string, string][] = [
      ["Hello World", "hello-world"],
      ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
      ["!!!", ""],
    ];
    let failed = 0;
    for (const [input, expected] of cases) {
      const actual = slugify(input);
      if (actual !== expected) {
        failed++;
        console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
      }
    }
    console.log(failed ? `${failed} failed` : "all tests pass");
    let line: string | null;
    while ((line = prompt()) !== null) console.log(slugify(line));
    ''',
    '''
    function slugify(title: string): string {
      return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
    }

    const cases: [string, string][] = [
      ["Hello World", "hello-world"],
      ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
      ["!!!", ""],
    ];
    let failed = 0;
    for (const [input, expected] of cases) {
      const actual = slugify(input);
      if (actual !== expected) {
        failed++;
        console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
      }
    }
    console.log(failed ? `${failed} failed` : "all tests pass");
    let line: string | null;
    while ((line = prompt()) !== null) console.log(slugify(line));
    ''',
    [('Learn Rust in 2026!\n', 'all tests pass\nlearn-rust-in-2026\n'), ('a--b\n', 'all tests pass\na-b\n'), ('Café au lait\n', 'all tests pass\ncaf-au-lait\n')],
    ('''
    **Theory.** Table-driven tests list input and expected output together; the harness compares each and reports all failures, not just the first. The edge cases (spaces at the ends, punctuation, nothing left) are where naive code breaks.

    **Practice.** `/[^a-z0-9]+/g` replaces each run of unwanted characters with one `-`, then `/^-+|-+$/g` trims dashes at both ends. Run the tests after each change until they all pass.
    ''', '''
    **Teori.** Tes berbasis tabel mendaftar input dan output yang diharapkan bersama-sama; harness membandingkan masing-masing dan melaporkan semua kegagalan, bukan hanya yang pertama. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat kode naif gagal.

    **Praktik.** `/[^a-z0-9]+/g` mengganti setiap rangkaian karakter yang tidak diinginkan dengan satu `-`, lalu `/^-+|-+$/g` memangkas tanda strip di kedua ujung. Jalankan tes setelah setiap perubahan sampai semuanya lolos.
    ''')),
  T(('Testable time', 'Waktu yang bisa diuji'),
    ('''
    Write `isOpen(day: number, minutes: number): boolean` for a shop open Monday to Friday (days 1–5) from 08:00 to 17:00 and Saturday (6) from 09:00 to 13:00, closed Sunday (0); closing time itself is closed. Each line is `day HH:MM`; print `open` or `closed`.
    ''', '''
    Tulis `isOpen(day: number, minutes: number): boolean` untuk toko yang buka Senin sampai Jumat (hari 1–5) pukul 08:00 sampai 17:00 dan Sabtu (6) pukul 09:00 sampai 13:00, tutup hari Minggu (0); tepat di jam tutup sudah dianggap tutup. Setiap baris berisi `hari HH:MM`; cetak `open` atau `closed`.
    '''),
    '''
    function isOpen(day: number, minutes: number): boolean {
      @TODO@
      return false;
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [day, time] = line.split(" ");
      const [h, m] = time.split(":").map(Number);
      console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
    }
    ''',
    '''
    const HOURS: Record<number, [open: number, close: number] | undefined> = {
      1: [480, 1020], 2: [480, 1020], 3: [480, 1020], 4: [480, 1020], 5: [480, 1020],
      6: [540, 780],
    };

    function isOpen(day: number, minutes: number): boolean {
      const hours = HOURS[day];
      if (!hours) return false;
      const [open, close] = hours;
      return minutes >= open && minutes < close;
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const [day, time] = line.split(" ");
      const [h, m] = time.split(":").map(Number);
      console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
    }
    ''',
    [('1 08:00\n', 'open\n'), ('5 16:59\n5 17:00\n6 12:30\n6 13:00\n', 'open\nclosed\nopen\nclosed\n'), ('0 10:00\n3 07:59\n6 08:30\n', 'closed\nclosed\nclosed\n')],
    ('''
    **Theory.** Because the day and time are parameters, the function is pure: the same input always gives the same answer, so tests can check Sunday or 16:59 at any moment instead of waiting for the real clock.

    **Practice.** Convert times to minutes and use half-open ranges (`open <= t < close`). A table of opening hours is easier to read and change than a chain of `if`s; `undefined` marks closed days.
    ''', '''
    **Teori.** Karena hari dan waktunya adalah parameter, fungsinya murni: input yang sama selalu memberi jawaban yang sama, sehingga tes bisa memeriksa hari Minggu atau pukul 16:59 kapan saja tanpa menunggu jam sungguhan.

    **Praktik.** Ubah waktu menjadi menit dan pakai rentang setengah terbuka (`buka <= t < tutup`). Tabel jam buka lebih mudah dibaca dan diubah daripada rangkaian `if`; `undefined` menandai hari tutup.
    ''')),
])

exam(L, 'idioms', [
  Q(('What does `const cfg = {...} satisfies Config` give you?', 'Apa yang kamu dapat dari `const cfg = {...} satisfies Config`?'),
    [('A check against Config while keeping the precise inferred type', 'Pemeriksaan terhadap Config sambil mempertahankan tipe inferensi yang tepat'), ('A conversion to Config', 'Konversi menjadi Config'), ('Nothing at compile time', 'Tidak ada apa pun saat kompilasi')], 0,
    ('Unlike an annotation, it does not widen.', 'Tidak seperti anotasi, ia tidak melebarkan.')),
  Q(('Which is usually preferred for a fixed set of string values?', 'Mana yang biasanya dipilih untuk sekumpulan nilai string yang tetap?'),
    [('A union of string literals', 'Union dari literal string'), ('`any`', '`any`'), ('A numeric enum', 'Enum numerik')], 0,
    ('No run-time code, full checking.', 'Tanpa kode saat berjalan, pemeriksaan penuh.')),
  Q(('What is risky about `value as User`?', 'Apa yang berisiko dari `value as User`?'),
    [('It is slow', 'Lambat'), ('It skips checking; if wrong, the bug surfaces later', 'Ia melewati pemeriksaan; jika salah, bug-nya muncul belakangan'), ('It copies the value', 'Ia menyalin nilainya')], 1,
    ('Prefer narrowing or a type guard.', 'Utamakan penyempitan atau type guard.')),
], [
  T(('State machine', 'Mesin keadaan'),
    ('''
    Model a request as `type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string }`. Events (one per line): `start <t>`, `success <data>`, `fail <message>`, `reset`. Valid transitions: idle → loading (start), loading → ok (success) or error (fail), ok or error → idle (reset). Print the state after each event as `idle`, `loading since <t>`, `ok <data>` or `error <message>`; an invalid event prints `ignored <event>` and keeps the state.
    ''', '''
    Modelkan sebuah request sebagai `type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string }`. Event (satu per baris): `start <t>`, `success <data>`, `fail <pesan>`, `reset`. Transisi yang sah: idle → loading (start), loading → ok (success) atau error (fail), ok atau error → idle (reset). Cetak keadaan setelah setiap event sebagai `idle`, `loading since <t>`, `ok <data>`, atau `error <pesan>`; event yang tidak sah mencetak `ignored <event>` dan keadaannya tetap.
    '''),
    '''
    type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

    function next(state: State, event: string, arg: string): State | null {
      @TODO@
      return null;
    }

    function show(state: State): string {
      return state.s;
    }

    let state: State = { s: "idle" };
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [event, ...rest] = line.split(" ");
      const updated = next(state, event, rest.join(" "));
      if (updated) {
        state = updated;
        console.log(show(state));
      } else console.log(`ignored ${event}`);
    }
    ''',
    '''
    type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

    function next(state: State, event: string, arg: string): State | null {
      switch (state.s) {
        case "idle":
          return event === "start" ? { s: "loading", since: Number(arg) } : null;
        case "loading":
          if (event === "success") return { s: "ok", data: arg };
          if (event === "fail") return { s: "error", message: arg };
          return null;
        case "ok":
        case "error":
          return event === "reset" ? { s: "idle" } : null;
      }
    }

    function show(state: State): string {
      switch (state.s) {
        case "idle": return "idle";
        case "loading": return `loading since ${state.since}`;
        case "ok": return `ok ${state.data}`;
        case "error": return `error ${state.message}`;
      }
    }

    let state: State = { s: "idle" };
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [event, ...rest] = line.split(" ");
      const updated = next(state, event, rest.join(" "));
      if (updated) {
        state = updated;
        console.log(show(state));
      } else console.log(`ignored ${event}`);
    }
    ''',
    [('start 5\nsuccess 3 items\nreset\n', 'loading since 5\nok 3 items\nidle\n'), ('success x\nstart 1\nfail timed out\nstart 2\n', 'ignored success\nloading since 1\nerror timed out\nignored start\n'), ('reset\nstart 0\nreset\n', 'ignored reset\nloading since 0\nignored reset\n')],
    ('''
    **Theory.** A discriminated union lists only the states that can exist, and each state carries only its own data, so "ok with an error message" cannot even be written. Switching on `s` narrows to the right fields.

    **Practice.** Put all transitions in one pure `next` function that returns `null` for invalid events; the caller decides what to print. Both `switch`es cover every state, so no default is needed.
    ''', '''
    **Teori.** Discriminated union hanya mendaftar keadaan yang mungkin ada, dan setiap keadaan hanya membawa datanya sendiri, sehingga "ok dengan pesan error" bahkan tidak bisa ditulis. Switch pada `s` mempersempit ke field yang benar.

    **Praktik.** Taruh semua transisi di satu fungsi murni `next` yang mengembalikan `null` untuk event yang tidak sah; pemanggil yang memutuskan apa yang dicetak. Kedua `switch` mencakup setiap keadaan, jadi tidak butuh default.
    ''')),
  T(('Clean up the code', 'Rapikan kodenya'),
    ('''
    The starter works but leans on `any` and index loops. Rewrite `summary` with a typed parameter, `filter`, `map`, `reduce`, destructuring and template literals; keep the same output. Each input line is `name qty price`; print `name×qty` for items with qty ≥ 1 joined by `, ` and ` = <total>` (with `id-ID` thousands), or `nothing to show`.
    ''', '''
    Kode awal sudah bekerja tetapi bergantung pada `any` dan loop indeks. Tulis ulang `summary` dengan parameter bertipe, `filter`, `map`, `reduce`, destructuring, dan template literal; output harus tetap sama. Setiap baris input berisi `nama jumlah harga`; cetak `nama×jumlah` untuk item dengan jumlah ≥ 1 digabung dengan `, ` dan ` = <total>` (dengan ribuan `id-ID`), atau `nothing to show`.
    '''),
    '''
    type Item = { name: string; qty: number; price: number };

    function summary(items: any): string {
      @TODO@
      let parts = [];
      let total = 0;
      for (let i = 0; i < items.length; i++) {
        if (items[i].qty >= 1) {
          parts.push(items[i].name + "×" + items[i].qty);
          total = total + items[i].qty * items[i].price;
        }
      }
      if (parts.length == 0) return "nothing to show";
      return parts.join(", ") + " = " + total.toLocaleString("id-ID");
    }

    const items: Item[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, qty, price] = line.split(" ");
      items.push({ name, qty: Number(qty), price: Number(price) });
    }
    console.log(summary(items));
    ''',
    '''
    type Item = { name: string; qty: number; price: number };

    function summary(items: readonly Item[]): string {
      const kept = items.filter(({ qty }) => qty >= 1);
      if (kept.length === 0) return "nothing to show";
      const names = kept.map(({ name, qty }) => `${name}×${qty}`).join(", ");
      const total = kept.reduce((sum, { qty, price }) => sum + qty * price, 0);
      return `${names} = ${total.toLocaleString("id-ID")}`;
    }

    const items: Item[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, qty, price] = line.split(" ");
      items.push({ name, qty: Number(qty), price: Number(price) });
    }
    console.log(summary(items));
    ''',
    [('tea 2 5000\ncake 0 18000\nrice 1 12000\n', 'tea×2, rice×1 = 22.000\n'), ('cake 0 1\n', 'nothing to show\n'), ('salt 3 1500\n', 'salt×3 = 4.500\n')],
    ('''
    **Theory.** `any` turns off checking for everything it touches, so a typo such as `items[i].prcie` would pass silently. A typed `readonly Item[]` parameter restores the checks and documents that the function does not change its input.

    **Practice.** Filter once, then build the text and the total from the kept items; destructuring in the arrow parameters names exactly the fields each step uses. Return early for the empty case.
    ''', '''
    **Teori.** `any` mematikan pemeriksaan untuk semua yang disentuhnya, sehingga salah ketik seperti `items[i].prcie` lolos diam-diam. Parameter bertipe `readonly Item[]` mengembalikan pemeriksaannya dan mendokumentasikan bahwa fungsi tidak mengubah inputnya.

    **Praktik.** Saring sekali, lalu bangun teks dan totalnya dari item yang tersisa; destructuring di parameter arrow menamai tepat field yang dipakai setiap langkah. Kembali lebih awal untuk kasus kosong.
    ''')),
])
