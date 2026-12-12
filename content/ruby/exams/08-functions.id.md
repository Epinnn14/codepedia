---
title: Ujian: Method dan blok
---

<!-- quiz -->
1. Apa yang dikembalikan method ketika baris terakhirnya `x * 2`?
   - [x] Nilai x * 2
   - [ ] nil
   - [ ] true
   > Ekspresi terakhir adalah nilai kembaliannya.
2. Apa yang diterima `def sum(*nums)`?
   - [x] Berapa pun argumen, dikumpulkan ke dalam array
   - [ ] Tepat satu array
   - [ ] Hanya keyword
   > sum(*list) menyebarkan array ke dalamnya.
3. Sebuah method menambah isi array yang diterimanya. Apakah pemanggil melihat perubahannya?
   - [x] Ya, keduanya merujuk ke array yang sama
   - [ ] Tidak, array disalin
   - [ ] Hanya dengan &
   > Memberi nilai baru ke parameter tidak akan terlihat.
<!-- /quiz -->

<!-- task -->
## Pemeriksa bilangan prima

Tulis `def prime?(n)` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.

```ruby starter
def prime?(n)
  # tulis kodemu di sini
  false
end

count = 0
while (line = gets)
  n = line.to_i
end
puts "primes: #{count}"
```

```ruby solution
def prime?(n)
  return false if n < 2

  d = 2
  while d * d <= n
    return false if (n % d).zero?

    d += 1
  end
  true
end

count = 0
while (line = gets)
  n = line.to_i
  if prime?(n)
    count += 1
    puts "#{n} prime"
  else
    puts "#{n} not prime"
  end
end
puts "primes: #{count}"
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return false` berhenti begitu pembagi ditemukan. `?` pada `prime?` mengikuti konvensi untuk method yang menjawab ya atau tidak.

**Praktik.** Guard clause menangani 0 dan 1 sebelum loop.
<!-- /task -->

<!-- task -->
## Minimum, maksimum, dan rata-rata

Tulis `def stats(values)` yang mengembalikan `nil` untuk array kosong, selain itu nilai `Stats` yang dibuat dengan `Stats = Data.define(:min, :max, :mean)`. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.

```ruby starter
Stats = Data.define(:min, :max, :mean)

def stats(values)
  # tulis kodemu di sini
  nil
end

while (line = gets)
  values = line.split.map(&:to_i)
end
```

```ruby solution
Stats = Data.define(:min, :max, :mean)

def stats(values)
  return nil if values.empty?

  Stats.new(min: values.min, max: values.max, mean: values.sum.fdiv(values.size))
end

while (line = gets)
  values = line.split.map(&:to_i)
  s = stats(values)
  puts s ? format("min=%d max=%d mean=%.1f", s.min, s.max, s.mean) : "empty"
end
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** Mengembalikan `nil` untuk "tidak ada statistik" adalah cara Ruby menyatakan "tidak ada nilai", dan pemanggil mengujinya dengan pemeriksaan truthy sederhana. `fdiv` membagi sebagai Float; `sum / size` akan menjadi pembagian bilangan bulat. `Data.define` memberi tipe hasil kecil yang immutable dengan field bernama.

**Praktik.** `values.min` pada array kosong mengembalikan `nil`, jadi guard clause menjaga hasilnya tetap jujur.
<!-- /task -->
