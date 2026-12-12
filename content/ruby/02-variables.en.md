---
title: Variables and types
level: beginner
minutes: 20
summary: Variables and naming, Integer, Float, String, Symbol, true, false and nil, everything as an object with .class, constants, frozen strings, and converting with to_i, Integer() and Float().
---

## Variables

A variable is created by assigning to it: `count = 3`. Names are `snake_case`. Ruby is **dynamically typed**: a variable can hold any object, and the object knows its class, which `.class` reports. Integers have no size limit, floats are double precision, and `nil` means "no value". Only `false` and `nil` are falsy; `0` and `""` are truthy, unlike many languages.

```ruby run
count = 3
price = 12_500.50
name = "Sari"
active = true
nothing = nil
status = :paid
[count, price, name, active, nothing, status].each { |v| puts "#{v.inspect} is #{v.class}" }

big = 2**100
puts big, big.class
puts "0 is truthy" if 0
puts "nil.to_a gives #{nil.to_a.inspect}"
```
```output
3 is Integer
12500.5 is Float
"Sari" is String
true is TrueClass
nil is NilClass
:paid is Symbol
1267650600228229401496703205376
Integer
0 is truthy
nil.to_a gives []
```

`:paid` is a **Symbol**: an immutable, unique name, used for hash keys and fixed options. `2**100` is still an exact `Integer`: Ruby switches to big numbers automatically.

## Constants and frozen objects

A name starting with a capital letter is a **constant**: `TAX_RATE = 0.11`. Reassigning one only prints a warning, so constants are a convention more than a lock. `.freeze` makes an object immutable; changing a frozen object raises `FrozenError`. A magic comment `# frozen_string_literal: true` at the top freezes every string literal in the file, which many projects use.

```ruby run
TAX_RATE = 0.11
SHOP = "Warung Sari".freeze
subtotal = 40_000
puts "#{SHOP}: tax #{subtotal * TAX_RATE}"
puts SHOP.frozen?, Float::INFINITY, Integer.sqrt(50)

SHOP << "!"
```
```output
Warung Sari: tax 4400.0
true
Infinity
7
main.rb:7:in '<main>': can't modify frozen String: "Warung Sari" (FrozenError)
```

## Converting values

Ruby never converts types silently: `"5" + 3` raises a `TypeError`. You convert explicitly. `to_i`, `to_f` and `to_s` are forgiving: `"42abc".to_i` is `42` and `"abc".to_i` is `0`. `Integer("42")` and `Float("3.5")` are strict and raise `ArgumentError` for bad text; `Integer("x", exception: false)` returns `nil` instead.

```ruby run
p "42abc".to_i, "abc".to_i, "3.7".to_f, 99.to_s, 7.9.to_i, 7.9.round, 7.5.round, 6.5.round
p Integer("42"), Integer("x", exception: false), Float("1e3")
p "5" + 3.to_s, "5".to_i + 3
p 7 / 2, 7 / 2.0, 7.fdiv(2)
Integer("12abc")
```
```output
42
0
3.7
"99"
7
8
8
7
42
nil
1000.0
"53"
8
3
3.5
3.5
<internal:kernel>:288:in 'Kernel#Integer': invalid value for Integer(): "12abc" (ArgumentError)
main.rb:5:in '<main>'
```

`7.5.round` and `6.5.round` both round **away from zero** (to 8 and 7). `7 / 2` is integer division (3) because both sides are integers; one float makes the result a float. The last line shows the strict converter refusing bad input, which is what you want when reading user data.

<!-- quiz -->
1. Which values are falsy in Ruby?
   - [x] Only false and nil
   - [ ] false, nil, 0 and ""
   - [ ] Only false
   > 0 and "" are truthy.
2. What does `"5" + 3` do?
   - [x] Raises a TypeError
   - [ ] Returns 8
   - [ ] Returns "53"
   > Convert explicitly with to_i or to_s.
3. What is `"abc".to_i`?
   - [x] 0
   - [ ] nil
   - [ ] An ArgumentError
   > Integer("abc") would raise.
4. What makes a name a constant in Ruby?
   - [x] Starting with a capital letter
   - [ ] The const keyword
   - [ ] Calling freeze
   > freeze makes an object immutable, a different thing.
<!-- /quiz -->
