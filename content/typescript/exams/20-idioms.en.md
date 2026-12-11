---
title: Exam: Idioms and good style
---

<!-- quiz -->
1. What does `const cfg = {...} satisfies Config` give you?
   - [x] A check against Config while keeping the precise inferred type
   - [ ] A conversion to Config
   - [ ] Nothing at compile time
   > Unlike an annotation, it does not widen.
2. Which is usually preferred for a fixed set of string values?
   - [x] A union of string literals
   - [ ] `any`
   - [ ] A numeric enum
   > No run-time code, full checking.
3. What is risky about `value as User`?
   - [ ] It is slow
   - [x] It skips checking; if wrong, the bug surfaces later
   - [ ] It copies the value
   > Prefer narrowing or a type guard.
<!-- /quiz -->

<!-- task -->
## State machine

Model a request as `type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string }`. Events (one per line): `start <t>`, `success <data>`, `fail <message>`, `reset`. Valid transitions: idle → loading (start), loading → ok (success) or error (fail), ok or error → idle (reset). Print the state after each event as `idle`, `loading since <t>`, `ok <data>` or `error <message>`; an invalid event prints `ignored <event>` and keeps the state.

```typescript starter
type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

function next(state: State, event: string, arg: string): State | null {
  // your code here
  return null;
}

function show(state: State): string {
  return state.s;
}

let state: State = { s: "idle" };
let line: string | null;
while ((line = prompt()) !== null) {
  const [event, ...rest] = line.split(" ");
  const updated = next(state, event, rest.join(" "));
  if (updated) {
    state = updated;
    console.log(show(state));
  } else console.log(`ignored ${event}`);
}
```

```typescript solution
type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

function next(state: State, event: string, arg: string): State | null {
  switch (state.s) {
    case "idle":
      return event === "start" ? { s: "loading", since: Number(arg) } : null;
    case "loading":
      if (event === "success") return { s: "ok", data: arg };
      if (event === "fail") return { s: "error", message: arg };
      return null;
    case "ok":
    case "error":
      return event === "reset" ? { s: "idle" } : null;
  }
}

function show(state: State): string {
  switch (state.s) {
    case "idle": return "idle";
    case "loading": return `loading since ${state.since}`;
    case "ok": return `ok ${state.data}`;
    case "error": return `error ${state.message}`;
  }
}

let state: State = { s: "idle" };
let line: string | null;
while ((line = prompt()) !== null) {
  const [event, ...rest] = line.split(" ");
  const updated = next(state, event, rest.join(" "));
  if (updated) {
    state = updated;
    console.log(show(state));
  } else console.log(`ignored ${event}`);
}
```

```tests
in:
start 5
success 3 items
reset
out:
loading since 5
ok 3 items
idle
---
in:
success x
start 1
fail timed out
start 2
out:
ignored success
loading since 1
error timed out
ignored start
---
in:
reset
start 0
reset
out:
ignored reset
loading since 0
ignored reset
```

<!-- explain -->
**Theory.** A discriminated union lists only the states that can exist, and each state carries only its own data, so "ok with an error message" cannot even be written. Switching on `s` narrows to the right fields.

**Practice.** Put all transitions in one pure `next` function that returns `null` for invalid events; the caller decides what to print. Both `switch`es cover every state, so no default is needed.
<!-- /task -->

<!-- task -->
## Clean up the code

The starter works but leans on `any` and index loops. Rewrite `summary` with a typed parameter, `filter`, `map`, `reduce`, destructuring and template literals; keep the same output. Each input line is `name qty price`; print `name×qty` for items with qty ≥ 1 joined by `, ` and ` = <total>` (with `id-ID` thousands), or `nothing to show`.

```typescript starter
type Item = { name: string; qty: number; price: number };

function summary(items: any): string {
  // your code here
  let parts = [];
  let total = 0;
  for (let i = 0; i < items.length; i++) {
    if (items[i].qty >= 1) {
      parts.push(items[i].name + "×" + items[i].qty);
      total = total + items[i].qty * items[i].price;
    }
  }
  if (parts.length == 0) return "nothing to show";
  return parts.join(", ") + " = " + total.toLocaleString("id-ID");
}

const items: Item[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, qty, price] = line.split(" ");
  items.push({ name, qty: Number(qty), price: Number(price) });
}
console.log(summary(items));
```

```typescript solution
type Item = { name: string; qty: number; price: number };

function summary(items: readonly Item[]): string {
  const kept = items.filter(({ qty }) => qty >= 1);
  if (kept.length === 0) return "nothing to show";
  const names = kept.map(({ name, qty }) => `${name}×${qty}`).join(", ");
  const total = kept.reduce((sum, { qty, price }) => sum + qty * price, 0);
  return `${names} = ${total.toLocaleString("id-ID")}`;
}

const items: Item[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, qty, price] = line.split(" ");
  items.push({ name, qty: Number(qty), price: Number(price) });
}
console.log(summary(items));
```

```tests
in:
tea 2 5000
cake 0 18000
rice 1 12000
out:
tea×2, rice×1 = 22.000
---
in:
cake 0 1
out:
nothing to show
---
in:
salt 3 1500
out:
salt×3 = 4.500
```

<!-- explain -->
**Theory.** `any` turns off checking for everything it touches, so a typo such as `items[i].prcie` would pass silently. A typed `readonly Item[]` parameter restores the checks and documents that the function does not change its input.

**Practice.** Filter once, then build the text and the total from the kept items; destructuring in the arrow parameters names exactly the fields each step uses. Return early for the empty case.
<!-- /task -->
