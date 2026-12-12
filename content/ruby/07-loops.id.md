---
title: Perulangan dan iterator
level: beginner
minutes: 20
summary: Iterator dengan blok: times, each, each_with_index, upto, dan step; while, until, dan loop; next, break, dan redo; break dengan nilai; dan mengapa kode Ruby jarang memakai for.
---

## Iterator dan blok

Kode Ruby kebanyakan melakukan perulangan dengan **iterator**: method yang memanggil **blok** untuk setiap elemen. `3.times { … }`, `list.each { |x| … }`, `1.upto(5)`, `10.step(1, -3)`, dan `each_with_index` mencakup sebagian besar kasus. Blok ditulis dengan `{ |x| … }` untuk satu baris atau `do |x| … end` untuk beberapa baris. Loop `for` ada tetapi jarang dipakai.

```ruby run
1.upto(3) do |i|
  puts (1..3).map { |j| format("%4d", i * j) }.join
end

3.times { |i| print i, " " }
puts
10.step(1, -3) { |n| print n, " " }
puts

prices = { "tea" => 5000, "cake" => 18000 }
prices.each { |item, price| puts "#{item} costs #{price}" }
%w[a b c].each_with_index { |letter, i| print "#{i}:#{letter} " }
puts
```
```output
   1   2   3
   2   4   6
   3   6   9
0 1 2 
10 7 4 1 
tea costs 5000
cake costs 18000
0:a 1:b 2:c 
```

## while, until, loop

`while kondisi` mengulang selama kondisinya true dan `until kondisi` selama kondisinya false. `loop do … end` mengulang selamanya sampai ada `break`. `begin … end while kondisi` menjalankan isinya setidaknya sekali.

```ruby run
n = 27
steps = 0
until n == 1
  n = n.even? ? n / 2 : 3 * n + 1
  steps += 1
end
puts "collatz steps: #{steps}"

tries = 0
begin
  tries += 1
end while tries < 0
puts "ran #{tries} time"

count = 0
loop do
  count += 1
  break if count == 4
end
puts count
```
```output
collatz steps: 111
ran 1 time
4
```

## next dan break

`next` melompat ke iterasi berikutnya dan `break` keluar dari loop. Karena iterator adalah method, `break` juga bisa membawa nilai keluar dari iterasi: `list.each { |x| break x if … }` mengembalikan kecocokan pertama. Untuk pencarian, `find`, `any?`, dan `index` (pelajaran 16) menyatakannya lebih langsung.

```ruby run
grid = [[3, 8, 1], [9, 4, 7], [2, 6, 5]]
target = 4
found = grid.each_with_index do |row, r|
  c = row.index(target)
  break [r, c] if c
end
puts "found #{target} at row #{found[0]}, column #{found[1]}"

odd = []
(1..10).each do |n|
  next if n.even?
  break if n > 7

  odd << n
end
p odd
p (1..10).select(&:odd?).take_while { |n| n <= 7 }
```
```output
found 4 at row 1, column 1
[1, 3, 5, 7]
[1, 3, 5, 7]
```

<!-- quiz -->
1. Berapa kali `3.times { }` menjalankan bloknya?
   - [x] 3, dengan i dari 0 sampai 2
   - [ ] 4
   - [ ] 2
   > 1.upto(3) memberi 1 sampai 3.
2. Apa arti `until x == 1`?
   - [x] Ulang selama x bukan 1
   - [ ] Ulang selama x bernilai 1
   - [ ] Berjalan sekali
   > until adalah while not.
3. Apa yang dikembalikan `list.each { |x| break x if x > 2 }` ketika 5 ada di list?
   - [x] Elemen pertama yang lebih besar dari 2
   - [ ] List-nya
   - [ ] nil
   > find { |x| x > 2 } menyatakannya langsung.
4. Sintaks blok mana yang dipakai untuk blok banyak baris menurut konvensi?
   - [x] do |x| … end
   - [ ] { |x| … }
   - [ ] begin … end
   > Kurung kurawal untuk satu baris.
<!-- /quiz -->
