---
title: Exam: Loops and iterators
---

<!-- quiz -->
1. What does `1.upto(3) { |i| print i }` print?
   - [x] 123
   - [ ] 012
   - [ ] 0123
   > 3.times gives 0, 1, 2.
2. What does `next` do inside a block?
   - [x] Skips to the next iteration
   - [ ] Leaves the method
   - [ ] Restarts the loop
   > break leaves the loop.
3. How do you repeat until a condition becomes true?
   - [x] `until condition … end`
   - [ ] `while condition … end`
   - [ ] `unless condition … end`
   > unless runs once at most.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```ruby starter
n = gets.to_i
# your code here
```

```ruby solution
n = gets.to_i
1.upto(n) do |row|
  puts (1..n).map { |col| format("%4d", row * col) }.join
end
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** `upto` walks the rows and `(1..n).map` builds the cells of one row, so the inner work runs n × n times. Building each row as a string and printing it once keeps rows and newlines together.

**Practice.** `format("%4d", …)` right-aligns each product so the columns line up.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.

```ruby starter
while (line = gets)
  start = line.to_i
  # your code here
end
```

```ruby solution
while (line = gets)
  start = line.to_i
  n = peak = start
  steps = 0
  until n == 1
    n = n.even? ? n / 2 : 3 * n + 1
    peak = [peak, n].max
    steps += 1
  end
  puts "#{start}: #{steps} steps, peak #{peak}"
end
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** `until n == 1` repeats while the condition is false and checks before each pass, so a start of 1 runs zero steps. Integers never overflow, so large peaks are exact.

**Practice.** `n = peak = start` sets both variables at once.
<!-- /task -->
