---
title: Exam: Modules and packages
---

<!-- quiz -->
1. How do you import a named export `circleArea` from `./shapes.js`?
   - [ ] `import circleArea from "./shapes.js"`
   - [x] `import { circleArea } from "./shapes.js"`
   - [ ] `require circleArea`
   > Named exports use braces; without braces you get the default export.
2. What prefix marks Node.js built-in modules?
   - [x] `node:`
   - [ ] `std:`
   - [ ] `@node/`
   > For example `import { readFile } from "node:fs/promises"`.
3. What does `import()` return?
   - [x] A promise of the module
   - [ ] The module object immediately
   - [ ] A string
   > Dynamic import loads on demand and must be awaited.
4. Which built-in parses a URL and its query string?
   - [x] `URL` with `searchParams`
   - [ ] `JSON.parse`
   - [ ] `String.split` only
   > The `URL` class is standard in browsers and Node.js.
<!-- /quiz -->

<!-- task -->
## Query string

Each input line is a URL. Using the built-in `URL` class, print the host name, then each query parameter as `name=value` sorted by name and separated by spaces (or `-` when there are none).

```text
input:  https://shop.example/search?q=tea&page=2      output: shop.example page=2 q=tea
```

```javascript starter
let line;
while ((line = prompt()) !== null) {
  const url = new URL(line);
  // your code here
}
```

```javascript solution
let line;
while ((line = prompt()) !== null) {
  const url = new URL(line);
  const params = [...url.searchParams].sort((a, b) => a[0].localeCompare(b[0]));
  const query = params.map(([k, v]) => `${k}=${v}`).join(" ") || "-";
  console.log(url.hostname, query);
}
```

```tests
in:
https://shop.example/search?q=tea&page=2
out:
shop.example page=2 q=tea
---
in:
http://localhost:5173/
out:
localhost -
---
in:
https://a.b/c?x=1%202&lang=id
https://x.y/?z=
out:
a.b lang=id x=1 2
x.y z=
```

<!-- explain -->
**Theory.** Built-in modules and classes save you from writing parsers: `URL` splits a URL into parts and `searchParams` decodes `%20` into a space. Spreading `searchParams` gives `[name, value]` pairs.

**Practice.** Splitting on `?` and `&` by hand breaks on encoded characters and edge cases. `|| "-"` replaces the empty string when there are no parameters.
<!-- /task -->

<!-- task -->
## A module object

Build a small "module" as an object with private state using a function (an IIFE) that returns `{ add, total, count }`. `add(n)` stores a number, `total()` returns the sum, `count()` how many were added; nothing else may be reachable from outside. Read numbers until the input ends, add each, then print `count total`, and print `typeof counter.items` to show the list is private.

```javascript starter
const counter = (() => {
  // your code here
  return {};
})();

let line;
while ((line = prompt()) !== null) counter.add(Number(line));
console.log(counter.count(), counter.total());
console.log(typeof counter.items);
```

```javascript solution
const counter = (() => {
  const items = [];
  const add = (n) => items.push(n);
  const total = () => items.reduce((a, b) => a + b, 0);
  const count = () => items.length;
  return { add, total, count };
})();

let line;
while ((line = prompt()) !== null) counter.add(Number(line));
console.log(counter.count(), counter.total());
console.log(typeof counter.items);
```

```tests
in:
1
2
3
out:
3 6
undefined
---
in:
10
out:
1 10
undefined
---
in:
-5
5
out:
2 0
undefined
```

<!-- explain -->
**Theory.** Before ES modules existed, the "module pattern" used a function that runs at once (an IIFE) to create private variables and return only the public functions. ES modules give the same privacy per file: anything not exported is invisible.

**Practice.** The returned functions are closures over `items`, so they share it while outside code cannot reach it; `counter.items` is `undefined`.
<!-- /task -->
