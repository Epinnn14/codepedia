---
title: Exam: Conditionals
---

<!-- quiz -->
1. How does `case x when 1..5` compare?
   - [x] With Range#===, so it matches 1 to 5
   - [ ] With ==, so only the range itself
   - [ ] It does not compile
   > Classes and regexps use === too.
2. What does `case … in` do that `case … when` does not?
   - [x] Destructures data and binds variables
   - [ ] Compares numbers
   - [ ] Nothing
   > It also raises when nothing matches.
3. What does `puts "big" if n > 10` do when n is 3?
   - [x] Nothing
   - [ ] Prints big
   - [ ] An error
   > A modifier if runs the statement only when true.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `case`/`when` with ranges.

```ruby starter
while (line = gets)
  text = line.strip
  score = Integer(text, exception: false)
  # your code here
end
```

```ruby solution
while (line = gets)
  text = line.strip
  score = Integer(text, exception: false)
  grade =
    case score
    when 85..100 then "A"
    when 70..84 then "B"
    when 55..69 then "C"
    when 0..54 then "D"
    else "invalid"
    end
  puts "#{text} #{grade}"
end
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** `when 85..100` uses `Range#===`, which is true when the score lies inside the range. A non-number gives `nil` from `Integer(…, exception: false)`, and `nil` is in no range, so it falls to `else` with the out-of-range scores. Because `case` is an expression, its value is assigned to `grade`.

**Practice.** Listing every range in full makes the boundaries easy to check.
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `case` on the operator to print the result. `/` and `%` must truncate towards zero like C (`-9 / 2` is `-4`, `-9 % 2` is `-1`), unlike Ruby's own `/` and `%`. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```ruby starter
while (line = gets)
  a, op, b = line.split
  a = a.to_i
  b = b.to_i
  # your code here
end
```

```ruby solution
while (line = gets)
  a, op, b = line.split
  a = a.to_i
  b = b.to_i
  result =
    case op
    when "/", "%" then
      if b.zero?
        "error: division by zero"
      elsif op == "/"
        a.quo(b).truncate
      else
        a.remainder(b)
      end
    when "+" then a + b
    when "-" then a - b
    when "*" then a * b
    else "error: unknown operator #{op}"
    end
  puts result
end
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Theory.** Ruby's integer `/` rounds down (`-9 / 2` is `-5`) and `%` follows the divisor's sign (`-9 % 2` is `1`). `a.quo(b)` gives the exact fraction `-9/2` and `truncate` cuts towards zero; `remainder` keeps the sign of the dividend. Checking for zero first means those methods never see a zero divisor.

**Practice.** One `when` can list several values, so `/` and `%` share the zero check.
<!-- /task -->
