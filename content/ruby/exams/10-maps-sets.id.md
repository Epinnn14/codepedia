---
title: Ujian: Hash dan himpunan
---

<!-- quiz -->
1. Apa yang dikembalikan `Hash.new(0)[:x]`?
   - [x] 0
   - [ ] nil
   - [ ] KeyError
   > Nilai bawaan tidak menyimpan key-nya.
2. Apa yang dikembalikan `%w[a b a].tally`?
   - [x] {"a" => 2, "b" => 1}
   - [ ] ["a", "b"]
   - [ ] 3
   > group_by mengelompokkan alih-alih menghitung.
3. Apa yang dikembalikan `Set[1, 2] & Set[2, 3]`?
   - [x] Set[2]
   - [ ] Set[1, 2, 3]
   - [ ] Set[1, 3]
   > | adalah gabungan, - adalah selisih.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.

```ruby starter
text = $stdin.read
# tulis kodemu di sini
```

```ruby solution
text = $stdin.read
counts = text.downcase.scan(/[a-z]+/).tally
counts.sort_by { |word, n| [-n, word] }.first(3).each do |word, n|
  puts "#{word} #{n}"
end
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `scan(/[a-z]+/)` mengembalikan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `tally` mengubah list menjadi hash berisi hitungan. `sort_by` dengan `[-n, word]` mengurutkan berdasarkan jumlah (yang tinggi dulu) lalu menurut abjad, dan `first(3)` mengambil paling banyak tiga.

**Praktik.** Setiap langkah menamai satu gagasan: temukan kata, hitung, urutkan, ambil tiga.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai `Set`.

```ruby starter
require "set"

a = Set.new(gets.to_s.split)
b = Set.new(gets.to_s.split)
# tulis kodemu di sini
```

```ruby solution
require "set"

def show(names) = names.empty? ? "-" : names.sort.join(", ")

a = Set.new(gets.to_s.split)
b = Set.new(gets.to_s.split)
puts "both: #{show(a & b)}"
puts "only A: #{show(a - b)}"
puts "only B: #{show(b - a)}"
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** `Set` membuang duplikat saat dibangun, jadi `x x y` menjadi `{x, y}`. `&` dan `-` mengembalikan himpunan **baru** dan membiarkan `a` dan `b` tidak berubah, jadi ketiga baris bisa memakai himpunan aslinya. `gets.to_s` mengubah baris yang tidak ada (`nil`) menjadi string kosong.

**Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-`.
<!-- /task -->
