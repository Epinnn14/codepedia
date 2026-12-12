---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: begin, rescue, else and ensure, the exception hierarchy and StandardError, raising and defining your own exceptions, retry, method-level rescue, and wrapping errors with a cause.
---

## begin, rescue, ensure

Code that may fail goes in `begin … end`. A `rescue SomeError => e` clause handles matching exceptions, `else` runs when nothing was raised, and `ensure` runs in every case, which is the place to release resources. A bare `rescue` catches `StandardError` and its subclasses, which covers ordinary errors (`ZeroDivisionError`, `ArgumentError`, `KeyError`, `NoMethodError`) but not system-level ones such as `Interrupt`. Inside a method, `rescue` can be written directly without `begin`.

<!-- diagram: exception-flow -->

```ruby run
def per_item(total, count)
  total / count
end

[[100_000, 4], [5000, 0]].each do |total, count|
  begin
    share = per_item(total, count)
  rescue ZeroDivisionError => e
    puts "cannot split: #{e.message}"
  else
    puts "share: #{share}"
  ensure
    puts "checked #{total}/#{count}"
  end
end

def parse_age(text)
  Integer(text)
rescue ArgumentError
  nil
end
p parse_age("21"), parse_age("abc")
```
```output
share: 25000
checked 100000/4
cannot split: divided by 0
checked 5000/0
21
nil
```

## Raising your own exceptions

`raise SomeError, "message"` stops the current method and unwinds until a matching `rescue`. Define your own exceptions by subclassing `StandardError` so callers can rescue exactly yours; extra data goes in attributes. `rescue A, B => e` handles several classes. `retry` inside `rescue` runs the `begin` block again, useful for temporary failures.

```ruby run
class InsufficientFunds < StandardError
  attr_reader :balance, :wanted

  def initialize(balance, wanted)
    @balance = balance
    @wanted = wanted
    super("insufficient funds: balance #{balance}, wanted #{wanted}")
  end
end

def withdraw(balance, amount)
  raise ArgumentError, "amount must be positive, got #{amount}" unless amount.positive?
  raise InsufficientFunds.new(balance, amount) if amount > balance

  balance - amount
end

[30, 80, -5].each do |amount|
  left = withdraw(50, amount)
  puts "left #{left}"
rescue InsufficientFunds => e
  puts "#{e.message} (short by #{e.wanted - e.balance})"
rescue ArgumentError, TypeError => e
  puts "bad input: #{e.message}"
end

attempts = 0
begin
  attempts += 1
  raise IOError, "network busy" if attempts < 3

  puts "sent after #{attempts} attempts"
rescue IOError
  retry
end
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
sent after 3 attempts
```

A `do … end` block can have `rescue` clauses directly, as the loop shows. Put a limit on `retry`, here `attempts < 3`, or a permanent failure will loop forever.

## Wrapping errors

When you rescue an exception only to raise a clearer one, Ruby records the original as `cause` automatically. Avoid `rescue Exception`: it also catches `Interrupt` and `SystemExit`, so Ctrl+C would stop working. Rescue the specific classes you can handle and let the rest reach a single handler at the top.

```ruby run
require "json"

class ConfigError < StandardError; end

def load_config(path)
  JSON.parse(File.read(path))
rescue Errno::ENOENT
  raise ConfigError, "cannot read #{path}"
rescue JSON::ParserError
  raise ConfigError, "invalid JSON in #{path}"
end

File.write("app.json", '{"port": 8080')
%w[missing.json app.json].each do |path|
  load_config(path)
rescue ConfigError => e
  cause = e.cause ? " (cause: #{e.cause.class})" : ""
  puts "#{e.message}#{cause}"
end
```
```output
cannot read missing.json (cause: Errno::ENOENT)
invalid JSON in app.json (cause: JSON::ParserError)
```

<!-- quiz -->
1. What does a bare `rescue` (no class) catch?
   - [x] StandardError and its subclasses
   - [ ] Every exception
   - [ ] Nothing
   > rescue Exception would also catch Interrupt.
2. When does `ensure` run?
   - [x] Always, whether or not something was raised
   - [ ] Only after an error
   - [ ] Only without errors
   > else runs only when nothing was raised.
3. Which class should your own exceptions usually inherit from?
   - [x] StandardError
   - [ ] Exception
   - [ ] Object
   > Then a plain rescue catches them.
4. What does `retry` do inside `rescue`?
   - [x] Runs the begin block again
   - [ ] Re-raises the error
   - [ ] Skips the error
   > Always limit the attempts.
<!-- /quiz -->
