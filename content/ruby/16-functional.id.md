---
title: Blok, proc, dan Enumerable
level: advanced
minutes: 25
summary: Blok, proc, dan lambda, closure, referensi method dengan &:nama dan method(:nama), rantai Enumerable dengan map, select, reduce, dan each_with_object, menyusun dengan >>, dan enumerator malas.
---

## Blok, proc, dan lambda

**Blok** adalah potongan kode yang dikirim ke method. Untuk menyimpan fungsi dalam variabel, pakai **lambda** (`->(x) { x * 2 }`) atau **proc** (`proc { |x| … }`); panggil dengan `.call(x)` atau `.(x)`. Lambda memeriksa jumlah argumennya dan `return` dari dirinya sendiri, jadi berperilaku seperti method; proc lebih longgar. Semuanya adalah **closure**: mereka mengingat variabel di sekitarnya. `&:upcase` mengubah nama method menjadi blok, dan `method(:puts)` mengubah method menjadi objek.

```ruby run
square = ->(x) { x * x }
rate = 0.11
with_tax = ->(price) { (price * (1 + rate)).round }

def multiplier(factor) = ->(x) { x * factor }

triple = multiplier(3)
p square.call(5), with_tax.(10_000), triple[4]
p %w[a b].map(&:upcase), [[1, 2], [3, 4]].map(&:sum)

def apply_twice(f, x) = f.(f.(x))
p apply_twice(square, 3), apply_twice(triple, 2)

add_then_square = ->(x) { x + 1 } >> square
p add_then_square.(4), (square << ->(x) { x + 1 }).(4)
%w[one two].each(&method(:puts))
```
```output
25
11100
12
["A", "B"]
[3, 7]
81
18
25
25
one
two
```

`>>` menyusun fungsi dari kiri ke kanan (`f >> g` berarti "f, lalu g"), `<<` dari kanan ke kiri.

## Pipeline Enumerable

Setiap koleksi meng-include `Enumerable`, jadi data mengalir melalui langkah-langkah bernama: `select` menyaring, `map` mengubah, `sum`, `count`, `min_by`, dan `max_by` meringkas, `group_by`, `tally`, dan `partition` menata, dan `reduce` (disebut juga `inject`) melipat semuanya menjadi satu nilai. `each_with_object` membangun hasil sambil beriterasi. Bersama-sama mereka menggambarkan *apa* yang terjadi alih-alih bagaimana caranya.

<!-- diagram: pipeline -->

```ruby run
Order = Data.define(:customer, :amount, :status)
orders = [
  Order.new("ana", 50_000, "paid"),
  Order.new("budi", 20_000, "cancelled"),
  Order.new("ana", 75_000, "paid"),
  Order.new("cici", 30_000, "paid"),
]

paid, other = orders.partition { |o| o.status == "paid" }
puts "paid total #{paid.sum(&:amount)}"
puts "cancelled #{other.count { |o| o.status == 'cancelled' }}"
puts "largest #{paid.max_by(&:amount).then { |o| "#{o.customer} #{o.amount}" }}"
puts "customers #{paid.map(&:customer).uniq.sort.join(',')}"
p paid.reduce(0) { |sum, o| sum + o.amount }
p orders.each_with_object(Hash.new(0)) { |o, totals| totals[o.customer] += o.amount }
```
```output
paid total 155000
cancelled 1
largest ana 75000
customers ana,cici
155000
{"ana" => 125000, "budi" => 20000, "cici" => 30000}
```

`then` mengirim nilai ke blok dan mengembalikan hasil bloknya, yang menjaga pipeline tetap mudah dibaca.

## Enumerator malas

Method yang dirangkai biasanya membangun array penuh di setiap langkah. `lazy` mengubah rantai itu menjadi **enumerator malas**: nilai mengalir melewati semua langkah satu per satu, dan tidak ada yang dihitung sampai `first`, `take(n).to_a`, atau `to_a` memintanya. Itu membuat pipeline bisa bekerja pada file yang sangat besar atau deret tanpa akhir.

```ruby run
naturals = (1..Float::INFINITY).lazy
even_squares = naturals.map { |n| n * n }.select(&:even?)
p even_squares.first(5)

fib = Enumerator.new do |y|
  a, b = 0, 1
  loop do
    y << a
    a, b = b, a + b
  end
end
p fib.take(10), fib.lazy.select(&:odd?).first(5)
```
```output
[4, 16, 36, 64, 100]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[1, 1, 3, 5, 13]
```

<!-- quiz -->
1. Apa perbedaan utama lambda dan proc?
   - [x] Lambda memeriksa jumlah argumennya dan return seperti method
   - [ ] Proc tidak bisa menerima argumen
   - [ ] Tidak ada
   > Pakai lambda untuk fungsi yang disimpan.
2. Apa yang dikembalikan `%w[a b].map(&:upcase)`?
   - [x] ["A", "B"]
   - [ ] "AB"
   - [ ] Error
   > &:upcase adalah blok { |x| x.upcase }.
3. Apa yang dikembalikan `[1, 2, 3].reduce(0) { |s, x| s + x }`?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > sum melakukan hal yang sama.
4. Mengapa `(1..Float::INFINITY).lazy.map { … }.first(5)` bisa selesai?
   - [x] Nilai hanya dihitung ketika first(5) memintanya
   - [ ] Ruby membatasi tak hingga
   - [ ] Tidak selesai
   > Tanpa lazy, map tidak akan pernah berakhir.
<!-- /quiz -->
