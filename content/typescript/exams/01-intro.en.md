---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. What does the TypeScript compiler produce from your `.ts` file?
   - [ ] Machine code
   - [x] Plain JavaScript without the types
   - [ ] Bytecode for a TypeScript VM
   > Types are checked and then erased.
2. A type error is reported. On this page, which lines run?
   - [ ] Lines before the error
   - [x] None
   - [ ] All except the bad line
   > The check happens before running.
3. In `main.ts:3:1 - error TS2322`, what is `3`?
   - [ ] The error count
   - [x] The line number
   - [ ] The severity
   > File, line, column, then the error code.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to TypeScript.` and `<name> has <n> letters.` where `n` is the length of the name.

```typescript starter
const name: string = prompt() ?? "";
// your code here
```

```typescript solution
const name: string = prompt() ?? "";
console.log(`Hello, ${name}!`);
console.log("Welcome to TypeScript.");
console.log(`${name} has ${name.length} letters.`);
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to TypeScript.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to TypeScript.
Budi Santoso has 12 letters.
---
in:
X
out:
Hello, X!
Welcome to TypeScript.
X has 1 letters.
```

<!-- explain -->
**Theory.** `prompt()` returns `string | null`; `?? ""` turns the "no input" case into an empty string, so `name` is a plain `string` and `.length` is allowed.

**Practice.** Template literals put values into text without `+`. Output is compared line by line, so spelling and punctuation must match exactly.
<!-- /task -->

<!-- task -->
## Fix the type error

The starter does not compile: `total` is declared as `string` but holds a number. Fix the declaration so the program reads two numbers (one per line) and prints `total: <sum>`.

```typescript starter
const a = Number(prompt());
const b = Number(prompt());
// your code here
const total: string = String(a + b);
console.log(`total: ${total}`);
```

```typescript solution
const a = Number(prompt());
const b = Number(prompt());
const total: number = a + b;
console.log(`total: ${total}`);
```

```tests
in:
2
3
out:
total: 5
---
in:
10
-4
out:
total: 6
---
in:
0.5
0.25
out:
total: 0.75
```

<!-- explain -->
**Theory.** An annotation is a promise about what a name holds; the checker rejects any value that breaks it. Here the honest type of `a + b` is `number`.

**Practice.** The starter "fixes" the error with `String(...)`, which compiles; the clean fix is to declare the type that matches the value (or leave it out and let inference work).
<!-- /task -->
