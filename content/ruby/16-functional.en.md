---
title: Blocks, procs and Enumerable
level: advanced
minutes: 25
summary: Blocks, procs and lambdas, closures, method references with &:name and method(:name), Enumerable chains with map, select, reduce and each_with_object, composing with >>, and lazy enumerators.
---

## Blocks, procs and lambdas

A **block** is a chunk of code passed to a method. To store a function in a variable, use a **lambda** (`->(x) { x * 2 }`) or a **proc** (`proc { |x| … }`); call it with `.call(x)` or `.(x)`. Lambdas check their argument count and `return` from themselves, so they behave like methods; procs are looser. All of them are **closures**: they remember the variables around them. `&:upcase` turns a method name into a block, and `method(:puts)` turns a method into an object.

```ruby run
square = ->(x) { x * x }
rate = 0.11
with_tax = ->(price) { (price * (1 + rate)).round }

def multiplier(factor) = ->(x) { x * factor }

triple = multiplier(3)
p square.call(5), with_tax.(10_000), triple[4]
p %w[a b].map(&:upcase), [[1, 2], [3, 4]].map(&:sum)

def apply_twice(f, x) = f.(f.(x))
p apply_twice(square, 3), apply_twice(triple, 2)

add_then_square = ->(x) { x + 1 } >> square
p add_then_square.(4), (square << ->(x) { x + 1 }).(4)
%w[one two].each(&method(:puts))
```
```output
25
11100
12
["A", "B"]
[3, 7]
81
18
25
25
one
two
```

`>>` composes functions left to right (`f >> g` means "f, then g"), `<<` right to left.

## Enumerable pipelines

Every collection includes `Enumerable`, so data flows through named steps: `select` filters, `map` transforms, `sum`, `count`, `min_by` and `max_by` reduce, `group_by`, `tally` and `partition` organise, and `reduce` (also called `inject`) folds everything into one value. `each_with_object` builds a result while iterating. Together they describe *what* happens rather than how.

<!-- diagram: pipeline -->

```ruby run
Order = Data.define(:customer, :amount, :status)
orders = [
  Order.new("ana", 50_000, "paid"),
  Order.new("budi", 20_000, "cancelled"),
  Order.new("ana", 75_000, "paid"),
  Order.new("cici", 30_000, "paid"),
]

paid, other = orders.partition { |o| o.status == "paid" }
puts "paid total #{paid.sum(&:amount)}"
puts "cancelled #{other.count { |o| o.status == 'cancelled' }}"
puts "largest #{paid.max_by(&:amount).then { |o| "#{o.customer} #{o.amount}" }}"
puts "customers #{paid.map(&:customer).uniq.sort.join(',')}"
p paid.reduce(0) { |sum, o| sum + o.amount }
p orders.each_with_object(Hash.new(0)) { |o, totals| totals[o.customer] += o.amount }
```
```output
paid total 155000
cancelled 1
largest ana 75000
customers ana,cici
155000
{"ana" => 125000, "budi" => 20000, "cici" => 30000}
```

`then` passes a value into a block and returns the block's result, which keeps a pipeline readable.

## Lazy enumerators

Chained methods normally build a full array at every step. `lazy` turns the chain into a **lazy enumerator**: values flow through all steps one at a time, and nothing is computed until `first`, `take(n).to_a` or `to_a` asks for it. That lets a pipeline work on huge files or infinite sequences.

```ruby run
naturals = (1..Float::INFINITY).lazy
even_squares = naturals.map { |n| n * n }.select(&:even?)
p even_squares.first(5)

fib = Enumerator.new do |y|
  a, b = 0, 1
  loop do
    y << a
    a, b = b, a + b
  end
end
p fib.take(10), fib.lazy.select(&:odd?).first(5)
```
```output
[4, 16, 36, 64, 100]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[1, 1, 3, 5, 13]
```

<!-- quiz -->
1. What is the main difference between a lambda and a proc?
   - [x] A lambda checks its argument count and returns like a method
   - [ ] Procs cannot take arguments
   - [ ] None
   > Use lambdas for stored functions.
2. What does `%w[a b].map(&:upcase)` return?
   - [x] ["A", "B"]
   - [ ] "AB"
   - [ ] An error
   > &:upcase is the block { |x| x.upcase }.
3. What does `[1, 2, 3].reduce(0) { |s, x| s + x }` return?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > sum does the same.
4. Why can `(1..Float::INFINITY).lazy.map { … }.first(5)` finish?
   - [x] Values are computed only as first(5) asks for them
   - [ ] Ruby limits infinity
   - [ ] It does not finish
   > Without lazy, map would never end.
<!-- /quiz -->
