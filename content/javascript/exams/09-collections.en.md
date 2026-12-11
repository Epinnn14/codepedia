---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What does `[1, 2, 3].at(-1)` return?
   - [ ] 1
   - [x] 3
   - [ ] `undefined`
   > `at` accepts negative positions counted from the end.
2. How do you sort numbers ascending?
   - [ ] `nums.sort()`
   - [x] `nums.sort((a, b) => a - b)`
   - [ ] `nums.order()`
   > Without a compare function the items are compared as text.
3. What does `const [first, ...rest] = [1, 2, 3]` give for `rest`?
   - [x] `[2, 3]`
   - [ ] `2`
   - [ ] `[1, 2, 3]`
   > The rest element collects the remaining items into a new array.
4. Which method changes the array in place?
   - [ ] `slice`
   - [x] `splice`
   - [ ] `toSorted`
   > `slice` and `toSorted` return copies.
<!-- /quiz -->

<!-- task -->
## Second largest

Read whole numbers on one line and print the second largest **distinct** value, or `none` if there is none.

```javascript starter
const nums = prompt().split(" ").map(Number);
// your code here
```

```javascript solution
const nums = prompt().split(" ").map(Number);
const distinct = [...new Set(nums)].sort((a, b) => b - a);
console.log(distinct.length >= 2 ? distinct[1] : "none");
```

```tests
in:
3 9 4 9 7
out:
7
---
in:
5 5 5
out:
none
---
in:
42
out:
none
---
in:
-1 -5 -3
out:
-3
---
in:
1 2
out:
1
```

<!-- explain -->
**Theory.** A `Set` keeps one copy of each value; spreading it back into an array lets you sort with a numeric compare function, largest first.

**Practice.** Sorting without removing duplicates returns 9 again for `3 9 4 9 7`. Check the length before reading index 1, because reading past the end gives `undefined` silently.
<!-- /task -->

<!-- task -->
## Rotate a list

The first line holds the items (words separated by spaces), the second a whole number `k`. Rotate the list `k` steps to the right and print it separated by spaces. `k` can be larger than the list or 0.

```javascript starter
const items = prompt().split(" ");
let k = Number(prompt());
// your code here
```

```javascript solution
const items = prompt().split(" ");
let k = Number(prompt());
k %= items.length;
const rotated = [...items.slice(items.length - k), ...items.slice(0, items.length - k)];
console.log(rotated.join(" "));
```

```tests
in:
a b c d e
2
out:
d e a b c
---
in:
a b c
0
out:
a b c
---
in:
a b c
3
out:
a b c
---
in:
1 2 3 4
5
out:
4 1 2 3
---
in:
x
7
out:
x
```

<!-- explain -->
**Theory.** `slice(start, end)` copies a range; two slices joined with spread give the rotated array. `k % length` reduces any `k` to a rotation shorter than the list.

**Practice.** Use `items.length - k` as the cut point instead of `-k`: `slice(-0)` would return the whole array and break the case `k = 0`. Reduce `k` first, or rotating 4 items by 5 would do nothing.
<!-- /task -->
