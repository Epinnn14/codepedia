---
title: Input dan output
level: beginner
minutes: 20
summary: Membaca baris dengan gets dan $stdin.each_line, chomp dan split, mengubah input dengan aman, perataan printf dan format, $stderr dan warn, dan menyusun output dengan join.
---

## Membaca input

`gets` mengembalikan baris berikutnya dari standard input **beserta** karakter baris barunya, atau `nil` di akhir, jadi `while (line = gets)` membaca setiap baris; `chomp` membuang baris barunya. `$stdin.each_line` dan `$stdin.read` membaca baris secara malas atau semuanya sekaligus. `split` mengubah baris menjadi kata dan `map(&:to_i)` mengubah tipenya.

```ruby run stdin="Sari 24\n1.5 2.25\n3 x\n"
name, age = gets.split
puts "#{name} will be #{age.to_i + 1} next year"

while (line = gets)
  numbers = line.split.map(&:to_f)
  puts "sum #{numbers.sum}"
end
```
```output
Sari will be 25 next year
sum 3.75
sum 3.0
```

`name, age = gets.split` memberikan kedua kata itu ke dua variabel. Baris terakhir menunjukkan bahayanya mengubah tanpa memeriksa: `"x".to_f` bernilai `0.0`, jadi `3 x` dijumlahkan menjadi `3.0` tanpa keluhan apa pun.

## Memvalidasi bilangan

Pengubah yang ketat `Integer(teks)` dan `Float(teks)` me-raise `ArgumentError` untuk teks yang buruk, dan dengan `exception: false` mengembalikan `nil`, sehingga "periksa lalu ubah" bisa dilakukan dalam satu langkah. Regular expression seperti `/\A-?\d+\z/` menyatakan persis karakter mana yang boleh.

```ruby run stdin="21\n12abc\n\n-4\n"
sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  if text.empty?
    puts "#{n}: empty"
  elsif (value = Integer(text, exception: false))
    sum += value
    puts "#{n}: ok #{value}"
  else
    puts "#{n}: bad #{text.inspect}"
  end
end
puts "sum #{sum}"
p Integer(" 5", exception: false), Integer("1_000", exception: false), "12" =~ /\A-?\d+\z/
```
```output
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
5
1000
0
```

`Integer` menerima spasi di sekitarnya dan garis bawah (`"1_000"`), jadi pakai pola ketika aturannya harus lebih ketat. `inspect` menampilkan string beserta tanda kutipnya, sehingga spasi yang tak terlihat menjadi terlihat.

## Menulis output

`puts`, `print`, dan `p` menulis ke standard output. `printf` dan `format` memakai kode `%` yang sama dengan C: lebar setelah `%`, `-` untuk rata kiri, `.2f` untuk dua desimal. Error dan pesan diagnosis ditulis ke standard error dengan `warn` atau `$stderr.puts`, sehingga tetap terlihat ketika output dialihkan ke file. Kumpulkan output panjang dalam array lalu `join` sekali.

```ruby run
items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]]
rows = items.map do |name, qty, price|
  format("%-8s%3d %8d", name, qty, qty * price)
end
grand = items.sum { |_, qty, price| qty * price }
puts rows.join("\n")
puts "-" * 20
printf("%-12s%8d\n", "TOTAL", grand)
warn "report printed"
```
```output
tea       2    10000
cake      1    18000
rice     10   125000
--------------------
TOTAL         153000
report printed
```

<!-- quiz -->
1. Apa yang dikembalikan `gets` di akhir input?
   - [x] nil
   - [ ] String kosong
   - [ ] false
   > Baris kosong mengembalikan "\n".
2. Berapa `Integer("12abc", exception: false)`?
   - [x] nil
   - [ ] 12
   - [ ] 0
   > "12abc".to_i akan memberi 12.
3. Panggilan mana yang menulis ke standard error?
   - [x] `warn "oops"`
   - [ ] `puts "oops"`
   - [ ] `p "oops"`
   > $stderr.puts juga bisa.
4. Apa hasil `format("%-6s|", "ab")`?
   - [x] `"ab    |"`
   - [ ] `"    ab|"`
   - [ ] `"ab|"`
   > - meratakan ke kiri dalam 6 kolom.
<!-- /quiz -->
