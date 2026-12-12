---
title: Files and paths
level: intermediate
minutes: 25
summary: Reading and writing whole files, File.open with a block that closes the file, reading line by line with each_line and foreach, appending, CSV and JSON files, and checking paths with File and Dir.
---

## Whole files

`File.write(path, text)` creates or replaces a file and returns the number of bytes; with `mode: "a"` it appends. `File.read(path)` returns the whole text and `File.readlines(path, chomp: true)` an array of lines. `File.exist?`, `File.size` and `File.delete` check, measure and remove. A missing file raises `Errno::ENOENT`.

```ruby run
path = "notes.txt"
bytes = File.write(path, "buy rice\ncall Budi\n")
File.write(path, "pay bill\n", mode: "a")
puts "wrote #{bytes} bytes, now #{File.size(path)}"
print File.read(path)
lines = File.readlines(path, chomp: true)
p lines.size, lines.last, File.exist?(path), File.exist?("nothing.txt")
File.delete(path)
p File.exist?(path)
File.read("nothing.txt")
```
```output
wrote 19 bytes, now 28
buy rice
call Budi
pay bill
3
"pay bill"
true
false
false
main.rb:10:in 'IO.read': No such file or directory @ rb_sysopen - nothing.txt (Errno::ENOENT)
main.rb:10:in '<main>'
```

## File.open with a block

`File.open(path, mode) { |f| … }` opens a file, passes it to the block, and **closes it when the block ends**, even if the block raises. Modes are `"r"` (read), `"w"` (write, truncating), `"a"` (append). Inside, `f.puts`, `f.write` and `f.each_line` work like on standard input and output. `File.foreach(path)` reads one line at a time, so memory stays small for big files.

```ruby run
File.write("log.txt", "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n")

def count_errors(path) = File.foreach(path).count { |line| line.start_with?("ERROR") }

puts "#{count_errors('log.txt')} errors"
File.open("summary.txt", "w") do |f|
  f.puts "checked log.txt"
  f.printf("%d errors\n", count_errors("log.txt"))
end # closed here
print File.read("summary.txt")
File.open("log.txt") { |f| p f.gets, f.readline.chomp, f.each_line.count }
```
```output
2 errors
checked log.txt
2 errors
"INFO start\n"
"ERROR disk full"
2
```

## CSV and JSON files

The `csv` library reads and writes CSV correctly, including quoted fields with commas; `CSV.foreach(path, headers: true)` yields each row as a `CSV::Row` you can index by column name. The `json` library turns hashes and arrays into JSON text with `JSON.generate` or `JSON.pretty_generate`, and back with `JSON.parse` (`symbolize_names: true` gives symbol keys).

```ruby run
require "csv"
require "json"

CSV.open("cities.csv", "w") do |csv|
  csv << ["city", "note"]
  csv << ["Jakarta", "hot, humid"]
  csv << ["Bandung", 'says "cool"']
end
print File.read("cities.csv")
CSV.foreach("cities.csv", headers: true) { |row| puts "#{row['city']} -> #{row['note']}" }

File.write("tasks.json", JSON.pretty_generate([{ id: 1, title: "Buy rice", done: false }]))
tasks = JSON.parse(File.read("tasks.json"), symbolize_names: true)
p tasks.first[:title], tasks.first[:done]
p Dir.glob("*.{csv,json}").sort, File.extname("tasks.json"), File.basename("/data/tasks.json", ".json")
```
```output
city,note
Jakarta,"hot, humid"
Bandung,"says ""cool"""
Jakarta -> hot, humid
Bandung -> says "cool"
"Buy rice"
false
["cities.csv", "tasks.json"]
".json"
"tasks"
```

<!-- quiz -->
1. What happens to the file in `File.open(p, "w") { |f| … }` when the block ends?
   - [x] It is closed, even after an exception
   - [ ] It stays open
   - [ ] It is deleted
   > That is why the block form is preferred.
2. How do you append text with File.write?
   - [x] `File.write(p, text, mode: "a")`
   - [ ] `File.write(p, text)`
   - [ ] `File.append(p)`
   > Without the mode the file is replaced.
3. What does reading a missing file raise?
   - [x] Errno::ENOENT
   - [ ] KeyError
   - [ ] Nothing, it returns nil
   > File.exist? checks first.
4. Why read a large file with `File.foreach`?
   - [x] It reads one line at a time
   - [ ] It is required for text
   - [ ] It parses CSV
   > File.read loads everything.
<!-- /quiz -->
