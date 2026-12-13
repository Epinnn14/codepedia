import sys; sys.path.insert(0, 'tools/content')
from pgen import project
from goutil import G
project('go', 'Go', 'go',
  [('**`Task`**, a struct with JSON tags, holds one task; its `Line` method shows it as a line.',
    '**`Task`**, sebuah struct dengan tag JSON, menyimpan satu tugas; method `Line`-nya menampilkannya sebagai satu baris.'),
   ('**`TaskList`** owns all the tasks in a map keyed by id: adding, finding, removing, sorting and counting. It never prints; its methods return values and an `error` (a `*TaskError`).',
    '**`TaskList`** memiliki semua tugas dalam map dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; method-nya mengembalikan nilai dan sebuah `error` (berupa `*TaskError`).'),
   ('**`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.'),
   ('**`main()`** scans standard input line by line, prints each command after `>` and its result, and turns a `*TaskError` (found with `errors.As`) into an `error:` line.',
    '**`main()`** memindai standard input baris demi baris, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `*TaskError` (ditemukan dengan `errors.As`) menjadi baris `error:`.')],
  [('`fmt.Println`, the package comment at the top', '`fmt.Println`, komentar paket di bagian atas'),
   ('`:=` declarations, zero values such as `priority := "normal"`', 'deklarasi `:=`, nilai nol seperti `priority := "normal"`'),
   ('the rounded percentage in `Stats`, `==` and `&&`', 'persentase yang dibulatkan di `Stats`, `==` dan `&&`'),
   ('`strings.Fields`, `Join`, `TrimPrefix`, `fmt.Sprintf("%3d …")`', '`strings.Fields`, `Join`, `TrimPrefix`, `fmt.Sprintf("%3d …")`'),
   ('reading `os.Stdin` with `bufio.Scanner`', 'membaca `os.Stdin` dengan `bufio.Scanner`'),
   ('the `switch` in `run()` and in `Add`', '`switch` di `run()` dan di `Add`'),
   ('`for … range` over words, tasks and tags', '`for … range` atas kata, tugas, dan tag'),
   ('functions with several results such as `(*Task, error)`', 'fungsi dengan beberapa hasil seperti `(*Task, error)`'),
   ('slices of words and tasks, `slices.SortFunc`, `slices.DeleteFunc`', 'slice berisi kata dan tugas, `slices.SortFunc`, `slices.DeleteFunc`'),
   ('`map[int]*Task` keyed by id, the tag counts, comma-ok lookups', '`map[int]*Task` dengan kunci id, hitungan tag, lookup comma-ok'),
   ('the `Task` and `TaskList` structs with pointer-receiver methods, `NewTaskList`', 'struct `Task` dan `TaskList` dengan method ber-receiver pointer, `NewTaskList`'),
   ('`*TaskError` satisfies `error` through its `Error()` method', '`*TaskError` memenuhi `error` lewat method `Error()`-nya'),
   ('`TaskError`, `fail()`, `errors.As` in `main`', '`TaskError`, `fail()`, `errors.As` di `main`'),
   ('one package `main`; `TaskList` could move to its own package', 'satu paket `main`; `TaskList` bisa dipindah ke paketnya sendiri'),
   ('`encoding/json` with struct tags in `export`', '`encoding/json` dengan struct tag di `export`'),
   ('the comparison functions with `cmp.Or` and `cmp.Compare`', 'fungsi pembanding dengan `cmp.Or` dan `cmp.Compare`'),
   ('`*Task` pointers: `t.Done = …` changes the stored task', 'pointer `*Task`: `t.Done = …` mengubah tugas yang tersimpan'),
   ('one goroutine: each command finishes before the next', 'satu goroutine: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('early returns on errors, `tags := []string{}` so JSON shows `[]`', 'return lebih awal saat error, `tags := []string{}` agar JSON menampilkan `[]`')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`Add` has to separate the title from tags and the priority. A value-less `switch` checks each word: a tag, a known priority (comma-ok lookup in the map), or part of the title.',
               '`Add` harus memisahkan judul dari tag dan prioritas. `switch` tanpa nilai memeriksa setiap kata: tag, prioritas yang dikenal (lookup comma-ok di map), atau bagian dari judul.'),
        code=(G('''
        package main

        import (
            "fmt"
            "strings"
        )

        var priorities = map[string]int{"high": 0, "normal": 1, "low": 2}

        func splitAdd(words []string) (string, []string, string) {
            var title []string
            tags := []string{}
            priority := "normal"
            for _, w := range words {
                rest := w[1:]
                _, known := priorities[rest]
                switch {
                case strings.HasPrefix(w, "#") && rest != "":
                    tags = append(tags, strings.ToLower(rest))
                case strings.HasPrefix(w, "!") && known:
                    priority = rest
                default:
                    title = append(title, w)
                }
            }
            return strings.Join(title, " "), tags, priority
        }

        func main() {
            for _, line := range []string{"Buy rice #Home !high", "Pay 100! bill #"} {
                title, tags, prio := splitAdd(strings.Fields(line))
                fmt.Printf("%q %q %q\\n", title, tags, prio)
            }
        }
        '''), G('''
        package main

        import (
            "fmt"
            "strings"
        )

        var prioritas = map[string]int{"high": 0, "normal": 1, "low": 2}

        func pisahAdd(kataKata []string) (string, []string, string) {
            var judul []string
            tag := []string{}
            prio := "normal"
            for _, k := range kataKata {
                sisa := k[1:]
                _, dikenal := prioritas[sisa]
                switch {
                case strings.HasPrefix(k, "#") && sisa != "":
                    tag = append(tag, strings.ToLower(sisa))
                case strings.HasPrefix(k, "!") && dikenal:
                    prio = sisa
                default:
                    judul = append(judul, k)
                }
            }
            return strings.Join(judul, " "), tag, prio
        }

        func main() {
            for _, baris := range []string{"Beli beras #Rumah !high", "Bayar 100! tagihan #"} {
                j, t, p := pisahAdd(strings.Fields(baris))
                fmt.Printf("%q %q %q\\n", j, t, p)
            }
        }
        ''')),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `cmp.Or` returns the first comparison that is not zero, so each key only matters when the earlier ones tie. Go cannot compare booleans with `<`, so `boolInt` turns them into 0 and 1.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `cmp.Or` mengembalikan perbandingan pertama yang bukan nol, sehingga setiap kunci hanya berperan ketika kunci sebelumnya seri. Go tidak bisa membandingkan boolean dengan `<`, jadi `boolInt` mengubahnya menjadi 0 dan 1.'),
        code=(G('''
        package main

        import (
            "cmp"
            "fmt"
            "slices"
        )

        type T struct {
            ID, Priority int
            Done         bool
        }

        func boolInt(b bool) int {
            if b {
                return 1
            }
            return 0
        }

        func main() {
            tasks := []T{{1, 0, true}, {2, 1, false}, {4, 2, false}, {5, 0, false}}
            slices.SortFunc(tasks, func(a, b T) int {
                return cmp.Or(cmp.Compare(boolInt(a.Done), boolInt(b.Done)), cmp.Compare(a.Priority, b.Priority), cmp.Compare(a.ID, b.ID))
            })
            for _, t := range tasks {
                fmt.Print(t.ID, " ")
            }
            fmt.Println()
        }
        '''), G('''
        package main

        import (
            "cmp"
            "fmt"
            "slices"
        )

        type T struct {
            ID, Prioritas int
            Selesai       bool
        }

        func boolInt(b bool) int {
            if b {
                return 1
            }
            return 0
        }

        func main() {
            tugas := []T{{1, 0, true}, {2, 1, false}, {4, 2, false}, {5, 0, false}}
            slices.SortFunc(tugas, func(a, b T) int {
                return cmp.Or(cmp.Compare(boolInt(a.Selesai), boolInt(b.Selesai)), cmp.Compare(a.Prioritas, b.Prioritas), cmp.Compare(a.ID, b.ID))
            })
            for _, t := range tugas {
                fmt.Print(t.ID, " ")
            }
            fmt.Println()
        }
        ''')))],
  [('Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change.',
    'Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah.'),
   ('Add a `due:2026-08-17` word parsed with `time.Parse("2006-01-02", …)`, and show overdue tasks first.',
    'Tambahkan kata `due:2026-08-17` yang diurai dengan `time.Parse("2006-01-02", …)`, lalu tampilkan tugas yang lewat tenggat lebih dulu.'),
   ('On your computer, save the tasks to `tasks.json` with `json.MarshalIndent` and `os.WriteFile` after each change, and load them at start; treat `fs.ErrNotExist` as an empty list (lesson 15).',
    'Di komputermu, simpan tugas ke `tasks.json` dengan `json.MarshalIndent` dan `os.WriteFile` setelah setiap perubahan, lalu muat saat mulai; anggap `fs.ErrNotExist` sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into a package `tasks` and write a table-driven `tasks_test.go` for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke paket `tasks` lalu tulis `tasks_test.go` berbasis tabel untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
