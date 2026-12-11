---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What does a function receive when you pass it an `int` array?
   - [ ] A copy of the array
   - [x] A pointer to the first element
   - [ ] The length
   > Pass the length separately.
2. What arguments does `qsort` need?
   - [x] Array, count, element size, comparison function
   - [ ] Only the array
   - [ ] Array and count
   > It works on any element type.
3. What does `realloc` return when it fails?
   - [ ] The old pointer
   - [x] `NULL`, leaving the old block untouched
   - [ ] It exits
   > Keep the old pointer until it succeeds.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score` (name up to 15 letters, at most 100 players). Print the players sorted by score from high to low; equal scores in alphabetical order (`strcmp`). Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4). Use `qsort`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Player;

int main(void) {
    Player players[100];
    size_t n = 0;
    while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
        n++;
    }
    // your code here
    printf("%zu\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Player;

int by_rank(const void *a, const void *b) {
    const Player *x = a, *y = b;
    if (x->score != y->score) {
        return (y->score > x->score) - (y->score < x->score);
    }
    return strcmp(x->name, y->name);
}

int main(void) {
    Player players[100];
    size_t n = 0;
    while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
        n++;
    }
    qsort(players, n, sizeof players[0], by_rank);
    size_t rank = 0;
    for (size_t i = 0; i < n; i++) {
        if (i == 0 || players[i].score != players[i - 1].score) {
            rank = i + 1;
        }
        printf("%zu. %s %d\n", rank, players[i].name, players[i].score);
    }
    return 0;
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Theory.** The comparison receives `const void *` and converts them to `const Player *`. Comparing `y` with `x` sorts high to low; ties fall through to `strcmp` on the names. `qsort` is not stable, so the tie-breaker must be part of the comparison. Shared ranks change only when the score differs from the previous player, and then jump to position `i + 1`.

**Practice.** `(y > x) - (y < x)` gives -1, 0 or 1 without the overflow risk of subtracting.
<!-- /task -->

<!-- task -->
## Growable list of numbers

Read integers until the end of input (there may be any number of them). Store them in an array that grows with `realloc`, doubling its capacity starting from 2. Print `count <n> capacity <c>`, then the numbers in reverse order separated by spaces (an empty line if there are none).

```c starter
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *items = NULL;
    size_t len = 0, cap = 0;
    int value;
    while (scanf("%d", &value) == 1) {
        // your code here
    }
    printf("count %zu capacity %zu\n", len, cap);
    free(items);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *items = NULL;
    size_t len = 0, cap = 0;
    int value;
    while (scanf("%d", &value) == 1) {
        if (len == cap) {
            size_t new_cap = cap ? cap * 2 : 2;
            int *bigger = realloc(items, new_cap * sizeof *bigger);
            if (bigger == NULL) {
                free(items);
                return 1;
            }
            items = bigger;
            cap = new_cap;
        }
        items[len++] = value;
    }
    printf("count %zu capacity %zu\n", len, cap);
    for (size_t i = len; i > 0; i--) {
        printf("%d%s", items[i - 1], i > 1 ? " " : "");
    }
    printf("\n");
    free(items);
    return 0;
}
```

```tests
in:
1 2 3
out:
count 3 capacity 4
3 2 1
---
in:
5
-1
7
8
9
out:
count 5 capacity 8
9 8 7 -1 5
---
in:
out:
count 0 capacity 0
```

<!-- explain -->
**Theory.** Doubling the capacity means only a few `realloc` calls even for many items, so appending is fast on average. `realloc(NULL, size)` acts like `malloc`, which makes the first allocation the same code path. Assign to a temporary so a failure does not lose the old block.

**Practice.** Counting down with `size_t` uses `i > 0` and `i - 1`, because an unsigned `i >= 0` is always true.
<!-- /task -->
