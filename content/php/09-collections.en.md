---
title: Arrays as lists
level: intermediate
minutes: 25
summary: PHP arrays as ordered lists, adding and removing with [] and array functions, slicing and splicing, sorting with sort and usort, array_map and array_filter, and the list-versus-map trap.
---

## One type for lists and maps

PHP has a single `array` type that is an **ordered map**: every element has a key and the order of insertion is kept. A list is simply an array whose keys are 0, 1, 2…. `[]` creates an array, `$a[] = x` appends, `$a[0]` reads by index, and `count($a)` gives the length. Reading an index that does not exist gives a warning and `null`, not an exception.

<!-- diagram: list-index -->

```php run
<?php
$fruits = ["apple", "mango"];
$fruits[] = "salak";
array_unshift($fruits, "durian");
echo count($fruits), ": ", implode(", ", $fruits), "\n";
echo $fruits[0], " ", $fruits[count($fruits) - 1], " ", end($fruits), "\n";

$last = array_pop($fruits);
$first = array_shift($fruits);
echo "$first $last | ", implode(", ", $fruits), "\n";
var_dump(in_array("mango", $fruits), array_search("mango", $fruits), $fruits[9] ?? "none");
```
```output
4: durian, apple, mango, salak
durian salak salak
durian salak | apple, mango
bool(true)
int(1)
string(4) "none"
```

`array_push`/`array_pop` work at the end, `array_unshift`/`array_shift` at the start (and renumber the keys). `in_array` tests membership and `array_search` returns the key or `false`. `??` reads a missing index without a warning.

## Slicing, splicing and the key trap

`array_slice($a, start, length)` returns a part without changing `$a`; `array_splice` removes or inserts **in place**. Removing an element with `unset($a[1])` leaves a gap in the keys, so the array is no longer a 0-based list; `array_values` renumbers it. `array_is_list` checks.

```php run
<?php
$nums = [10, 20, 30, 40, 50];
echo implode(",", array_slice($nums, 1, 3)), " | ", implode(",", array_slice($nums, -2)), "\n";
$removed = array_splice($nums, 1, 2, [99]);
echo implode(",", $nums), " removed ", implode(",", $removed), "\n";

unset($nums[1]);
print_r($nums);
var_dump(array_is_list($nums));
$nums = array_values($nums);
var_dump(array_is_list($nums));
echo json_encode([1, 2]), " ", json_encode([0 => 1, 2 => 2]), "\n";
```
```output
20,30,40 | 40,50
10,99,40,50 removed 20,30
Array
(
    [0] => 10
    [2] => 40
    [3] => 50
)
bool(false)
bool(true)
[1,2] {"0":1,"2":2}
```

The gap shows up when the array is turned into JSON: a list becomes `[…]`, but an array with keys 0 and 2 becomes an object `{"0":1,"2":2}`, a classic API bug.

## Sorting and transforming

`sort` and `rsort` sort a list **in place** and renumber it; `usort` takes a comparison callback, usually written with `<=>`. Since PHP 8 sorting is stable. `array_map` transforms every element, `array_filter` keeps the ones a callback accepts (and keeps their keys), and `array_sum`, `max` and `min` reduce to one value.

```php run
<?php
$scores = [70, 95, 80, 60];
sort($scores);
echo implode(" ", $scores), " | max ", max($scores), " sum ", array_sum($scores), "\n";

$players = [["ana", 80], ["budi", 95], ["cici", 80], ["dedi", 70]];
usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
foreach ($players as $i => [$name, $score]) {
    echo $i + 1, ". $name $score\n";
}

$doubled = array_map(fn($n) => $n * 2, [1, 2, 3]);
$evens = array_filter([1, 2, 3, 4, 5, 6], fn($n) => $n % 2 === 0);
echo implode(",", $doubled), " | ", json_encode($evens), " | ", json_encode(array_values($evens)), "\n";
```
```output
60 70 80 95 | max 95 sum 305
1. budi 95
2. ana 80
3. cici 80
4. dedi 70
2,4,6 | {"1":2,"3":4,"5":6} | [2,4,6]
```

Comparing arrays with `<=>` compares element by element, so `[$b[1], $a[0]] <=> [$a[1], $b[0]]` sorts by score descending and then by name ascending in one line. Note that `array_filter` kept keys 1, 3 and 5, so wrap it in `array_values` before treating the result as a list.

<!-- quiz -->
1. What does `$a[] = 5;` do?
   - [x] Appends 5 to the array
   - [ ] Replaces the array
   - [ ] Sets index 0
   > Same as array_push($a, 5).
2. After `unset($a[1])` on `[10, 20, 30]`, what are the keys?
   - [x] 0 and 2
   - [ ] 0 and 1
   - [ ] 1 and 2
   > array_values renumbers.
3. What does `sort($a)` return?
   - [x] true; it sorts $a in place
   - [ ] A sorted copy
   - [ ] null
   > Don't write $a = sort($a).
4. Does `array_filter` renumber the keys?
   - [x] No, it keeps the original keys
   - [ ] Yes
   - [ ] Only for lists
   > Use array_values afterwards for a list.
<!-- /quiz -->
