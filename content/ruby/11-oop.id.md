---
title: Class dan objek
level: intermediate
minutes: 30
summary: Class dengan initialize dan variabel instance, attr_reader dan attr_accessor, method public dan private, to_s dan inspect, method class dan konstanta, pewarisan dengan super, dan Struct serta Data untuk nilai sederhana.
---

## Class

Class membungkus data bersama method yang mengolahnya. `Account.new("Sari")` membuat objek dan memanggil `initialize`. Variabel instance diawali `@` dan **selalu privat**: kode lain hanya menjangkaunya lewat method. `attr_reader :owner` menuliskan getter untukmu, `attr_accessor` getter dan setter. Method yang ditulis setelah `private` hanya bisa dipanggil dari dalam objek.

<!-- diagram: class-instances -->

```ruby run
class Account
  attr_reader :owner, :balance

  def initialize(owner)
    @owner = owner
    @balance = 0
  end

  def deposit(amount)
    @balance += amount
    self
  end

  def withdraw(amount)
    return false if amount > @balance

    @balance -= amount
    log("withdrew #{amount}")
    true
  end

  def to_s = "#{owner}: #{balance}"

  private

  def log(message) = puts("[#{owner}] #{message}")
end

acc = Account.new("Sari")
acc.deposit(100).deposit(50)
p acc.withdraw(30), acc.withdraw(500)
puts acc
acc.balance = 0
```
```output
[Sari] withdrew 30
true
false
Sari: 120
main.rb:33:in '<main>': undefined method 'balance=' for an instance of Account (NoMethodError)
```

`deposit` mengembalikan `self`, jadi panggilan bisa dirangkai. Tidak ada setter `balance=`, jadi baris terakhir me-raise `NoMethodError`: satu-satunya cara mengubah saldo adalah lewat `deposit` dan `withdraw`. `puts acc` memanggil `to_s`.

## Method class, konstanta, dan pewarisan

`def self.nama` mendefinisikan method class, yang dipanggil pada class itu sendiri. Konstanta di dalam class dijangkau dengan `Class::NAMA`. `class Cat < Animal` mewarisi method; `super` memanggil versi induk dari method saat ini. Meng-include modul `Comparable` dan mendefinisikan `<=>` memberi objek kemampuan `<`, `>`, `==`, `clamp`, dan pengurutan.

```ruby run
class Money
  include Comparable
  CURRENCY = "Rp"

  attr_reader :amount

  def self.zero = new(0)

  def initialize(amount)
    @amount = amount
    freeze
  end

  def +(other) = Money.new(amount + other.amount)
  def <=>(other) = amount <=> other.amount
  def to_s = CURRENCY + amount.to_s.reverse.scan(/\d{1,3}/).join(".").reverse
end

class Animal
  def initialize(name) = @name = name
  def describe = "#{@name} makes #{sound}"
  def sound = "a sound"
end

class Cat < Animal
  def sound = "meow"
end

class Kitten < Cat
  def describe = super + " (softly)"
end

total = Money.new(12_500) + Money.new(1_250_000)
puts total, Money.zero, [Money.new(5), Money.new(2)].max, Money.new(3) > Money.new(1)
[Animal.new("Ox"), Cat.new("Tom"), Kitten.new("Mimi")].each { |a| puts a.describe }
p Kitten.ancestors.first(3), Kitten.new("x").is_a?(Animal)
```
```output
Rp1.262.500
Rp0
Rp5
true
Ox makes a sound
Tom makes meow
Mimi makes meow (softly)
[Kitten, Cat, Animal]
true
```

`Money` membekukan dirinya di `initialize`, jadi ia **immutable**: `+` mengembalikan `Money` baru. Operator adalah method biasa, sebabnya `def +(other)` bisa bekerja.

## Struct dan Data

Untuk tipe nilai sederhana, `Struct.new(:x, :y)` membuat class dengan accessor, kesetaraan, dan `to_s`; field-nya bisa diubah. `Data.define(:x, :y)` (Ruby 3.2) membuat value object yang **immutable** dengan pembuatan lewat keyword dan `with` untuk salinan yang diubah.

```ruby run
Point = Struct.new(:x, :y) do
  def distance_to_origin = Math.sqrt(x**2 + y**2)
end

Order = Data.define(:item, :qty) do
  def to_s = "#{qty}x #{item}"
end

pt = Point.new(3, 4)
pt.x = 6
p pt, pt.distance_to_origin.round(2), Point.new(1, 2) == Point.new(1, 2)

order = Order.new(item: "tea", qty: 2)
bigger = order.with(qty: 5)
puts order, bigger
p order == Order.new(item: "tea", qty: 2), order.frozen?
```
```output
#<struct Point x=6, y=4>
7.21
true
2x tea
5x tea
true
true
```

<!-- quiz -->
1. Bisakah kode di luar class membaca `@balance` secara langsung?
   - [x] Tidak, variabel instance bersifat privat; pakai method pembaca
   - [ ] Ya
   - [ ] Hanya subclass
   > attr_reader :balance menuliskan pembacanya.
2. Apa yang dibuat `attr_accessor :name`?
   - [x] Method name dan name=
   - [ ] Hanya name
   - [ ] Konstanta
   > attr_reader hanya membuat getter.
3. Apa yang dilakukan `super` di dalam method yang di-override?
   - [x] Memanggil versi class induk dari method itu
   - [ ] Membuat objek induk
   - [ ] Memanggil initialize
   > Tanpa argumen ia mengirim argumen yang sama.
4. Apa perbedaan utama Struct dan Data?
   - [x] Objek Data bersifat immutable
   - [ ] Struct tidak punya kesetaraan
   - [ ] Data tidak bisa punya method
   > with membuat salinan yang diubah.
<!-- /quiz -->
