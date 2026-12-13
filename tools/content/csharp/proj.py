import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('csharp', 'C#', 'csharp',
  [('**`TodoTask`** is a class with read-only properties (only `Done` can change) and two methods, `Line()` and `Json()`, that show it.',
    '**`TodoTask`** adalah class dengan property hanya-baca (hanya `Done` yang bisa berubah) dan dua method, `Line()` dan `Json()`, yang menampilkannya.'),
   ('**`TaskList`** owns a private `SortedDictionary<int, TodoTask>`: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskException`.',
    '**`TaskList`** memiliki `SortedDictionary<int, TodoTask>` privat: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskException`.'),
   ('**`Commands.Run`** turns one command into the lines to print. It is the only place that knows the command names.',
    '**`Commands.Run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**The top-level statements** read lines with `Console.ReadLine`, print each command after `>`, and catch `TaskException` to print an `error:` line.',
    '**Top-level statement** membaca baris dengan `Console.ReadLine`, mencetak setiap perintah setelah `>`, dan menangkap `TaskException` untuk mencetak baris `error:`.')],
  [('`Console.WriteLine`, the `//` comment block at the top', '`Console.WriteLine`, blok komentar `//` di bagian atas'),
   ('`readonly` fields, the `Help` array, `var` and `int` locals', 'field `readonly`, array `Help`, variabel lokal `var` dan `int`'),
   ('the rounded percentage in `Stats()`, `\\|\\|` in the find filter', 'persentase yang dibulatkan di `Stats()`, `\\|\\|` di filter find'),
   ('`{Id,3}` alignment, `StartsWith`, ranges like `w[1..]`, `ToLowerInvariant`', 'perataan `{Id,3}`, `StartsWith`, range seperti `w[1..]`, `ToLowerInvariant`'),
   ('`Console.ReadLine` until `null`, `int.TryParse` for ids', '`Console.ReadLine` sampai `null`, `int.TryParse` untuk id'),
   ('the `switch` in `Run`, the `switch` expression in `Line()`, `is "high" or "normal" or "low"`', '`switch` di `Run`, switch expression di `Line()`, `is "high" or "normal" or "low"`'),
   ('`foreach` over words, tags and output lines', '`foreach` atas kata, tag, dan baris output'),
   ('static methods `Run`, `Show` and `Quote`, expression-bodied members', 'method statis `Run`, `Show`, dan `Quote`, member berbadan ekspresi'),
   ('`List<string>` of words, collection expressions like `[empty]`', '`List<string>` berisi kata, collection expression seperti `[empty]`'),
   ('`SortedDictionary<int, TodoTask>` of tasks and `SortedDictionary<string, int>` of tag counts', '`SortedDictionary<int, TodoTask>` berisi tugas dan `SortedDictionary<string, int>` berisi hitungan tag'),
   ('the `TodoTask` and `TaskList` classes with primary constructors and private members', 'class `TodoTask` dan `TaskList` dengan primary constructor dan member privat'),
   ('`IReadOnlyList<string>` for tags, `IEnumerable<string>` as the result of `Run`', '`IReadOnlyList<string>` untuk tag, `IEnumerable<string>` sebagai hasil `Run`'),
   ('the custom `TaskException`, `throw` expressions with `??`, one `catch` in the main loop', '`TaskException` buatan sendiri, ekspresi `throw` dengan `??`, satu `catch` di loop utama'),
   ('`using System.Text`, static classes `Commands` and `Text` grouping helpers', '`using System.Text`, class statis `Commands` dan `Text` yang mengelompokkan fungsi bantu'),
   ('hand-written JSON with escaping in `Quote()` and a raw interpolated string `$$"""…"""`', 'JSON yang ditulis tangan dengan escaping di `Quote()` dan string interpolasi mentah `$$"""…"""`'),
   ('LINQ: `OrderBy().ThenBy()`, `Where`, `Select`, `SelectMany`, `Count`', 'LINQ: `OrderBy().ThenBy()`, `Where`, `Select`, `SelectMany`, `Count`'),
   ('`Sorted()` returns references to the same task objects, so `done` changes the stored task', '`Sorted()` mengembalikan referensi ke objek tugas yang sama, jadi `done` mengubah tugas yang tersimpan'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test with xUnit', '`TaskList` tidak pernah mencetak, sehingga mudah diuji dengan xUnit'),
   ('`enum Priority`, nullable `string?`, string interpolation, no magic numbers', '`enum Priority`, `string?` nullable, interpolasi string, tanpa bilangan ajaib')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. A tuple carries the three results.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Sebuah tuple membawa ketiga hasilnya.'),
        code=('''
        static (string Title, List<string> Tags, string Priority) SplitAdd(string line)
        {
            var title = new List<string>();
            var tags = new List<string>();
            string priority = "normal";
            foreach (string w in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
            {
                string rest = w[1..];
                if (w[0] == '#' && rest.Length > 0)
                    tags.Add(rest);
                else if (w[0] == '!' && rest is "high" or "normal" or "low")
                    priority = rest;
                else
                    title.Add(w);
            }
            return (string.Join(" ", title), tags, priority);
        }

        foreach (string line in new[] { "Buy rice #home !high", "Pay 100! bill #" })
        {
            var (title, tags, priority) = SplitAdd(line);
            Console.WriteLine($"\\"{title}\\" tags={tags.Count} priority={priority}");
        }
        ''', '''
        static (string Judul, List<string> Tag, string Prioritas) PisahAdd(string baris)
        {
            var judul = new List<string>();
            var tag = new List<string>();
            string prioritas = "normal";
            foreach (string k in baris.Split(' ', StringSplitOptions.RemoveEmptyEntries))
            {
                string sisa = k[1..];
                if (k[0] == '#' && sisa.Length > 0)
                    tag.Add(sisa);
                else if (k[0] == '!' && sisa is "high" or "normal" or "low")
                    prioritas = sisa;
                else
                    judul.Add(k);
            }
            return (string.Join(" ", judul), tag, prioritas);
        }

        foreach (string baris in new[] { "Beli beras #rumah !high", "Bayar 100! tagihan #" })
        {
            var (judul, tag, prioritas) = PisahAdd(baris);
            Console.WriteLine($"\\"{judul}\\" tag={tag.Count} prioritas={prioritas}");
        }
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Deconstruction unpacks the returned tuple in one line.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Dekonstruksi membongkar tuple yang dikembalikan dalam satu baris.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `OrderBy` followed by `ThenBy` expresses the three rules in order, and an `enum` sorts by its underlying number, so `High` (0) comes before `Low` (2).',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `OrderBy` yang diikuti `ThenBy` mengungkapkan ketiga aturan itu secara berurutan, dan `enum` diurutkan berdasarkan bilangan di baliknya, jadi `High` (0) muncul sebelum `Low` (2).'),
        code=('''
        var tasks = new List<T> { new(1, true, Priority.High), new(2, false, Priority.Normal), new(4, false, Priority.Low), new(5, false, Priority.High) };
        var sorted = tasks.OrderBy(t => t.Done).ThenBy(t => t.Priority).ThenBy(t => t.Id);
        Console.WriteLine(string.Join(" ", sorted.Select(t => t.Id)));

        enum Priority { High, Normal, Low }

        record T(int Id, bool Done, Priority Priority);
        ''', '''
        var tugas = new List<T> { new(1, true, Prioritas.High), new(2, false, Prioritas.Normal), new(4, false, Prioritas.Low), new(5, false, Prioritas.High) };
        var urut = tugas.OrderBy(t => t.Selesai).ThenBy(t => t.Prioritas).ThenBy(t => t.Id);
        Console.WriteLine(string.Join(" ", urut.Select(t => t.Id)));

        enum Prioritas { High, Normal, Low }

        record T(int Id, bool Selesai, Prioritas Prioritas);
        '''))],
  [('Add a `rename <id> <new title>` command. Reuse `Get`, and decide whether an empty new title should throw a `TaskException`.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `Get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskException`.'),
   ('Turn `TodoTask` into a `record` with `init` properties and make `done` return a copy made with `with` (lessons 11 and 20).',
    'Ubah `TodoTask` menjadi `record` dengan property `init` lalu buat `done` mengembalikan salinan yang dibuat dengan `with` (pelajaran 11 dan 20).'),
   ('Save the tasks to `tasks.json` with `System.Text.Json` after each change and load them at start; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.json` dengan `System.Text.Json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `TodoTask` and `TaskList` into a class library project and write xUnit tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `TodoTask` dan `TaskList` ke proyek class library lalu tulis tes xUnit untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
