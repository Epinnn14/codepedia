---
title: Hash dan himpunan
level: intermediate
minutes: 25
summary: Hash dengan key symbol dan string, membaca dengan aman lewat fetch dan dig, nilai bawaan, iterasi dan transformasi hash, menghitung dan mengelompokkan dengan tally dan group_by, dan Set.
---

## Hash

`Hash` memetakan key ke nilai dan menjaga urutan penyisipan. Key symbol punya sintaks pendek (`{ name: "Sari" }` berarti `{ :name => "Sari" }`); key lain memakai `=>`. `h[key]` mengembalikan `nil` untuk key yang tidak ada, `fetch` me-raise `KeyError` atau mengembalikan nilai bawaan yang kamu berikan, `key?` menguji, `delete` menghapus, dan `dig` membaca data bersarang tanpa gagal pada tingkat yang tidak ada.

<!-- diagram: hash-buckets -->

```ruby run
ages = { "Sari" => 21, "Budi" => 25 }
ages["Cici"] = 19
ages["Sari"] += 1
p ages["Dedi"], ages.fetch("Dedi", -1), ages.key?("Budi"), ages.size
ages.each { |name, age| puts "#{name} is #{age}" }
p ages.keys, ages.values.sum, ages.min_by { |_, age| age }

user = { name: "Sari", address: { city: "Bandung" } }
p user[:name], user.dig(:address, :city), user.dig(:phone, :mobile)
ages.fetch("Dedi")
```
```output
nil
-1
true
3
Sari is 22
Budi is 25
Cici is 19
["Sari", "Budi", "Cici"]
66
["Cici", 19]
"Sari"
"Bandung"
nil
main.rb:10:in 'Hash#fetch': key not found: "Dedi" (KeyError)
main.rb:10:in '<main>'
```

## Nilai bawaan, menghitung, dan mengelompokkan

`Hash.new(0)` mengembalikan 0 untuk key yang tidak ada, sehingga menghitung cukup satu baris: `counts[word] += 1`. Untuk list, `tally` menghitung elemen yang sama dan `group_by` mengelompokkan berdasarkan key yang dihitung. `sort_by`, `max_by`, `select`, `transform_values`, dan `to_h` juga bekerja pada hash.

```ruby run
text = "the cat and the hat the end"
counts = Hash.new(0)
text.split.each { |word| counts[word] += 1 }
p counts.sort_by { |word, n| [-n, word] }.first(2).to_h
p text.split.tally.max_by { |_, n| n }

orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]]
by_status = orders.group_by { |_, status| status }.transform_values { |rows| rows.map(&:first) }
p by_status
p({ a: 1, b: 2, c: 3 }.select { |_, v| v.odd? }, { a: 1 }.merge({ b: 2 }), [[:x, 1], [:y, 2]].to_h)
```
```output
{"the" => 3, "and" => 1}
["the", 3]
{"paid" => ["ana", "cici"], "cancelled" => ["budi"]}
{a: 1, c: 3}
{a: 1, b: 2}
{x: 1, y: 2}
```

Jangan pernah menulis `Hash.new([])`: objek array yang sama akan dipakai bersama oleh setiap key. Pakai `Hash.new { |h, k| h[k] = [] }`, yang membuat array baru per key.

## Himpunan

`Set` menyimpan elemen unik dengan pengujian keanggotaan yang cepat. `include?` (atau `===`), `<<`, dan `delete` bekerja pada satu elemen, dan `&`, `|`, `-`, serta `^` memberi irisan, gabungan, selisih, dan selisih simetris. Array juga punya `&`, `|`, dan `-`, yang sering kali cukup untuk list kecil.

```ruby run
require "set"

seen = Set.new
%w[ana budi ana cici budi].each do |name|
  puts "repeat: #{name}" unless seen.add?(name)
end
p seen.to_a

a = Set["ana", "budi", "cici"]
b = Set["cici", "dedi", "ana"]
p (a & b).sort, (a - b).to_a, (a | b).sort, (a ^ b).sort, a.subset?(a | b)
p %w[x x y] & %w[y z], %w[x y] | %w[y z]
```
```output
repeat: ana
repeat: budi
["ana", "budi", "cici"]
["ana", "cici"]
["budi"]
["ana", "budi", "cici", "dedi"]
["budi", "dedi"]
true
["y"]
["x", "y", "z"]
```

<!-- quiz -->
1. Apa yang dikembalikan `{ name: "Sari" }[:age]`?
   - [x] nil
   - [ ] KeyError
   - [ ] 0
   > fetch(:age) akan me-raise KeyError.
2. Mengapa `Hash.new(0)` praktis untuk menghitung?
   - [x] Key yang tidak ada terbaca 0, jadi counts[k] += 1 langsung bekerja
   - [ ] Ia mengurutkan key
   - [ ] Ia membatasi ukurannya
   > tally melakukannya untuk list.
3. Apa yang salah dengan `Hash.new([])`?
   - [x] Setiap key yang tidak ada berbagi satu array
   - [ ] Ia me-raise error
   - [ ] Tidak ada
   > Pakai blok: Hash.new { |h, k| h[k] = [] }.
4. Apa yang dikembalikan `set.add?(x)` ketika x sudah ada di himpunan?
   - [x] nil
   - [ ] Himpunannya
   - [ ] Error
   > add? mengembalikan himpunannya ketika x ditambahkan.
<!-- /quiz -->
