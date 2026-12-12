---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: Penamaan snake_case, predicate?, dan bang!, guard clause, Enumerable alih-alih loop indeks, argumen keyword, safe navigation dan fetch, Data untuk value object, literal string beku, dan RuboCop.
---

## Ruby dalam beberapa aturan

- `snake_case` untuk method dan variabel, `CamelCase` untuk class dan module, `SCREAMING_SNAKE_CASE` untuk konstanta; `?` untuk method yang menjawab ya/tidak, `!` untuk versi yang mengubah atau lebih berisiko.
- Guard clause (`return … if …`) alih-alih percabangan yang dalam; `unless` hanya untuk kondisi negatif yang sederhana.
- `each`, `map`, `select`, `sum`, dan kawan-kawannya alih-alih loop indeks.
- Argumen keyword untuk apa pun di luar satu atau dua parameter yang sudah jelas.
- `&.`, `fetch`, dan `dig` untuk nilai yang tidak ada; `Data.define` untuk value object kecil.

```ruby run
# frozen_string_literal: true

Coffee = Data.define(:size, :extra_shot, :note) do
  PRICES = { small: 15_000, medium: 20_000, large: 26_000 }.freeze

  def initialize(size: :medium, extra_shot: false, note: nil) = super

  def price = PRICES.fetch(size) + (extra_shot ? 6_000 : 0)
  def large? = size == :large
end

order = Coffee.new(extra_shot: true)
big = order.with(size: :large)
puts "#{order.size} #{order.price} | #{big.size} #{big.price} #{big.large?}"
customer = nil
puts order.note || "no note", customer&.address&.city || "unknown city"
Coffee.new(size: :huge).price
```
```output
medium 26000 | large 32000 true
no note
unknown city
main.rb:8:in 'Hash#fetch': key not found: :huge (KeyError)
main.rb:8:in 'Coffee#price'
main.rb:17:in '<main>'
```

Meng-override `initialize` dengan nilai bawaan keyword lalu memanggil `super` memberi `Data` nilai bawaan. `fetch` mengubah ukuran yang tidak dikenal menjadi `KeyError` saat itu juga, alih-alih `nil` yang baru gagal kemudian.

## Sebelum dan sesudah

Logika yang sama ditulis dengan dua cara: yang pertama memakai kondisi bersarang dan key string yang mudah salah ketik, yang kedua memakai guard clause, symbol, dan `case`.

```ruby run
# Before
def label_old(order)
  if order != nil
    if order["status"] == "paid"
      return "Lunas: " + order["customer"]
    else
      if order["status"] == "pending"
        return "Menunggu"
      end
    end
  end
  return "Tidak dikenal"
end

# After
Order = Data.define(:customer, :status)

def label(order)
  return "Tidak dikenal" if order.nil?

  case order.status
  in :paid then "Lunas: #{order.customer}"
  in :pending then "Menunggu"
  end
end

puts label_old({ "status" => "paid", "customer" => "Sari" }), label(Order.new("Sari", :paid))
puts label_old(nil), label(nil)
puts label(Order.new("Budi", :pending))

numbers = [4, 7, 10, 3]
total = 0
numbers.each_index { |i| total += numbers[i] if numbers[i].even? } # index loop
p total, numbers.select(&:even?).sum                             # idiomatic
```
```output
Lunas: Sari
Lunas: Sari
Tidak dikenal
Tidak dikenal
Menunggu
14
14
```

## Perkakas

- **RuboCop** menerapkan panduan gaya komunitas dan menangkap bug yang umum; **Standard** adalah preset-nya yang tanpa konfigurasi.
- `# frozen_string_literal: true` di awal setiap file mencegah perubahan string yang tidak disengaja dan menghemat memori.
- **Sorbet** atau **RBS dengan Steep** menambahkan pemeriksaan tipe opsional untuk basis kode yang lebih besar.

<!-- quiz -->
1. Apa arti `?` di akhir nama method menurut konvensi?
   - [x] Ia mengembalikan true atau false
   - [ ] Ia mungkin me-raise
   - [ ] Ia privat
   > ! menandai versi yang mengubah atau lebih berisiko.
2. Mengapa memakai `hash.fetch(:size)` alih-alih `hash[:size]` untuk data yang wajib ada?
   - [x] Key yang tidak ada langsung gagal dengan KeyError
   - [ ] Lebih cepat
   - [ ] [] tidak bisa membaca symbol
   > [] mengembalikan nil, yang baru gagal kemudian.
3. Apa yang dilakukan `# frozen_string_literal: true`?
   - [x] Membuat setiap literal string di file itu beku
   - [ ] Membekukan semua objek
   - [ ] Tidak ada, itu hanya komentar
   > Itu komentar ajaib yang dibaca Ruby.
4. Penamaan mana yang cocok untuk method Ruby?
   - [x] `total_price`
   - [ ] `TotalPrice`
   - [ ] `totalPrice`
   > Class memakai CamelCase.
<!-- /quiz -->
