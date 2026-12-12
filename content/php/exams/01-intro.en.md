---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which line prints `Hi` and a newline in PHP?
   - [x] `echo "Hi\n";`
   - [ ] `echo 'Hi\n';`
   - [ ] `console.log("Hi");`
   > Single quotes print \n as two characters.
2. What does every PHP code file start with?
   - [x] `<?php`
   - [ ] `#!php`
   - [ ] `<script>`
   > Text outside the tag is output as it is.
3. A script prints two lines, then throws an uncaught error. What do you see?
   - [x] The two lines, then "Fatal error: Uncaught …"
   - [ ] Only the error
   - [ ] Nothing
   > A parse error, by contrast, stops everything before it runs.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to PHP.` and `<name> has <n> characters.` where `n` is the name's length.

```php starter
<?php
$name = readline();
// your code here
echo $name, "\n";
```

```php solution
<?php
$name = readline();
echo "Hello, $name!\n";
echo "Welcome to PHP.\n";
echo "$name has " . strlen($name) . " characters.\n";
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to PHP.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to PHP.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to PHP.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `readline()` returns the whole line without its newline, so names with spaces stay intact. Inside double quotes `$name` is replaced by its value, but a function call such as `strlen($name)` is not, so it is joined with `.`.

**Practice.** Each `echo` ends with `\n`, because PHP never adds a newline by itself.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```php starter
<?php
$name = readline();
// your code here
echo "| $name |\n";
```

```php solution
<?php
$name = readline();
$edge = "+" . str_repeat("-", strlen($name) + 2) . "+";
echo "$edge\n";
echo "| $name |\n";
echo "$edge\n";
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
**Theory.** `str_repeat("-", n)` builds a string of one repeated piece, and `.` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

**Practice.** A variable named for what it holds (`$edge`) makes the three output lines easy to read.
<!-- /task -->
