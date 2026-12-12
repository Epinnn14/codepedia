---
title: Module, mixin, dan duck typing
level: intermediate
minutes: 30
summary: Duck typing dan respond_to?, module sebagai mixin dengan include, Comparable dan Enumerable sebagai kontrak bawaan, me-raise NotImplementedError untuk method abstrak, dan signature tipe RBS.
---

## Duck typing

Ruby tidak punya kata kunci `interface`. Kode mengandalkan **duck typing**: jika sebuah objek merespons method yang kamu panggil, ia cocok, apa pun class-nya. `respond_to?(:area)` memeriksa sebelum memanggil. Method yang wajib disediakan setiap implementasi sering dideklarasikan di class induk atau module yang me-raise `NotImplementedError`, yang mendokumentasikan kontraknya dan gagal dengan jelas ketika method itu tidak ada.

```ruby run
class Circle
  def initialize(r) = @r = r
  def name = "circle"
  def area = Math::PI * @r**2
end

class Rect
  def initialize(w, h) = (@w, @h = w, h)
  def name = "rect"
  def area = @w * @h
end

class Label
  def name = "label"
end

def total_area(shapes) = shapes.sum(&:area)

shapes = [Circle.new(1), Rect.new(2, 3)]
shapes.each { |s| puts format("%s %.2f", s.name, s.area) }
puts format("total %.2f", total_area(shapes))
p Label.new.respond_to?(:area)
total_area([Label.new])
```
```output
circle 3.14
rect 6.00
total 9.14
false
main.rb:17:in 'Array#sum': undefined method 'area' for an instance of Label (NoMethodError)
main.rb:17:in 'Object#total_area'
main.rb:23:in '<main>'
```

`Circle` dan `Rect` tidak punya induk bersama, tetapi `total_area` bekerja dengan keduanya. `Label` tidak punya `area`, jadi panggilan terakhir me-raise `NoMethodError` saat berjalan; tes dan pemeriksa tipe menangkap kesalahan seperti itu lebih awal.

## Module sebagai mixin

`module` berisi method yang bisa di-**include** oleh class. Sebuah class punya satu induk tetapi bisa meng-include banyak module, begitulah Ruby berbagi perilaku. `Comparable` dan `Enumerable` di pustaka standar adalah mixin yang berperan seperti kontrak: definisikan `<=>` maka kamu mendapat perbandingan, definisikan `each` maka kamu mendapat `map`, `select`, `sort`, `sum`, `min_by`, dan puluhan lainnya.

```ruby run
module Priced
  def price = raise(NotImplementedError, "#{self.class} must define price")
  def line = "#{label}: #{price}"
end

class Food
  include Priced
  def initialize(name, cost) = (@name, @cost = name, cost)
  def label = @name
  def price = @cost
end

class Ticket
  include Priced
  def initialize(event, seats, each) = (@event, @seats, @each = event, seats, each)
  def label = "#{@event} x#{@seats}"
  def price = @seats * @each
end

class Cart
  include Enumerable
  def initialize(*items) = @items = items
  def each(&) = @items.each(&)
end

cart = Cart.new(Food.new("nasi", 15_000), Ticket.new("concert", 2, 250_000))
cart.each { |item| puts item.line }
p cart.sum(&:price), cart.map(&:label), cart.max_by(&:price).label, cart.count
p Food.include?(Priced), Food.ancestors.take(3)
```
```output
nasi: 15000
concert x2: 500000
515000
["nasi", "concert x2"]
"concert x2"
2
true
[Food, Priced, Object]
```

`Cart` hanya mendefinisikan `each`, tetapi `sum`, `map`, `max_by`, dan `count` semuanya bekerja, karena `Enumerable` membangunnya di atas `each`. `def each(&) = @items.each(&)` meneruskan bloknya langsung.

## Tipe statis opsional

Informasi tipe bisa tinggal di luar kode dalam file **RBS** (`sig/*.rbs`), yang diperiksa oleh **Steep**, atau di dalam kode dengan anotasi **Sorbet**. Generik dinyatakan di sana: `def largest: [T] (Array[T]) -> T?`. Ruby sendiri mengabaikannya saat berjalan.

```text
# sig/shapes.rbs
interface _Shape
  def name: () -> String
  def area: () -> Float
end

class Circle
  def initialize: (Float r) -> void
  def name: () -> String
  def area: () -> Float
end

def total_area: (Array[_Shape] shapes) -> Float
def largest: [T < Comparable] (Array[T] items) -> T?
```

<!-- quiz -->
1. Apa itu duck typing?
   - [x] Sebuah objek cocok jika merespons method yang dipakai, apa pun class-nya
   - [ ] Memeriksa class dengan is_a?
   - [ ] Anotasi tipe
   > respond_to? memeriksa adanya method.
2. Apa yang kamu dapat dengan meng-include Enumerable dan mendefinisikan `each`?
   - [x] map, select, sort, sum, dan banyak lagi
   - [ ] Hanya each
   - [ ] Class baru
   > Comparable butuh <=>.
3. Berapa banyak module yang bisa di-include sebuah class?
   - [x] Berapa pun
   - [ ] Satu
   - [ ] Dua
   > Tetapi ia hanya punya satu class induk.
4. Di mana signature tipe RBS berada?
   - [x] Di file .rbs terpisah, diperiksa perkakas seperti Steep
   - [ ] Di dalam nama method
   - [ ] Ruby memberlakukannya saat berjalan
   > Ruby mengabaikannya saat berjalan.
<!-- /quiz -->
