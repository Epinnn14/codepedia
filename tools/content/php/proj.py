import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('php', 'PHP', 'php',
  [('**`Task`** is a class with readonly properties (only `done` can change) and two methods, `line()` and `json()`, that show it. **`Priority`** is a backed enum that knows its mark and its sort rank.',
    '**`Task`** adalah class dengan property readonly (hanya `done` yang bisa berubah) dan dua method, `line()` dan `json()`, yang menampilkannya. **`Priority`** adalah enum ber-backing yang tahu tanda dan urutan sortirnya.'),
   ('**`TaskList`** owns a private array of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskError`.',
    '**`TaskList`** memiliki array tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskError`.'),
   ('**`run()`** turns one command into the lines to print. It is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**The main loop** at the bottom reads lines with `fgets(STDIN)`, prints each command after `>`, and catches `TaskError` to print an `error:` line.',
    '**Loop utama** di bagian bawah membaca baris dengan `fgets(STDIN)`, mencetak setiap perintah setelah `>`, dan menangkap `TaskError` untuk mencetak baris `error:`.')],
  [('`echo`, the `//` comment block at the top, `declare(strict_types=1)`', '`echo`, blok komentar `//` di bagian atas, `declare(strict_types=1)`'),
   ('the `HELP` constant, typed properties, `$nextId`', 'konstanta `HELP`, property bertipe, `$nextId`'),
   ('`intdiv` for the rounded percentage, `===`, `<=>`, `??` and `||`', '`intdiv` untuk persentase yang dibulatkan, `===`, `<=>`, `??`, dan `||`'),
   ('`sprintf("%3d …")`, `substr`, `strtolower`, `str_contains`, `str_starts_with`', '`sprintf("%3d …")`, `substr`, `strtolower`, `str_contains`, `str_starts_with`'),
   ('`fgets(STDIN)` until `false`, `preg_split` into words, `ctype_digit` for ids', '`fgets(STDIN)` sampai `false`, `preg_split` menjadi kata, `ctype_digit` untuk id'),
   ('the `switch` in `run()`, `match` in the enum methods', '`switch` di `run()`, `match` di method enum'),
   ('`foreach` over words, tags and output lines', '`foreach` atas kata, tag, dan baris output'),
   ('typed functions `run` and `show`, default-free parameters, `throw` as an expression with `??`', 'fungsi bertipe `run` dan `show`, `throw` sebagai ekspresi dengan `??`'),
   ('lists of words and tags, `array_values`, `array_shift`, `array_map`', 'list berisi kata dan tag, `array_values`, `array_shift`, `array_map`'),
   ('the array of tasks keyed by id and the `$counts` map of tags', 'array tugas yang key-nya id dan map `$counts` berisi tag'),
   ('the `Task` and `TaskList` classes with constructor promotion and private members', 'class `Task` dan `TaskList` dengan constructor promotion dan member privat'),
   ('the `Priority` enum with methods, `Priority::tryFrom`', 'enum `Priority` dengan method, `Priority::tryFrom`'),
   ('the custom `TaskError`, one `try`/`catch` in the main loop', '`TaskError` buatan sendiri, satu `try`/`catch` di loop utama'),
   ('one file with classes, an enum and functions; PHPDoc types such as `list<Task>`', 'satu file berisi class, enum, dan fungsi; tipe PHPDoc seperti `list<Task>`'),
   ('`json_encode` for the export lines', '`json_encode` untuk baris export'),
   ('`array_filter`, `array_map`, `usort` with `<=>` on arrays, `uksort`', '`array_filter`, `array_map`, `usort` dengan `<=>` pada array, `uksort`'),
   ('`sorted()` returns the same `Task` objects, so `done` changes the stored task', '`sorted()` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan'),
   ('one process, one command at a time; a web version would keep tasks in a database', 'satu proses, satu perintah pada satu waktu; versi web akan menyimpan tugas di database'),
   ('`TaskList` never prints, so it is easy to test with PHPUnit', '`TaskList` tidak pernah mencetak, sehingga mudah diuji dengan PHPUnit'),
   ('`final` classes, `readonly` properties, enums instead of magic strings', 'class `final`, property `readonly`, enum alih-alih string ajaib')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. `Priority::tryFrom` returns `null` for an unknown priority, so `!soon` stays in the title.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. `Priority::tryFrom` mengembalikan `null` untuk prioritas yang tidak dikenal, jadi `!soon` tetap di judul.'),
        code=('''
        <?php
        enum Priority: string
        {
            case High = 'high';
            case Normal = 'normal';
            case Low = 'low';
        }

        function splitAdd(string $line): array
        {
            $title = [];
            $tags = [];
            $priority = Priority::Normal;
            foreach (preg_split('/\\s+/', trim($line)) as $w) {
                $rest = substr($w, 1);
                if ($w[0] === '#' && $rest !== '') {
                    $tags[] = $rest;
                } elseif ($w[0] === '!' && ($p = Priority::tryFrom($rest)) !== null) {
                    $priority = $p;
                } else {
                    $title[] = $w;
                }
            }
            return [implode(' ', $title), $tags, $priority];
        }

        foreach (["Buy rice #home !high", "Pay 100! bill # !soon"] as $line) {
            [$title, $tags, $priority] = splitAdd($line);
            echo "\\"$title\\" tags=", count($tags), " priority={$priority->value}\\n";
        }
        ''', '''
        <?php
        enum Prioritas: string
        {
            case High = 'high';
            case Normal = 'normal';
            case Low = 'low';
        }

        function pisahAdd(string $baris): array
        {
            $judul = [];
            $tag = [];
            $prioritas = Prioritas::Normal;
            foreach (preg_split('/\\s+/', trim($baris)) as $k) {
                $sisa = substr($k, 1);
                if ($k[0] === '#' && $sisa !== '') {
                    $tag[] = $sisa;
                } elseif ($k[0] === '!' && ($p = Prioritas::tryFrom($sisa)) !== null) {
                    $prioritas = $p;
                } else {
                    $judul[] = $k;
                }
            }
            return [implode(' ', $judul), $tag, $prioritas];
        }

        foreach (["Beli beras #rumah !high", "Bayar 100! tagihan # !segera"] as $baris) {
            [$judul, $tag, $prioritas] = pisahAdd($baris);
            echo "\\"$judul\\" tag=", count($tag), " prioritas={$prioritas->value}\\n";
        }
        '''),
        after=('The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title. Array destructuring unpacks the three results in one line.',
               'Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul. Destructuring array membongkar ketiga hasil dalam satu baris.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. Comparing two arrays with `<=>` goes element by element, so `[done, rank, id]` expresses all three rules in one `usort` callback.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Membandingkan dua array dengan `<=>` dilakukan elemen demi elemen, jadi `[done, rank, id]` mengungkapkan ketiga aturan itu dalam satu callback `usort`.'),
        code=('''
        <?php
        $tasks = [
            ['id' => 1, 'done' => true, 'rank' => 0],
            ['id' => 2, 'done' => false, 'rank' => 1],
            ['id' => 4, 'done' => false, 'rank' => 2],
            ['id' => 5, 'done' => false, 'rank' => 0],
        ];
        usort($tasks, fn($a, $b) => [$a['done'], $a['rank'], $a['id']] <=> [$b['done'], $b['rank'], $b['id']]);
        echo implode(' ', array_column($tasks, 'id')), "\\n";
        ''', '''
        <?php
        $tugas = [
            ['id' => 1, 'selesai' => true, 'urutan' => 0],
            ['id' => 2, 'selesai' => false, 'urutan' => 1],
            ['id' => 4, 'selesai' => false, 'urutan' => 2],
            ['id' => 5, 'selesai' => false, 'urutan' => 0],
        ];
        usort($tugas, fn($a, $b) => [$a['selesai'], $a['urutan'], $a['id']] <=> [$b['selesai'], $b['urutan'], $b['id']]);
        echo implode(' ', array_column($tugas, 'id')), "\\n";
        '''))],
  [('Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should throw a `TaskError`.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskError`.'),
   ('Make `Task` a `readonly class` and have `done` return a new task built with the new state (lessons 11 and 20).',
    'Jadikan `Task` sebuah `readonly class` lalu buat `done` mengembalikan tugas baru yang dibangun dengan state barunya (pelajaran 11 dan 20).'),
   ('Save the tasks to `tasks.json` after each change and load them at start, using `flock` so two terminals cannot overwrite each other; treat a missing file as an empty list (lessons 15 and 18).',
    'Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai, memakai `flock` agar dua terminal tidak saling menimpa; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15 dan 18).'),
   ('Move the classes into `src/` with the namespace `App\\Tasks`, set up Composer autoloading, and write PHPUnit tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan class-class itu ke `src/` dengan namespace `App\\Tasks`, siapkan autoloading Composer, lalu tulis tes PHPUnit untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
