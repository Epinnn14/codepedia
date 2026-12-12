---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 % 3` in Ruby?
   - [x] 2
   - [ ] -1
   - [ ] 1
   > % takes the sign of the right side; remainder takes the left.
2. What does `7.divmod(2)` return?
   - [x] [3, 1]
   - [ ] 3.5
   - [ ] [1, 3]
   > Quotient and remainder at once.
3. What does `1 == 1.0` return?
   - [x] true
   - [ ] false
   - [ ] An error
   > 1.eql?(1.0) is false.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```ruby starter
total = gets.to_i
# your code here
```

```ruby solution
total = gets.to_i
hours, rest = total.divmod(3600)
minutes, seconds = rest.divmod(60)
puts format("%d:%02d:%02d", hours, minutes, seconds)
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** `divmod` returns the whole quotient and the remainder in one call, and parallel assignment unpacks them. Splitting off hours first leaves the rest for minutes and seconds.

**Practice.** `%02d` pads to two digits with a leading zero.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in one byte (at most 255), otherwise `a+b=overflow`.

```ruby starter
BYTE_MAX = 255

while (line = gets)
  a, b = line.split.map(&:to_i)
  # your code here
end
```

```ruby solution
BYTE_MAX = 255

while (line = gets)
  a, b = line.split.map(&:to_i)
  sum = a + b
  if sum > BYTE_MAX
    puts "#{a}+#{b}=overflow"
  else
    puts "#{a}+#{b}=#{sum} #{sum.even? ? 'even' : 'odd'}"
  end
end
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** Ruby integers never overflow, so the one-byte limit is checked explicitly against a named constant. `even?` is a method on every Integer and reads more clearly than `sum % 2 == 0`.

**Practice.** `a, b = line.split.map(&:to_i)` converts both words and unpacks them in one line.
<!-- /task -->
