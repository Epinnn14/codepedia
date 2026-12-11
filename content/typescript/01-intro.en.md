---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What TypeScript adds to JavaScript, how this page checks and runs your code, your first typed program, and reading a type error.
---

## What TypeScript is

TypeScript is JavaScript with **types**. You write `.ts` files that describe what kind of value each name holds; the TypeScript compiler (`tsc`) checks that the code uses those values consistently and then removes the types, leaving ordinary JavaScript. The types exist only while you write and check the code: at run time it is plain JavaScript, with the same engines, the same libraries and the same behaviour.

Why bother? Mistakes such as calling a method that does not exist, passing a string where a number is expected, or forgetting that a value may be `undefined` are reported **before** the program runs, and your editor can complete names and show documentation because it knows the types.

On this page the TypeScript 5.9 compiler runs in your browser in `strict` mode. If the code has a type error, it is shown and the program does **not** run, so you always see the checker's verdict first.

<!-- diagram: how-code-runs -->

## Your first program

`console.log` prints its arguments on one line, separated by spaces. `: string` after a name is a **type annotation**: it says what the name may hold.

```typescript run
const greeting: string = "hello what can we build now?";
console.log(greeting);
console.log("two", "values", 42, true);
```
```output
hello what can we build now?
two values 42 true
```

Most of the time you do not need to write the annotation: TypeScript **infers** the type from the value. `const year = 2026` is a number without saying so. Annotate where inference cannot help, such as function parameters (lesson 8).

## Reading a type error

Here a number is assigned to a name declared as `string`. The checker stops before anything runs, so not even the first line prints.

```typescript run
console.log("start");
let title: string = "Codepedia";
title = 2026;
console.log(title);
```
```output
main.ts:3:1 - error TS2322: Type 'number' is not assignable to type 'string'.
```

The message reads `main.ts:3:1 - error TS2322: …`: file, line 3, column 1, then an error code you can search for, then the explanation. Fix it by assigning a string, or by changing the declared type if the name really should hold numbers.

A type error is different from a **run-time error**. The code below type-checks, but `JSON.parse` fails while the program runs, after the first line has already printed.

```typescript run
console.log("start");
const data: unknown = JSON.parse("{not json");
console.log(data);
```
```output
start
SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)
```

## Comments

`//` comments run to the end of the line and `/* … */` can span lines, as in JavaScript. `/** … */` above a declaration is a **JSDoc** comment that editors show when you hover over the name.

## Running TypeScript on your computer

- **Node.js 24** runs `.ts` files directly (`node main.ts`) by stripping the types, but it does not check them.
- **Deno** and **Bun** run TypeScript directly too.
- To **check** types, install the compiler in a project (`npm install --save-dev typescript`) and run `npx tsc --noEmit`. Editors such as VS Code check as you type.

A common setup is: the editor shows errors while you work, `tsc --noEmit` runs in continuous integration, and Node, Deno, Bun or a bundler such as Vite runs the code.

<!-- quiz -->
1. What happens to the types when TypeScript code runs?
   - [ ] They are checked again at run time
   - [x] They are removed; the program runs as plain JavaScript
   - [ ] They make the program faster
   > Types are only for the checker and the editor.
2. On this page, what happens when the code has a type error?
   - [x] The error is shown and nothing runs
   - [ ] It runs until the bad line
   - [ ] The error is ignored
   > The checker runs first, like `tsc --noEmit` followed by a run.
3. Do you have to annotate `const year = 2026`?
   - [ ] Yes, always
   - [x] No, TypeScript infers `number` from the value
   - [ ] Only in strict mode
   > Annotate where inference has nothing to go on, such as parameters.
4. Which command checks types without producing files?
   - [ ] `node main.ts`
   - [x] `npx tsc --noEmit`
   - [ ] `npm start`
   > Node only strips types; it does not check them.
<!-- /quiz -->
