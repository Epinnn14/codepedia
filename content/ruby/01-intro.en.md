---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Ruby is for, puts, print and p, string interpolation, syntax errors, and exceptions that stop a program.
---

## What Ruby is

Ruby is a dynamically typed, object-oriented language designed to make programmers happy: code reads close to English and small programs stay small. It powers Ruby on Rails (GitHub, Shopify and Basecamp started with it), scripts and command-line tools, and test tools such as RSpec. In Ruby **everything is an object**, even numbers and `nil`, so every value has methods.

On this page your code runs on **Ruby 3.4 compiled to WebAssembly** (ruby.wasm), the same interpreter you would run with `ruby main.rb`. Threads are not available in the browser; the concurrency lesson points that out.

<!-- diagram: how-code-runs -->

## Your first program

`puts` prints values, each followed by a newline; `print` prints without one; `p` prints a value the way you would write it in code (strings with quotes), which is handy for debugging. Strings in double quotes understand `\n` and **interpolation**: `#{expression}` is evaluated and inserted. There are no semicolons and no `main` function: the file runs from top to bottom. Parentheses around method arguments are optional.

```ruby run
puts "hello what can we build now?"
year = 2026
puts "20 lessons in #{year}"
puts 'single quotes keep #{year} as text'
print "no newline, "
puts "then one"
p "p shows quotes", 42
puts 3.even?, 10.to_s.length
```
```output
hello what can we build now?
20 lessons in 2026
single quotes keep #{year} as text
no newline, then one
"p shows quotes"
42
false
2
```

`3.even?` calls a method on the number 3: methods ending in `?` answer yes or no by convention. `puts` with several arguments prints each on its own line.

## Comments and syntax errors

`#` starts a comment that runs to the end of the line; `=begin … =end` at the start of lines comments out a block. Before running, Ruby **parses** the whole file; a syntax mistake stops it with a *syntax error* that names the file and line, and nothing runs.

```ruby run
# Adds 11% tax to a price in rupiah.
def with_tax(price)
  price + price * 11 / 100
end

puts "start"
puts with_tax(12500)
if with_tax(100) > 100
  puts "taxed"
```
```output
main.rb:9: syntax errors found (SyntaxError)
   7 | puts with_tax(12500)
   8 | if with_tax(100) > 100
>  9 |   puts "taxed"
     |               ^ unexpected end-of-input, assuming it is closing the parent top level context
> 10 | 
     | ^ expected an `end` to close the conditional clause
```

The `if` has no matching `end`, so Ruby reaches the end of the file still expecting one. Blocks in Ruby (`def`, `if`, `do`, `class`) close with `end`; an editor that indents automatically makes a missing `end` easy to spot.

## Exceptions

Other mistakes only appear while the program runs: dividing by zero, calling a method that does not exist on a value, converting text that is not a number. Ruby **raises an exception**. If nothing rescues it (lesson 13), the program stops and prints the exception's message, class and where it happened. Output printed before that point stays.

```ruby run
prices = [12500, 5000, 0]
prices.each do |p|
  puts "per item: #{100000 / p}"
end
puts "never printed"
```
```output
per item: 8
per item: 20
main.rb:3:in 'Integer#/': divided by 0 (ZeroDivisionError)
main.rb:3:in 'block in <main>'
main.rb:2:in 'Array#each'
main.rb:2:in '<main>'
```

The first two lines are printed, then `100000 / 0` raises `ZeroDivisionError` and the program stops. The class name in parentheses is what you would rescue.

## How to read this course

Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.

<!-- quiz -->
1. What does `puts "Total: #{2 + 3}"` print?
   - [x] `Total: 5`
   - [ ] `Total: #{2 + 3}`
   - [ ] An error
   > Single quotes would print it literally.
2. What is the difference between `puts "hi"` and `p "hi"`?
   - [x] p shows the quotes, as in code
   - [ ] None
   - [ ] p prints nothing
   > p is for debugging.
3. How does Ruby close an `if`, `def` or `class` block?
   - [x] With `end`
   - [ ] With `}`
   - [ ] By indentation
   > Braces are used for short blocks: { |x| … }.
4. What happens when an exception is raised and nothing rescues it?
   - [x] The program stops and prints the message and class
   - [ ] Ruby skips the line
   - [ ] It returns nil
   > Lesson 13 shows begin and rescue.
<!-- /quiz -->
