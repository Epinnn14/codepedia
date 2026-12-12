---
title: Loops and iterators
level: beginner
minutes: 20
summary: Iterators with blocks: times, each, each_with_index, upto and step; while, until and loop; next, break and redo; break with a value; and why Ruby code rarely uses for.
---

## Iterators and blocks

Ruby code loops mostly with **iterators**: methods that call a **block** for each element. `3.times { … }`, `list.each { |x| … }`, `1.upto(5)`, `10.step(1, -3)` and `each_with_index` cover most cases. A block is written with `{ |x| … }` for one line or `do |x| … end` for several. A `for` loop exists but is rarely used.

```ruby run
1.upto(3) do |i|
  puts (1..3).map { |j| format("%4d", i * j) }.join
end

3.times { |i| print i, " " }
puts
10.step(1, -3) { |n| print n, " " }
puts

prices = { "tea" => 5000, "cake" => 18000 }
prices.each { |item, price| puts "#{item} costs #{price}" }
%w[a b c].each_with_index { |letter, i| print "#{i}:#{letter} " }
puts
```
```output
   1   2   3
   2   4   6
   3   6   9
0 1 2 
10 7 4 1 
tea costs 5000
cake costs 18000
0:a 1:b 2:c 
```

## while, until, loop

`while condition` repeats while true and `until condition` while false. `loop do … end` repeats forever until a `break`. A `begin … end while condition` runs the body at least once.

```ruby run
n = 27
steps = 0
until n == 1
  n = n.even? ? n / 2 : 3 * n + 1
  steps += 1
end
puts "collatz steps: #{steps}"

tries = 0
begin
  tries += 1
end while tries < 0
puts "ran #{tries} time"

count = 0
loop do
  count += 1
  break if count == 4
end
puts count
```
```output
collatz steps: 111
ran 1 time
4
```

## next and break

`next` skips to the next iteration and `break` leaves the loop. Because iterators are methods, `break` can also carry a value out of the iteration: `list.each { |x| break x if … }` returns the first match. For searches, though, `find`, `any?` and `index` (lesson 16) say it more directly.

```ruby run
grid = [[3, 8, 1], [9, 4, 7], [2, 6, 5]]
target = 4
found = grid.each_with_index do |row, r|
  c = row.index(target)
  break [r, c] if c
end
puts "found #{target} at row #{found[0]}, column #{found[1]}"

odd = []
(1..10).each do |n|
  next if n.even?
  break if n > 7

  odd << n
end
p odd
p (1..10).select(&:odd?).take_while { |n| n <= 7 }
```
```output
found 4 at row 1, column 1
[1, 3, 5, 7]
[1, 3, 5, 7]
```

<!-- quiz -->
1. How many times does `3.times { }` run its block?
   - [x] 3, with i from 0 to 2
   - [ ] 4
   - [ ] 2
   > 1.upto(3) gives 1 to 3.
2. What does `until x == 1` mean?
   - [x] Repeat while x is not 1
   - [ ] Repeat while x is 1
   - [ ] Run once
   > until is while not.
3. What does `list.each { |x| break x if x > 2 }` return when 5 is in the list?
   - [x] The first element greater than 2
   - [ ] The list
   - [ ] nil
   > find { |x| x > 2 } says it directly.
4. Which block syntax is used for multi-line blocks by convention?
   - [x] do |x| … end
   - [ ] { |x| … }
   - [ ] begin … end
   > Braces are for one-liners.
<!-- /quiz -->
