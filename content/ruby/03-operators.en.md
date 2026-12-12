---
title: Operators and expressions
level: beginner
minutes: 20
summary: Integer and float arithmetic, / and % with negatives, divmod and **, comparison and <=>, == versus equal?, logical operators, ||=, the safe navigation operator &., and ranges.
---

## Arithmetic

Operators are methods: `2 + 3` calls `+` on 2. With two integers, `/` is integer division that rounds **down** (towards negative infinity), and `%` has the sign of the right-hand side, so `-7 / 2` is `-4` and `-7 % 2` is `1`. `divmod` returns both at once, `**` is power, and floats follow the usual IEEE rules.

```ruby run
puts 7 + 2, 7 - 2, 7 * 2
p 7 / 2, -7 / 2, 7 % 3, -7 % 3, 7.divmod(2), 2**10, 2**-1
p 7.0 / 2, 0.1 + 0.2, (0.1 + 0.2 - 0.3).abs < 1e-9, 1 / 0.0
seconds = 3725
hours, rest = seconds.divmod(3600)
minutes, secs = rest.divmod(60)
puts format("%d:%02d:%02d", hours, minutes, secs)
```
```output
9
5
14
3
-4
1
2
[3, 1]
1024
(1/2)
3.5
0.30000000000000004
true
Infinity
1:02:05
```

`2**-1` gives the exact fraction `(1/2)`, a `Rational`. `hours, rest = seconds.divmod(3600)` assigns two variables from the returned array. Ruby's floor-division rule differs from C, Java and Go (which truncate), so `-7 / 2` is a classic porting bug.

## Comparison

`==` compares values (`1 == 1.0` is true), `eql?` also compares types, and `equal?` is true only for the very same object. `<=>` (the spaceship) returns -1, 0 or 1, and any class that defines it and includes `Comparable` gets `<`, `>`, `between?` and `clamp` for free.

```ruby run
p 1 == 1.0, 1.eql?(1.0), "a" == "a", "a".equal?("a")
s = "same"
t = s
p s.equal?(t)
p 1 <=> 2, "b" <=> "a", [1, 2] <=> [1, 3]
p 5.between?(1, 10), 15.clamp(0, 10)
age = 20
member = false
p age >= 18 && !member, age < 13 || member
```
```output
true
false
true
false
true
-1
1
-1
true
10
true
false
```

## nil handling and ranges

`a || b` returns `a` if it is truthy, otherwise `b`, so `name || "guest"` supplies a default and `x ||= 5` assigns only when `x` is `nil` or `false`. `obj&.method` (safe navigation) returns `nil` instead of failing when `obj` is `nil`. `1..5` is a range including 5, `1...5` excludes it; ranges work in loops, `include?`, slicing and `case`.

```ruby run
settings = { theme: "dark" }
theme = settings[:theme] || "light"
lang = settings[:lang] || "id"
settings[:lang] ||= "en"
puts "#{theme} #{lang} #{settings[:lang]}"

user = nil
p user&.upcase, "sari"&.upcase
stock = 0
puts stock.positive? ? "in stock" : "sold out"

p (1..5).to_a, (1...5).to_a, (1..10).step(3).to_a, (1..5).include?(5), ("a".."e").to_a.join
total = 10_000
total += 2_500
total *= 2
puts total
```
```output
dark id en
nil
"SARI"
sold out
[1, 2, 3, 4, 5]
[1, 2, 3, 4]
[1, 4, 7, 10]
true
"abcde"
25000
```

<!-- quiz -->
1. What is `-7 / 2` in Ruby?
   - [x] -4
   - [ ] -3
   - [ ] -3.5
   > Integer division rounds down.
2. What does `x ||= 5` do when x is 0?
   - [x] Nothing, 0 is truthy
   - [ ] Sets x to 5
   - [ ] Raises an error
   > Only nil and false trigger it.
3. What does `user&.name` return when user is nil?
   - [x] nil
   - [ ] NoMethodError
   - [ ] ""
   > Without &. it would raise NoMethodError.
4. Which range excludes its end?
   - [x] `1...5`
   - [ ] `1..5`
   - [ ] Both
   > Three dots exclude.
<!-- /quiz -->
