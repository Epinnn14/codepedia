---
title: Idioms and good style
level: advanced
minutes: 25
summary: Letting inference work, unions over enums, satisfies, discriminated unions for state, avoiding any and casts, and the tools that keep a codebase consistent.
---

## Annotate the edges, infer the middle

Write types where values enter and leave: function parameters, exported functions' return types, data from outside. Inside a function, let inference work: `const total = items.reduce(...)` needs no annotation, and extra annotations only add noise to keep in sync.

## Union types instead of enums

`enum` is one of the few TypeScript features that generates JavaScript code, and numeric enums accept any number. A union of string literals gives the same safety, autocompletion and exhaustiveness checks with zero run-time cost; an `as const` object adds named constants when you want them.

```typescript run
const Status = { Draft: "draft", Live: "live", Archived: "archived" } as const;
type Status = (typeof Status)[keyof typeof Status];   // "draft" | "live" | "archived"

function badge(s: Status): string {
  return s === Status.Live ? "🟢 live" : s;
}
console.log(badge(Status.Live), badge("draft"), Object.values(Status));
```
```output
🟢 live draft [ 'draft', 'live', 'archived' ]
```

## satisfies

`value satisfies Type` checks that a value fits a type **without** widening it to that type. You keep the precise inferred type (exact keys, literal values) and still get the check: misspelt keys and wrong values are caught.

```typescript run
type Route = { path: string; auth: boolean };
const routes = {
  home: { path: "/", auth: false },
  settings: { path: "/settings", auth: true },
} satisfies Record<string, Route>;

// the keys are still known exactly, so this autocompletes and is checked:
console.log(routes.settings.path, Object.keys(routes));
```
```output
/settings [ 'home', 'settings' ]
```

```typescript run
type Route = { path: string; auth: boolean };
const routes = {
  home: { path: "/", auth: false },
  settings: { path: "/settings", auht: true },
} satisfies Record<string, Route>;
```
```output
main.ts:4:34 - error TS2353: Object literal may only specify known properties, and 'auht' does not exist in type 'Route'.
```

## Make impossible states impossible

A bag of optional fields (`loading?: boolean; data?: T; error?: string`) allows nonsense such as "loading with an error and data". A discriminated union lists only the real states, and narrowing gives each branch exactly the fields it has.

```typescript run
type Remote<T> =
  | { state: "idle" }
  | { state: "loading" }
  | { state: "error"; message: string }
  | { state: "ready"; data: T };

function render(r: Remote<string[]>): string {
  switch (r.state) {
    case "idle": return "Press load";
    case "loading": return "Loading…";
    case "error": return `Error: ${r.message}`;
    case "ready": return r.data.length ? r.data.join(", ") : "(empty)";
  }
}
const states: Remote<string[]>[] = [
  { state: "idle" },
  { state: "loading" },
  { state: "error", message: "offline" },
  { state: "ready", data: ["tea", "cake"] },
];
for (const s of states) console.log(render(s));
```
```output
Press load
Loading…
Error: offline
tea, cake
```

## Avoid any, casts and !

`any`, `as SomeType` and `!` each tell the checker "trust me", and each is a spot where it can no longer protect you. Prefer `unknown` plus narrowing, type guards, and handling `undefined` explicitly. When a cast is unavoidable (an untyped library), keep it in one small, well-named function.

## Small habits that pay off

- Use `const` by default; `readonly` for data you do not intend to change.
- Prefer named exports and small modules with one purpose.
- Return early instead of nesting `if`s; use `??` and `?.` instead of chains of checks.
- Name types after what they mean (`OrderId`, `Money`), not after their structure.

## Tools

- **tsc --noEmit** in CI, with `strict` on.
- **ESLint** with `typescript-eslint` for bugs the compiler does not catch (floating promises, unused values).
- **Prettier** (or Biome) for formatting, so reviews discuss logic, not spaces.

```typescript run
type Item = { name: string; qty: number; price: number };

function summary(items: readonly Item[], minQty = 1): string {
  const kept = items.filter((i) => i.qty >= minQty);
  if (kept.length === 0) return "nothing to show";
  const total = kept.reduce((sum, i) => sum + i.qty * i.price, 0);
  const names = kept.map((i) => `${i.name}×${i.qty}`).join(", ");
  return `${names} = ${total.toLocaleString("id-ID")}`;
}

const items: Item[] = [
  { name: "tea", qty: 2, price: 5000 },
  { name: "cake", qty: 0, price: 18000 },
  { name: "rice", qty: 1, price: 12000 },
];
console.log(summary(items));
console.log(summary(items, 5));
```
```output
tea×2, rice×1 = 22.000
nothing to show
```

<!-- quiz -->
1. Where are explicit types most valuable?
   - [ ] On every local variable
   - [x] At the edges: parameters, exported return types, outside data
   - [ ] Nowhere
   > Inference handles the rest.
2. What does `satisfies` do that an annotation does not?
   - [x] Checks the value but keeps its precise inferred type
   - [ ] Converts the value
   - [ ] Disables checking
   > An annotation widens the value to the declared type.
3. Why model loading state as a discriminated union?
   - [ ] It uses less memory
   - [x] Impossible combinations cannot be represented
   - [ ] It is required by React
   > Each state carries exactly the fields it has.
4. Which tool reports floating (un-awaited) promises?
   - [ ] Prettier
   - [x] typescript-eslint
   - [ ] tsc --init
   > Its `no-floating-promises` rule uses type information.
<!-- /quiz -->
