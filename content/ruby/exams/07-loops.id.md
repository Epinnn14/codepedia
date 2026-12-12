---
title: Ujian: Perulangan dan iterator
---

<!-- quiz -->
1. Apa yang dicetak `1.upto(3) { |i| print i }`?
   - [x] 123
   - [ ] 012
   - [ ] 0123
   > 3.times memberi 0, 1, 2.
2. Apa yang dilakukan `next` di dalam blok?
   - [x] Melompat ke iterasi berikutnya
   - [ ] Keluar dari method
   - [ ] Mengulang loop dari awal
   > break keluar dari loop.
3. Bagaimana mengulang sampai sebuah kondisi menjadi true?
   - [x] `until kondisi … end`
   - [ ] `while kondisi … end`
   - [ ] `unless kondisi … end`
   > unless paling banyak berjalan sekali.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.

```ruby starter
n = gets.to_i
# tulis kodemu di sini
```

```ruby solution
n = gets.to_i
1.upto(n) do |row|
  puts (1..n).map { |col| format("%4d", row * col) }.join
end
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** `upto` menelusuri baris dan `(1..n).map` membangun sel-sel satu baris, jadi pekerjaan di dalamnya berjalan n × n kali. Membangun setiap baris sebagai string lalu mencetaknya sekali menjaga baris dan baris barunya tetap bersama.

**Praktik.** `format("%4d", …)` meratakan setiap hasil kali ke kanan sehingga kolomnya sejajar.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.

```ruby starter
while (line = gets)
  start = line.to_i
  # tulis kodemu di sini
end
```

```ruby solution
while (line = gets)
  start = line.to_i
  n = peak = start
  steps = 0
  until n == 1
    n = n.even? ? n / 2 : 3 * n + 1
    peak = [peak, n].max
    steps += 1
  end
  puts "#{start}: #{steps} steps, peak #{peak}"
end
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** `until n == 1` mengulang selama kondisinya false dan memeriksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. Integer tidak pernah meluap, jadi puncak yang besar tetap tepat.

**Praktik.** `n = peak = start` mengisi kedua variabel sekaligus.
<!-- /task -->
