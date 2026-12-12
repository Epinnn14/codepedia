---
title: Classes and objects
level: intermediate
minutes: 30
summary: Classes with initialize and instance variables, attr_reader and attr_accessor, public and private methods, to_s and inspect, class methods and constants, inheritance with super, and Struct and Data for simple values.
---

## Classes

A class bundles data with the methods that work on it. `Account.new("Sari")` creates an object and calls `initialize`. Instance variables start with `@` and are **always private**: other code reaches them only through methods. `attr_reader :owner` writes a getter for you, `attr_accessor` a getter and a setter. Methods listed after `private` can only be called from inside the object.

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

`deposit` returns `self`, so calls can be chained. There is no `balance=` setter, so the last line raises `NoMethodError`: the only way to change the balance is through `deposit` and `withdraw`. `puts acc` calls `to_s`.

## Class methods, constants and inheritance

`def self.name` defines a class method, called on the class itself. Constants inside a class are reached with `Class::NAME`. `class Cat < Animal` inherits methods; `super` calls the parent's version of the current method. Including the `Comparable` module and defining `<=>` gives an object `<`, `>`, `==`, `clamp` and sorting.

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

`Money` freezes itself in `initialize`, so it is **immutable**: `+` returns a new `Money`. Operators are ordinary methods, which is why `def +(other)` works.

## Struct and Data

For simple value types, `Struct.new(:x, :y)` creates a class with accessors, equality and `to_s`; its fields can be changed. `Data.define(:x, :y)` (Ruby 3.2) creates an **immutable** value object with keyword construction and `with` for modified copies.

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
1. Can code outside a class read `@balance` directly?
   - [x] No, instance variables are private; use a reader method
   - [ ] Yes
   - [ ] Only subclasses
   > attr_reader :balance writes the reader.
2. What does `attr_accessor :name` create?
   - [x] name and name= methods
   - [ ] Only name
   - [ ] A constant
   > attr_reader creates only the getter.
3. What does `super` inside an overridden method do?
   - [x] Calls the parent class's version of that method
   - [ ] Creates the parent object
   - [ ] Calls initialize
   > Without arguments it passes the same ones.
4. What is the main difference between Struct and Data?
   - [x] Data objects are immutable
   - [ ] Struct has no equality
   - [ ] Data cannot have methods
   > with makes modified copies.
<!-- /quiz -->
