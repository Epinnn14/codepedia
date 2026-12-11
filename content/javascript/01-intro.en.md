---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What JavaScript is and where it runs, how this page runs your code, console.log, comments, and reading your first error.
---

## What JavaScript is

JavaScript is the language of the web: every browser has a JavaScript engine (V8 in Chrome and Edge, SpiderMonkey in Firefox, JavaScriptCore in Safari), and the same engines run JavaScript outside the browser in **Node.js**, **Deno** and **Bun**. It is dynamically typed, garbage collected, and runs one piece of code at a time on an **event loop**, which lesson 18 explains.

On this page your code runs in your browser's own engine, inside a Web Worker, so a slow program never freezes the page. `console.log` output is formatted the way Node.js prints it, so what you see here matches a terminal.

<!-- diagram: how-code-runs -->

## Your first program

`console.log` prints its arguments on one line, separated by spaces. Text goes in quotes: single, double, or backticks.

```javascript run
console.log("hello what can we build now?");
console.log('single quotes work too');
console.log("two", "values", 42, true);
```
```output
hello what can we build now?
single quotes work too
two values 42 true
```

Statements end with a semicolon. JavaScript inserts missing semicolons automatically in most places, but writing them yourself avoids a few surprising cases, and most style guides (and formatters such as Prettier) keep them.

## Comments

`//` starts a comment that runs to the end of the line; `/* … */` can span several lines. Comments are for people: explain **why**, not what the code already says.

```javascript run
// a price in rupiah, without decimals
const price = 12500;
/* tax is 11%, rounded
   to whole rupiah */
const tax = Math.round(price * 0.11);
console.log(price, tax, price + tax);
```
```output
12500 1375 13875
```

## Template literals

Backtick strings can span lines and insert values with `${…}`. You will use them constantly.

```javascript run
const name = "Sari";
const lessons = 20;
console.log(`Hi ${name}, ${lessons} lessons are waiting.`);
console.log(`Two lines:
first, then second`);
```
```output
Hi Sari, 20 lessons are waiting.
Two lines:
first, then second
```

## Reading an error

When something goes wrong the engine throws an **error**: its type, a message, and the place in your file. Here line 3 uses a name that was never defined. Lines before the error already ran, which is why the first line still prints.

```javascript run
console.log("start");
const total = 10;
console.log(totl * 2);
console.log("never reached");
```
```output
start
ReferenceError: totl is not defined
    at main.js:3:13
```

`ReferenceError` means "this name does not exist here", usually a typo (`totl` instead of `total`). Read the first line of an error for the cause and the `at main.js:3:13` part for the line and column.

## Where to go from here

To run JavaScript on your own computer, install Node.js and run `node main.js` in a terminal, or open the browser's developer tools (F12) and use the Console tab. Everything in these lessons works in both places, except reading input, which lesson 5 explains.

<!-- quiz -->
1. Where can JavaScript run?
   - [ ] Only in web browsers
   - [x] In browsers and in runtimes such as Node.js, Deno and Bun
   - [ ] Only on servers
   > The same engines that power browsers also power server-side runtimes.
2. What does `console.log("a", 1)` print?
   - [ ] `a1`
   - [x] `a 1`
   - [ ] `"a", 1`
   > Arguments are separated by one space.
3. Which string inserts a value with `${x}`?
   - [ ] `"total ${x}"`
   - [ ] `'total ${x}'`
   - [x] `` `total ${x}` ``
   > Only template literals (backticks) interpolate; in quotes `${x}` is just text.
4. What does a `ReferenceError` usually mean?
   - [x] A name is used that does not exist, often a typo
   - [ ] A number is too big
   - [ ] A file is missing
   > Check the spelling of the name on the line the error points to.
<!-- /quiz -->
