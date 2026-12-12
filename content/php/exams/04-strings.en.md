---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `"Total: {$order['total']}"` do?
   - [x] Inserts the value of $order['total']
   - [ ] Prints the braces
   - [ ] A syntax error
   > Braces mark the expression in double quotes.
2. Which function counts characters in "Café" as 4?
   - [x] mb_strlen
   - [ ] strlen
   - [ ] count
   > strlen counts bytes: 5.
3. What does `implode("-", ["a", "b", "c"])` return?
   - [x] "a-b-c"
   - [ ] ["a-", "b-", "c-"]
   - [ ] "abc"
   > explode splits it back.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```php starter
<?php
$name = readline();
$words = preg_split('/ +/', trim($name));
// your code here
```

```php solution
<?php
$name = readline();
$words = preg_split('/ +/', trim($name));
$titled = array_map(fn($w) => ucfirst(strtolower($w)), $words);
$initials = array_map(fn($w) => strtoupper($w[0]) . ".", $words);
echo implode(" ", $titled), "\n";
echo implode("", $initials), "\n";
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Theory.** `preg_split('/ +/', …)` splits on runs of spaces, so several spaces never produce empty words, and `trim` removes the spaces at both ends first. `ucfirst(strtolower($w))` lowers everything and then raises the first letter; `ucwords` alone would leave `NURHALIZA` in capitals.

**Practice.** Two `array_map` calls describe the two outputs directly, and `implode` joins each list once.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    // your code here
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $kept = strtolower(preg_replace('/[^a-z0-9]/i', '', $line));
    echo $kept === strrev($kept) ? "yes" : "no", "\n";
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Theory.** `preg_replace('/[^a-z0-9]/i', '', $line)` removes every character that is not a letter or digit (the `i` flag ignores case), including the newline from `fgets`. After `strtolower`, comparing the text with `strrev` of itself answers the question in one expression.

**Practice.** Compare strings with `===`: with `==`, two numeric strings such as `"12321"` and `"012321"` would be compared as numbers.
<!-- /task -->
