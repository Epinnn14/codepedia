---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa Ruby dibuat, puts, print, dan p, interpolasi string, syntax error, dan exception yang menghentikan program.
---

## Apa itu Ruby

Ruby adalah bahasa berorientasi objek bertipe dinamis yang dirancang agar programmer senang: kodenya terbaca mendekati bahasa Inggris dan program kecil tetap kecil. Ruby menggerakkan Ruby on Rails (GitHub, Shopify, dan Basecamp bermula dengannya), skrip dan perkakas baris perintah, serta perkakas tes seperti RSpec. Di Ruby **semuanya adalah objek**, bahkan bilangan dan `nil`, jadi setiap nilai punya method.

Di halaman ini kodemu berjalan di **Ruby 3.4 yang dikompilasi ke WebAssembly** (ruby.wasm), interpreter yang sama dengan yang kamu jalankan dengan `ruby main.rb`. Thread tidak tersedia di browser; pelajaran konkurensi menunjukkan hal itu.

<!-- diagram: how-code-runs -->

## Program pertamamu

`puts` mencetak nilai, masing-masing diikuti baris baru; `print` mencetak tanpa baris baru; `p` mencetak nilai sebagaimana kamu menulisnya di kode (string dengan tanda kutip), yang berguna untuk debugging. String bertanda kutip ganda memahami `\n` dan **interpolasi**: `#{ekspresi}` dievaluasi lalu disisipkan. Tidak ada titik koma dan tidak ada fungsi `main`: file berjalan dari atas ke bawah. Tanda kurung di sekitar argumen method bersifat opsional.

```ruby run
puts "hello what can we build now?"
year = 2026
puts "20 lessons in #{year}"
puts 'single quotes keep #{year} as text'
print "no newline, "
puts "then one"
p "p shows quotes", 42
puts 3.even?, 10.to_s.length
```
```output
hello what can we build now?
20 lessons in 2026
single quotes keep #{year} as text
no newline, then one
"p shows quotes"
42
false
2
```

`3.even?` memanggil method pada bilangan 3: method yang diakhiri `?` menjawab ya atau tidak menurut konvensi. `puts` dengan beberapa argumen mencetak masing-masing di barisnya sendiri.

## Komentar dan syntax error

`#` memulai komentar yang berlaku sampai akhir baris; `=begin … =end` di awal baris menjadikan satu blok sebagai komentar. Sebelum berjalan, Ruby **mem-parse** seluruh file; kesalahan sintaks menghentikannya dengan *syntax error* yang menyebut file dan barisnya, dan tidak ada yang berjalan.

```ruby run
# Adds 11% tax to a price in rupiah.
def with_tax(price)
  price + price * 11 / 100
end

puts "start"
puts with_tax(12500)
if with_tax(100) > 100
  puts "taxed"
```
```output
main.rb:9: syntax errors found (SyntaxError)
   7 | puts with_tax(12500)
   8 | if with_tax(100) > 100
>  9 |   puts "taxed"
     |               ^ unexpected end-of-input, assuming it is closing the parent top level context
> 10 | 
     | ^ expected an `end` to close the conditional clause
```

`if` itu tidak punya pasangan `end`, jadi Ruby mencapai akhir file sambil masih menunggunya. Blok di Ruby (`def`, `if`, `do`, `class`) ditutup dengan `end`; editor yang membuat indentasi otomatis membuat `end` yang hilang mudah terlihat.

## Exception

Kesalahan lain baru muncul ketika program berjalan: membagi dengan nol, memanggil method yang tidak ada pada sebuah nilai, mengubah teks yang bukan bilangan. Ruby **me-raise exception**. Jika tidak ada yang me-rescue-nya (pelajaran 13), program berhenti dan mencetak pesan exception, class-nya, dan di mana terjadinya. Output yang sudah tercetak sebelum titik itu tetap ada.

```ruby run
prices = [12500, 5000, 0]
prices.each do |p|
  puts "per item: #{100000 / p}"
end
puts "never printed"
```
```output
per item: 8
per item: 20
main.rb:3:in 'Integer#/': divided by 0 (ZeroDivisionError)
main.rb:3:in 'block in <main>'
main.rb:2:in 'Array#each'
main.rb:2:in '<main>'
```

Dua baris pertama tercetak, lalu `100000 / 0` me-raise `ZeroDivisionError` dan program berhenti. Nama class di dalam kurung itulah yang akan kamu rescue.

## Cara membaca kursus ini

Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.

<!-- quiz -->
1. Apa yang dicetak `puts "Total: #{2 + 3}"`?
   - [x] `Total: 5`
   - [ ] `Total: #{2 + 3}`
   - [ ] Error
   > Kutip tunggal akan mencetaknya apa adanya.
2. Apa beda `puts "hi"` dan `p "hi"`?
   - [x] p menampilkan tanda kutip, seperti di kode
   - [ ] Tidak ada
   - [ ] p tidak mencetak apa pun
   > p untuk debugging.
3. Bagaimana Ruby menutup blok `if`, `def`, atau `class`?
   - [x] Dengan `end`
   - [ ] Dengan `}`
   - [ ] Dengan indentasi
   > Kurung kurawal dipakai untuk blok pendek: { |x| … }.
4. Apa yang terjadi ketika exception di-raise dan tidak ada yang me-rescue-nya?
   - [x] Program berhenti dan mencetak pesan serta class-nya
   - [ ] Ruby melewati baris itu
   - [ ] Ia mengembalikan nil
   > Pelajaran 13 menunjukkan begin dan rescue.
<!-- /quiz -->
