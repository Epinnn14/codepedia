---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa yang dikembalikan `"ABC".upcase!` ketika string-nya sudah kapital?
   - [x] nil, karena tidak ada yang berubah
   - [ ] "ABC"
   - [ ] Error
   > Karena itu jangan merangkai method bang.
2. Apa yang dikembalikan `"a  b".split`?
   - [x] ["a", "b"]
   - [ ] ["a", "", "b"]
   - [ ] "a b"
   > Tanpa argumen ia memecah pada deretan spasi.
3. Apa hasil `"budi".capitalize`?
   - [x] "Budi"
   - [ ] "BUDI"
   - [ ] "budI"
   > Ia juga mengecilkan sisanya: "bUDI".capitalize adalah "Budi".
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```ruby starter
words = gets.split
# tulis kodemu di sini
```

```ruby solution
words = gets.split
puts words.map(&:capitalize).join(" ")
puts words.map { |w| "#{w[0].upcase}." }.join
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** `split` tanpa argumen mengabaikan spasi di depan, di belakang, dan yang berulang, jadi tidak pernah ada kata kosong. `capitalize` membesarkan huruf pertama dan mengecilkan sisanya, yang mengubah `NURHALIZA` menjadi `Nurhaliza`.

**Praktik.** Dua panggilan `map` menggambarkan kedua output secara langsung; `join` tanpa argumen tidak menaruh apa pun di antara inisial.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```ruby starter
while (line = gets)
  # tulis kodemu di sini
end
```

```ruby solution
while (line = gets)
  kept = line.downcase.gsub(/[^a-z0-9]/, "")
  puts kept == kept.reverse ? "yes" : "no"
end
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** `gsub(/[^a-z0-9]/, "")` membuang setiap karakter yang bukan huruf kecil atau angka setelah `downcase`, termasuk baris baru dari `gets`. Membandingkan teks dengan `reverse`-nya menjawab pertanyaan dalam satu ekspresi.

**Praktik.** `==` pada string membandingkan isinya, jadi tidak butuh method khusus.
<!-- /task -->
