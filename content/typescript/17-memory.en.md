---
title: Memory, references and mutability
level: advanced
minutes: 25
summary: Values versus references, shared objects, shallow and deep copies, readonly and as const, immutable updates, and what the garbage collector does.
---

## Values and references

Numbers, strings, booleans, `null` and `undefined` are **primitives**: copying one copies the value. Objects, arrays, maps and class instances live in the **heap**, and a variable holds a **reference** to them. Assigning or passing an object copies the reference, so both names reach the same object.

<!-- diagram: names-objects -->

```typescript run
let a = 5;
let b = a;
b++;
console.log(a, b);

const cart: string[] = ["tea"];
const same = cart;
same.push("cake");
console.log(cart, cart === same);

function addRice(list: string[]): void {
  list.push("rice");   // changes the caller's array
}
addRice(cart);
console.log(cart);

const x = [1, 2];
const y = [1, 2];
console.log(x === y, x === x, JSON.stringify(x) === JSON.stringify(y));
```
```output
5 6
[ 'tea', 'cake' ] true
[ 'tea', 'cake', 'rice' ]
false true true
```

`===` on objects compares references, not contents: two separate arrays with the same items are not `===`.

## Shallow and deep copies

Spread (`[...arr]`, `{ ...obj }`) makes a **shallow** copy: a new outer container whose nested objects are still shared. `structuredClone` makes a **deep** copy of plain data (it does not copy functions or class methods).

<!-- diagram: shallow-copy -->

```typescript run
type User = { name: string; tags: string[] };
const original: User = { name: "Ana", tags: ["admin"] };
const shallow = { ...original };
const deep = structuredClone(original);

shallow.name = "Budi";        // own property: only the copy changes
shallow.tags.push("editor");  // shared array: the original changes too
deep.tags.push("viewer");
console.log(original);
console.log(shallow);
console.log(deep);
```
```output
{ name: 'Ana', tags: [ 'admin', 'editor' ] }
{ name: 'Budi', tags: [ 'admin', 'editor' ] }
{ name: 'Ana', tags: [ 'admin', 'viewer' ] }
```

## readonly and as const

Types can forbid mutation: `readonly` properties, `readonly T[]` and `Readonly<T>`. `as const` turns a literal into a deeply readonly value with literal types. These checks happen at compile time only; at run time, `Object.freeze` prevents changes (shallowly).

```typescript run
const LEVELS = ["beginner", "intermediate", "advanced"] as const;
type Level = (typeof LEVELS)[number];   // "beginner" | "intermediate" | "advanced"

const config = { theme: "dark", sizes: [12, 14] } as const;
const level: Level = LEVELS[1];
console.log(level, config.theme, LEVELS.length);

const frozen = Object.freeze({ count: 1, items: [1] });
frozen.items.push(2);            // allowed: freeze is shallow
console.log(frozen);
```
```output
intermediate dark 3
{ count: 1, items: [ 1, 2 ] }
```

```typescript run
const config = { theme: "dark", sizes: [12, 14] } as const;
config.theme = "light";
config.sizes.push(16);
```
```output
main.ts:2:8 - error TS2540: Cannot assign to 'theme' because it is a read-only property.
main.ts:3:14 - error TS2339: Property 'push' does not exist on type 'readonly [12, 14]'.
```

`(typeof LEVELS)[number]` turns the array of literals into a union type, so the list and the type stay in sync.

## Immutable updates

Instead of changing shared objects, build new ones: spread the object and replace what changed, and use `map`, `filter`, `toSorted`, `with` and `toSpliced` for arrays. Code that receives a value can then rely on it not changing underneath it. React state, Redux and many libraries work this way.

```typescript run
type Todo = Readonly<{ id: number; title: string; done: boolean }>;
const todos: readonly Todo[] = [
  { id: 1, title: "Buy rice", done: false },
  { id: 2, title: "Call grandma", done: false },
];

const finished = todos.map((t) => (t.id === 2 ? { ...t, done: true } : t));
const renamed = todos.with(0, { ...todos[0], title: "Buy rice and eggs" });
const without = todos.toSpliced(0, 1);
console.log(todos.map((t) => `${t.id}:${t.done}`), finished.map((t) => `${t.id}:${t.done}`));
console.log(renamed[0].title, without.length, todos.length, finished[0] === todos[0]);
```
```output
[ '1:false', '2:false' ] [ '1:false', '2:true' ]
Buy rice and eggs 1 2 true
```

`finished[0] === todos[0]` is `true`: unchanged items are reused, not copied, which keeps updates cheap.

## Garbage collection

You never free memory yourself. The engine's **garbage collector** finds objects no longer reachable from your variables and reclaims them. Leaks happen when references stay reachable by accident: a growing cache, a forgotten timer or event listener, a closure holding a large object. `WeakMap` and `WeakSet` hold keys without keeping them alive.

```typescript run
const metadata = new WeakMap<object, { seen: number }>();
function visit(obj: object): number {
  const entry = metadata.get(obj) ?? { seen: 0 };
  entry.seen++;
  metadata.set(obj, entry);
  return entry.seen;
}
let page: { url: string } | null = { url: "/home" };
visit(page);
console.log(visit(page));
page = null;   // the WeakMap entry can now be collected with the object
console.log("released");
```
```output
2
released
```

<!-- quiz -->
1. After `const b = a; b.push(1)` with `a` an array, what happened to `a`?
   - [ ] Nothing
   - [x] It has the new element: both names reference one array
   - [ ] An error
   > Assignment copies the reference.
2. What does `{ ...obj }` copy?
   - [ ] Everything, deeply
   - [x] Only the top level; nested objects are shared
   - [ ] Nothing, it is a reference
   > Use `structuredClone` for a deep copy.
3. When is `readonly` enforced?
   - [x] At compile time only
   - [ ] At run time only
   - [ ] Both
   > `Object.freeze` is the run-time counterpart.
4. What does `todos.with(0, x)` return?
   - [ ] Nothing; it changes `todos`
   - [x] A new array with element 0 replaced
   - [ ] A boolean
   > It is the non-mutating version of `todos[0] = x`.
<!-- /quiz -->
