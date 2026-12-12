---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 % 3` di Ruby?
   - [x] 2
   - [ ] -1
   - [ ] 1
   > % mengikuti tanda sisi kanan; remainder mengikuti sisi kiri.
2. Apa yang dikembalikan `7.divmod(2)`?
   - [x] [3, 1]
   - [ ] 3.5
   - [ ] [1, 3]
   > Hasil bagi dan sisa sekaligus.
3. Apa yang dikembalikan `1 == 1.0`?
   - [x] true
   - [ ] false
   - [ ] Error
   > 1.eql?(1.0) bernilai false.
<!-- /quiz -->

<!-- task -->
## Memecah waktu

Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```ruby starter
total = gets.to_i
# tulis kodemu di sini
```

```ruby solution
total = gets.to_i
hours, rest = total.divmod(3600)
minutes, seconds = rest.divmod(60)
puts format("%d:%02d:%02d", hours, minutes, seconds)
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Teori.** `divmod` mengembalikan hasil bagi bulat dan sisanya dalam satu panggilan, dan parallel assignment membongkarnya. Memisahkan jam lebih dulu menyisakan sisanya untuk menit dan detik.

**Praktik.** `%02d` melengkapi menjadi dua digit dengan nol di depan.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di satu byte (paling banyak 255), selain itu `a+b=overflow`.

```ruby starter
BYTE_MAX = 255

while (line = gets)
  a, b = line.split.map(&:to_i)
  # tulis kodemu di sini
end
```

```ruby solution
BYTE_MAX = 255

while (line = gets)
  a, b = line.split.map(&:to_i)
  sum = a + b
  if sum > BYTE_MAX
    puts "#{a}+#{b}=overflow"
  else
    puts "#{a}+#{b}=#{sum} #{sum.even? ? 'even' : 'odd'}"
  end
end
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Teori.** Integer Ruby tidak pernah meluap, jadi batas satu byte diperiksa secara eksplisit terhadap konstanta bernama. `even?` adalah method pada setiap Integer dan lebih jelas dibaca daripada `sum % 2 == 0`.

**Praktik.** `a, b = line.split.map(&:to_i)` mengubah kedua kata dan membongkarnya dalam satu baris.
<!-- /task -->
