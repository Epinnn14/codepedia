# Ruby reference

One short, complete program per concept. The Reference page shows these side by side with other languages.

## hello
```ruby
puts "hello what can we build now?"
```

## comment
```ruby
# A line comment runs to the end of the line.

=begin
A block comment, rarely used.
=end

# Returns the area of a rectangle.
def area(w, h) = w * h

puts area(2, 3)
```

## variable
```ruby
count = 3
count += 1
name = "Sari"
price = 12_500.0
puts "#{count} #{name} #{price}"
```

## constant
```ruby
MAX_USERS = 100
TAX_RATE = 0.11
SHOPS = %w[Bandung Medan].freeze

module Limits
  MAX_ITEMS = 50
end

puts MAX_USERS, TAX_RATE, SHOPS.frozen?, Limits::MAX_ITEMS
```

## types
```ruby
age = 25            # Integer (any size)
ratio = 4.5         # Float
ok = true           # true / false
name = "Sari"       # String
status = :paid      # Symbol
nothing = nil       # nil
[age, ratio, ok, name, status, nothing].each { |v| puts "#{v.inspect} #{v.class}" }
```

## convert
```ruby
p "42".to_i + 1, "3.5".to_f * 2, 99.to_s + "!", 7.9.to_i, 7.9.round
p Integer("42"), Integer("4x", exception: false), Float("1e3"), :paid.to_s, "paid".to_sym
```

## arithmetic
```ruby
p 7 + 2, 7 - 2, 7 * 2
p 7 / 2, 7 % 2, 7 / 2.0, 7.divmod(2), 2**10, -7 / 2
```

## logic
```ruby
age = 20
member = false
p age >= 18 && !member, age < 13 || member, 1 == 1.0, 1.eql?(1.0)
name = nil
puts name || "guest", name&.upcase.inspect
```

## format
```ruby
name = "Sari"
score = 92.456
puts format("%s scored %.1f", name, score)
puts format("[%-6s] [%5d] [%03d]", name, 42, 7), name.ljust(6, ".") + "|"
```

## string-ops
```ruby
t = "  Hello, World  ".strip
p t.upcase, t.length, t.include?("World"), t.sub("World", "Ruby")
p t[0, 5], t.split(", ").join("-"), t.index("W"), t.chars.first(3)
```

## read-line
```ruby
print "Your name: "
name = gets.chomp
puts "Hi, #{name}!"
```

## if
```ruby
temp = 31
if temp > 30
  puts "hot"
elsif temp > 20
  puts "warm"
else
  puts "cool"
end
puts "bring water" if temp > 30
```

## match
```ruby
def describe(value)
  case value
  in 0 then "zero"
  in Integer => n if n.negative? then "negative"
  in Integer then "positive"
  in "" then "empty text"
  in String => s then "text #{s}"
  in { name: String => name } then "named #{name}"
  else "something else"
  end
end

[0, -4, 9, "", "hi", { name: "Sari" }, 2.5].each { |v| puts describe(v) }
```

## for-range
```ruby
(0...5).each { |i| print i, " " }
puts
10.step(1, -3) { |i| print i, " " }
puts
```

## for-each
```ruby
fruits = %w[apple mango salak]
fruits.each { |fruit| puts fruit }
fruits.each_with_index { |fruit, i| puts "#{i}: #{fruit}" }
```

## while
```ruby
n = 3
while n > 0
  puts n
  n -= 1
end
puts "liftoff"
```

## function
```ruby
def greet(name, greeting: "Hello") = "#{greeting}, #{name}!"

def min_max(xs) = [xs.min, xs.max]

puts greet("Sari"), greet("Budi", greeting: "Hi")
lo, hi = min_max([3, 9, 4])
puts "#{lo} #{hi}"
```

## lambda
```ruby
square = ->(x) { x * x }
add = ->(a, b) { a + b }
factor = 3
times = ->(x) { x * factor } # captures factor
p square.(5), add.call(2, 3), times[4], [1, 2, 3].map(&square)
```

## list
```ruby
nums = [3, 1, 2]
nums << 5
nums.unshift(9)
p nums, nums.size, nums.first, nums.last, nums[9]
```

## list-ops
```ruby
nums = [5, 3, 8, 1]
p nums.sort, nums.sort.reverse, nums.include?(3), nums.index(8)
nums.delete(3)
p nums.first(2), nums.sum, nums.minmax
```

