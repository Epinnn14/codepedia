---
title: Exam: Classes and objects
---

<!-- quiz -->
1. How do other objects read an instance variable `@balance`?
   - [x] Through a method such as attr_reader :balance
   - [ ] Directly as obj.@balance
   - [ ] They cannot
   > Instance variables are always private.
2. What do you get by including Comparable and defining `<=>`?
   - [x] <, >, ==, between? and clamp
   - [ ] each and map
   - [ ] Nothing
   > max and sort also work on lists of them.
3. What does `to_s` control?
   - [x] How puts and interpolation show the object
   - [ ] How it is compared
   - [ ] How it is copied
   > inspect is what p uses.
<!-- /quiz -->

<!-- task -->
## Bank account

Write `class Account` with `attr_reader :owner, :balance`, an `initialize(owner)` that starts the balance at 0, `deposit(amount)` and `withdraw(amount)` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```ruby starter
class Account
  # your code here
end

account = Account.new(gets.chomp)
while (line = gets)
  command, amount = line.split
end
```

```ruby solution
class Account
  attr_reader :owner, :balance

  def initialize(owner)
    @owner = owner
    @balance = 0
  end

  def deposit(amount)
    @balance += amount
    true
  end

  def withdraw(amount)
    return false if amount > @balance

    @balance -= amount
    true
  end
end

account = Account.new(gets.chomp)
while (line = gets)
  command, amount = line.split
  ok = command == "deposit" ? account.deposit(amount.to_i) : account.withdraw(amount.to_i)
  puts ok ? "ok #{account.balance}" : "error: insufficient funds (#{account.balance})"
end
puts "#{account.owner}: #{account.balance}"
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** `@balance` can only be changed by the class's own methods; `attr_reader` exposes it for reading but writes no setter. So the only way to lower the balance is `withdraw`, which refuses to go below zero. That is encapsulation.

**Practice.** Returning `true`/`false` lets the caller decide what to print; the class never prints.
<!-- /task -->

<!-- task -->
## Money type

Write `class Money` holding rupiah as an Integer `amount` (frozen after creation), with `+`, `*` by an Integer, `<=>` plus `include Comparable`, and `to_s` returning `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.

```ruby starter
class Money
  attr_reader :amount

  def initialize(amount)
    @amount = amount
    freeze
  end
  # your code here
end

lines = []
while (line = gets)
  price, qty = line.split.map(&:to_i)
end
```

```ruby solution
class Money
  include Comparable
  attr_reader :amount

  def initialize(amount)
    @amount = amount
    freeze
  end

  def +(other) = Money.new(amount + other.amount)
  def *(n) = Money.new(amount * n)
  def <=>(other) = amount <=> other.amount
  def to_s = "Rp" + amount.to_s.reverse.scan(/\d{1,3}/).join(".").reverse
end

lines = []
while (line = gets)
  price, qty = line.split.map(&:to_i)
  unit = Money.new(price)
  total = unit * qty
  lines << total
  puts "#{qty} x #{unit} = #{total}"
end
puts "total #{lines.reduce(Money.new(0), :+)}"
puts "max #{lines.max}"
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Theory.** Operators are methods, so `def +(other)` and `def *(n)` let `Money` values be added and multiplied; each returns a **new** frozen object. Defining `<=>` and including `Comparable` gives comparisons, and that is all `max` needs. `to_s` is what interpolation calls.

**Practice.** `reduce(Money.new(0), :+)` sums the lines starting from zero, so an empty input would still print `Rp0`.
<!-- /task -->
