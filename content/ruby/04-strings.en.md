---
title: Strings and text
level: beginner
minutes: 25
summary: Single and double quotes, interpolation, heredocs, string methods with ! and ?, split and join, format, mutable strings and frozen literals, and Unicode-aware text.
---

## Writing strings

Single quotes take text literally; double quotes understand escapes and `#{…}` interpolation. A **heredoc** writes multi-line text; `<<~TXT` removes the common indentation so it can follow the code. `%w[a b c]` is a short way to write an array of words.

```ruby run
user = { name: "Sari", city: "Bandung" }
items = 3
puts 'literal: #{items}\n'
puts "#{user[:name]} from #{user[:city]} has #{items} items"
total = 37_500
puts <<~TXT
  Receipt for #{user[:name]}
    Items: #{items}
  Total: Rp#{total}
TXT
p %w[rice eggs tea]
```
```output
literal: #{items}\n
Sari from Bandung has 3 items
Receipt for Sari
  Items: 3
Total: Rp37500
["rice", "eggs", "tea"]
```

## String methods

Strings come with many methods. Most return a **new** string; versions ending in `!` change the string in place, and methods ending in `?` answer yes or no. Indexing accepts negative positions and ranges: `s[0]`, `s[-1]`, `s[0, 4]`, `s[0..3]`. `split` and `join` convert between strings and arrays.

```ruby run
s = "  budi santoso  "
name = s.strip
p s.length, name.length, name.upcase, name.capitalize, name.split.map(&:capitalize).join(" ")
p name.include?("san"), name.start_with?("budi"), name.index("x"), name.index("san")
p name[0], name[-1], name[0, 4], name[5..], name.reverse, name.sub("budi", "Budi"), "-" * 5

csv = "rice,eggs,,tea"
parts = csv.split(",")
p parts, parts.reject(&:empty?).join(" | ")

word = +"kopi"   # + gives a mutable copy
word.upcase!
word << " susu"
p word
```
```output
16
12
"BUDI SANTOSO"
"Budi santoso"
"Budi Santoso"
true
true
nil
5
"b"
"o"
"budi"
"santoso"
"osotnas idub"
"Budi santoso"
"-----"
["rice", "eggs", "", "tea"]
"rice | eggs | tea"
"KOPI susu"
```

`split` with no argument splits on any run of whitespace. `map(&:capitalize)` calls `capitalize` on each element (lesson 16). The `+"kopi"` gives a string that may be changed in place; Ruby 3.4 warns when a plain string literal is mutated, and with `# frozen_string_literal: true` it raises.

## Formatting and Unicode

`format` (also `%` on a string) builds formatted text: `%d`, `%.2f`, `%5s` right-aligned, `%-5s` left-aligned, `%05d` zero-padded. `ljust`, `rjust` and `center` pad strings. Ruby strings are Unicode-aware: `length` counts characters, `bytesize` counts bytes, and `upcase` handles letters such as `é`.

```ruby run
item = "Kopi"
price = 18_500
puts format("[%-8s][%8s][%05d][%.2f]", item, item, 42, 3.14159)
puts "%s x%d = Rp%s" % [item, 3, (price * 3).to_s.reverse.scan(/\d{1,3}/).join(".").reverse]
puts item.ljust(8, ".") + "|" + item.rjust(8) + "|" + item.center(10, "*")

city = "Café Medan"
p city.length, city.bytesize, city.upcase, city[0, 4], city.chars.first(4)
```
```output
[Kopi    ][    Kopi][00042][3.14]
Kopi x3 = Rp55.500
Kopi....|    Kopi|***Kopi***
10
11
"CAFÉ MEDAN"
"Café"
["C", "a", "f", "é"]
```

Ruby has no built-in thousands separator, so the second line reverses the digits, groups them in threes and reverses back; Rails adds `number_with_delimiter` for this.

<!-- quiz -->
1. What does `puts '#{1 + 1}'` print?
   - [x] `#{1 + 1}`
   - [ ] `2`
   - [ ] An error
   > Single quotes do not interpolate.
2. What is the difference between `upcase` and `upcase!`?
   - [x] upcase! changes the string in place
   - [ ] None
   - [ ] upcase! raises on lower case
   > upcase returns a new string.
3. What does `"a,b,,c".split(",")` return?
   - [x] ["a", "b", "", "c"]
   - [ ] ["a", "b", "c"]
   - [ ] "a b c"
   > reject(&:empty?) removes the empty item.
4. What is `"Café".length`?
   - [x] 4
   - [ ] 5
   - [ ] 3
   > bytesize would be 5.
<!-- /quiz -->
