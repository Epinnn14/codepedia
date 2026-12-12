---
title: Variabel dan tipe
level: beginner
minutes: 20
summary: Variabel dan penamaan, Integer, Float, String, Symbol, true, false, dan nil, semuanya objek dengan .class, konstanta, string beku, dan konversi dengan to_i, Integer(), dan Float().
---

## Variabel

Variabel dibuat dengan memberinya nilai: `count = 3`. Nama memakai `snake_case`. Ruby **bertipe dinamis**: variabel bisa memegang objek apa pun, dan objek itu tahu class-nya, yang dilaporkan `.class`. Integer tidak punya batas ukuran, float berpresisi ganda, dan `nil` berarti "tidak ada nilai". Hanya `false` dan `nil` yang falsy; `0` dan `""` bernilai truthy, tidak seperti banyak bahasa lain.

```ruby run
count = 3
price = 12_500.50
name = "Sari"
active = true
nothing = nil
status = :paid
[count, price, name, active, nothing, status].each { |v| puts "#{v.inspect} is #{v.class}" }

big = 2**100
puts big, big.class
puts "0 is truthy" if 0
puts "nil.to_a gives #{nil.to_a.inspect}"
```
```output
3 is Integer
12500.5 is Float
"Sari" is String
true is TrueClass
nil is NilClass
:paid is Symbol
1267650600228229401496703205376
Integer
0 is truthy
nil.to_a gives []
```

`:paid` adalah **Symbol**: nama yang immutable dan unik, dipakai untuk key hash dan opsi yang tetap. `2**100` tetap `Integer` yang tepat: Ruby beralih ke bilangan besar secara otomatis.

## Konstanta dan objek beku

Nama yang diawali huruf kapital adalah **konstanta**: `TAX_RATE = 0.11`. Memberinya nilai baru hanya mencetak warning, jadi konstanta lebih merupakan konvensi daripada kunci. `.freeze` membuat objek immutable; mengubah objek yang beku me-raise `FrozenError`. Komentar ajaib `# frozen_string_literal: true` di bagian atas membekukan setiap literal string di file itu, yang dipakai banyak proyek.

```ruby run
TAX_RATE = 0.11
SHOP = "Warung Sari".freeze
subtotal = 40_000
puts "#{SHOP}: tax #{subtotal * TAX_RATE}"
puts SHOP.frozen?, Float::INFINITY, Integer.sqrt(50)

SHOP << "!"
```
```output
Warung Sari: tax 4400.0
true
Infinity
7
main.rb:7:in '<main>': can't modify frozen String: "Warung Sari" (FrozenError)
```

## Mengubah nilai

Ruby tidak pernah mengubah tipe diam-diam: `"5" + 3` me-raise `TypeError`. Kamu mengubahnya secara eksplisit. `to_i`, `to_f`, dan `to_s` bersifat pemaaf: `"42abc".to_i` bernilai `42` dan `"abc".to_i` bernilai `0`. `Integer("42")` dan `Float("3.5")` bersifat ketat dan me-raise `ArgumentError` untuk teks yang buruk; `Integer("x", exception: false)` justru mengembalikan `nil`.

```ruby run
p "42abc".to_i, "abc".to_i, "3.7".to_f, 99.to_s, 7.9.to_i, 7.9.round, 7.5.round, 6.5.round
p Integer("42"), Integer("x", exception: false), Float("1e3")
p "5" + 3.to_s, "5".to_i + 3
p 7 / 2, 7 / 2.0, 7.fdiv(2)
Integer("12abc")
```
```output
42
0
3.7
"99"
7
8
8
7
42
nil
1000.0
"53"
8
3
3.5
3.5
<internal:kernel>:288:in 'Kernel#Integer': invalid value for Integer(): "12abc" (ArgumentError)
main.rb:5:in '<main>'
```

`7.5.round` dan `6.5.round` sama-sama membulatkan **menjauhi nol** (menjadi 8 dan 7). `7 / 2` adalah pembagian bilangan bulat (3) karena kedua sisinya bilangan bulat; satu float membuat hasilnya float. Baris terakhir menunjukkan pengubah yang ketat menolak input buruk, persis yang kamu inginkan ketika membaca data pengguna.

<!-- quiz -->
1. Nilai mana yang falsy di Ruby?
   - [x] Hanya false dan nil
   - [ ] false, nil, 0, dan ""
   - [ ] Hanya false
   > 0 dan "" bernilai truthy.
2. Apa yang dilakukan `"5" + 3`?
   - [x] Me-raise TypeError
   - [ ] Mengembalikan 8
   - [ ] Mengembalikan "53"
   > Ubah secara eksplisit dengan to_i atau to_s.
3. Berapa `"abc".to_i`?
   - [x] 0
   - [ ] nil
   - [ ] ArgumentError
   > Integer("abc") akan me-raise.
4. Apa yang menjadikan sebuah nama konstanta di Ruby?
   - [x] Diawali huruf kapital
   - [ ] Kata kunci const
   - [ ] Memanggil freeze
   > freeze membuat objek immutable, hal yang berbeda.
<!-- /quiz -->
