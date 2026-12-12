---
title: Exam: Idioms and style
---

<!-- quiz -->
1. Which name fits a Ruby method that returns true or false?
   - [x] `empty?`
   - [ ] `is_empty`
   - [ ] `isEmpty`
   > A trailing ? marks predicates.
2. What is a guard clause?
   - [x] An early return for a special case at the top of a method
   - [ ] A rescue block
   - [ ] A private method
   > It keeps the main path unindented.
3. How do you "change" a field of a Data object?
   - [x] `obj.with(field: value)` returns a modified copy
   - [ ] `obj.field = value`
   - [ ] You cannot copy it
   > Data objects are immutable.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written like C (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `def summary(nums)` with Enumerable methods and interpolation. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.

```ruby starter
def summary(nums)
  # your code here
  sum = 0
  max = -999_999_999_999
  evens = 0
  i = 0
  while i < nums.length
    sum = sum + nums[i]
    max = nums[i] if nums[i] > max
    evens = evens + 1 if nums[i] % 2 == 0
    i = i + 1
  end
  max_text = max == -999_999_999_999 ? "-" : max.to_s
  "count=" + nums.length.to_s + " sum=" + sum.to_s + " max=" + max_text + " evens=" + evens.to_s
end

nums = []
while (line = gets)
  value = Integer(line.strip, exception: false)
  nums << value if value
end
puts summary(nums)
```

```ruby solution
def summary(nums)
  "count=#{nums.size} sum=#{nums.sum} max=#{nums.max || '-'} evens=#{nums.count(&:even?)}"
end

nums = $stdin.each_line.filter_map { |line| Integer(line.strip, exception: false) }
puts summary(nums)
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Theory.** The sentinel `-999_999_999_999` is a bug waiting to happen: a list that really contains that number would print `-`. `nums.max` returns `nil` for an empty list, so `|| '-'` states the real condition. `sum`, `count(&:even?)` and `filter_map` (map and drop `nil`s) each name what the old code did by hand.

**Practice.** One interpolated string replaces eight `+` and `to_s` calls.
<!-- /task -->

<!-- task -->
## Orders with defaults

Define `Order = Data.define(:item, :qty, :express, :note)` with keyword defaults `item: "unknown"`, `qty: 1`, `express: false`, `note: nil` (override `initialize` and call `super`), and a `to_s` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `Order.new` and apply each valid pair with `with`. Unknown keys and bad values (`qty` must be an integer, `express` must be `true` or `false`) are ignored.

```ruby starter
Order = Data.define(:item, :qty, :express, :note) do
  # your code here
end

while (line = gets)
  order = Order.new
  puts order
end
```

```ruby solution
Order = Data.define(:item, :qty, :express, :note) do
  def initialize(item: "unknown", qty: 1, express: false, note: nil) = super

  def to_s
    text = "#{qty}x #{item}"
    text += " (express)" if express
    text += " - #{note}" if note
    text
  end
end

def parse(key, value)
  case key
  when "item", "note" then { key.to_sym => value }
  when "qty" then (n = Integer(value, exception: false)) && { qty: n }
  when "express" then %w[true false].include?(value) && { express: value == "true" }
  end
end

while (line = gets)
  order = Order.new
  line.split.each do |pair|
    key, value = pair.split("=", 2)
    change = parse(key, value)
    order = order.with(**change) if change
  end
  puts order
end
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** `Data` objects are immutable, so each valid pair produces a new order with `with(**change)`; the double splat turns the small hash into keyword arguments. Defaults live in one place, the overridden `initialize`, and `super` passes the keywords on. `parse` returns `nil` or `false` for anything invalid, so a single `if change` ignores it.

**Practice.** `to_s` keeps the display rule next to the data, so `puts order` prints the line.
<!-- /task -->
