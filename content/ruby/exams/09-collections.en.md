---
title: Exam: Arrays
---

<!-- quiz -->
1. What does `[1, 2, 3].fetch(10)` do?
   - [x] Raises IndexError
   - [ ] Returns nil
   - [ ] Returns 3
   > [10] would return nil.
2. What does `[1, 2, 3, 4].rotate(1)` return?
   - [x] [2, 3, 4, 1]
   - [ ] [4, 1, 2, 3]
   - [ ] [1, 2, 3, 4]
   > rotate(-1) goes the other way.
3. What does `[3, 1, 2].sort!` do?
   - [x] Sorts the array in place
   - [ ] Returns a sorted copy and keeps the original
   - [ ] Raises
   > sort returns a copy.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).

```ruby starter
players = $stdin.each_line.map do |line|
  name, score = line.split
  [name, score.to_i]
end
# your code here
```

```ruby solution
players = $stdin.each_line.map do |line|
  name, score = line.split
  [name, score.to_i]
end
ranked = players.sort_by { |name, score| [-score, name] }
rank = 0
ranked.each_with_index do |(name, score), i|
  rank = i + 1 if i.zero? || score != ranked[i - 1][1]
  puts "#{rank}. #{name} #{score}"
end
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Theory.** `sort_by` with the key `[-score, name]` compares arrays element by element: score from high to low (negated), then name. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

**Practice.** `|(name, score), i|` unpacks each pair together with its index.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.

```ruby starter
nums = gets.split.map(&:to_i)
k = gets.to_i
# your code here
```

```ruby solution
nums = gets.split.map(&:to_i)
k = gets.to_i
puts nums.rotate(k).join(" ")
puts nums.size < 3 ? "too short" : nums.each_cons(3).map(&:sum).max
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Theory.** `rotate(k)` returns a new array and handles any `k`, including values larger than the length, so `nums` itself is unchanged for the second part. `each_cons(3)` yields every run of three neighbours; summing each and taking `max` gives the best window.

**Practice.** Knowing the built-in methods turns a sliding-window loop into one readable line; for very long lists the manual O(1)-per-step window is faster.
<!-- /task -->
