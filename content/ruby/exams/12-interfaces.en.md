---
title: Exam: Modules, mixins and duck typing
---

<!-- quiz -->
1. What makes an object usable where `area` is called, in Ruby?
   - [x] Responding to area, whatever its class
   - [ ] Inheriting from Shape
   - [ ] Declaring an interface
   > This is duck typing.
2. What does a module do when a class `include`s it?
   - [x] Adds its methods to the class's instances
   - [ ] Makes the class a module
   - [ ] Copies its constants only
   > The module joins the ancestors chain.
3. How do Ruby strings "Ada" and "ada" compare with `<=>`?
   - [x] By byte, so "ada" is larger
   - [ ] Equal, ignoring case
   - [ ] By length
   > casecmp ignores case.
<!-- /quiz -->

<!-- task -->
## Priced items

Write a module `Priced` with `line` returning `<label>: <price>` and a `price` that raises `NotImplementedError`. Include it in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in an array, print each `line`, then `total <sum>`.

```ruby starter
module Priced
  # your code here
end

items = []
while (line = gets)
  kind, *rest = line.split
end
```

```ruby solution
module Priced
  def price = raise(NotImplementedError, "#{self.class} must define price")
  def line = "#{label}: #{price}"
end

class Food
  include Priced
  attr_reader :label, :price

  def initialize(name, cost)
    @label = name
    @price = cost
  end
end

class Ticket
  include Priced

  def initialize(event, seats, each)
    @event = event
    @seats = seats
    @each = each
  end

  def label = "#{@event} x#{@seats}"
  def price = @seats * @each
end

items = []
while (line = gets)
  kind, *rest = line.split
  items << (kind == "food" ? Food.new(rest[0], rest[1].to_i) : Ticket.new(rest[0], rest[1].to_i, rest[2].to_i))
end
items.each { |item| puts item.line }
puts "total #{items.sum(&:price)}"
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** The module states the contract (`price` must exist) and shares `line`, written only in terms of `label` and `price`. `Food` gets its `label` and `price` from `attr_reader`, `Ticket` computes them, and both work with `line` and `sum(&:price)` without a common parent class.

**Practice.** `kind, *rest = line.split` takes the first word and collects the rest into an array.
<!-- /task -->

<!-- task -->
## Largest of any type

Write `def largest(items)` returning the largest element compared with `<=>` (the first one on ties), or `nil` for an empty array, without using `max`. The input has three lines: integers, then decimals, then words (any may be empty). Convert the first line with `Integer` and the second with `Float`, keep the words as strings, and print `largest: <value>` or `largest: none` for each line.

```ruby starter
def largest(items)
  # your code here
  nil
end

lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
```

```ruby solution
def largest(items)
  items.reduce { |best, x| (x <=> best).positive? ? x : best }
end

lines = [gets.to_s.split.map { Integer(_1) }, gets.to_s.split.map { Float(_1) }, gets.to_s.split]
lines.each do |items|
  best = largest(items)
  puts "largest: #{best.nil? ? 'none' : best}"
end
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** Ruby needs no generics: `largest` works for any objects that understand `<=>`, which Integers, Floats and Strings all do. Strings compare byte by byte, so `ada` is larger than `Ada`. `reduce` without a start value uses the first element and returns `nil` for an empty array; replacing only when `<=>` is positive keeps the first element on ties.

**Practice.** `_1` is the implicit first block parameter, handy in very short blocks.
<!-- /task -->
