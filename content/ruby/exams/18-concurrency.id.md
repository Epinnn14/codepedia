---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Apa yang dilakukan `fiber.resume`?
   - [x] Menjalankan fiber sampai Fiber.yield berikutnya atau sampai selesai
   - [ ] Memulai thread
   - [ ] Memulainya ulang dari atas
   > alive? memberi tahu apakah ia sudah selesai.
2. Mengapa thread Ruby mempercepat banyak panggilan HTTP tetapi tidak perhitungan angka?
   - [x] GVL dilepas selama menunggu I/O
   - [ ] HTTP lebih cepat
   - [ ] Thread hanya bekerja untuk string
   > Pakai proses untuk pekerjaan berat di CPU.
3. Apa yang dijamin `mutex.synchronize { … }`?
   - [x] Hanya satu thread yang menjalankan blok itu pada satu waktu
   - [ ] Bloknya berjalan lebih cepat
   - [ ] Bloknya berjalan di fiber
   > Setiap thread harus memakai mutex yang sama.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif dengan Fiber. Setiap baris input berisi `nama kerja`. Tulis `def job(work)` yang mengembalikan `Fiber` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `[ran, left]`. Penjadwal melanjutkan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.

```ruby starter
def job(work)
  Fiber.new do
    # tulis kodemu di sini
  end
end

jobs = $stdin.each_line.map do |line|
  name, work = line.split
  [name, job(work.to_i)]
end
round = 0
puts "rounds #{round}"
```

```ruby solution
def job(work)
  Fiber.new do
    while work.positive?
      slice = [3, work].min
      work -= slice
      Fiber.yield [slice, work]
    end
  end
end

jobs = $stdin.each_line.map do |line|
  name, work = line.split
  [name, job(work.to_i)]
end
round = 0
until jobs.empty?
  round += 1
  jobs.reject! do |name, fiber|
    ran, left = fiber.resume
    puts "#{name} ran #{ran}, #{left} left"
    next false unless left.zero?

    puts "#{name} finished at round #{round}"
    true
  end
end
puts "rounds #{round}"
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** Fiber berjalan sampai `Fiber.yield` lalu berhenti sejenak dengan `work` tetap diingat; `resume` berikutnya berlanjut tepat setelahnya. Melanjutkan setiap job sekali per ronde adalah multitasking kooperatif dalam satu thread. Meng-yield `[ran, left]` membuat penjadwal bisa melihat bahwa sebuah job selesai di ronde yang sama.

**Praktik.** `reject!` dengan blok yang mengembalikan `true` untuk job yang selesai menghapusnya sambil beriterasi, dengan aman.
<!-- /task -->

<!-- task -->
## Penghitung kunjungan terjaga

Tulis `class VisitCounter` untuk halaman `/home`, `/shop`, `/cart`, `/help`, yang aman dipanggil dari banyak thread: sebuah `Mutex` menjaga hash berisi hitungan, dan `hit(path)` mengembalikan hitungan baru halaman itu, atau `nil` untuk path yang tidak dikenal, dengan pembacaan dan pembaruan dilakukan di dalam `synchronize`. Setiap baris input berisi path: cetak `<path> #<n>` atau `<path> 404`. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.

```ruby starter
class VisitCounter
  PAGES = %w[/home /shop /cart /help].freeze

  # tulis kodemu di sini
end

counter = VisitCounter.new
while (line = gets)
  path = line.strip
end
```

```ruby solution
class VisitCounter
  PAGES = %w[/home /shop /cart /help].freeze

  def initialize
    @lock = Mutex.new
    @counts = PAGES.to_h { |page| [page, 0] }
  end

  def hit(path)
    return nil unless @counts.key?(path)

    @lock.synchronize { @counts[path] += 1 }
  end

  def report
    @lock.synchronize { @counts.select { |_, n| n.positive? } }
  end
end

counter = VisitCounter.new
while (line = gets)
  path = line.strip
  n = counter.hit(path)
  puts n ? "#{path} ##{n}" : "#{path} 404"
end
report = counter.report
report.each { |page, n| puts "#{page} #{n}" }
puts "total #{report.values.sum}"
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** `@counts[path] += 1` terdiri dari baca, tambah, dan tulis; dua thread bisa sama-sama membaca 1 lalu sama-sama menulis 2. Di dalam `@lock.synchronize { … }` hanya satu thread pada satu waktu yang menjalankan bloknya, dan nilai blok (hitungan baru) dikembalikan, jadi setiap pemanggil mendapat nomornya sendiri. Hash menjaga halaman sesuai urutan daftar karena dibangun dari `PAGES`.

**Praktik.** `PAGES.to_h { |page| [page, 0] }` membangun hitungan awal dalam satu baris.
<!-- /task -->
