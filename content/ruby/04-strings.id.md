---
title: String dan teks
level: beginner
minutes: 25
summary: Kutip tunggal dan ganda, interpolasi, heredoc, method string dengan ! dan ?, split dan join, format, string yang bisa diubah dan literal beku, serta teks yang memahami Unicode.
---

## Menulis string

Kutip tunggal mengambil teks apa adanya; kutip ganda memahami escape dan interpolasi `#{…}`. **Heredoc** menulis teks banyak baris; `<<~TXT` membuang indentasi yang sama sehingga bisa mengikuti kodenya. `%w[a b c]` adalah cara singkat menulis array berisi kata.

```ruby run
user = { name: "Sari", city: "Bandung" }
items = 3
puts 'literal: #{items}\n'
puts "#{user[:name]} from #{user[:city]} has #{items} items"
total = 37_500
puts <<~TXT
  Receipt for #{user[:name]}
    Items: #{items}
  Total: Rp#{total}
TXT
p %w[rice eggs tea]
```
```output
literal: #{items}\n
Sari from Bandung has 3 items
Receipt for Sari
  Items: 3
Total: Rp37500
["rice", "eggs", "tea"]
```

## Method string

String punya banyak method. Kebanyakan mengembalikan string **baru**; versi yang diakhiri `!` mengubah string di tempat, dan method yang diakhiri `?` menjawab ya atau tidak. Indeks menerima posisi negatif dan range: `s[0]`, `s[-1]`, `s[0, 4]`, `s[0..3]`. `split` dan `join` mengubah antara string dan array.

```ruby run
s = "  budi santoso  "
name = s.strip
p s.length, name.length, name.upcase, name.capitalize, name.split.map(&:capitalize).join(" ")
p name.include?("san"), name.start_with?("budi"), name.index("x"), name.index("san")
p name[0], name[-1], name[0, 4], name[5..], name.reverse, name.sub("budi", "Budi"), "-" * 5

csv = "rice,eggs,,tea"
parts = csv.split(",")
p parts, parts.reject(&:empty?).join(" | ")

word = +"kopi"   # + gives a mutable copy
word.upcase!
word << " susu"
p word
```
```output
16
12
"BUDI SANTOSO"
"Budi santoso"
"Budi Santoso"
true
true
nil
5
"b"
"o"
"budi"
"santoso"
"osotnas idub"
"Budi santoso"
"-----"
["rice", "eggs", "", "tea"]
"rice | eggs | tea"
"KOPI susu"
```

`split` tanpa argumen memecah pada deretan spasi apa pun. `map(&:capitalize)` memanggil `capitalize` pada setiap elemen (pelajaran 16). `+"kopi"` memberi string yang boleh diubah di tempat; Ruby 3.4 memberi warning ketika literal string biasa diubah, dan dengan `# frozen_string_literal: true` ia me-raise error.

## Format dan Unicode

`format` (juga `%` pada string) membangun teks berformat: `%d`, `%.2f`, `%5s` rata kanan, `%-5s` rata kiri, `%05d` diisi nol. `ljust`, `rjust`, dan `center` menambah spasi pada string. String Ruby memahami Unicode: `length` menghitung karakter, `bytesize` menghitung byte, dan `upcase` menangani huruf seperti `é`.

```ruby run
item = "Kopi"
price = 18_500
puts format("[%-8s][%8s][%05d][%.2f]", item, item, 42, 3.14159)
puts "%s x%d = Rp%s" % [item, 3, (price * 3).to_s.reverse.scan(/\d{1,3}/).join(".").reverse]
puts item.ljust(8, ".") + "|" + item.rjust(8) + "|" + item.center(10, "*")

city = "Café Medan"
p city.length, city.bytesize, city.upcase, city[0, 4], city.chars.first(4)
```
```output
[Kopi    ][    Kopi][00042][3.14]
Kopi x3 = Rp55.500
Kopi....|    Kopi|***Kopi***
10
11
"CAFÉ MEDAN"
"Café"
["C", "a", "f", "é"]
```

Ruby tidak punya pemisah ribuan bawaan, jadi baris kedua membalik digitnya, mengelompokkannya per tiga, lalu membaliknya kembali; Rails menambahkan `number_with_delimiter` untuk ini.

<!-- quiz -->
1. Apa yang dicetak `puts '#{1 + 1}'`?
   - [x] `#{1 + 1}`
   - [ ] `2`
   - [ ] Error
   > Kutip tunggal tidak menyisipkan.
2. Apa beda `upcase` dan `upcase!`?
   - [x] upcase! mengubah string di tempat
   - [ ] Tidak ada
   - [ ] upcase! me-raise pada huruf kecil
   > upcase mengembalikan string baru.
3. Apa yang dikembalikan `"a,b,,c".split(",")`?
   - [x] ["a", "b", "", "c"]
   - [ ] ["a", "b", "c"]
   - [ ] "a b c"
   > reject(&:empty?) membuang item kosong.
4. Berapa `"Café".length`?
   - [x] 4
   - [ ] 5
   - [ ] 3
   > bytesize akan bernilai 5.
<!-- /quiz -->
