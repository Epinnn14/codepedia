---
title: Ujian: Array
---

<!-- quiz -->
1. Apa yang dilakukan `[1, 2, 3].fetch(10)`?
   - [x] Me-raise IndexError
   - [ ] Mengembalikan nil
   - [ ] Mengembalikan 3
   > [10] akan mengembalikan nil.
2. Apa yang dikembalikan `[1, 2, 3, 4].rotate(1)`?
   - [x] [2, 3, 4, 1]
   - [ ] [4, 1, 2, 3]
   - [ ] [1, 2, 3, 4]
   > rotate(-1) bergerak ke arah sebaliknya.
3. Apa yang dilakukan `[3, 1, 2].sort!`?
   - [x] Mengurutkan array di tempat
   - [ ] Mengembalikan salinan terurut dan mempertahankan aslinya
   - [ ] Me-raise
   > sort mengembalikan salinan.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).

```ruby starter
players = $stdin.each_line.map do |line|
  name, score = line.split
  [name, score.to_i]
end
# tulis kodemu di sini
```

```ruby solution
players = $stdin.each_line.map do |line|
  name, score = line.split
  [name, score.to_i]
end
ranked = players.sort_by { |name, score| [-score, name] }
rank = 0
ranked.each_with_index do |(name, score), i|
  rank = i + 1 if i.zero? || score != ranked[i - 1][1]
  puts "#{rank}. #{name} #{score}"
end
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** `sort_by` dengan key `[-score, name]` membandingkan array elemen demi elemen: skor dari tinggi ke rendah (dinegasikan), lalu nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

**Praktik.** `|(name, score), i|` membongkar setiap pasangan bersama indeksnya.
<!-- /task -->

<!-- task -->
## Rotasi dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.

```ruby starter
nums = gets.split.map(&:to_i)
k = gets.to_i
# tulis kodemu di sini
```

```ruby solution
nums = gets.split.map(&:to_i)
k = gets.to_i
puts nums.rotate(k).join(" ")
puts nums.size < 3 ? "too short" : nums.each_cons(3).map(&:sum).max
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Teori.** `rotate(k)` mengembalikan array baru dan menangani `k` berapa pun, termasuk yang lebih besar dari panjangnya, jadi `nums` sendiri tidak berubah untuk bagian kedua. `each_cons(3)` menghasilkan setiap deret tiga tetangga; menjumlahkan masing-masing lalu mengambil `max` memberi jendela terbaik.

**Praktik.** Mengenal method bawaan mengubah loop jendela geser menjadi satu baris yang mudah dibaca; untuk list yang sangat panjang, jendela manual dengan O(1) per langkah lebih cepat.
<!-- /task -->
