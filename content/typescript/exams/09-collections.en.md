---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. Which call leaves the original array unchanged?
   - [ ] `arr.sort()`
   - [x] `arr.toSorted()`
   - [ ] `arr.reverse()`
   > `toSorted` returns a new array.
2. What is the type of `arr.pop()` for `arr: string[]`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `string[]`
   > The array might be empty.
3. What is `[name: string, age: number]`?
   - [x] A tuple type with labels
   - [ ] An object type
   - [ ] Two parameters
   > Each position has its own type.
<!-- /quiz -->

<!-- task -->
## Top three

Each line is `name score`. Print the three highest scores as `rank. name score` (fewer if there are fewer players). Ties are broken by name A to Z. Store each line as a tuple `[name: string, score: number]`.

```typescript starter
type Entry = [name: string, score: number];
const entries: Entry[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, score] = line.split(" ");
  entries.push([name, Number(score)]);
}
// your code here
```

```typescript solution
type Entry = [name: string, score: number];
const entries: Entry[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, score] = line.split(" ");
  entries.push([name, Number(score)]);
}
const top = entries.toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
for (const [i, [name, score]] of top.entries()) console.log(`${i + 1}. ${name} ${score}`);
```

```tests
in:
ana 70
budi 95
cici 80
dedi 60
out:
1. budi 95
2. cici 80
3. ana 70
---
in:
zaki 50
adi 50
out:
1. adi 50
2. zaki 50
---
in:
x 1
y 3
z 3
w 3
out:
1. w 3
2. y 3
3. z 3
```

<!-- explain -->
**Theory.** A tuple keeps the name and score together with a type for each position. The comparator returns a negative, zero or positive number; `||` moves to the name only when scores tie (difference `0`).

**Practice.** `slice(0, 3)` copes with fewer than three entries. Nested destructuring `[i, [name, score]]` unpacks the index and the tuple in one step.
<!-- /task -->

<!-- task -->
## Rotate and chunk

The first line holds numbers, the second `k size`. Print the array rotated left by `k` positions (k may exceed the length) as a JSON array, then the rotated array split into chunks of `size` elements as JSON. Write generic `rotate<T>` and `chunk<T>`; do not change the input array.

```typescript starter
function rotate<T>(items: readonly T[], k: number): T[] {
  // your code here
  return [...items];
}
function chunk<T>(items: readonly T[], size: number): T[][] {
  return [];
}

const nums = (prompt() ?? "").split(" ").map(Number);
const [k, size] = (prompt() ?? "").split(" ").map(Number);
const rotated = rotate(nums, k);
console.log(JSON.stringify(rotated));
console.log(JSON.stringify(chunk(rotated, size)));
```

```typescript solution
function rotate<T>(items: readonly T[], k: number): T[] {
  if (items.length === 0) return [];
  const s = k % items.length;
  return [...items.slice(s), ...items.slice(0, s)];
}
function chunk<T>(items: readonly T[], size: number): T[][] {
  const out: T[][] = [];
  for (let i = 0; i < items.length; i += size) out.push(items.slice(i, i + size));
  return out;
}

const nums = (prompt() ?? "").split(" ").map(Number);
const [k, size] = (prompt() ?? "").split(" ").map(Number);
const rotated = rotate(nums, k);
console.log(JSON.stringify(rotated));
console.log(JSON.stringify(chunk(rotated, size)));
```

```tests
in:
1 2 3 4 5
2 2
out:
[3,4,5,1,2]
[[3,4],[5,1],[2]]
---
in:
7 8 9
4 3
out:
[8,9,7]
[[8,9,7]]
---
in:
1 2 3 4
0 1
out:
[1,2,3,4]
[[1],[2],[3],[4]]
```

<!-- explain -->
**Theory.** A type parameter `<T>` makes the helpers work for any element type while keeping it: `rotate` of a `number[]` returns `number[]`. `readonly T[]` promises not to change the input.

**Practice.** `k % length` handles large shifts, and `slice` with a step of `size` builds chunks; the last chunk may be shorter. Both functions build new arrays instead of mutating.
<!-- /task -->
