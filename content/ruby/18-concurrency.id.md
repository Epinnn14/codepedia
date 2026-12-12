---
title: Konkurensi
level: advanced
minutes: 25
summary: Thread dan global VM lock, Mutex dan Queue, Fiber dan enumerator sebagai coroutine, fiber scheduler untuk I/O non-blocking, Ractor, dan cara web server Ruby menskalakan diri.
---

## Thread dan GVL

`Thread.new { … }` menjalankan sebuah blok secara bersamaan. Interpreter Ruby standar punya **global VM lock (GVL)**: hanya satu thread yang menjalankan kode Ruby pada satu waktu, tetapi thread yang menunggu I/O (jaringan, disk, `sleep`) melepasnya, jadi thread mempercepat pekerjaan yang banyak I/O seperti banyak panggilan HTTP. Data bersama tetap butuh `Mutex`, dan `Queue` mengoper pekerjaan antar thread dengan aman. Thread tidak tersedia di build browser ini, jadi contoh ini untuk dibaca.

```ruby
counter = 0
lock = Mutex.new
threads = 4.times.map do
  Thread.new do
    1_000.times { lock.synchronize { counter += 1 } }
  end
end
threads.each(&:join)
puts counter # 4000

jobs = Queue.new
%w[a.jpg b.jpg c.jpg].each { |f| jobs << f }
jobs.close
workers = 2.times.map { Thread.new { while (f = jobs.pop) do puts "resize #{f}" end } }
workers.each(&:join)
```

## Fiber: task kooperatif

**Fiber** adalah potongan kode yang bisa menghentikan dirinya sejenak dengan `Fiber.yield` dan dilanjutkan kemudian, sambil mempertahankan state lokalnya. Beberapa fiber yang dimajukan bergiliran memberi multitasking kooperatif dalam satu thread. **Fiber scheduler** di Ruby 3 (dipakai gem `async` dan Falcon) dibangun di atas ini: ketika sebuah fiber menunggu I/O, scheduler menjalankan fiber lain, jadi ribuan koneksi bisa dilayani tanpa thread.

<!-- diagram: event-loop -->

```ruby run
def job(name, steps)
  Fiber.new do
    1.upto(steps) { |i| Fiber.yield "#{name} step #{i}/#{steps}" }
    nil
  end
end

jobs = [job("download", 3), job("resize", 2), job("email", 1)]
tick = 0
until jobs.empty?
  tick += 1
  jobs.each do |fiber|
    message = fiber.resume
    puts "tick #{tick}: #{message}" if message
  end
  jobs.select!(&:alive?)
end
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

`Enumerator` dibangun dengan cara yang sama: bloknya berjalan sampai menghasilkan nilai dengan `<<`, lalu berhenti sejenak. Itulah sebabnya `next` pada enumerator mengembalikan satu nilai setiap kali.

## Ractor dan proses

**Ractor** (Ruby 3.0, masih eksperimental) menjalankan kode Ruby secara paralel di beberapa core dengan mengisolasi objeknya: mereka tidak berbagi apa pun yang bisa diubah dan berkomunikasi dengan mengirim pesan. Di produksi, web server Ruby seperti Puma menjalankan beberapa **proses** (worker), masing-masing dengan beberapa thread, sehingga server multi-core terpakai penuh. Pekerjaan latar belakang dikirim ke antrean yang diproses Sidekiq atau Solid Queue.

```ruby run
ticket = Enumerator.new do |y|
  n = 0
  loop { y << "T#{n += 1}" }
end
p ticket.next, ticket.next, ticket.next

visits = Hash.new(0)
log = []
%w[/home /shop /home].each do |path|
  visits[path] += 1
  log << "#{path} ##{visits[path]}"
end
p log, visits
```
```output
"T1"
"T2"
"T3"
["/home #1", "/shop #1", "/home #2"]
{"/home" => 2, "/shop" => 1}
```

<!-- quiz -->
1. Apa arti GVL untuk thread Ruby yang berat di CPU?
   - [x] Hanya satu yang menjalankan kode Ruby pada satu waktu, jadi tidak mempercepatnya
   - [ ] Mereka berjalan di semua core
   - [ ] Mereka tidak bisa dibuat
   > Menunggu I/O melepas lock-nya.
2. Apa yang dilakukan `Fiber.yield`?
   - [x] Menjeda fiber dan menyerahkan nilai kepada yang melanjutkannya
   - [ ] Mengakhiri program
   - [ ] Memulai thread
   > resume melanjutkannya.
3. Mengapa memakai `lock.synchronize { counter += 1 }` dengan thread?
   - [x] counter += 1 terdiri dari baca, tambah, tulis dan bisa kehilangan pembaruan
   - [ ] Lebih cepat
   - [ ] Ruby mewajibkannya
   > Bahkan dengan GVL, perpindahan bisa terjadi di antara langkah.
4. Bagaimana Puma memakai server multi-core?
   - [x] Beberapa proses worker, masing-masing dengan thread
   - [ ] Satu thread
   - [ ] Hanya Ractor
   > Proses tidak berbagi GVL.
<!-- /quiz -->
