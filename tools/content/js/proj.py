import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('javascript', 'JavaScript', 'javascript',
  [('**`Task`**, a class, holds one task and knows how to show itself as a line.',
    '**`Task`**, sebuah class, menyimpan satu tugas dan tahu cara menampilkan dirinya sebagai satu baris.'),
   ('**`TaskList`** owns all the tasks in a private `#tasks` map: adding, finding, removing, sorting and counting. It never prints; it returns values or throws `TaskError`.',
    '**`TaskList`** memiliki semua tugas dalam map privat `#tasks`: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskError`.'),
   ('**`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.'),
   ('**`main()`** reads lines with `prompt()` until it returns `null`, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line. Any other error is thrown again, because it is a bug, not a user mistake.',
    '**`main()`** membaca baris dengan `prompt()` sampai mengembalikan `null`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`. Error lain dilempar lagi, karena itu bug, bukan kesalahan pengguna.')],
  [('`console.log`, the JSDoc comment at the top', '`console.log`, komentar JSDoc di bagian atas'),
   ('`const PRIORITIES`, `let shown`, numbers and booleans', '`const PRIORITIES`, `let shown`, angka dan boolean'),
   ('`a.done - b.done \\|\\| …` in the sort, `??`, `===`', '`a.done - b.done \\|\\| …` di pengurutan, `??`, `===`'),
   ('template literals, `padStart(3)`, `trim`, `split(/\\s+/)`, `join`', 'template literal, `padStart(3)`, `trim`, `split(/\\s+/)`, `join`'),
   ('reading lines with `prompt()` until `null`', 'membaca baris dengan `prompt()` sampai `null`'),
   ('the `switch` in `run()`, the `if`/`else if` chain in `add`', '`switch` di `run()`, rangkaian `if`/`else if` di `add`'),
   ('`for…of` over words and tasks, the `while` loop in `main()`', '`for…of` atas kata dan tugas, loop `while` di `main()`'),
   ('`run()` and `main()`, default parameters, early `return`', '`run()` dan `main()`, parameter bawaan, `return` lebih awal'),
   ('the title words array, `[...tasks].sort(…)`, `filter`, `map`', 'array kata judul, `[...tasks].sort(…)`, `filter`, `map`'),
   ('the `#tasks` `Map` keyed by id, the tag counts', '`Map` `#tasks` dengan kunci id, hitungan tag'),
   ('the `Task` and `TaskList` classes, private `#` fields', 'class `Task` dan `TaskList`, field privat `#`'),
   ('`run()` only needs objects with `add`, `get`, `sorted`… (duck typing)', '`run()` hanya butuh objek yang punya `add`, `get`, `sorted`… (duck typing)'),
   ('`TaskError extends Error`, `throw`, `try`/`catch`, `instanceof`', '`TaskError extends Error`, `throw`, `try`/`catch`, `instanceof`'),
   ('one file here; `TaskList` would move to its own module with `export`', 'di sini satu file; `TaskList` bisa dipindah ke modulnya sendiri dengan `export`'),
   ('`JSON.stringify` in `export`', '`JSON.stringify` di `export`'),
   ('the arrow functions passed to `sort`, `filter` and `map`', 'arrow function yang dioper ke `sort`, `filter`, dan `map`'),
   ('`[...tasks]` copies before sorting; each task gets its own `tags` array', '`[...tasks]` menyalin sebelum mengurutkan; setiap tugas punya array `tags` sendiri'),
   ('everything is synchronous: one command finishes before the next starts', 'semuanya sinkron: satu perintah selesai sebelum perintah berikutnya dimulai'),
   ('`TaskList` never prints, so it is easy to test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('destructuring `const [command, ...args]`, `??`, guard clauses', 'destructuring `const [command, ...args]`, `??`, guard clause')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn; anything that is not a tag or a known priority is part of the title.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran; apa pun yang bukan tag atau prioritas yang dikenal menjadi bagian judul.'),
        code=('''
        const PRIORITIES = { high: 0, normal: 1, low: 2 };

        function splitAdd(words) {
          const title = [], tags = [];
          let priority = "normal";
          for (const w of words) {
            if (w.startsWith("#") && w.length > 1) tags.push(w.slice(1).toLowerCase());
            else if (w.startsWith("!") && w.slice(1) in PRIORITIES) priority = w.slice(1);
            else title.push(w);
          }
          return [title.join(" "), tags, priority];
        }

        console.log(splitAdd("Buy rice #Home !high".split(" ")));
        console.log(splitAdd("Pay 100! bill #".split(" ")));
        ''', '''
        const PRIORITAS = { high: 0, normal: 1, low: 2 };

        function pisahAdd(kataKata) {
          const judul = [], tag = [];
          let prioritas = "normal";
          for (const k of kataKata) {
            if (k.startsWith("#") && k.length > 1) tag.push(k.slice(1).toLowerCase());
            else if (k.startsWith("!") && k.slice(1) in PRIORITAS) prioritas = k.slice(1);
            else judul.push(k);
          }
          return [judul.join(" "), tag, prioritas];
        }

        console.log(pisahAdd("Beli beras #Rumah !high".split(" ")));
        console.log(pisahAdd("Bayar 100! tagihan #".split(" ")));
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. `in` checks whether the object has that key.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. `in` memeriksa apakah objek punya kunci itu.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. The comparator subtracts each key in turn and moves on with `||` only when the result is `0` (a tie). `true - false` is `1`, so finished tasks go last.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Pembandingnya mengurangkan setiap kunci bergiliran dan lanjut dengan `||` hanya jika hasilnya `0` (seri). `true - false` adalah `1`, sehingga tugas yang selesai ditaruh di akhir.'),
        code=('''
        const tasks = [
          { id: 1, done: true, priority: 0 },
          { id: 2, done: false, priority: 1 },
          { id: 4, done: false, priority: 2 },
          { id: 5, done: false, priority: 0 },
        ];
        const order = tasks.toSorted((a, b) => a.done - b.done || a.priority - b.priority || a.id - b.id);
        console.log(order.map((t) => t.id));
        ''', '''
        const tugas = [
          { id: 1, selesai: true, prioritas: 0 },
          { id: 2, selesai: false, prioritas: 1 },
          { id: 4, selesai: false, prioritas: 2 },
          { id: 5, selesai: false, prioritas: 0 },
        ];
        const urutan = tugas.toSorted((a, b) => a.selesai - b.selesai || a.prioritas - b.prioritas || a.id - b.id);
        console.log(urutan.map((t) => t.id));
        '''))],
  [('Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change.',
    'Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah.'),
   ('Add a `due:2026-08-17` word that sets a due date, and show overdue tasks first. `new Date("2026-08-17")` parses the date; `Temporal.PlainDate` is the newer API where available.',
    'Tambahkan kata `due:2026-08-17` yang mengatur tenggat, lalu tampilkan tugas yang lewat tenggat lebih dulu. `new Date("2026-08-17")` mengurai tanggalnya; `Temporal.PlainDate` adalah API yang lebih baru jika tersedia.'),
   ('In Node.js, save the tasks to `tasks.json` after each change with `fs/promises` and load them at start (lesson 15). Handle a missing file.',
    'Di Node.js, simpan tugas ke `tasks.json` setelah setiap perubahan dengan `fs/promises` dan muat saat mulai (pelajaran 15). Tangani file yang belum ada.'),
   ('Move `Task`, `TaskList` and `TaskError` into `tasks.mjs` with `export`, and write `node:test` tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task`, `TaskList`, dan `TaskError` ke `tasks.mjs` dengan `export`, lalu tulis tes `node:test` untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
