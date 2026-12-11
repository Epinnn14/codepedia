---
title: Exam: Loops
---

<!-- quiz -->
1. How many times does `for (let i = 10; i > 0; i -= 3)` run?
   - [ ] 3
   - [x] 4
   - [ ] 10
   > i is 10, 7, 4, 1.
2. What does `continue` do?
   - [ ] Leaves the loop
   - [x] Skips to the next round
   - [ ] Restarts the loop from the beginning
   > `break` leaves the loop.
3. What does `for (const [i, x] of arr.entries())` give you?
   - [x] Index and element
   - [ ] Key and value of an object
   - [ ] Two elements at a time
   > `entries()` yields `[index, value]` pairs.
<!-- /quiz -->

<!-- task -->
## FizzBuzz range

The input holds two whole numbers `from to`. For each number in that range (inclusive, counting up), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. If `from` is greater than `to`, print nothing.

```typescript starter
const [from, to] = (prompt() ?? "").split(" ").map(Number);
// your code here
```

```typescript solution
const [from, to] = (prompt() ?? "").split(" ").map(Number);
for (let n = from; n <= to; n++) {
  if (n % 15 === 0) console.log("FizzBuzz");
  else if (n % 3 === 0) console.log("Fizz");
  else if (n % 5 === 0) console.log("Buzz");
  else console.log(n);
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Theory.** A counting `for` loop whose condition is false at the start runs zero times, which handles `from > to` without an extra `if`.

**Practice.** Test 15 before 3 and 5, since a multiple of 15 is also a multiple of both. Negative numbers and 0 work too: `0 % 15` is `0`.
<!-- /task -->

<!-- task -->
## First repeated word

Read words separated by spaces across all lines. Print the first word (case-insensitive, printed in lower case) that appears a second time, together with the position (1-based) of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.

```typescript starter
const seen = new Set<string>();
let position = 0;
let answer: string | null = null;
let line: string | null;
// your code here
console.log(answer ?? "no repeats");
```

```typescript solution
const seen = new Set<string>();
let position = 0;
let answer: string | null = null;
let line: string | null;
reading: while ((line = prompt()) !== null) {
  for (const raw of line.split(" ")) {
    if (raw === "") continue;
    position++;
    const word = raw.toLowerCase();
    if (seen.has(word)) {
      answer = `${word} at ${position}`;
      break reading;
    }
    seen.add(word);
  }
}
console.log(answer ?? "no repeats");
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Theory.** A label on the outer `while` lets `break reading` leave both loops at once. A `Set` answers "seen before?" in constant time.

**Practice.** Count positions across lines, skip empty strings from repeated spaces, and compare in lower case. Stopping at the first repeat avoids reading the rest of the input.
<!-- /task -->
