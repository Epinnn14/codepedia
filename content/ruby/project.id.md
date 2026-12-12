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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa Ruby ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList#add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di Ruby:** `w[1..]` mengambil semua karakter setelah yang pertama, `if`/`elsif` memilih kelompoknya, `raise TaskError, "..." if title.empty?` menolak judul kosong, dan `Task.new(id:, title:, priority:, tags:)` memakai argumen keyword.

### 2. Mencari tugas lewat id-nya: `TaskList#get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di Ruby:** `digits.match?(/\A\d+\z/) && @tasks[digits.to_i]` memberi tugasnya atau nilai false, dan `task || raise(TaskError, ...)` mengubah setiap kegagalan menjadi error yang sama.

### 3. Menampilkan tugas sebagai satu baris: `Task#line`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di Ruby:** `format("%3d %s %s %s%s", ...)` menyusun barisnya dan `tags.map { |t| "##{t}" }.join(" ")` membangun tag-nya.

### 4. Urutan tampilan: `TaskList#sorted`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di Ruby:** `sort_by { |t| [t.done ? 1 : 0, PRIORITIES[t.priority], t.id] }`: array dibandingkan item demi item, dan `done ? 1 : 0` diperlukan karena `true` dan `false` tidak bisa dibandingkan.

### 5. Mencari: `find in run`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di Ruby:** `select { |t| t.title.downcase.include?(word) || t.tag?(word) }`; method yang diakhiri `?` menurut kebiasaan mengembalikan true atau false.

### 6. Statistik: `TaskList#stats`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di Ruby:** `(100 * done + total / 2) / total` membulatkan dengan bilangan bulat, `flat_map(&:tags).tally` menghitung tag dalam satu pemanggilan, dan `sort_by { |tag, n| [-n, tag] }` mengurutkannya.

### 7. Ekspor sebagai JSON: `Task#json`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di Ruby:** `JSON.generate({ id:, title:, priority:, tags:, done: })`: singkatan `id:` berarti `id: id`, dan pustaka `json` meng-escape teksnya.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di Ruby:** `case`/`when` pada perintahnya; setiap cabang adalah ekspresi, jadi baris terakhirnya menjadi nilai yang dikembalikan `run`.

### 9. Loop utama: `the loop at the bottom`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di Ruby:** `$stdin.each_line` membaca baris demi baris, `command, *args = line.split` membongkar kata-katanya, dan `rescue TaskError => e` mencetak baris error-nya.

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
