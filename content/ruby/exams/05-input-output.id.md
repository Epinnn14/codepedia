---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang disertakan `gets` di akhir baris?
   - [x] Karakter baris baru
   - [ ] Tidak ada
   - [ ] Spasi
   > chomp membuangnya.
2. Berapa `"12abc".to_i`?
   - [x] 12
   - [ ] nil
   - [ ] Error
   > Integer("12abc") akan me-raise.
3. Format mana yang mencetak bilangan rata kanan dalam 8 kolom?
   - [x] `%8d`
   - [ ] `%-8d`
   - [ ] `%.8d`
   > Tanda minus meratakan ke kiri.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.

```ruby starter
grand = 0
while (line = gets)
  name, qty, price = line.split
  # tulis kodemu di sini
end
puts "-" * 20
```

```ruby solution
grand = 0
while (line = gets)
  name, qty, price = line.split
  total = qty.to_i * price.to_i
  grand += total
  puts format("%-8s%3d %8d", name, qty.to_i, total)
end
puts "-" * 20
puts format("%-12s%8d", "TOTAL", grand)
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Di sebuah format, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh.

**Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan kedua kalinya.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.

```ruby starter
sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  # tulis kodemu di sini
end
puts "sum #{sum}"
```

```ruby solution
CLEAN_INT = /\A-?\d+\z/

sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  if text.empty?
    puts "#{n}: empty"
  elsif text.match?(CLEAN_INT)
    sum += text.to_i
    puts "#{n}: ok #{text.to_i}"
  else
    puts "#{n}: bad \"#{text}\""
  end
end
puts "sum #{sum}"
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Teori.** `chomp` hanya membuang baris baru, jadi spasi di depan atau belakang tetap ada dan bisa ditolak. `\A` dan `\z` mengikat pola ke seluruh string; `^` dan `$` akan cocok di batas baris. `Integer(text)` akan menerima `" 5"` dan `"+7"`, yang dilarang soal ini, jadi polanya yang memutuskan dan `to_i` yang mengubah.

**Praktik.** `each_line.with_index(1)` menomori baris mulai dari 1.
<!-- /task -->
