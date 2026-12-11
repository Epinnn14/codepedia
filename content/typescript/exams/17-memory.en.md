---
title: Exam: Memory, references and mutability
---

<!-- quiz -->
1. Which makes a fully independent copy of `{ a: [1, 2] }`?
   - [ ] `{ ...obj }`
   - [x] `structuredClone(obj)`
   - [ ] `Object.freeze(obj)`
   > Spread is shallow; freeze copies nothing.
2. What does `as const` do to `["a", "b"]`?
   - [x] Makes it a readonly tuple of the literals
   - [ ] Freezes it at run time
   - [ ] Nothing
   > Type `readonly ["a", "b"]`.
3. Why can a growing `Map` used as a cache leak memory?
   - [ ] Maps are slow
   - [x] It keeps every key and value reachable
   - [ ] Maps cannot be garbage collected
   > Reachable objects are never collected.
<!-- /quiz -->

<!-- task -->
## Immutable update

The first line is a JSON array of todos `{ id, title, done }`. Each later line is `done <id>`, `rename <id> <title…>` or `remove <id>`. Apply each with a function that returns a **new** array (unknown ids change nothing). Finally print the original JSON unchanged, then the final array as JSON.

```typescript starter
type Todo = Readonly<{ id: number; title: string; done: boolean }>;

function apply(todos: readonly Todo[], command: string): readonly Todo[] {
  const [cmd, idText, ...rest] = command.split(" ");
  const id = Number(idText);
  // your code here
  return todos;
}

const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
let todos = original;
let line: string | null;
while ((line = prompt()) !== null) todos = apply(todos, line);
console.log(JSON.stringify(original));
console.log(JSON.stringify(todos));
```

```typescript solution
type Todo = Readonly<{ id: number; title: string; done: boolean }>;

function apply(todos: readonly Todo[], command: string): readonly Todo[] {
  const [cmd, idText, ...rest] = command.split(" ");
  const id = Number(idText);
  switch (cmd) {
    case "done":
      return todos.map((t) => (t.id === id ? { ...t, done: true } : t));
    case "rename":
      return todos.map((t) => (t.id === id ? { ...t, title: rest.join(" ") } : t));
    case "remove":
      return todos.filter((t) => t.id !== id);
    default:
      return todos;
  }
}

const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
let todos = original;
let line: string | null;
while ((line = prompt()) !== null) todos = apply(todos, line);
console.log(JSON.stringify(original));
console.log(JSON.stringify(todos));
```

```tests
in:
[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]
done 2
rename 1 buy rice
out:
[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]
[{"id":1,"title":"buy rice","done":false},{"id":2,"title":"b","done":true}]
---
in:
[{"id":1,"title":"x","done":true}]
remove 1
out:
[{"id":1,"title":"x","done":true}]
[]
---
in:
[{"id":5,"title":"y","done":false}]
done 9
remove 7
out:
[{"id":5,"title":"y","done":false}]
[{"id":5,"title":"y","done":false}]
```

<!-- explain -->
**Theory.** `readonly Todo[]` and `Readonly<…>` forbid mutation at compile time, so the only way to "change" the list is to build a new one. Unchanged items are reused, not copied.

**Practice.** `map` with a spread replaces one item, `filter` removes one; both leave the input alone, which is why printing `original` at the end still shows the first state.
<!-- /task -->

<!-- task -->
## Copies and sharing

The input line holds numbers for a grid size `rows cols`. Create `grid` filled with 0 using `Array.from`, then `alias = grid`, `shallow = [...grid]` and `deep = structuredClone(grid)`. Set `alias[0][0] = 1`, `shallow[0][1] = 2` (if cols > 1), `deep[0][0] = 9`, and push `[7]` onto `shallow`. Print `grid`, `shallow` and `deep` as JSON, then `grid === alias`, `grid === shallow` and `grid[0] === shallow[0]`.

```typescript starter
const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
// your code here
```

```typescript solution
const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
const grid: number[][] = Array.from({ length: rows }, () => Array<number>(cols).fill(0));
const alias = grid;
const shallow = [...grid];
const deep = structuredClone(grid);
alias[0][0] = 1;
if (cols > 1) shallow[0][1] = 2;
deep[0][0] = 9;
shallow.push([7]);
console.log(JSON.stringify(grid));
console.log(JSON.stringify(shallow));
console.log(JSON.stringify(deep));
console.log(grid === alias, grid === shallow, grid[0] === shallow[0]);
```

```tests
in:
2 2
out:
[[1,2],[0,0]]
[[1,2],[0,0],[7]]
[[9,0],[0,0]]
true false true
---
in:
1 1
out:
[[1]]
[[1],[7]]
[[9]]
true false true
---
in:
2 3
out:
[[1,2,0],[0,0,0]]
[[1,2,0],[0,0,0],[7]]
[[9,0,0],[0,0,0]]
true false true
```

<!-- explain -->
**Theory.** `alias` is the same array; `shallow` is a new outer array holding the same row arrays; `deep` copies every level. So changes through `alias` and `shallow[0]` reach `grid`, but `deep` and the pushed row do not.

**Practice.** `Array.from` with a function creates a separate row each time; `fill` with an array would share one row. `===` compares references, which makes the sharing visible.
<!-- /task -->
