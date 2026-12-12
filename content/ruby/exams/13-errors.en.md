---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which class should your own exceptions inherit from?
   - [x] StandardError
   - [ ] Exception
   - [ ] Error
   > A bare rescue catches StandardError.
2. What does `else` in a begin/rescue block do?
   - [x] Runs only when nothing was raised
   - [ ] Runs always
   - [ ] Runs after a rescue
   > ensure runs always.
3. What does `Integer("x")` raise?
   - [x] ArgumentError
   - [ ] TypeError
   - [ ] Nothing
   > Integer(nil) raises TypeError.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `def parse_line(line)` returning `[key, value]` or raising a custom `ConfigError` (a `StandardError`) with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Strip spaces around key and value. Rescue the error per line and print `<key> = <value>` or `line <n>: <message>`.

```ruby starter
class ConfigError < StandardError; end

def parse_line(line)
  # your code here
end

$stdin.each_line.with_index(1) do |line, n|
end
```

```ruby solution
class ConfigError < StandardError; end

def parse_line(line)
  raise ConfigError, "missing '='" unless line.include?("=")

  key, value = line.split("=", 2).map(&:strip)
  raise ConfigError, "empty key" if key.empty?

  number = Integer(value, 10, exception: false)
  raise ConfigError, "bad number" unless number&.between?(0, 65_535)

  [key, number]
end

$stdin.each_line.with_index(1) do |line, n|
  key, value = parse_line(line.chomp)
  puts "#{key} = #{value}"
rescue ConfigError => e
  puts "line #{n}: #{e.message}"
end
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** A custom exception class lets the caller rescue exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. `split("=", 2)` splits at the first `=` only. `Integer(value, 10, exception: false)` returns `nil` for bad text, and `number&.between?` is `nil` (falsy) in that case, so one `unless` covers both bad text and out-of-range values.

**Practice.** A `do … end` block can carry its own `rescue`, so one bad line does not stop the rest.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn, truncating towards zero like C (`-9` divided by `2` is `-4`). Write `def chain(words)` that converts every word with `Integer(word, 10)` first (raising `ArgumentError` for a bad word) and lets a zero divisor raise `ZeroDivisionError`. Print the result, `invalid` or `undefined`.

```ruby starter
def chain(words)
  # your code here
end

while (line = gets)
  words = line.split
end
```

```ruby solution
def chain(words)
  start, *divisors = words.map { |w| Integer(w, 10) }
  divisors.reduce(start) { |value, d| value.quo(d).truncate }
end

while (line = gets)
  words = line.split
  begin
    puts chain(words)
  rescue ArgumentError
    puts "invalid"
  rescue ZeroDivisionError
    puts "undefined"
  end
end
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** Two kinds of failure travel through the same call: `Integer` raises `ArgumentError` for bad text, and `quo` raises `ZeroDivisionError` for a zero divisor. Separate `rescue` clauses handle each. Converting every word before dividing means a bad word is reported even when a zero comes first. `quo(d).truncate` divides exactly and cuts towards zero, because Ruby's `/` would round `-9 / 2` down to `-5`.

**Practice.** `start, *divisors = …` splits the first number from the rest in one line.
<!-- /task -->
