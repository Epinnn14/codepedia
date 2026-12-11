---
title: Modules and packages
level: intermediate
minutes: 25
summary: ES modules with import and export, named versus default exports, dynamic import, Node.js built-in modules, and installing packages with npm.
---

## One file, one module

An ES module is a file with its own scope: names inside are private unless you `export` them, and other files `import` what they need. This keeps a large program organised and avoids name clashes.

```javascript
// shapes.js
export const PI = 3.14159;
export function circleArea(r) {
  return PI * r * r;
}
export default function square(side) {
  return side * side;
}
```

```javascript
// main.js
import square, { circleArea, PI as pi } from "./shapes.js";
import * as shapes from "./shapes.js";

console.log(square(3), circleArea(2).toFixed(2), pi);
console.log(Object.keys(shapes)); // [ 'PI', 'circleArea', 'default' ]
```

- **Named exports** (`export function circleArea`) are imported by name in braces and can be renamed with `as`.
- A **default export** is imported without braces under any name you choose. Many teams prefer named exports only, because names stay consistent across files.
- `import * as shapes` gives one namespace object with every export.

In the browser, load the entry file with `<script type="module" src="main.js">`. In Node.js, use the `.mjs` extension or `"type": "module"` in `package.json`.

## Modules run once

However many files import a module, its top-level code runs **once** and every importer shares the same exported values. A module is therefore a natural place for shared state, such as a cache.

This page runs a single file, but `import()` (dynamic import) can load a module from a URL at run time, and it returns a promise. The example builds a tiny module as a data URL to show the mechanics.

```javascript run
const source = `
  console.log("module code runs");
  export const greet = (name) => "Hello, " + name;
  export default 42;
`;
const url = "data:text/javascript," + encodeURIComponent(source);
const mod = await import(url);
const again = await import(url);
console.log(mod.greet("Sari"), mod.default, mod === again);
```
```output
module code runs
Hello, Sari 42 true
```

The message prints once and both imports return the same module object. Top-level `await` like this works in modules (and on this page).

## Built-in modules in Node.js

Node.js ships modules for files, paths, processes and more. Import them with the `node:` prefix.

```javascript
import { readFile } from "node:fs/promises";
import path from "node:path";
import { randomUUID } from "node:crypto";

const text = await readFile(path.join("data", "notes.txt"), "utf8");
console.log(text.length, randomUUID());
```

## Packages with npm

Third-party code comes from the npm registry. `npm install` records dependencies in `package.json` and the exact versions in `package-lock.json`; commit both and never edit `node_modules` by hand.

```text
npm init -y                 # create package.json
npm install date-fns        # a dependency
npm install -D vitest       # a development-only dependency
npm run test                # run a script from package.json
```

The standard library of the browser and Node.js covers a lot (`Intl`, `URL`, `crypto.randomUUID`, `structuredClone`, `fetch`); check there before adding a package.

```javascript run
const url = new URL("https://example.com/search?q=codepedia&page=2");
console.log(url.hostname, url.searchParams.get("q"), Number(url.searchParams.get("page")) + 1);
const copy = structuredClone({ when: new Date(0), tags: new Set(["a"]) });
console.log(copy.when.toISOString(), copy.tags.has("a"));
console.log(typeof crypto.randomUUID(), crypto.randomUUID().length);
```
```output
example.com codepedia 3
1970-01-01T00:00:00.000Z true
string 36
```

<!-- quiz -->
1. How do you import a default export?
   - [ ] `import { default } from "./m.js"`
   - [x] `import anyName from "./m.js"`
   - [ ] `require.default("./m.js")`
   > Default imports have no braces and take any name.
2. How many times does a module’s top-level code run when three files import it?
   - [ ] Three
   - [x] Once
   - [ ] Never
   > Modules are evaluated once and cached; importers share the same instance.
3. What does `import("./m.js")` return?
   - [ ] The module object directly
   - [x] A promise of the module object
   - [ ] A string
   > Dynamic import loads on demand and is awaited.
4. Which file records the exact installed versions of npm packages?
   - [ ] `package.json`
   - [x] `package-lock.json`
   - [ ] `node_modules/.versions`
   > `package.json` holds the allowed ranges; the lock file pins exact versions for repeatable installs.
<!-- /quiz -->
