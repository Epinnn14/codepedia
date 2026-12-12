---
title: Catatan Tugas dalam Ruby
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** adalah class dengan pembaca untuk field-nya (hanya `done` yang punya penulis) dan dua method, `line` dan `json`, yang menampilkannya.
2. **`TaskList`** memiliki hash tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia me-raise `TaskError`.
3. **`run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.
4. **Loop utama** di bagian bawah membaca baris dengan `$stdin.each_line`, mencetak setiap perintah setelah `>`, dan me-rescue `TaskError` untuk mencetak baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `puts`, blok komentar `#` di bagian atas, `# frozen_string_literal: true` | [Pengenalan dan program pertama](#/ruby/intro) |
| konstanta beku `PRIORITIES`, `MARKS`, dan `HELP`, variabel instance | [Variabel dan tipe](#/ruby/variables) |
| persentase yang dibulatkan di `stats`, `||` dan `&&` di filter | [Operator dan ekspresi](#/ruby/operators) |
| `format("%3d …")`, `start_with?`, `delete_prefix`, `downcase`, range seperti `w[1..]` | [String dan teks](#/ruby/strings) |
| `$stdin.each_line`, `split`, pemeriksaan regex untuk id | [Input dan output](#/ruby/input-output) |
| `case` di `run`, `if`/`elsif` di `add`, ternary di `line` | [Percabangan](#/ruby/conditionals) |
| `each` atas kata, `map` atas tugas, `next` di loop utama | [Perulangan dan iterator](#/ruby/loops) |
| method `run` dan `show`, method satu baris, argumen keyword untuk `Task.new` | [Method dan blok](#/ruby/functions) |
| array berisi kata, tag, dan baris output, `command, *args = line.split` | [Array](#/ruby/collections) |
| hash tugas yang key-nya id dan `tally` untuk hitungan tag | [Hash dan himpunan](#/ruby/maps-sets) |
| class `Task` dan `TaskList`, `attr_reader` dan `attr_accessor` | [Class dan objek](#/ruby/oop) |
| duck typing: `show` bekerja dengan apa pun yang punya `line` | [Module, mixin, dan duck typing](#/ruby/interfaces) |
| `TaskError` buatan sendiri, `raise` di dalam `||`, satu `rescue` di loop utama | [Error dan exception](#/ruby/errors) |
| `require "json"` dari pustaka standar | [File, module, dan gem](#/ruby/modules) |
| `JSON.generate` untuk baris export, dengan key hash singkat `{ id:, title: }` | [File dan path](#/ruby/files) |
| `select`, `map`, `sort_by` dengan key array, `count`, `flat_map`, `tally` | [Blok, proc, dan Enumerable](#/ruby/functional) |
| `sorted` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan | [Memori, referensi, dan penyalinan](#/ruby/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi](#/ruby/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji dengan Minitest atau RSpec | [Testing dan debugging](#/ruby/testing) |
| konstanta beku, predikat `tag?`, guard clause, Enumerable alih-alih loop indeks | [Idiom dan gaya](#/ruby/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Ketiga hasil dikembalikan sebagai array dan dibongkar dalam satu baris.

```ruby run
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
```
```output
"Beli beras" tag=1 prioritas=high
"Bayar 100! tagihan # !segera" tag=0 prioritas=normal
```

Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `sort_by` dengan key berupa array membandingkan elemen demi elemen, jadi `[done ? 1 : 0, rank, id]` mengungkapkan ketiga aturan itu sekaligus.

```ruby run
T = Data.define(:id, :selesai, :urutan)
tugas = [T.new(1, true, 0), T.new(2, false, 1), T.new(4, false, 2), T.new(5, false, 0)]
p tugas.sort_by { |t| [t.selesai ? 1 : 0, t.urutan, t.id] }.map(&:id)
```
```output
[5, 2, 4, 1]
```

`true` dan `false` tidak bisa dibandingkan dengan `<=>`, jadi `done ? 1 : 0` mengubah penanda itu menjadi bilangan lebih dulu.

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus me-raise `TaskError`.
2. Ubah `Task` menjadi nilai `Data` lalu buat `done` mengembalikan salinan yang dibuat dengan `with` (pelajaran 11 dan 20).
3. Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke `lib/task_list.rb`, muat dengan `require_relative`, lalu tulis tes Minitest atau RSpec untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
