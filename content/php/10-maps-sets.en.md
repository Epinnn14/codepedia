---
title: Associative arrays and sets
level: intermediate
minutes: 25
summary: Associative arrays as maps, adding, reading safely and deleting keys, looping with keys, counting with array_count_values, sorting by key or value, and sets built from array keys.
---

## Arrays with string keys

The same `array` type is PHP's map: `['tea' => 5000]`. Keys are strings or ints (a numeric string key such as `"7"` becomes the int `7`). `$m[$key] = $v` adds or replaces, `isset($m[$key])` is true when the key exists and the value is not `null`, `array_key_exists` is true even for `null`, and `unset` deletes. Insertion order is kept, which makes output predictable.

<!-- diagram: hash-buckets -->

```php run
<?php
$ages = ['Sari' => 21, 'Budi' => 25];
$ages['Cici'] = 19;
$ages['Sari']++;
$ages['Dedi'] = null;
var_dump(isset($ages['Dedi']), array_key_exists('Dedi', $ages), $ages['Eka'] ?? -1);
unset($ages['Dedi']);
foreach ($ages as $name => $age) {
    echo "$name is $age\n";
}
echo implode(",", array_keys($ages)), " | ", array_sum($ages), "\n";
var_dump(array_keys(["7" => 'a', "07" => 'b']));
```
```output
bool(false)
bool(true)
int(-1)
Sari is 22
Budi is 25
Cici is 19
Sari,Budi,Cici | 66
array(2) {
  [0]=>
  int(7)
  [1]=>
  string(2) "07"
}
```

The last line shows the key rule: `"7"` became the int `7`, while `"07"` is not a canonical number and stays a string.

## Counting and grouping

Counting with a map is a two-step pattern: read the current count with `?? 0`, add one, store it. `array_count_values` does it in one call for a list of strings or ints. For grouping, append to `$groups[$key][]`, which creates the inner array the first time.

```php run
<?php
$text = "the cat and the hat the end";
$counts = [];
foreach (explode(" ", $text) as $word) {
    $counts[$word] = ($counts[$word] ?? 0) + 1;
}
arsort($counts);
print_r(array_slice($counts, 0, 2, true));
print_r(array_count_values(["a", "b", "a"]));

$orders = [["ana", "paid"], ["budi", "cancelled"], ["cici", "paid"]];
$byStatus = [];
foreach ($orders as [$customer, $status]) {
    $byStatus[$status][] = $customer;
}
ksort($byStatus);
echo json_encode($byStatus), "\n";
```
```output
Array
(
    [the] => 3
    [cat] => 1
)
Array
(
    [a] => 2
    [b] => 1
)
{"cancelled":["budi"],"paid":["ana","cici"]}
```

`asort`/`arsort` sort by value and `ksort`/`krsort` by key, all **keeping** the key-value pairs together (plain `sort` would throw the keys away). `uasort` and `uksort` take a callback.

## Sets

PHP has no separate set type. The usual set is an array whose **keys** are the members: adding is `$set[$x] = true`, membership is `isset($set[$x])` (fast, unlike `in_array`, which scans). For lists of values, `array_unique`, `array_intersect`, `array_diff` and `array_merge` give the set operations.

```php run
<?php
$seen = [];
foreach (["ana", "budi", "ana", "cici", "budi"] as $name) {
    if (isset($seen[$name])) {
        echo "repeat: $name\n";
        continue;
    }
    $seen[$name] = true;
}
echo implode(",", array_keys($seen)), "\n";

$a = ["ana", "budi", "cici"];
$b = ["cici", "dedi", "ana"];
$both = array_values(array_intersect($a, $b));
$onlyA = array_values(array_diff($a, $b));
$all = array_values(array_unique(array_merge($a, $b)));
sort($both);
sort($all);
echo implode(",", $both), " | ", implode(",", $onlyA), " | ", implode(",", $all), "\n";
```
```output
repeat: ana
repeat: budi
ana,budi,cici
ana,cici | budi | ana,budi,cici,dedi
```

<!-- quiz -->
1. What does `isset($m["k"])` return when `$m["k"]` is null?
   - [x] false
   - [ ] true
   - [ ] null
   > array_key_exists returns true.
2. Which function sorts by value and keeps the keys?
   - [x] asort
   - [ ] sort
   - [ ] ksort
   > ksort sorts by key.
3. What does `$counts[$w] = ($counts[$w] ?? 0) + 1;` do for a new word?
   - [x] Stores 1 without a warning
   - [ ] Throws an error
   - [ ] Stores null
   > ?? supplies 0 for the missing key.
4. Why use array keys for a set instead of `in_array`?
   - [x] Key lookup is fast; in_array scans every element
   - [ ] in_array does not exist
   - [ ] Keys can repeat
   > Keys are unique, so duplicates vanish too.
<!-- /quiz -->
