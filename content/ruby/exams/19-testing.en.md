---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. What does Minitest's `assert_equal 5, add(2, 3)` expect first?
   - [x] The expected value
   - [ ] The actual value
   - [ ] A message
   > Swapping them makes failures misleading.
2. How does RSpec check equality?
   - [x] `expect(actual).to eq(expected)`
   - [ ] `assert actual == expected`
   - [ ] `check(actual, expected)`
   > raise_error checks exceptions.
3. Why print values with `inspect` in a failure message?
   - [x] It shows quotes and types, so "5" and 5 look different
   - [ ] It is shorter
   - [ ] Ruby requires it
   > p uses inspect too.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`split_bill(total, people)` should return each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `nil` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the method so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```ruby starter
def split_bill(total, people)
  # your code here
  return nil if people.zero?

  Array.new(people, total / people)
end

def run_tests
  cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
  cases.count { |args, want| split_bill(*args) == want }
end

puts "tests #{run_tests}/3"
```

```ruby solution
def split_bill(total, people)
  return nil if people.zero?

  base, extra = total.divmod(people)
  Array.new(people) { |i| i < extra ? base + 1 : base }
end

def run_tests
  cases = [[[100, 4], [25, 25, 25, 25]], [[10, 3], [4, 3, 3]], [[5, 0], nil]]
  cases.count { |args, want| split_bill(*args) == want }
end

puts "tests #{run_tests}/3"
while (line = gets)
  total, people = line.split.map(&:to_i)
  shares = split_bill(total, people)
  puts shares ? shares.join(" ") : "error: no people"
end
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The starter passed 2 of 3 tests: the failing case `split_bill(10, 3)` shows the remainder was lost (3 + 3 + 3 = 9). `divmod` gives the base share and how many people pay one more, and `Array.new(people) { |i| … }` builds each share from its position. Running the tests before reading input means a broken method is noticed first.

**Practice.** `split_bill(*args)` spreads each case's arguments, so the table of cases stays compact.
<!-- /task -->

<!-- task -->
## Check helper

Write `class Checker` with `check(name, got, want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>` (values shown with `inspect`), and counts passes and failures, plus `summary` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, call `check` with the expected value as an Integer, and finish with the summary.

```ruby starter
class Checker
  # your code here
end

checker = Checker.new
while (line = gets)
  name, expr, want = line.split
end
puts checker.summary
```

```ruby solution
class Checker
  def initialize
    @passed = 0
    @failed = 0
  end

  def check(name, got, want)
    if got == want
      @passed += 1
      puts "ok #{name}"
    else
      @failed += 1
      puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
    end
  end

  def summary = "#{@passed} passed, #{@failed} failed"
end

def evaluate(expr)
  a, op, b = expr.match(/\A(-?\d+)([-+*])(-?\d+)\z/).captures
  a.to_i.public_send(op, b.to_i)
end

checker = Checker.new
while (line = gets)
  name, expr, want = line.split
  checker.check(name, evaluate(expr), want.to_i)
end
puts checker.summary
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** A check is only useful if a failure shows both values; `inspect` makes types visible. Operators are methods in Ruby, so `a.public_send("+", b)` calls `+` by name, which replaces a `case` over the operator. The regular expression captures the first number with its optional minus, the operator and the second number.

**Practice.** Keeping the counters inside an object avoids global variables.
<!-- /task -->
