---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika integer dan float, / dan % dengan bilangan negatif, divmod dan **, perbandingan dan <=>, == dibanding equal?, operator logika, ||=, operator safe navigation &., dan range.
---

## Aritmetika

Operator adalah method: `2 + 3` memanggil `+` pada 2. Dengan dua bilangan bulat, `/` adalah pembagian bilangan bulat yang membulatkan **ke bawah** (ke arah minus tak hingga), dan `%` mengikuti tanda sisi kanan, jadi `-7 / 2` adalah `-4` dan `-7 % 2` adalah `1`. `divmod` mengembalikan keduanya sekaligus, `**` adalah pangkat, dan float mengikuti aturan IEEE biasa.

```ruby run
puts 7 + 2, 7 - 2, 7 * 2
p 7 / 2, -7 / 2, 7 % 3, -7 % 3, 7.divmod(2), 2**10, 2**-1
p 7.0 / 2, 0.1 + 0.2, (0.1 + 0.2 - 0.3).abs < 1e-9, 1 / 0.0
seconds = 3725
hours, rest = seconds.divmod(3600)
minutes, secs = rest.divmod(60)
puts format("%d:%02d:%02d", hours, minutes, secs)
```
```output
9
5
14
3
-4
1
2
[3, 1]
1024
(1/2)
3.5
0.30000000000000004
true
Infinity
1:02:05
```

`2**-1` memberi pecahan tepat `(1/2)`, sebuah `Rational`. `hours, rest = seconds.divmod(3600)` mengisi dua variabel dari array yang dikembalikan. Aturan pembagian ke bawah milik Ruby berbeda dari C, Java, dan Go (yang memotong), jadi `-7 / 2` adalah bug klasik ketika memindahkan kode.

## Perbandingan

`==` membandingkan nilai (`1 == 1.0` bernilai true), `eql?` juga membandingkan tipe, dan `equal?` bernilai true hanya untuk objek yang persis sama. `<=>` (spaceship) mengembalikan -1, 0, atau 1, dan setiap class yang mendefinisikannya lalu meng-include `Comparable` mendapat `<`, `>`, `between?`, dan `clamp` secara cuma-cuma.

```ruby run
p 1 == 1.0, 1.eql?(1.0), "a" == "a", "a".equal?("a")
s = "same"
t = s
p s.equal?(t)
p 1 <=> 2, "b" <=> "a", [1, 2] <=> [1, 3]
p 5.between?(1, 10), 15.clamp(0, 10)
age = 20
member = false
p age >= 18 && !member, age < 13 || member
```
```output
true
false
true
false
true
-1
1
-1
true
10
true
false
```

## Menangani nil dan range

`a || b` mengembalikan `a` jika truthy, selain itu `b`, jadi `name || "guest"` memberi nilai bawaan dan `x ||= 5` hanya memberi nilai ketika `x` bernilai `nil` atau `false`. `obj&.method` (safe navigation) mengembalikan `nil` alih-alih gagal ketika `obj` bernilai `nil`. `1..5` adalah range yang mencakup 5, `1...5` tidak mencakupnya; range bekerja di loop, `include?`, slicing, dan `case`.

```ruby run
settings = { theme: "dark" }
theme = settings[:theme] || "light"
lang = settings[:lang] || "id"
settings[:lang] ||= "en"
puts "#{theme} #{lang} #{settings[:lang]}"

user = nil
p user&.upcase, "sari"&.upcase
stock = 0
puts stock.positive? ? "in stock" : "sold out"

p (1..5).to_a, (1...5).to_a, (1..10).step(3).to_a, (1..5).include?(5), ("a".."e").to_a.join
total = 10_000
total += 2_500
total *= 2
puts total
```
```output
dark id en
nil
"SARI"
sold out
[1, 2, 3, 4, 5]
[1, 2, 3, 4]
[1, 4, 7, 10]
true
"abcde"
25000
```

<!-- quiz -->
1. Berapa `-7 / 2` di Ruby?
   - [x] -4
   - [ ] -3
   - [ ] -3.5
   > Pembagian bilangan bulat membulatkan ke bawah.
2. Apa yang dilakukan `x ||= 5` ketika x bernilai 0?
   - [x] Tidak ada, 0 bernilai truthy
   - [ ] Mengisi x dengan 5
   - [ ] Me-raise error
   > Hanya nil dan false yang memicunya.
3. Apa yang dikembalikan `user&.name` ketika user bernilai nil?
   - [x] nil
   - [ ] NoMethodError
   - [ ] ""
   > Tanpa &. ia akan me-raise NoMethodError.
4. Range mana yang tidak mencakup ujungnya?
   - [x] `1...5`
   - [ ] `1..5`
   - [ ] Keduanya
   > Tiga titik tidak mencakup.
<!-- /quiz -->
