---
title: Exam: Memory, references and mutability
---

<!-- quiz -->
1. After `const b = a` (an object), what does `b.x = 1` change?
   - [ ] Only `b`
   - [x] The object both names refer to
   - [ ] Nothing: `const`
   > Assignment copies the reference, not the object.
2. Which makes a deep copy?
   - [ ] `{ ...obj }`
   - [x] `structuredClone(obj)`
   - [ ] `Object.assign({}, obj)`
   > Spread and `Object.assign` copy only the top level.
3. What does `Object.freeze(obj)` protect?
   - [ ] Every nested object
   - [x] Only `obj`’s own properties
   - [ ] Nothing
   > Freezing is shallow; nested objects stay changeable.
4. What is wrong with `Array(3).fill([])`?
   - [ ] It throws
   - [x] All three slots hold the same array
   - [ ] Nothing
   > Use `Array.from({ length: 3 }, () => [])` for separate arrays.
<!-- /quiz -->

<!-- task -->
## Update without mutating

Write `addTag(user, tag)` that returns a **new** user object with `tag` added to a **new** `tags` array, leaving the original untouched. Read the starting tags on the first line and one new tag per line after it; build a new user for each tag from the **original** user, then print the original tags and every new user's tags, each joined with `,`.

```javascript starter
function addTag(user, tag) {
  // your code here
  user.tags.push(tag);
  return user;
}

const original = { name: "Ana", tags: prompt().split(" ") };
const updated = [];
let line;
while ((line = prompt()) !== null) updated.push(addTag(original, line));
console.log(original.tags.join(","));
for (const u of updated) console.log(u.tags.join(","));
```

```javascript solution
function addTag(user, tag) {
  return { ...user, tags: [...user.tags, tag] };
}

const original = { name: "Ana", tags: prompt().split(" ") };
const updated = [];
let line;
while ((line = prompt()) !== null) updated.push(addTag(original, line));
console.log(original.tags.join(","));
for (const u of updated) console.log(u.tags.join(","));
```

```tests
in:
admin
editor
viewer
out:
admin
admin,editor
admin,viewer
---
in:
a b
c
out:
a,b
a,b,c
---
in:
x
out:
x
```

<!-- explain -->
**Theory.** The starter mutates the shared object, so every "updated" user is the same object and the tags pile up. Spread creates a new object (`{ ...user }`) and a new array (`[...user.tags, tag]`), leaving the original intact.

**Practice.** Spread is shallow: copying the object alone would still share the `tags` array, so copy the array you change as well. This "copy on update" style is what React state and many reducers rely on.
<!-- /task -->

<!-- task -->
## Independent grids

The first line holds `rows cols`. Build a grid of zeros, make a deep copy with `structuredClone` and a shallow copy with spread, then set `deep[0][0] = 1`, `shallow[0][0] = 2` and push a row of 9s to `shallow`. Print the three grids as JSON, one per line.

```javascript starter
const [rows, cols] = prompt().split(" ").map(Number);
// your code here
```

```javascript solution
const [rows, cols] = prompt().split(" ").map(Number);
const grid = Array.from({ length: rows }, () => Array(cols).fill(0));
const deep = structuredClone(grid);
const shallow = [...grid];
deep[0][0] = 1;
shallow[0][0] = 2;
shallow.push(Array(cols).fill(9));
console.log(JSON.stringify(grid));
console.log(JSON.stringify(deep));
console.log(JSON.stringify(shallow));
```

```tests
in:
2 2
out:
[[2,0],[0,0]]
[[1,0],[0,0]]
[[2,0],[0,0],[9,9]]
---
in:
1 3
out:
[[2,0,0]]
[[1,0,0]]
[[2,0,0],[9,9,9]]
---
in:
3 1
out:
[[2],[0],[0]]
[[1],[0],[0]]
[[2],[0],[0],[9]]
```

<!-- explain -->
**Theory.** `[...grid]` copies only the outer array, so its rows are the same objects as `grid`'s: `shallow[0][0] = 2` shows up in `grid`. `structuredClone` copies every level.

**Practice.** Build rows with `Array.from` and a function; `Array(rows).fill(Array(cols).fill(0))` would make every row the same array. `Array(cols).fill(0)` is fine for numbers, because numbers are not shared objects.
<!-- /task -->
