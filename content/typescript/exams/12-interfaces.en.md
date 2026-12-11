---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. Can a plain object literal satisfy an interface?
   - [ ] No, only classes
   - [x] Yes, if it has the required members
   - [ ] Only with `implements`
   > Typing is structural.
2. What does `K extends keyof T` guarantee?
   - [x] K is a property name of T
   - [ ] K is a subclass of T
   - [ ] K is a number
   > So `T[K]` is a valid type.
3. What does `Omit<User, "password">` produce?
   - [x] User without the password property
   - [ ] Only the password
   - [ ] A User with optional password
   > `Pick` is the opposite.
<!-- /quiz -->

<!-- task -->
## Generic stack

Implement `class Stack<T>` with `push(item)`, `pop(): T | undefined`, `peek(): T | undefined` and a `size` getter. Commands: `push x`, `pop`, `peek`, `size`. Print the result of every command except `push`; print `empty` when `pop` or `peek` finds nothing.

```typescript starter
class Stack<T> {
  // your code here
  push(item: T): void {}
  pop(): T | undefined {
    return undefined;
  }
  peek(): T | undefined {
    return undefined;
  }
  get size(): number {
    return 0;
  }
}

const stack = new Stack<string>();
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "push") stack.push(arg);
  else if (cmd === "pop") console.log(stack.pop() ?? "empty");
  else if (cmd === "peek") console.log(stack.peek() ?? "empty");
  else console.log(stack.size);
}
```

```typescript solution
class Stack<T> {
  private items: T[] = [];
  push(item: T): void {
    this.items.push(item);
  }
  pop(): T | undefined {
    return this.items.pop();
  }
  peek(): T | undefined {
    return this.items.at(-1);
  }
  get size(): number {
    return this.items.length;
  }
}

const stack = new Stack<string>();
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "push") stack.push(arg);
  else if (cmd === "pop") console.log(stack.pop() ?? "empty");
  else if (cmd === "peek") console.log(stack.peek() ?? "empty");
  else console.log(stack.size);
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Theory.** `Stack<T>` is written once and used with any element type; `new Stack<string>()` fixes `T` to `string`, so pushing a number would be a compile error.

**Practice.** Delegate to a private array: `push`, `pop` and `at(-1)` already return `T | undefined` where needed. Callers handle the empty case with `??`.
<!-- /task -->

<!-- task -->
## Group by key

Write `groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]>`. Each input line is `name city level`; group the people by the property named on the first line (`city` or `level`) and print `value: name, name` per group, in first-seen order of the values and the names.

```typescript starter
interface Person {
  name: string;
  city: string;
  level: string;
}

function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
  // your code here
  return new Map();
}

const key = prompt() === "level" ? "level" : "city";
const people: Person[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, city, level] = line.split(" ");
  people.push({ name, city, level });
}
for (const [value, group] of groupBy(people, key)) {
  console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
}
```

```typescript solution
interface Person {
  name: string;
  city: string;
  level: string;
}

function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
  const groups = new Map<T[K], T[]>();
  for (const item of items) {
    const value = item[key];
    const list = groups.get(value);
    if (list) list.push(item);
    else groups.set(value, [item]);
  }
  return groups;
}

const key = prompt() === "level" ? "level" : "city";
const people: Person[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, city, level] = line.split(" ");
  people.push({ name, city, level });
}
for (const [value, group] of groupBy(people, key)) {
  console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
}
```

```tests
in:
city
ana Medan junior
budi Solo senior
cici Medan senior
out:
Medan: ana, cici
Solo: budi
---
in:
level
ana Medan junior
budi Solo senior
cici Medan senior
out:
junior: ana
senior: budi, cici
---
in:
city
x A a
out:
A: x
```

<!-- explain -->
**Theory.** `K extends keyof T` restricts `key` to real property names, and `T[K]` is the type of that property, which becomes the Map's key type. A typo such as `"cty"` would not compile.

**Practice.** Get the list for a value, push into it if it exists, otherwise start a new one. A `Map` keeps insertion order, which gives the first-seen order the task asks for.
<!-- /task -->
