---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `gets` include at the end of a line?
   - [x] The newline character
   - [ ] Nothing
   - [ ] A space
   > chomp removes it.
2. What is `"12abc".to_i`?
   - [x] 12
   - [ ] nil
   - [ ] An error
   > Integer("12abc") would raise.
3. Which format prints a number right-aligned in 8 columns?
   - [x] `%8d`
   - [ ] `%-8d`
   - [ ] `%.8d`
   > A minus left-aligns.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```ruby starter
grand = 0
while (line = gets)
  name, qty, price = line.split
  # your code here
end
puts "-" * 20
```

```ruby solution
grand = 0
while (line = gets)
  name, qty, price = line.split
  total = qty.to_i * price.to_i
  grand += total
  puts format("%-8s%3d %8d", name, qty.to_i, total)
end
puts "-" * 20
puts format("%-12s%8d", "TOTAL", grand)
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In a format, the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` on the right (left-aligned). Longer values are printed in full.

**Practice.** Keeping a running `grand` total while printing each row avoids a second pass.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.

```ruby starter
sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  # your code here
end
puts "sum #{sum}"
```

```ruby solution
CLEAN_INT = /\A-?\d+\z/

sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  if text.empty?
    puts "#{n}: empty"
  elsif text.match?(CLEAN_INT)
    sum += text.to_i
    puts "#{n}: ok #{text.to_i}"
  else
    puts "#{n}: bad \"#{text}\""
  end
end
puts "sum #{sum}"
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Theory.** `chomp` removes only the newline, so leading or trailing spaces stay and can be rejected. `\A` and `\z` anchor the pattern to the whole string; `^` and `$` would match at line boundaries. `Integer(text)` would accept `" 5"` and `"+7"`, which this task forbids, so the pattern decides and `to_i` converts.

**Practice.** `each_line.with_index(1)` numbers the lines from 1.
<!-- /task -->
