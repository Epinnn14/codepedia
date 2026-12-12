---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with Minitest and RSpec, assertions and expectations, testing exceptions, a small check helper, p, pp and binding.irb for debugging, and RuboCop.
---

## Minitest and RSpec

Ruby ships with **Minitest**: a test class inherits from `Minitest::Test`, each method starting with `test_` is a test, and assertions such as `assert_equal expected, actual` and `assert_raises(SomeError) { … }` check results. **RSpec** is the other popular choice, with `describe`/`it` blocks and `expect(actual).to eq(expected)`. Both print the expected and actual values when a test fails. The runner uses threads, so here the tests are shown, not run.

```ruby
require "minitest/autorun"
require_relative "../lib/prices"

class PricesTest < Minitest::Test
  def test_ten_percent
    assert_equal 45_000, Prices.discount(50_000, 10)
  end

  def test_negative_percent_raises
    assert_raises(ArgumentError) { Prices.discount(100, -5) }
  end
end
```

```ruby
RSpec.describe Prices do
  it "takes ten percent off" do
    expect(Prices.discount(50_000, 10)).to eq(45_000)
  end

  it "rejects a negative percent" do
    expect { Prices.discount(100, -5) }.to raise_error(ArgumentError)
  end
end
# $ bundle exec rspec  ->  2 examples, 0 failures
```

## A check helper

The core of a test framework fits in a few lines: compare, and on failure print both values with `inspect` so differences such as `"5"` versus `5` are visible.

```ruby run
def discount(price, percent) = price - price * percent / 100

def initials(name) = name.split.map { |w| "#{w[0]}." }.join

$run = 0
$failed = 0
def check(name, got, want)
  $run += 1
  return if got == want

  $failed += 1
  puts "FAIL #{name}: got #{got.inspect}, want #{want.inspect}"
end

check("10% off", discount(50_000, 10), 45_000)
check("half of 999", discount(999, 50), 499)
check("initials", initials("budi santoso"), "B.S.")
check("one word", initials("Ana"), "A.")
puts "#{$run} run, #{$failed} failed"
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got "b.s.", want "B.S."
4 run, 2 failed
```

Two checks fail for different reasons. `discount(999, 50)` is `500`, because `999 * 50 / 100` rounds the **discount** down, so the expectation was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `upcase`. Printing both values tells you which to fix.

## Debugging and linting

- `p` prints a value with `inspect` and returns it, so it can be dropped into an expression; `pp` pretty-prints nested data.
- `binding.irb` (or `debug` gem's `binding.break`) stops the program and opens a console with the local variables.
- Read the backtrace from the top: the message and class, then the first line in your own code.
- **RuboCop** checks style and common bugs; `rubocop -a` fixes many automatically.

```ruby run
def average(values)
  raise ArgumentError, "average needs at least one value" if values.empty?

  values.sum.fdiv(values.size)
end

total = p(average([2, 4, 9])) * 2
p total
pp({ id: 7, tags: ["home"], owner: { name: "Sari", city: "Bandung" } })
average([])
```
```output
5.0
10.0
{id: 7, tags: ["home"], owner: {name: "Sari", city: "Bandung"}}
main.rb:2:in 'Object#average': average needs at least one value (ArgumentError)
main.rb:10:in '<main>'
```

<!-- quiz -->
1. In Minitest, what is the order of arguments to `assert_equal`?
   - [x] Expected first, then actual
   - [ ] Actual first
   - [ ] It does not matter
   > Swapping them makes failure messages misleading.
2. How does RSpec check that code raises?
   - [x] `expect { … }.to raise_error(SomeError)`
   - [ ] `expect(…).to eq(error)`
   - [ ] It cannot
   > Note the block, not parentheses.
3. What does `p value` return?
   - [x] The value itself
   - [ ] nil
   - [ ] A string
   > puts returns nil.
4. What does RuboCop do?
   - [x] Checks style and common bugs, and can fix many
   - [ ] Runs tests
   - [ ] Installs gems
   > rubocop -a autocorrects.
<!-- /quiz -->
