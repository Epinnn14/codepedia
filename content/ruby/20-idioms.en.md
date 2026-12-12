---
title: Idioms and style
level: advanced
minutes: 25
summary: snake_case and predicate? and bang! names, guard clauses, Enumerable instead of index loops, keyword arguments, safe navigation and fetch, Data for value objects, frozen string literals, and RuboCop.
---

## Ruby in a few rules

- `snake_case` for methods and variables, `CamelCase` for classes and modules, `SCREAMING_SNAKE_CASE` for constants; `?` for methods that answer yes/no, `!` for the version that mutates or is riskier.
- Guard clauses (`return … if …`) instead of deep nesting; `unless` only for simple negative conditions.
- `each`, `map`, `select`, `sum` and friends instead of index loops.
- Keyword arguments for anything beyond one or two obvious parameters.
- `&.`, `fetch` and `dig` for missing values; `Data.define` for small value objects.

```ruby run
# frozen_string_literal: true

Coffee = Data.define(:size, :extra_shot, :note) do
  PRICES = { small: 15_000, medium: 20_000, large: 26_000 }.freeze

  def initialize(size: :medium, extra_shot: false, note: nil) = super

  def price = PRICES.fetch(size) + (extra_shot ? 6_000 : 0)
  def large? = size == :large
end

order = Coffee.new(extra_shot: true)
big = order.with(size: :large)
puts "#{order.size} #{order.price} | #{big.size} #{big.price} #{big.large?}"
customer = nil
puts order.note || "no note", customer&.address&.city || "unknown city"
Coffee.new(size: :huge).price
```
```output
medium 26000 | large 32000 true
no note
unknown city
main.rb:8:in 'Hash#fetch': key not found: :huge (KeyError)
main.rb:8:in 'Coffee#price'
main.rb:17:in '<main>'
```

Overriding `initialize` with keyword defaults and calling `super` gives `Data` default values. `fetch` turns an unknown size into a `KeyError` right away instead of a `nil` that fails later.

## Before and after

The same logic written two ways: the first uses nested conditions and string keys that are easy to mistype, the second uses a guard clause, symbols and `case`.

```ruby run
# Before
def label_old(order)
  if order != nil
    if order["status"] == "paid"
      return "Lunas: " + order["customer"]
    else
      if order["status"] == "pending"
        return "Menunggu"
      end
    end
  end
  return "Tidak dikenal"
end

# After
Order = Data.define(:customer, :status)

def label(order)
  return "Tidak dikenal" if order.nil?

  case order.status
  in :paid then "Lunas: #{order.customer}"
  in :pending then "Menunggu"
  end
end

puts label_old({ "status" => "paid", "customer" => "Sari" }), label(Order.new("Sari", :paid))
puts label_old(nil), label(nil)
puts label(Order.new("Budi", :pending))

numbers = [4, 7, 10, 3]
total = 0
numbers.each_index { |i| total += numbers[i] if numbers[i].even? } # index loop
p total, numbers.select(&:even?).sum                             # idiomatic
```
```output
Lunas: Sari
Lunas: Sari
Tidak dikenal
Tidak dikenal
Menunggu
14
14
```

## Tools

- **RuboCop** enforces the community style guide and catches common bugs; **Standard** is a zero-configuration preset of it.
- `# frozen_string_literal: true` at the top of each file prevents accidental string mutation and saves memory.
- **Sorbet** or **RBS with Steep** add optional type checking for larger code bases.

<!-- quiz -->
1. What does a `?` at the end of a method name mean by convention?
   - [x] It returns true or false
   - [ ] It may raise
   - [ ] It is private
   > ! marks the mutating or riskier version.
2. Why use `hash.fetch(:size)` instead of `hash[:size]` for required data?
   - [x] A missing key fails at once with KeyError
   - [ ] It is faster
   - [ ] [] cannot read symbols
   > [] returns nil, which fails later.
3. What does `# frozen_string_literal: true` do?
   - [x] Makes every string literal in the file frozen
   - [ ] Freezes all objects
   - [ ] Nothing, it is a comment
   > It is a magic comment Ruby reads.
4. Which naming fits a Ruby method?
   - [x] `total_price`
   - [ ] `TotalPrice`
   - [ ] `totalPrice`
   > Classes use CamelCase.
<!-- /quiz -->
