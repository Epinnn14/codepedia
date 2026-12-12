---
title: Exam: Methods and blocks
---

<!-- quiz -->
1. What does a method return when its last line is `x * 2`?
   - [x] The value of x * 2
   - [ ] nil
   - [ ] true
   > The last expression is the return value.
2. What does `def sum(*nums)` accept?
   - [x] Any number of arguments, collected into an array
   - [ ] Exactly one array
   - [ ] Keywords only
   > sum(*list) spreads an array into it.
3. A method appends to an array it received. Does the caller see the change?
   - [x] Yes, both refer to the same array
   - [ ] No, arrays are copied
   - [ ] Only with &
   > Reassigning the parameter would not be seen.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `def prime?(n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.

```ruby starter
def prime?(n)
  # your code here
  false
end

count = 0
while (line = gets)
  n = line.to_i
end
puts "primes: #{count}"
```

```ruby solution
def prime?(n)
  return false if n < 2

  d = 2
  while d * d <= n
    return false if (n % d).zero?

    d += 1
  end
  true
end

count = 0
while (line = gets)
  n = line.to_i
  if prime?(n)
    count += 1
    puts "#{n} prime"
  else
    puts "#{n} not prime"
  end
end
puts "primes: #{count}"
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return false` stops as soon as a divisor is found. The `?` in `prime?` follows the convention for methods that answer yes or no.

**Practice.** A guard clause handles 0 and 1 before the loop.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `def stats(values)` returning `nil` for an empty array, otherwise a `Stats` value made with `Stats = Data.define(:min, :max, :mean)`. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```ruby starter
Stats = Data.define(:min, :max, :mean)

def stats(values)
  # your code here
  nil
end

while (line = gets)
  values = line.split.map(&:to_i)
end
```

```ruby solution
Stats = Data.define(:min, :max, :mean)

def stats(values)
  return nil if values.empty?

  Stats.new(min: values.min, max: values.max, mean: values.sum.fdiv(values.size))
end

while (line = gets)
  values = line.split.map(&:to_i)
  s = stats(values)
  puts s ? format("min=%d max=%d mean=%.1f", s.min, s.max, s.mean) : "empty"
end
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Theory.** Returning `nil` for "no statistics" is the Ruby way to say "no value", and the caller tests it with a simple truthiness check. `fdiv` divides as Float; `sum / size` would be integer division. `Data.define` gives a small immutable result type with named fields.

**Practice.** `values.min` on an empty array returns `nil`, so the guard clause keeps the result honest.
<!-- /task -->
