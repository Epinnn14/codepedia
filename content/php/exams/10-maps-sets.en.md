---
title: Exam: Associative arrays and sets
---

<!-- quiz -->
1. What does `isset($m["k"])` return for a missing key?
   - [x] false, without a warning
   - [ ] A warning
   - [ ] null
   > It is also false when the value is null.
2. What happens to the key `"5"` in `["5" => "x"]`?
   - [x] It becomes the int 5
   - [ ] It stays a string
   - [ ] It is an error
   > Canonical numeric strings become ints.
3. What does `ksort($m)` do?
   - [x] Sorts by key, keeping each key with its value
   - [ ] Sorts values and drops keys
   - [ ] Returns a sorted copy
   > asort sorts by value.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.

```php starter
<?php
$text = stream_get_contents(STDIN);
$counts = [];
// your code here
```

```php solution
<?php
$text = stream_get_contents(STDIN);
$counts = [];
preg_match_all('/[a-z]+/', strtolower($text), $matches);
foreach ($matches[0] as $word) {
    $counts[$word] = ($counts[$word] ?? 0) + 1;
}
uksort($counts, fn($a, $b) => [$counts[$b], $a] <=> [$counts[$a], $b]);
foreach (array_slice($counts, 0, 3, true) as $word => $n) {
    echo "$word $n\n";
}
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
**Theory.** `preg_match_all('/[a-z]+/', …)` finds every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `($counts[$word] ?? 0) + 1` counts without a missing-key warning. `uksort` sorts the keys with a callback that can look up the counts, ordering by count (reversed) and then by word, and keeps each key with its count.

**Practice.** `array_slice(…, 0, 3, true)` keeps the string keys while taking the first three.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use arrays keyed by name as sets.

```php starter
<?php
function readSet(): array
{
    $names = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    return array_fill_keys($names, true);
}

$a = readSet();
$b = readSet();
// your code here
```

```php solution
<?php
function readSet(): array
{
    $names = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    return array_fill_keys($names, true);
}

function show(array $set): string
{
    $names = array_map('strval', array_keys($set));
    sort($names);
    return $names === [] ? "-" : implode(", ", $names);
}

$a = readSet();
$b = readSet();
echo "both: ", show(array_intersect_key($a, $b)), "\n";
echo "only A: ", show(array_diff_key($a, $b)), "\n";
echo "only B: ", show(array_diff_key($b, $a)), "\n";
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
**Theory.** `array_fill_keys($names, true)` turns a list into a set: keys are unique, so repeated names collapse. `array_intersect_key` keeps keys present in both arrays and `array_diff_key` keeps keys missing from the second, so set operations work directly on the keys. `(string) fgets(STDIN)` turns a missing line (`false`) into an empty string.

**Practice.** One `show` helper handles sorting, joining and the `-` case for all three lines.
<!-- /task -->
