---
title: Methods and blocks
level: beginner
minutes: 25
summary: Defining methods with def, implicit return, default, keyword and splat arguments, passing objects, yield and block_given?, endless methods, and recursion.
---

## Defining methods

`def name(params) … end` defines a method; it returns the value of its last expression, so `return` is only needed to leave early. Parameters can have defaults, **keyword arguments** (`greeting: "Hello"`) are passed by name in any order, `*rest` collects extra positional arguments into an array and `**opts` extra keywords into a hash. A one-line **endless method** is written `def square(x) = x * x`.

```ruby run
def greet(name, greeting: "Hello", title: nil)
  who = title ? "#{title} #{name}" : name
  "#{greeting}, #{who}!"
end

def average(*values)
  return 0.0 if values.empty?

  values.sum.fdiv(values.size)
end

def square(x) = x * x

puts greet("Sari")
puts greet("Budi", title: "Pak")
puts greet("Cici", greeting: "Hi")
p average(3, 9, 4), average, average(*[1, 2.5]), square(7)
```
```output
Hello, Sari!
Hello, Pak Budi!
Hi, Cici!
5.333333333333333
0.0
1.75
49
```

`*[1, 2.5]` spreads an array into separate arguments. A misspelled keyword (`greet("x", titel: "Pak")`) raises `ArgumentError`, so keyword arguments are safer than long positional lists.

## Passing objects

Ruby passes **references to objects**: a method can change an object the caller sees (`cart << item`), but assigning a new object to the parameter only changes the local name. Methods that change their receiver usually end in `!` (`sort!`, `upcase!`), a convention that makes mutation visible.

<!-- diagram: call-stack -->

```ruby run
def add_item!(cart, item)
  cart << item           # the caller sees this
end

def replace(cart)
  cart = ["new"]         # only the local name changes
  cart
end

cart = ["rice"]
add_item!(cart, "tea")
replace(cart)
p cart

def with_logging(label)
  puts "start #{label}"
  result = block_given? ? yield(label.length) : :no_block
  puts "end #{label}"
  result
end

p with_logging("report") { |n| n * 10 }
p with_logging("plain")
```
```output
["rice", "tea"]
start report
end report
60
start plain
end plain
:no_block
```

`yield` calls the block passed to the method, with arguments, and returns its value; `block_given?` checks whether there is one. This is how `each`, `map` and `File.open` are built.

## Recursion

A method can call itself; every call has its own local variables on the call stack, and every recursive method needs a base case. Ruby has no tail-call optimisation by default, so very deep recursion raises `SystemStackError`; use a loop or an iterator for long chains.

```ruby run
def factorial(n) = n <= 1 ? 1 : n * factorial(n - 1)

def count_down(n)
  return "liftoff" if n.zero?

  "#{n} #{count_down(n - 1)}"
end

def sum_digits(n) = n < 10 ? n : n % 10 + sum_digits(n / 10)

p factorial(5), factorial(25)
puts count_down(3)
p sum_digits(98_765)
```
```output
120
15511210043330985984000000
3 2 1 liftoff
35
```

<!-- quiz -->
1. What does a Ruby method return without `return`?
   - [x] The value of its last expression
   - [ ] nil
   - [ ] true
   > return is for leaving early.
2. How do you call `def greet(name, greeting: "Hi")` with another greeting?
   - [x] `greet("Sari", greeting: "Halo")`
   - [ ] `greet("Sari", "Halo")`
   - [ ] `greet(greeting = "Halo")`
   > Keyword arguments are passed by name.
3. What does `yield` do inside a method?
   - [x] Calls the block passed to the method
   - [ ] Returns early
   - [ ] Pauses a thread
   > block_given? checks for a block.
4. By convention, what does a `!` at the end of a method name signal?
   - [x] It changes its receiver or is the riskier version
   - [ ] It returns a boolean
   - [ ] It is private
   > ? marks yes/no methods.
<!-- /quiz -->
