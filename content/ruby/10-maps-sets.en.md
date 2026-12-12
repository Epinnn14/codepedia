---
title: Hashes and sets
level: intermediate
minutes: 25
summary: Hashes with symbol and string keys, reading safely with fetch and dig, default values, iterating and transforming hashes, counting and grouping with tally and group_by, and Set.
---

## Hashes

A `Hash` maps keys to values and keeps insertion order. Symbol keys have a short syntax (`{ name: "Sari" }` means `{ :name => "Sari" }`); other keys use `=>`. `h[key]` returns `nil` for a missing key, `fetch` raises `KeyError` or returns a default you give, `key?` tests, `delete` removes, and `dig` reads nested data without failing on a missing level.

<!-- diagram: hash-buckets -->

```ruby run
ages = { "Sari" => 21, "Budi" => 25 }
ages["Cici"] = 19
ages["Sari"] += 1
p ages["Dedi"], ages.fetch("Dedi", -1), ages.key?("Budi"), ages.size
ages.each { |name, age| puts "#{name} is #{age}" }
p ages.keys, ages.values.sum, ages.min_by { |_, age| age }

user = { name: "Sari", address: { city: "Bandung" } }
p user[:name], user.dig(:address, :city), user.dig(:phone, :mobile)
ages.fetch("Dedi")
```
```output
nil
-1
true
3
Sari is 22
Budi is 25
Cici is 19
["Sari", "Budi", "Cici"]
66
["Cici", 19]
"Sari"
"Bandung"
nil
main.rb:10:in 'Hash#fetch': key not found: "Dedi" (KeyError)
main.rb:10:in '<main>'
```

## Default values, counting and grouping

`Hash.new(0)` returns 0 for a missing key, which makes counting a one-liner: `counts[word] += 1`. For lists, `tally` counts equal elements and `group_by` groups them by a computed key. `sort_by`, `max_by`, `select`, `transform_values` and `to_h` work on hashes too.

```ruby run
text = "the cat and the hat the end"
counts = Hash.new(0)
text.split.each { |word| counts[word] += 1 }
p counts.sort_by { |word, n| [-n, word] }.first(2).to_h
p text.split.tally.max_by { |_, n| n }

orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]]
by_status = orders.group_by { |_, status| status }.transform_values { |rows| rows.map(&:first) }
p by_status
p({ a: 1, b: 2, c: 3 }.select { |_, v| v.odd? }, { a: 1 }.merge({ b: 2 }), [[:x, 1], [:y, 2]].to_h)
```
```output
{"the" => 3, "and" => 1}
["the", 3]
{"paid" => ["ana", "cici"], "cancelled" => ["budi"]}
{a: 1, c: 3}
{a: 1, b: 2}
{x: 1, y: 2}
```

Never write `Hash.new([])`: the same array object would be shared by every key. Use `Hash.new { |h, k| h[k] = [] }`, which creates a new array per key.

## Sets

`Set` holds unique elements with fast membership tests. `include?` (or `===`), `<<` and `delete` work on single elements, and `&`, `|`, `-` and `^` give intersection, union, difference and symmetric difference. Arrays also have `&`, `|` and `-`, which is often enough for small lists.

```ruby run
require "set"

seen = Set.new
%w[ana budi ana cici budi].each do |name|
  puts "repeat: #{name}" unless seen.add?(name)
end
p seen.to_a

a = Set["ana", "budi", "cici"]
b = Set["cici", "dedi", "ana"]
p (a & b).sort, (a - b).to_a, (a | b).sort, (a ^ b).sort, a.subset?(a | b)
p %w[x x y] & %w[y z], %w[x y] | %w[y z]
```
```output
repeat: ana
repeat: budi
["ana", "budi", "cici"]
["ana", "cici"]
["budi"]
["ana", "budi", "cici", "dedi"]
["budi", "dedi"]
true
["y"]
["x", "y", "z"]
```

<!-- quiz -->
1. What does `{ name: "Sari" }[:age]` return?
   - [x] nil
   - [ ] KeyError
   - [ ] 0
   > fetch(:age) would raise KeyError.
2. Why is `Hash.new(0)` handy for counting?
   - [x] Missing keys read as 0, so counts[k] += 1 just works
   - [ ] It sorts keys
   - [ ] It limits the size
   > tally does it for a list.
3. What is wrong with `Hash.new([])`?
   - [x] Every missing key shares one array
   - [ ] It raises an error
   - [ ] Nothing
   > Use a block: Hash.new { |h, k| h[k] = [] }.
4. What does `set.add?(x)` return when x is already in the set?
   - [x] nil
   - [ ] The set
   - [ ] An error
   > add? returns the set when x was added.
<!-- /quiz -->
