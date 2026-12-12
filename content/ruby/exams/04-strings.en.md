---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `"abc".upcase!` return when the string is already upper case, like `"ABC".upcase!`?
   - [x] nil, because nothing changed
   - [ ] "ABC"
   - [ ] An error
   > Do not chain bang methods for that reason.
2. What does `"a  b".split` return?
   - [x] ["a", "b"]
   - [ ] ["a", "", "b"]
   - [ ] "a b"
   > With no argument it splits on runs of whitespace.
3. What is `"budi".capitalize`?
   - [x] "Budi"
   - [ ] "BUDI"
   - [ ] "budI"
   > It also lowers the rest: "bUDI".capitalize is "Budi".
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```ruby starter
words = gets.split
# your code here
```

```ruby solution
words = gets.split
puts words.map(&:capitalize).join(" ")
puts words.map { |w| "#{w[0].upcase}." }.join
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
**Theory.** `split` with no argument ignores leading, trailing and repeated spaces, so there are never empty words. `capitalize` upper-cases the first letter and lower-cases the rest, which turns `NURHALIZA` into `Nurhaliza`.

**Practice.** Two `map` calls describe the two outputs directly; `join` without an argument puts nothing between the initials.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```ruby starter
while (line = gets)
  # your code here
end
```

```ruby solution
while (line = gets)
  kept = line.downcase.gsub(/[^a-z0-9]/, "")
  puts kept == kept.reverse ? "yes" : "no"
end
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
**Theory.** `gsub(/[^a-z0-9]/, "")` removes every character that is not a lower-case letter or digit after `downcase`, including the newline from `gets`. Comparing the text with its `reverse` answers the question in one expression.

**Practice.** `==` on strings compares their contents, so no special method is needed.
<!-- /task -->
