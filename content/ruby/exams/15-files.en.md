---
title: Exam: Files and paths
---

<!-- quiz -->
1. What does `File.open(p, "w") { |f| … }` do with an existing file?
   - [x] Empties it, and closes it when the block ends
   - [ ] Appends to it
   - [ ] Refuses to open it
   > Mode "a" appends.
2. What does `File.readlines(p, chomp: true)` return?
   - [x] An array of lines without newlines
   - [ ] One string
   - [ ] A File object
   > Without chomp each line keeps its newline.
3. Why use the csv library instead of `line.split(",")`?
   - [x] It handles quoted fields that contain commas
   - [ ] It is shorter
   - [ ] split cannot split
   > It writes them correctly too.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after stripping spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.

```ruby starter
PATH = "notes.txt"
notes = $stdin.each_line.map(&:strip).reject(&:empty?)
# your code here
```

```ruby solution
PATH = "notes.txt"
notes = $stdin.each_line.map(&:strip).reject(&:empty?)
File.open(PATH, "w") do |f|
  notes.each.with_index(1) { |text, n| f.puts "#{n}. #{text}" }
end
File.write(PATH, "(#{notes.size} notes)\n", mode: "a")
print File.read(PATH)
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
**Theory.** `File.open` with a block closes the file when the block ends, so everything is flushed before the next step reads it. `File.write(…, mode: "a")` opens the existing file, appends and closes it. Reading it back with `File.read` shows what was actually stored.

**Practice.** `print` (not `puts`) prints the file exactly, because its last line already ends with a newline.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with the `csv` library, skipping the header. A row must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```ruby starter
require "csv"

File.write("temps.csv", $stdin.read)
temps = Hash.new { |h, k| h[k] = [] }
bad = 0
# your code here
puts "bad lines: #{bad}"
```

```ruby solution
require "csv"

File.write("temps.csv", $stdin.read)
temps = Hash.new { |h, k| h[k] = [] }
bad = 0
CSV.foreach("temps.csv").drop(1).each do |row|
  value = row.size == 2 ? Float(row[1], exception: false) : nil
  if value.nil?
    bad += 1
  else
    temps[row[0]] << value
  end
end
temps.sort.each { |city, values| puts format("%s avg %.1f", city, values.sum / values.size) }
puts "bad lines: #{bad}"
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
**Theory.** `CSV.foreach` parses each row into an array of fields, so `row.size == 2` catches rows with too few or too many fields, and `Float(…, exception: false)` rejects non-numbers. `Hash.new { |h, k| h[k] = [] }` creates a fresh array for each new city, so readings are grouped without a separate check.

**Practice.** `drop(1)` skips the header row; `sort` orders the cities by name.
<!-- /task -->
