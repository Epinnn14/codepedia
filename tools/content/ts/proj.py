import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('typescript', 'TypeScript', 'typescript',
  [('**`Task`**, a class with parameter properties, holds one task and knows how to show itself as a line. `id` is `readonly`.',
    '**`Task`**, class dengan parameter property, menyimpan satu tugas dan tahu cara menampilkan dirinya sebagai satu baris. `id` bersifat `readonly`.'),
   ('**`TaskList`** owns all the tasks in a private `#tasks` map: adding, finding, removing, sorting and counting. It never prints; it returns values or throws `TaskError`.',
    '**`TaskList`** memiliki semua tugas dalam map privat `#tasks`: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskError`.'),
   ('**`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.'),
   ('**`main()`** reads lines with `prompt()` until it returns `null`, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line. Any other error is thrown again, because it is a bug, not a user mistake.',
    '**`main()`** membaca baris dengan `prompt()` sampai mengembalikan `null`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`. Error lain dilempar lagi, karena itu bug, bukan kesalahan pengguna.')],
  [('`console.log`, the JSDoc comments', '`console.log`, komentar JSDoc'),
   ('`PRIORITIES` `as const`, inferred `let` and `const` types', '`PRIORITIES` `as const`, tipe `let` dan `const` hasil inferensi'),
   ('`Number(a.done) - Number(b.done) \\|\\| …` in the sort, `??`', '`Number(a.done) - Number(b.done) \\|\\| …` di pengurutan, `??`'),
   ('template literals, `padStart(3)`, `trim`, `split(/\\s+/)`, `join`', 'template literal, `padStart(3)`, `trim`, `split(/\\s+/)`, `join`'),
   ('reading `string \\| null` lines with `prompt()` until `null`', 'membaca baris `string \\| null` dengan `prompt()` sampai `null`'),
   ('the `switch` in `run()`, narrowing `first !== undefined`', '`switch` di `run()`, penyempitan `first !== undefined`'),
   ('`for…of` over words and tasks, the `while` loop in `main()`', '`for…of` atas kata dan tugas, loop `while` di `main()`'),
   ('typed parameters and return types, default parameters', 'parameter dan tipe kembali bertipe, parameter bawaan'),
   ('`string[]` for title words, `readonly string[]` parameters', '`string[]` untuk kata judul, parameter `readonly string[]`'),
   ('`Map<number, Task>` keyed by id, `Record<Priority, string>`', '`Map<number, Task>` dengan kunci id, `Record<Priority, string>`'),
   ('the `Task` and `TaskList` classes, `readonly`, private `#` fields', 'class `Task` dan `TaskList`, `readonly`, field privat `#`'),
   ('`Iterable<Task>` parameter, the `Priority` type from `keyof typeof`', 'parameter `Iterable<Task>`, tipe `Priority` dari `keyof typeof`'),
   ('`TaskError extends Error`, `override`, narrowing with `instanceof`', '`TaskError extends Error`, `override`, penyempitan dengan `instanceof`'),
   ('one file here; `TaskList` would move to its own module with `export`', 'di sini satu file; `TaskList` bisa dipindah ke modulnya sendiri dengan `export`'),
   ('`JSON.stringify` in `export`', '`JSON.stringify` di `export`'),
   ('the arrow functions passed to `sort`, `filter` and `map`', 'arrow function yang dioper ke `sort`, `filter`, dan `map`'),
   ('`[...tasks]` copies before sorting; each task gets its own `tags` array', '`[...tasks]` menyalin sebelum mengurutkan; setiap tugas punya array `tags` sendiri'),
   ('everything is synchronous: one command finishes before the next starts', 'semuanya sinkron: satu perintah selesai sebelum perintah berikutnya dimulai'),
   ('`TaskList` never prints, so it is easy to test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('the type guard `isPriority`, `as const` instead of an enum', 'type guard `isPriority`, `as const` alih-alih enum')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. The type guard `isPriority` checks a word at run time **and** tells the checker that, inside the `if`, the word is a `Priority`, so it can be assigned without a cast.',
               '`add` harus memisahkan judul dari tag dan prioritas. Type guard `isPriority` memeriksa sebuah kata saat berjalan **dan** memberi tahu pemeriksa bahwa di dalam `if` kata itu bertipe `Priority`, sehingga bisa diberikan tanpa cast.'),
        code=('''
        const PRIORITIES = { high: 0, normal: 1, low: 2 } as const;
        type Priority = keyof typeof PRIORITIES;
        const isPriority = (word: string): word is Priority => word in PRIORITIES;

        function splitAdd(words: string[]): [title: string, tags: string[], priority: Priority] {
          const title: string[] = [], tags: string[] = [];
          let priority: Priority = "normal";
          for (const w of words) {
            const rest = w.slice(1);
            if (w.startsWith("#") && rest) tags.push(rest.toLowerCase());
            else if (w.startsWith("!") && isPriority(rest)) priority = rest;
            else title.push(w);
          }
          return [title.join(" "), tags, priority];
        }

        console.log(splitAdd("Buy rice #Home !high".split(" ")));
        console.log(splitAdd("Pay 100! bill #".split(" ")));
        ''', '''
        const PRIORITAS = { high: 0, normal: 1, low: 2 } as const;
        type Prioritas = keyof typeof PRIORITAS;
        const isPrioritas = (kata: string): kata is Prioritas => kata in PRIORITAS;

        function pisahAdd(kataKata: string[]): [judul: string, tag: string[], prioritas: Prioritas] {
          const judul: string[] = [], tag: string[] = [];
          let prioritas: Prioritas = "normal";
          for (const k of kataKata) {
            const sisa = k.slice(1);
            if (k.startsWith("#") && sisa) tag.push(sisa.toLowerCase());
            else if (k.startsWith("!") && isPrioritas(sisa)) prioritas = sisa;
            else judul.push(k);
          }
          return [judul.join(" "), tag, prioritas];
        }

        console.log(pisahAdd("Beli beras #Rumah !high".split(" ")));
        console.log(pisahAdd("Bayar 100! tagihan #".split(" ")));
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. The labelled tuple return type documents what each position means.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Tipe kembali berupa tuple berlabel mendokumentasikan arti setiap posisi.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. The comparator subtracts each key in turn and moves on with `||` only on a tie. TypeScript does not allow arithmetic on booleans, so `Number(done)` turns `false`/`true` into `0`/`1` explicitly.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Pembandingnya mengurangkan setiap kunci bergiliran dan lanjut dengan `||` hanya jika seri. TypeScript tidak mengizinkan aritmetika pada boolean, jadi `Number(done)` mengubah `false`/`true` menjadi `0`/`1` secara eksplisit.'),
        code=('''
        type T = { id: number; done: boolean; priority: number };
        const tasks: T[] = [
          { id: 1, done: true, priority: 0 },
          { id: 2, done: false, priority: 1 },
          { id: 4, done: false, priority: 2 },
          { id: 5, done: false, priority: 0 },
        ];
        const order = tasks.toSorted((a, b) => Number(a.done) - Number(b.done) || a.priority - b.priority || a.id - b.id);
        console.log(order.map((t) => t.id));
        ''', '''
        type T = { id: number; selesai: boolean; prioritas: number };
        const tugas: T[] = [
          { id: 1, selesai: true, prioritas: 0 },
          { id: 2, selesai: false, prioritas: 1 },
          { id: 4, selesai: false, prioritas: 2 },
          { id: 5, selesai: false, prioritas: 0 },
        ];
        const urutan = tugas.toSorted((a, b) => Number(a.selesai) - Number(b.selesai) || a.prioritas - b.prioritas || a.id - b.id);
        console.log(urutan.map((t) => t.id));
        '''))],
  [('Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change; the checker will point at anything you forget.',
    'Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah; pemeriksa akan menunjuk apa pun yang terlupa.'),
   ('Add a `due:2026-08-17` word that sets an optional `due?: string` on `Task`, and show overdue tasks first.',
    'Tambahkan kata `due:2026-08-17` yang mengatur `due?: string` opsional pada `Task`, lalu tampilkan tugas yang lewat tenggat lebih dulu.'),
   ('Turn the command names into a union type `Command` and make `run` exhaustive with a `never` check (lesson 6).',
    'Ubah nama-nama perintah menjadi union type `Command` dan buat `run` lengkap dengan pemeriksaan `never` (pelajaran 6).'),
   ('Move `Task`, `TaskList` and `TaskError` into `tasks.ts` with `export`, and write Vitest tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task`, `TaskList`, dan `TaskError` ke `tasks.ts` dengan `export`, lalu tulis tes Vitest untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
