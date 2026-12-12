---
title: Input and output
level: beginner
minutes: 20
summary: Reading lines with gets and $stdin.each_line, chomp and split, converting input safely, printf and format alignment, $stderr and warn, and building output with join.
---

## Reading input

`gets` returns the next line of standard input **including** its newline, or `nil` at the end, so `while (line = gets)` reads every line; `chomp` removes the newline. `$stdin.each_line` and `$stdin.read` read lines lazily or everything at once. `split` turns a line into words and `map(&:to_i)` converts them.

```ruby run stdin="Sari 24\n1.5 2.25\n3 x\n"
name, age = gets.split
puts "#{name} will be #{age.to_i + 1} next year"

while (line = gets)
  numbers = line.split.map(&:to_f)
  puts "sum #{numbers.sum}"
end
```
```output
Sari will be 25 next year
sum 3.75
sum 3.0
```

`name, age = gets.split` assigns the two words to two variables. The last line shows the danger of converting blindly: `"x".to_f` is `0.0`, so `3 x` sums to `3.0` without any complaint.

## Validating numbers

The strict converters `Integer(text)` and `Float(text)` raise `ArgumentError` for bad text, and with `exception: false` they return `nil` instead, which makes a clean "check and convert" in one step. A regular expression such as `/\A-?\d+\z/` states exactly which characters are allowed.

```ruby run stdin="21\n12abc\n\n-4\n"
sum = 0
$stdin.each_line.with_index(1) do |line, n|
  text = line.chomp
  if text.empty?
    puts "#{n}: empty"
  elsif (value = Integer(text, exception: false))
    sum += value
    puts "#{n}: ok #{value}"
  else
    puts "#{n}: bad #{text.inspect}"
  end
end
puts "sum #{sum}"
p Integer(" 5", exception: false), Integer("1_000", exception: false), "12" =~ /\A-?\d+\z/
```
```output
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
5
1000
0
```

`Integer` accepts surrounding spaces and underscores (`"1_000"`), so use a pattern when the rule must be stricter. `inspect` shows a string with its quotes, which makes invisible spaces visible.

## Writing output

`puts`, `print` and `p` write to standard output. `printf` and `format` use the same `%` codes as C: a width after `%`, `-` to left-align, `.2f` for two decimals. Errors and diagnostics go to standard error with `warn` or `$stderr.puts`, so they stay visible when output is redirected to a file. Collect long output in an array and `join` it once.

```ruby run
items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]]
rows = items.map do |name, qty, price|
  format("%-8s%3d %8d", name, qty, qty * price)
end
grand = items.sum { |_, qty, price| qty * price }
puts rows.join("\n")
puts "-" * 20
printf("%-12s%8d\n", "TOTAL", grand)
warn "report printed"
```
```output
tea       2    10000
cake      1    18000
rice     10   125000
--------------------
TOTAL         153000
report printed
```

<!-- quiz -->
1. What does `gets` return at the end of input?
   - [x] nil
   - [ ] An empty string
   - [ ] false
   > An empty line returns "\n".
2. What is `Integer("12abc", exception: false)`?
   - [x] nil
   - [ ] 12
   - [ ] 0
   > "12abc".to_i would give 12.
3. Which call writes to standard error?
   - [x] `warn "oops"`
   - [ ] `puts "oops"`
   - [ ] `p "oops"`
   > $stderr.puts works too.
4. What does `format("%-6s|", "ab")` produce?
   - [x] `"ab    |"`
   - [ ] `"    ab|"`
   - [ ] `"ab|"`
   > - left-aligns in 6 columns.
<!-- /quiz -->
