import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('ruby', 'Ruby', 'ruby',
  [('**`Task`** is a class with readers for its fields (only `done` has a writer) and two methods, `line` and `json`, that show it.',
    '**`Task`** adalah class dengan pembaca untuk field-nya (hanya `done` yang punya penulis) dan dua method, `line` dan `json`, yang menampilkannya.'),
   ('**`TaskList`** owns a private hash of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it raises a `TaskError`.',
    '**`TaskList`** memiliki hash tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia me-raise `TaskError`.'),
   ('**`run`** turns one command into the lines to print. It is the only place that knows the command names.',
    '**`run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**The main loop** at the bottom reads lines with `$stdin.each_line`, prints each command after `>`, and rescues `TaskError` to print an `error:` line.',
    '**Loop utama** di bagian bawah membaca baris dengan `$stdin.each_line`, mencetak setiap perintah setelah `>`, dan me-rescue `TaskError` untuk mencetak baris `error:`.')],
  [('`puts`, the `#` comment block at the top, `# frozen_string_literal: true`', '`puts`, blok komentar `#` di bagian atas, `# frozen_string_literal: true`'),
   ('frozen constants `PRIORITIES`, `MARKS` and `HELP`, instance variables', 'konstanta beku `PRIORITIES`, `MARKS`, dan `HELP`, variabel instance'),
   ('the rounded percentage in `stats`, `||` and `&&` in the filters', 'persentase yang dibulatkan di `stats`, `||` dan `&&` di filter'),
   ('`format("%3d …")`, `start_with?`, `delete_prefix`, `downcase`, ranges like `w[1..]`', '`format("%3d …")`, `start_with?`, `delete_prefix`, `downcase`, range seperti `w[1..]`'),
   ('`$stdin.each_line`, `split`, a regex check for ids', '`$stdin.each_line`, `split`, pemeriksaan regex untuk id'),
   ('the `case` in `run`, `if`/`elsif` in `add`, ternaries in `line`', '`case` di `run`, `if`/`elsif` di `add`, ternary di `line`'),
   ('`each` over words, `map` over tasks, `next` in the main loop', '`each` atas kata, `map` atas tugas, `next` di loop utama'),
   ('methods `run` and `show`, endless methods, keyword arguments for `Task.new`', 'method `run` dan `show`, method satu baris, argumen keyword untuk `Task.new`'),
   ('arrays of words, tags and output lines, `command, *args = line.split`', 'array berisi kata, tag, dan baris output, `command, *args = line.split`'),
   ('the hash of tasks keyed by id and `tally` for tag counts', 'hash tugas yang key-nya id dan `tally` untuk hitungan tag'),
   ('the `Task` and `TaskList` classes, `attr_reader` and `attr_accessor`', 'class `Task` dan `TaskList`, `attr_reader` dan `attr_accessor`'),
   ('duck typing: `show` works with anything that has `line`', 'duck typing: `show` bekerja dengan apa pun yang punya `line`'),
   ('the custom `TaskError`, `raise` inside `||`, one `rescue` in the main loop', '`TaskError` buatan sendiri, `raise` di dalam `||`, satu `rescue` di loop utama'),
   ('`require "json"` from the standard library', '`require "json"` dari pustaka standar'),
   ('`JSON.generate` for the export lines, with shorthand hash keys `{ id:, title: }`', '`JSON.generate` untuk baris export, dengan key hash singkat `{ id:, title: }`'),
   ('`select`, `map`, `sort_by` with an array key, `count`, `flat_map`, `tally`', '`select`, `map`, `sort_by` dengan key array, `count`, `flat_map`, `tally`'),
   ('`sorted` returns the same `Task` objects, so `done` changes the stored task', '`sorted` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test with Minitest or RSpec', '`TaskList` tidak pernah mencetak, sehingga mudah diuji dengan Minitest atau RSpec'),
   ('frozen constants, predicate `tag?`, guard clauses, Enumerable instead of index loops', 'konstanta beku, predikat `tag?`, guard clause, Enumerable alih-alih loop indeks')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. Three results come back as an array and are unpacked in one line.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Ketiga hasil dikembalikan sebagai array dan dibongkar dalam satu baris.'),
        code=('''
        PRIORITIES = %w[high normal low].freeze

        def split_add(line)
          title = []
          tags = []
          priority = "normal"
          line.split.each do |w|
            rest = w[1..]
            if w.start_with?("#") && !rest.empty?
              tags << rest
            elsif w.start_with?("!") && PRIORITIES.include?(rest)
              priority = rest
            else
              title << w
            end
          end
          [title.join(" "), tags, priority]
        end

        ["Buy rice #home !high", "Pay 100! bill # !soon"].each do |line|
          title, tags, priority = split_add(line)
          puts "#{title.inspect} tags=#{tags.size} priority=#{priority}"
        end
        ''', '''
        PRIORITAS = %w[high normal low].freeze

        def pisah_add(baris)
          judul = []
          tag = []
          prioritas = "normal"
          baris.split.each do |k|
            sisa = k[1..]
            if k.start_with?("#") && !sisa.empty?
              tag << sisa
            elsif k.start_with?("!") && PRIORITAS.include?(sisa)
              prioritas = sisa
            else
              judul << k
            end
          end
          [judul.join(" "), tag, prioritas]
        end

        ["Beli beras #rumah !high", "Bayar 100! tagihan # !segera"].each do |baris|
          judul, tag, prioritas = pisah_add(baris)
          puts "#{judul.inspect} tag=#{tag.size} prioritas=#{prioritas}"
        end
        '''),
        after=('The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title.',
               'Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `sort_by` with an array key compares element by element, so `[done ? 1 : 0, rank, id]` expresses all three rules at once.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `sort_by` dengan key berupa array membandingkan elemen demi elemen, jadi `[done ? 1 : 0, rank, id]` mengungkapkan ketiga aturan itu sekaligus.'),
        code=('''
        T = Data.define(:id, :done, :rank)
        tasks = [T.new(1, true, 0), T.new(2, false, 1), T.new(4, false, 2), T.new(5, false, 0)]
        p tasks.sort_by { |t| [t.done ? 1 : 0, t.rank, t.id] }.map(&:id)
        ''', '''
        T = Data.define(:id, :selesai, :urutan)
        tugas = [T.new(1, true, 0), T.new(2, false, 1), T.new(4, false, 2), T.new(5, false, 0)]
        p tugas.sort_by { |t| [t.selesai ? 1 : 0, t.urutan, t.id] }.map(&:id)
        '''),
        after=('`true` and `false` cannot be compared with `<=>`, so `done ? 1 : 0` turns the flag into a number first.',
               '`true` dan `false` tidak bisa dibandingkan dengan `<=>`, jadi `done ? 1 : 0` mengubah penanda itu menjadi bilangan lebih dulu.'))],
  [('Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should raise a `TaskError`.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus me-raise `TaskError`.'),
   ('Turn `Task` into a `Data` value and make `done` return a copy made with `with` (lessons 11 and 20).',
    'Ubah `Task` menjadi nilai `Data` lalu buat `done` mengembalikan salinan yang dibuat dengan `with` (pelajaran 11 dan 20).'),
   ('Save the tasks to `tasks.json` after each change and load them at start; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into `lib/task_list.rb`, load it with `require_relative`, and write Minitest or RSpec tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke `lib/task_list.rb`, muat dengan `require_relative`, lalu tulis tes Minitest atau RSpec untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
