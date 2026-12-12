---
title: Ujian: Module, mixin, dan duck typing
---

<!-- quiz -->
1. Apa yang membuat sebuah objek bisa dipakai di tempat `area` dipanggil, di Ruby?
   - [x] Merespons area, apa pun class-nya
   - [ ] Mewarisi Shape
   - [ ] Mendeklarasikan interface
   > Inilah duck typing.
2. Apa yang dilakukan module ketika sebuah class meng-`include`-nya?
   - [x] Menambahkan method-nya ke instance class itu
   - [ ] Menjadikan class itu module
   - [ ] Hanya menyalin konstantanya
   > Module itu bergabung ke rantai ancestors.
3. Bagaimana string Ruby "Ada" dan "ada" dibandingkan dengan `<=>`?
   - [x] Berdasarkan byte, jadi "ada" lebih besar
   - [ ] Sama, tanpa membedakan huruf
   - [ ] Berdasarkan panjang
   > casecmp mengabaikan huruf besar/kecil.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Tulis module `Priced` dengan `line` yang mengembalikan `<label>: <harga>` dan `price` yang me-raise `NotImplementedError`. Include module itu di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di array, cetak setiap `line`, lalu `total <jumlah>`.

```ruby starter
module Priced
  # tulis kodemu di sini
end

items = []
while (line = gets)
  kind, *rest = line.split
end
```

```ruby solution
module Priced
  def price = raise(NotImplementedError, "#{self.class} must define price")
  def line = "#{label}: #{price}"
end

class Food
  include Priced
  attr_reader :label, :price

  def initialize(name, cost)
    @label = name
    @price = cost
  end
end

class Ticket
  include Priced

  def initialize(event, seats, each)
    @event = event
    @seats = seats
    @each = each
  end

  def label = "#{@event} x#{@seats}"
  def price = @seats * @each
end

items = []
while (line = gets)
  kind, *rest = line.split
  items << (kind == "food" ? Food.new(rest[0], rest[1].to_i) : Ticket.new(rest[0], rest[1].to_i, rest[2].to_i))
end
items.each { |item| puts item.line }
puts "total #{items.sum(&:price)}"
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Module itu menyatakan kontraknya (`price` wajib ada) dan membagikan `line`, yang hanya ditulis dengan `label` dan `price`. `Food` mendapat `label` dan `price` dari `attr_reader`, `Ticket` menghitungnya, dan keduanya bekerja dengan `line` dan `sum(&:price)` tanpa class induk bersama.

**Praktik.** `kind, *rest = line.split` mengambil kata pertama dan mengumpulkan sisanya ke dalam array.
<!-- /task -->

<!-- task -->
## Terbesar dari tipe apa pun

Tulis `def largest(items)` yang mengembalikan elemen terbesar yang dibandingkan dengan `<=>` (yang pertama jika seri), atau `nil` untuk array kosong, tanpa memakai `max`. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Ubah baris pertama dengan `Integer` dan baris kedua dengan `Float`, biarkan kata tetap string, lalu cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.

```ruby starter
def largest(items)
  # tulis kodemu di sini
  nil
end

lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
```

```ruby solution
def largest(items)
  items.reduce { |best, x| (x <=> best).positive? ? x : best }
end

lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
lines.each do |items|
  best = largest(items)
  puts "largest: #{best.nil? ? 'none' : best}"
end
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** Ruby tidak butuh generik: `largest` bekerja untuk objek apa pun yang memahami `<=>`, dan Integer, Float, serta String semuanya memahaminya. String dibandingkan byte demi byte, jadi `ada` lebih besar daripada `Ada`. `reduce` tanpa nilai awal memakai elemen pertama dan mengembalikan `nil` untuk array kosong; mengganti hanya ketika `<=>` positif mempertahankan elemen pertama jika seri.

**Praktik.** `_1` adalah parameter blok pertama yang implisit, praktis untuk blok yang sangat pendek.
<!-- /task -->
