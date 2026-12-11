---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. What does a hash table use the hash value for?
   - [x] To choose a bucket
   - [ ] To sort keys
   - [ ] To encrypt values
   > hash % number_of_buckets.
2. Why does the example map copy each key with malloc?
   - [x] So it does not depend on the caller's buffer staying unchanged
   - [ ] For speed
   - [ ] Keys must be on the heap
   > The map owns its keys and frees them.
3. Which is a simple set for lowercase letters?
   - [x] `bool seen[26]` indexed by `c - 'a'`
   - [ ] A linked list
   - [ ] A string
   > The letter is the index.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words; words are at most 31 letters; at most 1000 distinct words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char word[32];
    int count;
} WordCount;

int main(void) {
    static WordCount words[1000];
    size_t n = 0;
    // your code here
    printf("%zu\n", n);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char word[32];
    int count;
} WordCount;

static WordCount words[1000];
static size_t n = 0;

void add_word(const char *w) {
    for (size_t i = 0; i < n; i++) {
        if (strcmp(words[i].word, w) == 0) {
            words[i].count++;
            return;
        }
    }
    snprintf(words[n].word, sizeof words[n].word, "%s", w);
    words[n].count = 1;
    n++;
}

int by_count(const void *a, const void *b) {
    const WordCount *x = a, *y = b;
    if (x->count != y->count) {
        return y->count - x->count;
    }
    return strcmp(x->word, y->word);
}

int main(void) {
    char current[32];
    size_t len = 0;
    int c;
    while ((c = getchar()) != EOF) {
        if (isalpha(c)) {
            if (len < sizeof current - 1) {
                current[len++] = (char)tolower(c);
            }
        } else if (len > 0) {
            current[len] = '\0';
            add_word(current);
            len = 0;
        }
    }
    if (len > 0) {
        current[len] = '\0';
        add_word(current);
    }
    qsort(words, n, sizeof words[0], by_count);
    for (size_t i = 0; i < n && i < 3; i++) {
        printf("%s %d\n", words[i].word, words[i].count);
    }
    return 0;
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** Reading one character at a time with `getchar` and collecting letters into `current` splits words on any non-letter. The table here is an array searched linearly, which is fine for a few hundred words; a hash table would make each lookup constant time for large texts. Sorting by count descending, then by word, gives the top three.

**Practice.** Remember the last word when the input does not end with a separator.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists student ids in class A, the second in class B (integers from 0 to 999 separated by spaces; a line may be empty; ids may repeat). Print three lines: `both: …`, `only A: …`, `only B: …`, each with ids ascending separated by spaces, or `-` when empty. Use two `bool` arrays as sets.

```c starter
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

static bool in_a[1000], in_b[1000];

void read_set(bool *set) {
    char line[4096];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return;
    }
    // your code here
}

int main(void) {
    read_set(in_a);
    read_set(in_b);
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

static bool in_a[1000], in_b[1000];

void read_set(bool *set) {
    char line[4096];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return;
    }
    char *p = line, *end;
    for (long id = strtol(p, &end, 10); end != p; id = strtol(p, &end, 10)) {
        set[id] = true;
        p = end;
    }
}

void show(const char *label, bool want_a, bool want_b) {
    printf("%s:", label);
    bool any = false;
    for (int id = 0; id < 1000; id++) {
        if (in_a[id] == want_a && in_b[id] == want_b && (want_a || want_b)) {
            printf(" %d", id);
            any = true;
        }
    }
    printf("%s\n", any ? "" : " -");
}

int main(void) {
    read_set(in_a);
    read_set(in_b);
    show("both", true, true);
    show("only A", true, false);
    show("only B", false, true);
    return 0;
}
```

```tests
in:
3 1 2
2 4 3
out:
both: 2 3
only A: 1
only B: 4
---
in:
7 7 9
9
out:
both: 9
only A: 7
only B: -
---
in:

500 0
out:
both: -
only A: -
only B: 0 500
```

<!-- explain -->
**Theory.** When values come from a small known range, a `bool` array indexed by the value is the simplest and fastest set: inserting, testing and removing are one array access each, repeats are harmless, and walking the array in order gives sorted output for free. Intersection and differences are just combinations of the two flags.

**Practice.** Repeated `strtol` calls walk through a line of numbers: each call starts where the previous one ended, and stops when `end` does not move.
<!-- /task -->
