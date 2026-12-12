---
title: Exam: Hashes and sets
---

<!-- quiz -->
1. What does `Hash.new(0)[:x]` return?
   - [x] 0
   - [ ] nil
   - [ ] KeyError
   > The default does not store the key.
2. What does `%w[a b a].tally` return?
   - [x] {"a" => 2, "b" => 1}
   - [ ] ["a", "b"]
   - [ ] 3
   > group_by groups instead of counting.
3. What does `Set[1, 2] & Set[2, 3]` return?
   - [x] Set[2]
   - [ ] Set[1, 2, 3]
   - [ ] Set[1, 3]
   > | is union, - is difference.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.

```ruby starter
text = $stdin.read
# your code here
```

```ruby solution
text = $stdin.read
counts = text.downcase.scan(/[a-z]+/).tally
counts.sort_by { |word, n| [-n, word] }.first(3).each do |word, n|
  puts "#{word} #{n}"
end
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** `scan(/[a-z]+/)` returns every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `tally` turns the list into a hash of counts. `sort_by` with `[-n, word]` orders by count (high first) and then alphabetically, and `first(3)` takes at most three.

**Practice.** Each step names one idea: find words, count them, order them, take three.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `Set`.

```ruby starter
require "set"

a = Set.new(gets.to_s.split)
b = Set.new(gets.to_s.split)
# your code here
```

```ruby solution
require "set"

def show(names) = names.empty? ? "-" : names.sort.join(", ")

a = Set.new(gets.to_s.split)
b = Set.new(gets.to_s.split)
puts "both: #{show(a & b)}"
puts "only A: #{show(a - b)}"
puts "only B: #{show(b - a)}"
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Theory.** A `Set` drops duplicates as it is built, so `x x y` becomes `{x, y}`. `&` and `-` return **new** sets and leave `a` and `b` unchanged, so all three lines can use the original sets. `gets.to_s` turns a missing line (`nil`) into an empty string.

**Practice.** One `show` helper handles sorting, joining and the `-` case.
<!-- /task -->
