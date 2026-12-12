---
title: Exam: Arrays as lists
---

<!-- quiz -->
1. What does `$a[5]` give on a 2-element list?
   - [x] A warning and null
   - [ ] An exception
   - [ ] 0
   > $a[5] ?? default avoids the warning.
2. Which call removes elements in place and can insert others?
   - [x] array_splice
   - [ ] array_slice
   - [ ] array_filter
   > array_slice returns a copy of a part.
3. What does `usort($a, fn($x, $y) => $y <=> $x)` do?
   - [x] Sorts $a from high to low
   - [ ] Sorts from low to high
   - [ ] Returns a sorted copy
   > Swapping the operands reverses the order.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).

```php starter
<?php
$players = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $score] = explode(" ", trim($line));
    $players[] = [$name, (int) $score];
}
// your code here
```

```php solution
<?php
$players = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $score] = explode(" ", trim($line));
    $players[] = [$name, (int) $score];
}
usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
$rank = 0;
foreach ($players as $i => [$name, $score]) {
    if ($i === 0 || $score !== $players[$i - 1][1]) {
        $rank = $i + 1;
    }
    echo "$rank. $name $score\n";
}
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
**Theory.** Arrays compared with `<=>` are compared element by element, so `[$b[1], $a[0]] <=> [$a[1], $b[0]]` sorts by score (reversed, because `$b` comes first) and then by name. A rank changes only when the score changes, and then it jumps to the position `$i + 1`, which skips the shared places. `usort` renumbers the keys, so `$i` is the position.

**Practice.** `foreach ($players as $i => [$name, $score])` unpacks each pair right in the loop header.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.

```php starter
<?php
$nums = array_map('intval', explode(" ", trim(readline())));
$k = (int) readline();
// your code here
```

```php solution
<?php
$nums = array_map('intval', explode(" ", trim(readline())));
$k = (int) readline();
$n = count($nums);
$shift = $k % $n;
$rotated = array_merge(array_slice($nums, $shift), array_slice($nums, 0, $shift));
echo implode(" ", $rotated), "\n";
if ($n < 3) {
    echo "too short\n";
} else {
    $window = $nums[0] + $nums[1] + $nums[2];
    $best = $window;
    for ($i = 3; $i < $n; $i++) {
        $window += $nums[$i] - $nums[$i - 3];
        $best = max($best, $window);
    }
    echo "$best\n";
}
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
**Theory.** `$k % $n` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. `array_slice` returns copies, so `array_merge` of the tail and the head builds the rotated list and leaves `$nums` unchanged. The sliding window adds the new number and removes the one that left, so each step is O(1).

**Practice.** Starting `$best` from the first window, not from 0, handles lists of only negative numbers.
<!-- /task -->
