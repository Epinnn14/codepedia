---
title: Conditionals
level: beginner
minutes: 20
summary: if, elsif, else and unless, modifier ifs, truthiness, case/when with ranges and classes, pattern matching with case/in, and guard clauses.
---

## if, elsif, else, unless

`if condition … elsif … else … end` picks a branch; only `false` and `nil` are falsy. `unless` is "if not". A short statement can take an `if` or `unless` **modifier** at the end: `return 0 if kg <= 0`. In Ruby `if` is an expression, so its value can be assigned: `label = if … then … else … end`.

```ruby run
def shipping_fee(kg, abroad)
  return 0 if kg <= 0
  return 50_000 + kg.ceil * 80_000 if abroad

  if kg <= 1
    9_000
  else
    9_000 + (kg - 1).ceil * 4_000
  end
end

puts shipping_fee(0.5, false), shipping_fee(2.3, false), shipping_fee(9.5, true)

stock = 0
puts "restock soon" unless stock.positive?
label = stock.zero? ? "sold out" : "in stock"
puts label
```
```output
9000
17000
850000
restock soon
sold out
```

A method returns the value of its last expression, so the `if`/`else` at the end needs no `return`. Guard clauses at the top handle special cases early and keep the main path unindented.

## case / when

`case value when … end` compares with `===`, which is smarter than `==`: a **range** matches numbers inside it, a **class** matches its instances, and a **regex** matches strings. One `when` can list several values, and there is no fall-through.

```ruby run
def grade(score)
  case score
  when 85..100 then "A"
  when 70...85 then "B"
  when 55...70 then "C"
  when 0...55 then "D"
  else "invalid"
  end
end

def describe(value)
  case value
  when nil then "nothing"
  when Integer, Float then "number #{value}"
  when /\A\d{4}-\d{2}-\d{2}\z/ then "a date"
  when String then "text #{value}"
  else "something else"
  end
end

p [90, 70, 54, 101].map { |s| grade(s) }
p [nil, 3, 2.5, "2026-12-12", "hi", [1]].map { |v| describe(v) }
```
```output
["A", "B", "D", "invalid"]
["nothing", "number 3", "number 2.5", "a date", "text hi", "something else"]
```

## Pattern matching

`case … in` (pattern matching) checks the **shape** of data and pulls values out of it at the same time: array patterns `[x, y]`, hash patterns `{name: String => name}`, alternatives with `|`, and guards with `if`. When no pattern matches and there is no `else`, it raises `NoMatchingPatternError`, so a forgotten case is never silent.

```ruby run
def handle(event)
  case event
  in { type: "click", x: Integer => x, y: Integer => y }
    "click at #{x},#{y}"
  in { type: "key", key: "Enter" | "Return" }
    "submit"
  in { type: "key", key: String => key } if key.length == 1
    "typed #{key}"
  in [command, *args]
    "command #{command} with #{args.size} args"
  end
end

puts handle({ type: "click", x: 3, y: 4 })
puts handle({ type: "key", key: "Return" })
puts handle({ type: "key", key: "a" })
puts handle(["move", 1, 2])
puts handle({ type: "scroll" })
```
```output
click at 3,4
submit
typed a
command move with 2 args
main.rb:2:in 'Object#handle': {type: "scroll"} (NoMatchingPatternError)
main.rb:18:in '<main>'
```

<!-- quiz -->
1. Is `0` truthy in Ruby?
   - [x] Yes, only false and nil are falsy
   - [ ] No
   - [ ] Only in case
   > Use .zero? to test for zero.
2. What does `when 70...85` match?
   - [x] 70 up to 84 (85 excluded)
   - [ ] Only 70 and 85
   - [ ] 70 up to 85
   > case/when uses Range#===.
3. What does `case … in` raise when nothing matches and there is no else?
   - [x] NoMatchingPatternError
   - [ ] Nothing, it returns nil
   - [ ] ArgumentError
   > case/when returns nil instead.
4. What does `return 0 if kg <= 0` do?
   - [x] Returns 0 early when kg is not positive
   - [ ] Always returns 0
   - [ ] A syntax error
   > A modifier if reads left to right.
<!-- /quiz -->
