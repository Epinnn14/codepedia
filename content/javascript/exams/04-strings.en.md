---
title: Exam: Strings and text
---

<!-- quiz -->
1. What is `"script".slice(-3)`?
   - [ ] `"scr"`
   - [x] `"ipt"`
   - [ ] `"t"`
   > Negative positions count from the end.
2. After `let s = "a"; s.toUpperCase();`, what is `s`?
   - [ ] `"A"`
   - [x] `"a"`
   - [ ] `undefined`
   > Strings are immutable; assign the result: `s = s.toUpperCase()`.
3. What does `"a,b,,c".split(",")` return?
   - [ ] `['a', 'b', 'c']`
   - [x] `['a', 'b', '', 'c']`
   - [ ] `"abc"`
   > Empty pieces between separators are kept.
4. How do you reverse a string?
   - [ ] `s.reverse()`
   - [x] `[...s].reverse().join("")`
   - [ ] `s.slice(-1)`
   > Strings have no `reverse`; spread into an array, reverse, and join.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name in any mix of upper and lower case, single spaces between the words. Print the name with each word capitalised, then the initials in upper case.

```text
input: budi SANTOSO     output: Budi Santoso
                                BS
```

```javascript starter
const name = prompt();
// your code here
```

```javascript solution
const words = prompt().split(" ");
console.log(words.map((w) => w[0].toUpperCase() + w.slice(1).toLowerCase()).join(" "));
console.log(words.map((w) => w[0].toUpperCase()).join(""));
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
**Theory.** `split(" ")` gives the words; `w[0]` is the first character and `w.slice(1)` the rest; `map` transforms each word and `join` puts them back together.

**Practice.** Lower-case the rest (`slice(1).toLowerCase()`), otherwise `SANTOSO` stays shouty. Chaining `map` and `join` avoids a manual loop and an accumulator.
<!-- /task -->

<!-- task -->
## Palindrome

Read a line and print `YES` if it reads the same backwards when you ignore spaces and upper/lower case, otherwise `NO`.

```javascript starter
const text = prompt();
// your code here
```

```javascript solution
const cleaned = prompt().replaceAll(" ", "").toLowerCase();
const reversed = [...cleaned].reverse().join("");
console.log(cleaned === reversed ? "YES" : "NO");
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
**Theory.** Strings have no `reverse` method, but arrays do: spread the string into characters, reverse, and `join("")`. `toLowerCase` makes the comparison ignore case.

**Practice.** Remove spaces before comparing: reversed, "Never odd or even" puts its spaces elsewhere ("neve ro ddo reven"). `replaceAll(" ", "")` (or `split(" ").join("")`) does it.
<!-- /task -->
