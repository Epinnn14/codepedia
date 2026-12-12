---
title: Files and paths
level: intermediate
minutes: 25
summary: Reading and writing whole files, reading line by line with fopen and fgets, appending, CSV with fgetcsv and fputcsv, JSON files, checking paths, and closing handles in finally.
---

## Whole files

`file_put_contents($path, $text)` creates or replaces a file and returns the number of bytes written; with the `FILE_APPEND` flag it adds to the end. `file_get_contents($path)` reads it all into a string, and `file($path, FILE_IGNORE_NEW_LINES)` returns an array of lines. These are the simplest choice for small files. `file_exists`, `is_file`, `filesize` and `unlink` check, measure and delete.

```php run
<?php
$path = "notes.txt";
$bytes = file_put_contents($path, "buy rice\ncall Budi\n");
file_put_contents($path, "pay bill\n", FILE_APPEND);
echo "wrote $bytes bytes, now ", filesize($path), "\n";
echo file_get_contents($path);
$lines = file($path, FILE_IGNORE_NEW_LINES);
echo count($lines), " lines, last: ", end($lines), "\n";
var_dump(file_exists($path), file_exists("nothing.txt"));
unlink($path);
var_dump(file_exists($path));
```
```output
wrote 19 bytes, now 28
buy rice
call Budi
pay bill
3 lines, last: pay bill
bool(true)
bool(false)
bool(false)
```

## Line by line with handles

For large files, open a **handle** with `fopen($path, $mode)` (`"r"` read, `"w"` write and truncate, `"a"` append) and read one line at a time with `fgets`, so memory use stays small. A handle must be closed with `fclose`; putting it in `finally` makes sure it happens even when processing throws. `fopen` returns `false` (with a warning) when it fails.

```php run
<?php
file_put_contents("log.txt", "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n");

function countErrors(string $path): int
{
    $handle = fopen($path, "r");
    if ($handle === false) {
        throw new RuntimeException("cannot open $path");
    }
    try {
        $errors = 0;
        while (($line = fgets($handle)) !== false) {
            if (str_starts_with($line, "ERROR")) {
                $errors++;
            }
        }
        return $errors;
    } finally {
        fclose($handle);
    }
}

echo countErrors("log.txt"), " errors\n";
$out = fopen("summary.txt", "w");
fwrite($out, "checked log.txt\n");
fprintf($out, "%d errors\n", countErrors("log.txt"));
fclose($out);
echo file_get_contents("summary.txt");
```
```output
2 errors
checked log.txt
2 errors
```

## CSV and JSON files

`fgetcsv` reads one CSV row into an array, handling quoted fields with commas inside; `fputcsv` writes a row with the quoting done for you. For structured data, `json_encode($data, JSON_PRETTY_PRINT)` and `json_decode($text, true)` turn arrays into JSON text and back. Never build CSV or JSON by joining strings by hand when the data can contain commas or quotes.

```php run
<?php
$rows = [["city", "note"], ["Jakarta", "hot, humid"], ["Bandung", 'says "cool"']];
$out = fopen("cities.csv", "w");
foreach ($rows as $row) {
    fputcsv($out, $row, escape: "");
}
fclose($out);
echo file_get_contents("cities.csv");

$in = fopen("cities.csv", "r");
$header = fgetcsv($in, escape: "");
while (($row = fgetcsv($in, escape: "")) !== false) {
    $record = array_combine($header, $row);
    echo "{$record['city']} -> {$record['note']}\n";
}
fclose($in);

file_put_contents("tasks.json", json_encode([["id" => 1, "title" => "Buy rice", "done" => false]], JSON_PRETTY_PRINT));
$tasks = json_decode(file_get_contents("tasks.json"), true);
echo $tasks[0]["title"], " ", var_export($tasks[0]["done"], true), "\n";
```
```output
city,note
Jakarta,"hot, humid"
Bandung,"says ""cool"""
Jakarta -> hot, humid
Bandung -> says "cool"
Buy rice false
```

`array_combine($header, $row)` pairs header names with values, so the code reads `$record['city']` instead of `$row[0]`. Passing `escape: ""` turns off PHP's old non-standard backslash escaping, which newer PHP versions recommend.

<!-- quiz -->
1. How do you add text to the end of an existing file in one call?
   - [x] `file_put_contents($p, $t, FILE_APPEND)`
   - [ ] `file_put_contents($p, $t)`
   - [ ] `fopen($p, "w")`
   > Mode "w" truncates the file.
2. Why read a large file with `fgets` instead of `file_get_contents`?
   - [x] Only one line is in memory at a time
   - [ ] It is required for text
   - [ ] fgets parses CSV
   > file_get_contents loads everything.
3. Why put `fclose` in `finally`?
   - [x] The handle is closed even if processing throws
   - [ ] It is faster
   - [ ] PHP requires it
   > finally always runs.
4. How should you write a CSV field that contains a comma?
   - [x] Use fputcsv, which quotes it
   - [ ] Join with implode(",")
   - [ ] Remove the comma
   > fgetcsv reads it back correctly.
<!-- /quiz -->
