---
title: Exam: Strings and text
---

<!-- quiz -->
1. What is `"python"[1:4]`?
   - [ ] `"pyt"`
   - [x] `"yth"`
   - [ ] `"ytho"`
   > Slices start at the first index and stop before the second: indexes 1, 2 and 3.
2. What happens with `s = "cat"; s[0] = "b"`?
   - [ ] `s` becomes `"bat"`
   - [x] A `TypeError`: strings cannot be changed
   - [ ] A new character is inserted
   > Strings are immutable. Build a new one instead: `"b" + s[1:]`.
3. What does `"a,b,,c".split(",")` return?
   - [ ] `['a', 'b', 'c']`
   - [x] `['a', 'b', '', 'c']`
   - [ ] `"abc"`
   > With a separator, `split` keeps empty pieces between two separators. Without an argument it splits on runs of whitespace and drops empty pieces.
4. Which call joins `["a", "b", "c"]` into `"a-b-c"`?
   - [ ] `["a", "b", "c"].join("-")`
   - [x] `"-".join(["a", "b", "c"])`
   - [ ] `join("-", ["a", "b", "c"])`
   > `join` is a method of the separator string and takes the list.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name in any mix of upper and lower case, with single spaces between the words. Print the name with each word capitalised on the first line, and the initials in upper case on the second.

```text
input: budi SANTOSO     output: Budi Santoso
                                BS
```

```python starter
name = input()
# your code here
```

```python solution
name = input()
words = name.split()
print(" ".join(w.capitalize() for w in words))
print("".join(w[0].upper() for w in words))
```

```tests
in:
budi SANTOSO
out:
Budi Santoso
BS
---
in:
ada lovelace
out:
Ada Lovelace
AL
---
in:
guido van rossum
out:
Guido Van Rossum
GVR
---
in:
X
out:
X
X
```

<!-- explain -->
**Theory.** `split()` breaks text into words, `capitalize()` gives one capital letter followed by lower case, and `"sep".join(items)` puts pieces back together. Indexing `w[0]` takes the first character.

**Practice.** `name.title()` is tempting but also capitalises letters after apostrophes (`o'neil` → `O'Neil`) and does not lower the rest in every case you might expect; splitting into words keeps you in control. Generator expressions inside `join` avoid building temporary lists by hand.
<!-- /task -->

<!-- task -->
## Palindrome

Read a line of text and print `YES` if it reads the same backwards when you ignore spaces and upper/lower case, otherwise `NO`.

```text
input: Never odd or even     output: YES
```

```python starter
text = input()
# your code here
```

```python solution
text = input()
cleaned = text.replace(" ", "").lower()
print("YES" if cleaned == cleaned[::-1] else "NO")
```

```tests
in:
Never odd or even
out:
YES
---
in:
kasur rusak
out:
YES
---
in:
codepedia
out:
NO
---
in:
A
out:
YES
---
in:
ab ba c
out:
NO
```

<!-- explain -->
**Theory.** `[::-1]` is a slice with step -1: it walks the string backwards and builds a reversed copy. `lower()` makes the comparison ignore case.

**Practice.** Clean the text first, then compare it with its reverse. Forgetting to remove spaces makes "Never odd or even" fail: reversed, its spaces land in different places ("neve ro ddo reven").
<!-- /task -->