## map
```ruby
ages = { "Sari" => 21, "Budi" => 25 }
ages["Cici"] = 19
ages["Sari"] += 1
p ages["Sari"], ages.key?("Dedi"), ages.fetch("Dedi", -1)
ages.sort.each { |name, age| puts "#{name} #{age}" }
```

## set
```ruby
require "set"

a = Set[1, 2, 3, 3]
b = Set[2, 3, 4]
p a.size, a.include?(2), (a & b).to_a, (a | b).sort, (a - b).to_a
```

## class
```ruby
class Account
  attr_reader :owner, :balance

  def initialize(owner)
    @owner = owner
    @balance = 0
  end

  def deposit(amount) = @balance += amount
  def to_s = "#{owner}: #{balance}"
end

account = Account.new("Sari")
account.deposit(100)
puts account
```

## interface
```ruby
module Shape
  def describe = format("%s %.2f", name, area)
end

class Circle
  include Shape
  def initialize(r) = @r = r
  def name = "circle"
  def area = Math::PI * @r**2
end

class Square
  include Shape
  def initialize(side) = @side = side
  def name = "square"
  def area = @side**2
end

[Circle.new(1), Square.new(2)].each { |s| puts s.describe } # duck typing
```

## generic
```ruby
# Ruby needs no generics: any objects that understand <=> work.
def largest(items) = items.max

Pair = Data.define(:key, :value)
p largest([3, 9, 4]), largest([1.5, 0.5]), largest(%w[pear apple]), Pair.new("age", 30)
```

## error
```ruby
begin
  10 / 0
rescue ZeroDivisionError => e
  puts "cannot divide: #{e.message}"
ensure
  puts "always runs"
end
```

## raise
```ruby
class InsufficientFunds < StandardError
  attr_reader :balance

  def initialize(balance)
    @balance = balance
    super("insufficient funds")
  end
end

def withdraw(balance, amount)
  raise ArgumentError, "amount must be positive" unless amount.positive?
  raise InsufficientFunds.new(balance) if amount > balance

  balance - amount
end

begin
  withdraw(50, 80)
rescue InsufficientFunds => e
  puts "#{e.message} (#{e.balance})"
end
```

## import
```ruby
require "json"          # standard library
# require_relative "lib/money"   # a file in the project
# Gems: bundle add httparty, then require "httparty"

module Util
  def self.shout(s) = s.upcase + "!"
end

puts Util.shout("built"), JSON.generate({ ok: true })
```

## file
```ruby
File.write("notes.txt", "first\n")
File.write("notes.txt", "second\n", mode: "a")
File.foreach("notes.txt") { |line| puts "> #{line}" }
File.open("notes.txt", "a") { |f| f.puts "third" } # closed after the block
p File.readlines("notes.txt", chomp: true).size
```

## json
```ruby
require "json"

user = { name: "Sari", age: 21, roles: ["admin"] }
json = JSON.generate(user)
puts json
back = JSON.parse(json, symbolize_names: true)
p back[:name], back[:roles].size
```

## map-filter
```ruby
nums = [1, 2, 3, 4, 5, 6]
p nums.select(&:even?).map { |n| n * n } # [4, 16, 36]
p nums.sum, nums.reduce(:*), nums.partition(&:odd?), nums.lazy.map { _1 * 10 }.first(2)
```

## reference
```ruby
a = [1, 2, 3]
b = a        # the same array
c = a.dup    # a shallow copy
b[0] = 100
p a, c, a.equal?(b), a.equal?(c)
s = "frozen".freeze
p s.frozen?, s.dup.frozen?
```

## concurrent
```ruby
# Threads share the GVL; Fibers interleave work cooperatively in one thread.
fibers = %w[a b].map do |name|
  Fiber.new { 2.times { |i| Fiber.yield "#{name} #{i + 1}" } }
end
2.times { fibers.each { |f| puts f.resume } }
# Real threads: Thread.new { … }.join, guarded by Mutex#synchronize
```

## assert
```ruby
def add(a, b) = a + b

raise "add is broken" unless add(2, 3) == 5
puts "all checks pass"
# Minitest: assert_equal 5, add(2, 3)
# RSpec:    expect(add(2, 3)).to eq(5)
```
