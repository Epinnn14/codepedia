---
title: Modules, mixins and duck typing
level: intermediate
minutes: 30
summary: Duck typing and respond_to?, modules as mixins with include, Comparable and Enumerable as built-in contracts, raising NotImplementedError for abstract methods, and RBS type signatures.
---

## Duck typing

Ruby has no `interface` keyword. Code relies on **duck typing**: if an object responds to the methods you call, it fits, whatever its class. `respond_to?(:area)` checks before calling. A method that every implementer must provide is often declared in a base class or module that raises `NotImplementedError`, which documents the contract and fails loudly when it is missing.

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

`Circle` and `Rect` share no parent, yet `total_area` works with both. `Label` has no `area`, so the last call raises `NoMethodError` at run time; tests and type checkers catch such mistakes earlier.

## Modules as mixins

A `module` holds methods that classes can **include**. A class has one parent but can include many modules, which is how Ruby shares behaviour. The standard library's `Comparable` and `Enumerable` are mixins that act like contracts: define `<=>` and get comparisons, define `each` and get `map`, `select`, `sort`, `sum`, `min_by` and dozens more.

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

`Cart` only defines `each`, yet `sum`, `map`, `max_by` and `count` all work, because `Enumerable` builds them on top of `each`. `def each(&) = @items.each(&)` passes the block straight through.

## Optional static types

Type information can live outside the code in **RBS** files (`sig/*.rbs`), checked by **Steep**, or inline with **Sorbet** annotations. Generics are expressed there: `def largest: [T] (Array[T]) -> T?`. Ruby itself ignores them at run time.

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
1. What is duck typing?
   - [x] An object fits if it responds to the methods used, whatever its class
   - [ ] Checking classes with is_a?
   - [ ] A type annotation
   > respond_to? checks for a method.
2. What do you get by including Enumerable and defining `each`?
   - [x] map, select, sort, sum and many more
   - [ ] Only each
   - [ ] A new class
   > Comparable needs <=>.
3. How many modules can a class include?
   - [x] Any number
   - [ ] One
   - [ ] Two
   > But it has only one parent class.
4. Where do RBS type signatures live?
   - [x] In separate .rbs files, checked by tools like Steep
   - [ ] Inside method names
   - [ ] Ruby enforces them at run time
   > Ruby ignores them while running.
<!-- /quiz -->
