---
title: Exam: Files and paths
---

<!-- quiz -->
1. What does mode `"w"` in `fopen($path, "w")` do to an existing file?
   - [x] Empties it before writing
   - [ ] Appends to it
   - [ ] Refuses to open it
   > Use "a" to append.
2. What does `file($path, FILE_IGNORE_NEW_LINES)` return?
   - [x] An array of lines without newlines
   - [ ] One string
   - [ ] A handle
   > Without the flag each line keeps its newline.
3. Why use `fgetcsv` instead of `explode(",", $line)`?
   - [x] It handles quoted fields that contain commas
   - [ ] It is shorter
   - [ ] explode cannot split
   > fputcsv writes them correctly too.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.

```php starter
<?php
const PATH = "notes.txt";
$notes = [];
while (($line = fgets(STDIN)) !== false) {
}
// your code here
```

```php solution
<?php
const PATH = "notes.txt";
$notes = [];
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    if ($text !== "") {
        $notes[] = sprintf("%d. %s\n", count($notes) + 1, $text);
    }
}
file_put_contents(PATH, implode("", $notes));
file_put_contents(PATH, "(" . count($notes) . " notes)\n", FILE_APPEND);
echo file_get_contents(PATH);
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** `file_put_contents` creates or replaces the file; with `FILE_APPEND` it opens the existing file, adds to its end and closes it. Each call opens and closes the file itself, so nothing is left half-written. Reading it back with `file_get_contents` proves what was actually stored.

**Practice.** Each note already ends with `\n`, so `implode("", …)` joins them without adding separators.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with `fgetcsv`, skipping the header. A row must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```php starter
<?php
file_put_contents("temps.csv", stream_get_contents(STDIN));
$temps = [];
$bad = 0;
// your code here
echo "bad lines: $bad\n";
```

```php solution
<?php
file_put_contents("temps.csv", stream_get_contents(STDIN));
$temps = [];
$bad = 0;
$in = fopen("temps.csv", "r");
try {
    fgetcsv($in, escape: "");
    while (($row = fgetcsv($in, escape: "")) !== false) {
        if (count($row) !== 2 || !is_numeric($row[1])) {
            $bad++;
            continue;
        }
        $temps[$row[0]][] = (float) $row[1];
    }
} finally {
    fclose($in);
}
ksort($temps, SORT_STRING);
foreach ($temps as $city => $values) {
    printf("%s avg %.1f\n", $city, array_sum($values) / count($values));
}
echo "bad lines: $bad\n";
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `fgetcsv` returns one row as an array, so `count($row) !== 2` catches rows with too few or too many fields; the first call simply skips the header. `$temps[$city][] = …` groups the readings per city, creating the inner array on first use. `fclose` in `finally` releases the handle even if processing fails.

**Practice.** `ksort` sorts the cities while keeping each city with its readings.
<!-- /task -->
