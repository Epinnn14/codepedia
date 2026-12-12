---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which line prints `Hi` followed by a newline?
   - [x] `puts "Hi"`
   - [ ] `print "Hi"`
   - [ ] `echo "Hi"`
   > print does not add a newline.
2. What does `"#{1 + 2}"` evaluate to?
   - [x] "3"
   - [ ] "#{1 + 2}"
   - [ ] 3 as an Integer
   > Interpolation always produces a String.
3. A program prints two lines, then raises an exception nobody rescues. What do you see?
   - [x] The two lines, then the error message and class
   - [ ] Only the error
   - [ ] Nothing
   > A syntax error, by contrast, stops everything before it runs.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to Ruby.` and `<name> has <n> characters.` where `n` is the name's length.

```ruby starter
name = gets.chomp
# your code here
puts name
```

```ruby solution
name = gets.chomp
puts "Hello, #{name}!"
puts "Welcome to Ruby."
puts "#{name} has #{name.length} characters."
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Ruby.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Ruby.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to Ruby.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `gets` returns the whole line including the newline, and `chomp` removes it, so names with spaces stay intact and the length is right. Interpolation evaluates any expression inside `#{ }`, including a method call such as `name.length`.

**Practice.** `puts` adds the newline, so no `\n` is needed.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```ruby starter
name = gets.chomp
# your code here
puts "| #{name} |"
```

```ruby solution
name = gets.chomp
edge = "+#{'-' * (name.length + 2)}+"
puts edge, "| #{name} |", edge
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** `'-' * n` repeats a string n times, and interpolation builds the edge in one expression. Building it once and printing it twice keeps the top and bottom identical.

**Practice.** `puts` with several arguments prints each on its own line.
<!-- /task -->
