---
title: Modules and the standard library
level: intermediate
minutes: 25
summary: ES module import and export, type-only imports, npm packages and @types, tsconfig.json essentials, and the built-in objects every program can use.
---

## Modules

Every `.ts` file with an `import` or `export` is a **module**: its names are private unless exported. TypeScript uses standard ES module syntax. Examples on this page are a single file, so the snippets below are for reading; they work as written in a project with two files.

```typescript
// cart.ts
export const TAX_RATE = 0.11;

export interface Item {
  name: string;
  price: number;
  qty: number;
}

export function total(items: readonly Item[]): number {
  const sub = items.reduce((sum, i) => sum + i.price * i.qty, 0);
  return Math.round(sub * (1 + TAX_RATE));
}

export default class Cart {
  items: Item[] = [];
}
```

```typescript
// main.ts
import Cart, { total, TAX_RATE } from "./cart.js";
import type { Item } from "./cart.js";       // erased from the output
import * as cart from "./cart.js";           // everything as one object

const tea: Item = { name: "tea", price: 5000, qty: 2 };
console.log(total([tea]), TAX_RATE, cart.TAX_RATE, new Cart().items);
```

- **Named exports** (`export function total`) are imported by name in braces; prefer them, because renaming and auto-import work better.
- A **default export** is imported with any name you like.
- `import type` imports only types; it disappears from the JavaScript output, which avoids loading a module just for its types.
- With `"module": "nodenext"` you write the `.js` extension in imports, even though the file on disk is `.ts`, because the import must name the file that will exist at run time. Bundlers such as Vite accept extensionless imports.

## Packages and @types

Install packages with `npm install name`. Many ship their own type declarations (`.d.ts` files). For older JavaScript packages, the community publishes types separately: `npm install --save-dev @types/name`. Node's own APIs come from `@types/node`.

## tsconfig.json

`npx tsc --init` creates a `tsconfig.json`. The settings that matter most:

```json
{
  "compilerOptions": {
    "target": "es2022",              // which JavaScript to produce
    "module": "nodenext",            // how imports work (Node); "esnext" + "bundler" for Vite
    "strict": true,                  // all the important checks; always on
    "noUncheckedIndexedAccess": true,// arr[i] and obj[key] may be undefined
    "outDir": "dist",                // where tsc writes .js files
    "skipLibCheck": true             // do not re-check every package's .d.ts
  },
  "include": ["src"]
}
```

This page compiles with `strict` on, which is what new projects should use.

## The standard library

No import is needed for JavaScript's built-in objects, and every one is fully typed: `Math`, `JSON`, `Date`, `Intl`, `Map`, `Set`, `Promise`, `structuredClone`, and more. Runtimes add their own APIs: `fetch` and the DOM in browsers; `fs`, `path` and `process` in Node.js (imported from `node:fs` and so on).

```typescript run
console.log(Math.max(3, 9, 4), Math.sqrt(2).toFixed(4), Math.PI.toFixed(2));

const money = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
console.log(money.format(1_250_000));

const day = new Date(Date.UTC(2026, 7, 17));
console.log(day.toISOString().slice(0, 10), day.getUTCDay());
const long = new Intl.DateTimeFormat("en-GB", { dateStyle: "full", timeZone: "UTC" });
console.log(long.format(day));

const list = new Intl.ListFormat("en", { type: "conjunction" });
console.log(list.format(["tea", "coffee", "milk"]));
```
```output
9 1.4142 3.14
Rp 1.250.000
2026-08-17 1
Monday, 17 August 2026
tea, coffee, and milk
```

## Declaring what you did not write

When code comes from outside TypeScript (a script tag, a global set by the page), `declare` tells the checker it exists without producing any code. This page itself declares `prompt` and `console` that way. `.d.ts` files are collections of such declarations.

```typescript
// globals.d.ts
declare const APP_VERSION: string;
declare function track(event: string, data?: Record<string, unknown>): void;

// a package without types
declare module "tiny-slugify" {
  export default function slugify(text: string): string;
}
```

<!-- quiz -->
1. How do you import a named export `total` from `./cart.js`?
   - [ ] `import total from "./cart.js"`
   - [x] `import { total } from "./cart.js"`
   - [ ] `require total`
   > Without braces you get the default export.
2. What happens to `import type { Item }` in the JavaScript output?
   - [x] It is removed
   - [ ] It loads the module twice
   - [ ] It becomes a variable
   > Types do not exist at run time.
3. Where do types for an untyped npm package usually come from?
   - [x] `@types/<name>`
   - [ ] They are generated at run time
   - [ ] `tsconfig.json`
   > The DefinitelyTyped project publishes them.
4. Which tsconfig option should every new project turn on?
   - [x] `"strict": true`
   - [ ] `"allowJs": true`
   - [ ] `"noEmit": false`
   > It enables null checks, `unknown` in catch and more.
<!-- /quiz -->
