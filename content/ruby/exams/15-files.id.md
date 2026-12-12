---
title: Ujian: File dan path
---

<!-- quiz -->
1. Apa yang dilakukan `File.open(p, "w") { |f| … }` terhadap file yang sudah ada?
   - [x] Mengosongkannya, lalu menutupnya ketika blok selesai
   - [ ] Menambah di akhirnya
   - [ ] Menolak membukanya
   > Mode "a" menambah.
2. Apa yang dikembalikan `File.readlines(p, chomp: true)`?
   - [x] Array berisi baris tanpa baris baru
   - [ ] Satu string
   - [ ] Objek File
   > Tanpa chomp setiap baris mempertahankan baris barunya.
3. Mengapa memakai pustaka csv alih-alih `line.split(",")`?
   - [x] Ia menangani field berkutip yang berisi koma
   - [ ] Lebih pendek
   - [ ] split tidak bisa memecah
   > Ia juga menulisnya dengan benar.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.

```ruby starter
PATH = "notes.txt"
notes = $stdin.each_line.map(&:strip).reject(&:empty?)
# tulis kodemu di sini
```

```ruby solution
PATH = "notes.txt"
notes = $stdin.each_line.map(&:strip).reject(&:empty?)
File.open(PATH, "w") do |f|
  notes.each.with_index(1) { |text, n| f.puts "#{n}. #{text}" }
end
File.write(PATH, "(#{notes.size} notes)\n", mode: "a")
print File.read(PATH)
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** `File.open` dengan blok menutup file ketika blok selesai, jadi semuanya sudah ditulis sebelum langkah berikutnya membacanya. `File.write(…, mode: "a")` membuka file yang sudah ada, menambah di akhir, lalu menutupnya. Membacanya kembali dengan `File.read` menunjukkan apa yang benar-benar tersimpan.

**Praktik.** `print` (bukan `puts`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan pustaka `csv`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```ruby starter
require "csv"

File.write("temps.csv", $stdin.read)
temps = Hash.new { |h, k| h[k] = [] }
bad = 0
# tulis kodemu di sini
puts "bad lines: #{bad}"
```

```ruby solution
require "csv"

File.write("temps.csv", $stdin.read)
temps = Hash.new { |h, k| h[k] = [] }
bad = 0
CSV.foreach("temps.csv").drop(1).each do |row|
  value = row.size == 2 ? Float(row[1], exception: false) : nil
  if value.nil?
    bad += 1
  else
    temps[row[0]] << value
  end
end
temps.sort.each { |city, values| puts format("%s avg %.1f", city, values.sum / values.size) }
puts "bad lines: #{bad}"
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `CSV.foreach` mem-parse setiap baris menjadi array berisi field, jadi `row.size == 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak, dan `Float(…, exception: false)` menolak yang bukan bilangan. `Hash.new { |h, k| h[k] = [] }` membuat array baru untuk setiap kota baru, sehingga bacaan dikelompokkan tanpa pemeriksaan terpisah.

**Praktik.** `drop(1)` melewati baris header; `sort` mengurutkan kota menurut nama.
<!-- /task -->
