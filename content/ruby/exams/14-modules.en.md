---
title: Exam: Files, modules and gems
---

<!-- quiz -->
1. What does `require_relative "money"` load?
   - [x] money.rb next to the current file, once
   - [ ] A gem called money
   - [ ] money.rb every time it is called
   > require searches the load path for gems.
2. How do you call a class method `c_to_f` on the module `Temperature`?
   - [x] `Temperature.c_to_f(20)`
   - [ ] `Temperature::new.c_to_f(20)`
   - [ ] `c_to_f(Temperature)`
   > Define it with def self.c_to_f.
3. What does `bundle exec` guarantee?
   - [x] The program runs with the gem versions in Gemfile.lock
   - [ ] The program runs faster
   - [ ] Gems are updated
   > Commit Gemfile.lock.
<!-- /quiz -->

<!-- task -->
## Temperature module

Write a `module Temperature` with class methods `c_to_f`, `f_to_c` and `c_to_k` and a helper `round1` (rounding to one decimal) that is hidden with `private_class_method`. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.

```ruby starter
module Temperature
  # your code here
end

while (line = gets)
  value, conversion = line.split
end
```

```ruby solution
module Temperature
  def self.c_to_f(c) = round1(c * 9 / 5 + 32)
  def self.f_to_c(f) = round1((f - 32) * 5 / 9)
  def self.c_to_k(c) = round1(c + 273.15)

  def self.round1(x) = x.round(1)
  private_class_method :round1
end

while (line = gets)
  value, conversion = line.split
  x = Float(value)
  result =
    case conversion
    when "C>F" then Temperature.c_to_f(x)
    when "F>C" then Temperature.f_to_c(x)
    when "C>K" then Temperature.c_to_k(x)
    end
  puts result ? format("%.1f", result) : "unsupported"
end
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** A module groups related methods under one name, and `def self.…` makes them callable as `Temperature.c_to_f`. `private_class_method :round1` keeps the helper out of the public interface, so callers cannot depend on it. `Float#round(1)` rounds halves away from zero.

**Practice.** A `case` without `else` returns `nil` for an unknown conversion, and the `puts` turns that into `unsupported`.
<!-- /task -->

<!-- task -->
## Inventory class

Inside `module Store`, write `class Inventory` with a private hash of stock and public methods `add(item, qty)`, `take(item, qty)` (returns false and changes nothing if not enough) and `report` (`item:qty` pairs joined by spaces, sorted by item, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.

```ruby starter
module Store
  class Inventory
    # your code here
  end
end

inventory = Store::Inventory.new
while (line = gets)
  command, item, qty = line.split
end
```

```ruby solution
module Store
  class Inventory
    def initialize
      @stock = Hash.new(0)
    end

    def add(item, qty)
      @stock[item] += qty
    end

    def take(item, qty)
      return false if @stock[item] < qty

      @stock[item] -= qty
      @stock.delete(item) if @stock[item].zero?
      true
    end

    def report
      return "empty" if @stock.empty?

      @stock.sort.map { |item, qty| "#{item}:#{qty}" }.join(" ")
    end
  end
end

inventory = Store::Inventory.new
while (line = gets)
  command, item, qty = line.split
  if command == "add"
    inventory.add(item, qty.to_i)
  elsif !inventory.take(item, qty.to_i)
    puts "no"
  end
end
puts inventory.report
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** `Store::Inventory` lives in its own namespace, and `@stock` is reachable only through `add` and `take`, which keep the rule "never below zero". `Hash.new(0)` reads a missing item as 0, so `take` needs no special case for unknown items. Deleting items that reach zero means `report` never has to filter.

**Practice.** `sort` on a hash returns `[key, value]` pairs ordered by key.
<!-- /task -->
