---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which runtime lets you run JavaScript outside a browser?
   - [x] Node.js
   - [ ] HTML
   - [ ] CSS
   > Node.js (and Deno, Bun) run the same language on servers and in terminals.
2. What does `console.log("a" + "b", 1 + 2)` print?
   - [x] `ab 3`
   - [ ] `a b 1 2`
   - [ ] `ab3`
   > `+` joins the strings, adds the numbers, and the two arguments are separated by a space.
3. Which starts a comment that runs to the end of the line?
   - [ ] `#`
   - [x] `//`
   - [ ] `--`
   > `//` for one line, `/* … */` for several.
4. What does `` `${2 * 3} apples` `` produce?
   - [ ] `"${2 * 3} apples"`
   - [x] `"6 apples"`
   - [ ] An error
   > Template literals evaluate the expression inside `${}`.
<!-- /quiz -->

<!-- task -->
## Greeting

Read a name (one line, with `prompt()`) and print two lines:

```text
Hello, <name>!
Welcome to codepedia.
```

```javascript starter
const name = prompt();
// your code here
```

```javascript solution
const name = prompt();
console.log(`Hello, ${name}!`);
console.log("Welcome to codepedia.");
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to codepedia.
---
in:
Budi
out:
Hello, Budi!
Welcome to codepedia.
---
in:
Ada Lovelace
out:
Hello, Ada Lovelace!
Welcome to codepedia.
```

<!-- explain -->
**Theory.** On codepedia `prompt()` returns the next input line as a string. A template literal builds the exact text, and each `console.log` call prints one line.

**Practice.** `console.log("Hello,", name, "!")` adds spaces between arguments and prints `Hello, Sari !`. Build the whole line as one string. Do not pass a question to `prompt("Name?")` in an exam: it would be printed as part of your output.
<!-- /task -->

<!-- task -->
## Framed word

Read one word and print it inside a frame of `*` with one space on each side. The top and bottom lines are as long as the middle line.

```text
********
* code *
********
```

```javascript starter
const word = prompt();
// your code here
```

```javascript solution
const word = prompt();
const middle = `* ${word} *`;
const border = "*".repeat(middle.length);
console.log(border);
console.log(middle);
console.log(border);
```

```tests
in:
code
out:
********
* code *
********
---
in:
a
out:
*****
* a *
*****
---
in:
JavaScript
out:
**************
* JavaScript *
**************
```

<!-- explain -->
**Theory.** `"*".repeat(n)` builds a string of `n` stars, and `length` counts the characters of a string.

**Practice.** Build the middle line first and use its `length` for the border, so the frame always fits whatever the padding.
<!-- /task -->
