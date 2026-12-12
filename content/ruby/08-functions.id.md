---
title: Method dan blok
level: beginner
minutes: 25
summary: Mendefinisikan method dengan def, return implisit, argumen bawaan, keyword, dan splat, pengiriman objek, yield dan block_given?, method satu baris, dan rekursi.
---

## Mendefinisikan method

`def nama(param) … end` mendefinisikan method; ia mengembalikan nilai ekspresi terakhirnya, jadi `return` hanya dibutuhkan untuk keluar lebih awal. Parameter bisa punya nilai bawaan, **argumen keyword** (`greeting: "Hello"`) dikirim berdasarkan nama dalam urutan apa pun, `*rest` mengumpulkan argumen posisional tambahan ke dalam array dan `**opts` keyword tambahan ke dalam hash. **Method satu baris** ditulis `def square(x) = x * x`.

```ruby run
def greet(name, greeting: "Hello", title: nil)
  who = title ? "#{title} #{name}" : name
  "#{greeting}, #{who}!"
end

def average(*values)
  return 0.0 if values.empty?

  values.sum.fdiv(values.size)
end

def square(x) = x * x

puts greet("Sari")
puts greet("Budi", title: "Pak")
puts greet("Cici", greeting: "Hi")
p average(3, 9, 4), average, average(*[1, 2.5]), square(7)
```
```output
Hello, Sari!
Hello, Pak Budi!
Hi, Cici!
5.333333333333333
0.0
1.75
49
```

`*[1, 2.5]` menyebarkan array menjadi argumen-argumen terpisah. Keyword yang salah ketik (`greet("x", titel: "Pak")`) me-raise `ArgumentError`, jadi argumen keyword lebih aman daripada daftar posisional yang panjang.

## Mengirim objek

Ruby mengirim **referensi ke objek**: method bisa mengubah objek yang dilihat pemanggil (`cart << item`), tetapi memberi objek baru ke parameter hanya mengubah nama lokalnya. Method yang mengubah penerimanya biasanya diakhiri `!` (`sort!`, `upcase!`), konvensi yang membuat perubahan terlihat.

<!-- diagram: call-stack -->

```ruby run
def add_item!(cart, item)
  cart << item           # the caller sees this
end

def replace(cart)
  cart = ["new"]         # only the local name changes
  cart
end

cart = ["rice"]
add_item!(cart, "tea")
replace(cart)
p cart

def with_logging(label)
  puts "start #{label}"
  result = block_given? ? yield(label.length) : :no_block
  puts "end #{label}"
  result
end

p with_logging("report") { |n| n * 10 }
p with_logging("plain")
```
```output
["rice", "tea"]
start report
end report
60
start plain
end plain
:no_block
```

`yield` memanggil blok yang dikirim ke method, beserta argumennya, dan mengembalikan nilainya; `block_given?` memeriksa apakah ada blok. Begitulah `each`, `map`, dan `File.open` dibangun.

## Rekursi

Method bisa memanggil dirinya sendiri; setiap panggilan punya variabel lokalnya sendiri di call stack, dan setiap method rekursif butuh kasus dasar. Ruby tidak punya optimasi tail call secara bawaan, jadi rekursi yang sangat dalam me-raise `SystemStackError`; pakai loop atau iterator untuk rantai yang panjang.

```ruby run
def factorial(n) = n <= 1 ? 1 : n * factorial(n - 1)

def count_down(n)
  return "liftoff" if n.zero?

  "#{n} #{count_down(n - 1)}"
end

def sum_digits(n) = n < 10 ? n : n % 10 + sum_digits(n / 10)

p factorial(5), factorial(25)
puts count_down(3)
p sum_digits(98_765)
```
```output
120
15511210043330985984000000
3 2 1 liftoff
35
```

<!-- quiz -->
1. Apa yang dikembalikan method Ruby tanpa `return`?
   - [x] Nilai ekspresi terakhirnya
   - [ ] nil
   - [ ] true
   > return untuk keluar lebih awal.
2. Bagaimana memanggil `def greet(name, greeting: "Hi")` dengan sapaan lain?
   - [x] `greet("Sari", greeting: "Halo")`
   - [ ] `greet("Sari", "Halo")`
   - [ ] `greet(greeting = "Halo")`
   > Argumen keyword dikirim berdasarkan nama.
3. Apa yang dilakukan `yield` di dalam method?
   - [x] Memanggil blok yang dikirim ke method
   - [ ] Keluar lebih awal
   - [ ] Menjeda thread
   > block_given? memeriksa adanya blok.
4. Menurut konvensi, apa yang ditandai `!` di akhir nama method?
   - [x] Ia mengubah penerimanya atau versi yang lebih berisiko
   - [ ] Ia mengembalikan boolean
   - [ ] Ia privat
   > ? menandai method ya/tidak.
<!-- /quiz -->
