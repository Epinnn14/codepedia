---
title: Ujian: Blok, proc, dan Enumerable
---

<!-- quiz -->
1. Apa yang dikembalikan `->(x) { x * 2 }.(5)`?
   - [x] 10
   - [ ] Sebuah lambda
   - [ ] Error
   > .() adalah singkatan .call().
2. Apa yang dikembalikan `[1, 2, 3, 4].partition(&:even?)`?
   - [x] [[2, 4], [1, 3]]
   - [ ] [2, 4]
   - [ ] 2
   > Array pertama berisi yang cocok.
3. Apa yang dihitung `(f >> g).(x)`?
   - [x] g(f(x))
   - [ ] f(g(x))
   - [ ] f(x) + g(x)
   > << menyusun ke arah sebaliknya.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan method Enumerable (tanpa `while` atau loop indeks atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.

```ruby starter
Order = Data.define(:customer, :amount, :status)

orders = $stdin.each_line.map do |line|
  customer, amount, status = line.split
  Order.new(customer, amount.to_i, status)
end
# tulis kodemu di sini
```

```ruby solution
Order = Data.define(:customer, :amount, :status)

orders = $stdin.each_line.map do |line|
  customer, amount, status = line.split
  Order.new(customer, amount.to_i, status)
end
paid = orders.select { |o| o.status == "paid" }
largest = paid.reduce { |best, o| o.amount > best.amount ? o : best }
names = paid.map(&:customer).uniq.sort

puts "paid total #{paid.sum(&:amount)}"
puts "cancelled #{orders.count { |o| o.status == 'cancelled' }}"
puts largest ? "largest #{largest.customer} #{largest.amount}" : "largest none"
puts "customers #{names.empty? ? 'none' : names.join(',')}"
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap method menamai satu langkah: `select` menyaring, `map` mengambil, `uniq` membuang duplikat, `sort` mengurutkan, `sum` dan `count` meringkas. `reduce` tanpa nilai awal mengembalikan `nil` untuk list kosong; mengganti pesanan terbaik hanya ketika jumlahnya benar-benar lebih besar mempertahankan yang pertama jika seri (`max_by` tidak menjanjikan hal itu).

**Praktik.** Nilai `Data` mengubah setiap baris menjadi field bernama, sehingga pipeline membaca `o.amount` alih-alih `parts[1]`.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun array berisi pasangan `[nama, lambda]` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan lambda-nya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.

```ruby starter
x = gets.to_i
steps = gets.to_s.split
pipeline = []
# tulis kodemu di sini
puts "result #{x}"
```

```ruby solution
def build(step)
  name, arg = step.split(":", 2)
  n = arg && Integer(arg, exception: false)
  case [name, arg.nil?, n.nil?]
  in ["neg", true, _] then ->(v) { -v }
  in ["sq", true, _] then ->(v) { v * v }
  in ["add", false, false] then ->(v) { v + n }
  in ["mul", false, false] then ->(v) { v * n }
  else nil
  end
end

x = gets.to_i
steps = gets.to_s.split
pipeline = []
steps.each do |step|
  fn = build(step)
  fn ? pipeline << [step, fn] : puts("skip #{step}")
end
pipeline.each do |name, fn|
  x = fn.(x)
  puts "#{name} -> #{x}"
end
puts "result #{x}"
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** Lambda adalah closure: `->(v) { v + n }` mengingat `n` yang ada ketika ia dibuat, jadi setiap langkah mempertahankan bilangannya sendiri setelah `build` selesai. Pattern matching pada `[name, arg.nil?, n.nil?]` memeriksa bentuk langkah di satu tempat: `neg` dan `sq` tidak boleh punya argumen, `add` dan `mul` butuh bilangan yang valid.

**Praktik.** Menyimpan nama langkah di samping lambda-nya membuat loop kedua bisa mencetak apa yang diterapkannya.
<!-- /task -->
