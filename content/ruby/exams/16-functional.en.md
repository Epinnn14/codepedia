---
title: Exam: Blocks, procs and Enumerable
---

<!-- quiz -->
1. What does `->(x) { x * 2 }.(5)` return?
   - [x] 10
   - [ ] A lambda
   - [ ] An error
   > .() is short for .call().
2. What does `[1, 2, 3, 4].partition(&:even?)` return?
   - [x] [[2, 4], [1, 3]]
   - [ ] [2, 4]
   - [ ] 2
   > The first array holds the matches.
3. What does `(f >> g).(x)` compute?
   - [x] g(f(x))
   - [ ] f(g(x))
   - [ ] f(x) + g(x)
   > << composes the other way.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using Enumerable methods (no `while` or index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.

```ruby starter
Order = Data.define(:customer, :amount, :status)

orders = $stdin.each_line.map do |line|
  customer, amount, status = line.split
  Order.new(customer, amount.to_i, status)
end
# your code here
```

```ruby solution
Order = Data.define(:customer, :amount, :status)

orders = $stdin.each_line.map do |line|
  customer, amount, status = line.split
  Order.new(customer, amount.to_i, status)
end
paid = orders.select { |o| o.status == "paid" }
largest = paid.reduce { |best, o| o.amount > best.amount ? o : best }
names = paid.map(&:customer).uniq.sort

puts "paid total #{paid.sum(&:amount)}"
puts "cancelled #{orders.count { |o| o.status == 'cancelled' }}"
puts largest ? "largest #{largest.customer} #{largest.amount}" : "largest none"
puts "customers #{names.empty? ? 'none' : names.join(',')}"
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** Each method names one step: `select` filters, `map` extracts, `uniq` removes duplicates, `sort` orders, `sum` and `count` reduce. `reduce` without a start value returns `nil` for an empty list; replacing the best order only when the amount is strictly greater keeps the first one on ties (`max_by` makes no such promise).

**Practice.** A `Data` value turns each line into named fields, so the pipeline reads `o.amount` instead of `parts[1]`.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build an array of `[name, lambda]` pairs from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the lambdas in order, printing `<step> -> <value>` after each, and finally `result <value>`.

```ruby starter
x = gets.to_i
steps = gets.to_s.split
pipeline = []
# your code here
puts "result #{x}"
```

```ruby solution
def build(step)
  name, arg = step.split(":", 2)
  n = arg && Integer(arg, exception: false)
  case [name, arg.nil?, n.nil?]
  in ["neg", true, _] then ->(v) { -v }
  in ["sq", true, _] then ->(v) { v * v }
  in ["add", false, false] then ->(v) { v + n }
  in ["mul", false, false] then ->(v) { v * n }
  else nil
  end
end

x = gets.to_i
steps = gets.to_s.split
pipeline = []
steps.each do |step|
  fn = build(step)
  fn ? pipeline << [step, fn] : puts("skip #{step}")
end
pipeline.each do |name, fn|
  x = fn.(x)
  puts "#{name} -> #{x}"
end
puts "result #{x}"
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** A lambda is a closure: `->(v) { v + n }` remembers the `n` that existed when it was created, so each step keeps its own number after `build` returns. Pattern matching on `[name, arg.nil?, n.nil?]` checks the step's shape in one place: `neg` and `sq` must have no argument, `add` and `mul` need a valid number.

**Practice.** Storing the step name next to the lambda lets the second loop print what it applies.
<!-- /task -->
