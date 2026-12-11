---
title: Lists, arrays and tuples
level: intermediate
minutes: 30
summary: Fixed-size arrays, passing arrays with their length, 2D arrays, sorting with qsort, a growable array with malloc and realloc, and structs as tuples.
---

## Arrays

`int scores[5];` reserves room for exactly five ints side by side in memory. Indexes run from 0 to 4, and C does **not** check them: writing `scores[5]` silently corrupts whatever comes next. An initialiser can set the values (`{90, 75}`), and any elements not listed become 0.

When you pass an array to a function, only the address of its first element is passed, so the function cannot know the length: pass it as a separate `size_t` parameter.

<!-- diagram: list-index -->

```c run
#include <stdio.h>

double average(const int *values, size_t n) {
    long sum = 0;
    for (size_t i = 0; i < n; i++) {
        sum += values[i];
    }
    return n ? (double)sum / n : 0;
}

int main(void) {
    int scores[6] = {90, 75, 82};
    size_t n = sizeof scores / sizeof scores[0];
    for (size_t i = 0; i < n; i++) {
        printf("%d ", scores[i]);
    }
    printf("\n%.2f %.2f\n", average(scores, 3), average(scores, n));

    int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};
    grid[1][2] = 60;
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 3; c++) {
            printf("%3d", grid[r][c]);
        }
        printf("\n");
    }
    return 0;
}
```
```output
90 75 82 0 0 0 
82.33 41.17
  1  2  3
  4  5 60
```

A 2D array is stored row after row, so `grid[1][2]` is the sixth int in memory.

## Sorting and searching

`qsort` from `<stdlib.h>` sorts any array. You give it the array, the count, the size of one element and a **comparison function** that receives two `const void *` pointers and returns a negative, zero or positive int. `bsearch` finds an item in a sorted array with the same comparison. Write comparisons with `(a > b) - (a < b)` rather than `a - b`, which can overflow.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int by_value(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int by_name(const void *a, const void *b) {
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

int main(void) {
    int nums[] = {10, 9, 1, 25, 9};
    size_t n = sizeof nums / sizeof nums[0];
    qsort(nums, n, sizeof nums[0], by_value);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", nums[i]);
    }
    int key = 25;
    int *hit = bsearch(&key, nums, n, sizeof nums[0], by_value);
    printf("\n25 at index %td\n", hit ? hit - nums : -1);

    const char *names[] = {"Cici", "ana", "Budi"};
    qsort(names, 3, sizeof names[0], by_name);
    printf("%s %s %s\n", names[0], names[1], names[2]);
    return 0;
}
```
```output
1 9 9 10 25 
25 at index 4
Budi Cici ana
```

For an array of strings, each element is a `const char *`, so the comparison receives pointers **to** those pointers. `strcmp` compares bytes, which is why lower-case `ana` sorts after the capitals.

## A growable array

Fixed arrays cannot grow. For a list whose size is known only at run time, allocate memory on the **heap** with `malloc` and enlarge it with `realloc`, doubling the capacity when it is full so that adding stays fast on average. Every successful `malloc` needs exactly one `free` (lesson 17 goes deeper).

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *items;
    size_t len, cap;
} IntList;

int push(IntList *list, int value) {
    if (list->len == list->cap) {
        size_t cap = list->cap ? list->cap * 2 : 4;
        int *bigger = realloc(list->items, cap * sizeof *bigger);
        if (bigger == NULL) {
            return 0; // out of memory: the old block is still valid
        }
        list->items = bigger;
        list->cap = cap;
    }
    list->items[list->len++] = value;
    return 1;
}

int main(void) {
    IntList squares = {0};
    for (int i = 1; i <= 10; i++) {
        push(&squares, i * i);
        printf("len %zu cap %zu\n", squares.len, squares.cap);
    }
    printf("last %d\n", squares.items[squares.len - 1]);
    free(squares.items);
    return 0;
}
```
```output
len 1 cap 4
len 2 cap 4
len 3 cap 4
len 4 cap 4
len 5 cap 8
len 6 cap 8
len 7 cap 8
len 8 cap 8
len 9 cap 16
len 10 cap 16
last 100
```

`realloc` may move the block, so always assign its result to a temporary first: if it fails and you overwrite the only pointer, the old memory leaks. `IntList squares = {0};` sets every field to zero, and `realloc(NULL, …)` behaves like `malloc`.

## Tuples

C has no tuples; a small `struct` groups values of different types, and you can return it by value: `struct MinMax { int lo, hi; }`. Lesson 11 covers structs in detail.

<!-- quiz -->
1. What happens when you write `arr[10]` into a 10-element array?
   - [ ] A compile error
   - [x] Undefined behaviour: memory after the array is overwritten
   - [ ] The array grows
   > C does not check indexes.
2. Why pass the length along with an array?
   - [x] The function only receives a pointer to the first element
   - [ ] It is faster
   - [ ] qsort needs it
   > Arrays decay to pointers when passed.
3. Why write `(x > y) - (x < y)` in a comparator instead of `x - y`?
   - [x] x - y can overflow for large values
   - [ ] It sorts descending
   - [ ] qsort requires it
   > Overflow gives the wrong sign.
4. Why assign `realloc`'s result to a temporary first?
   - [x] If it returns NULL, the original pointer is still needed to free the old block
   - [ ] Style only
   - [ ] realloc returns a copy
   > Overwriting it would leak memory.
<!-- /quiz -->
