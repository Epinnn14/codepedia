---
title: Arrays
level: intermediate
minutes: 25
summary: Creating and indexing arrays, negative indexes and slices, adding and removing with push, pop, shift and insert, sorting with sort_by, map and select, destructive versus non-destructive methods, and nested arrays.
---

## Arrays

An `Array` is an ordered, growable list of any objects. `[]` creates one, `<<` or `push` appends, `arr[0]` reads, `arr[-1]` is the last element, and `size` gives the length. Reading past the end returns `nil` instead of raising; `fetch` raises an `IndexError` when you want that.

<!-- diagram: list-index -->

```ruby run
fruits = ["apple", "mango"]
fruits << "salak"
fruits.unshift("durian")
puts "#{fruits.size}: #{fruits.join(', ')}"
p fruits[0], fruits[-1], fruits[9], fruits.first(2), fruits.last

last = fruits.pop
first = fruits.shift
fruits.insert(1, "kiwi")
p first, last, fruits
p fruits.include?("mango"), fruits.index("mango"), fruits.fetch(9, "none")
fruits.fetch(9)
```
```output
4: durian, apple, mango, salak
"durian"
"salak"
nil
["durian", "apple"]
"salak"
"durian"
"salak"
["apple", "kiwi", "mango"]
true
2
"none"
main.rb:12:in 'Array#fetch': index 9 outside of array bounds: -3...3 (IndexError)
main.rb:12:in '<main>'
```

## Slices and ranges

`arr[start, length]` and `arr[range]` return a new array. `slice!` and `delete_at` remove in place, `delete` removes every element equal to a value, and `compact` drops `nil`s. Methods that change the array are either named for it (`push`, `delete`, `insert`) or end in `!`.

```ruby run
nums = [10, 20, 30, 40, 50]
p nums[1, 3], nums[1..3], nums[-2..], nums.take(2), nums.drop(3)
removed = nums.slice!(1, 2)
p nums, removed
nums.delete_at(0)
p nums, [1, nil, 2, nil].compact, [3, 1, 3, 2].uniq, [[1, 2], [3]].flatten
p nums.rotate(1), nums + [60], nums - [40], nums * 2
```
```output
[20, 30, 40]
[20, 30, 40]
[40, 50]
[10, 20]
[40, 50]
[10, 40, 50]
[20, 30]
[40, 50]
[1, 2]
[3, 1, 2]
[1, 2, 3]
[50, 40]
[40, 50, 60]
[50]
[40, 50, 40, 50]
```

## Sorting and transforming

`sort` returns a sorted copy and `sort!` sorts in place; `sort_by { |x| key }` sorts by a computed key, and an array key such as `[-score, name]` sorts by several fields. `map` transforms each element, `select` and `reject` filter, `sum`, `min`, `max`, `minmax` and `tally` summarise. These all return new arrays and leave the original alone.

```ruby run
scores = [70, 95, 80, 60]
p scores.sort, scores, scores.max, scores.sum, scores.minmax

players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]]
players.sort_by { |name, score| [-score, name] }.each_with_index do |(name, score), i|
  puts "#{i + 1}. #{name} #{score}"
end

p [1, 2, 3].map { |n| n * 2 }, (1..6).select(&:even?), (1..6).reject(&:even?)
p %w[a b a c a].tally, [3, 1, 2].sort.reverse, [[1, "b"], [1, "a"]].sort
```
```output
[60, 70, 80, 95]
[70, 95, 80, 60]
95
305
[60, 95]
1. budi 95
2. ana 80
3. cici 80
4. dedi 70
[2, 4, 6]
[2, 4, 6]
[1, 3, 5]
{"a" => 3, "b" => 1, "c" => 1}
[3, 2, 1]
[[1, "a"], [1, "b"]]
```

`[-score, name]` sorts by score from high to low (negated) and then by name. `|(name, score), i|` destructures the pair inside the block parameters.

<!-- quiz -->
1. What does `[1, 2, 3][5]` return?
   - [x] nil
   - [ ] IndexError
   - [ ] 0
   > fetch(5) would raise IndexError.
2. What is the difference between `sort` and `sort!`?
   - [x] sort! changes the array in place
   - [ ] None
   - [ ] sort! sorts descending
   > sort returns a sorted copy.
3. What does `%w[a b a].tally` return?
   - [x] {"a" => 2, "b" => 1}
   - [ ] 3
   - [ ] ["a", "b"]
   > tally counts equal elements.
4. How do you sort players by score descending, then name?
   - [x] `sort_by { |n, s| [-s, n] }`
   - [ ] `sort.reverse`
   - [ ] `sort_by(&:last)`
   > Arrays compare element by element.
<!-- /quiz -->
