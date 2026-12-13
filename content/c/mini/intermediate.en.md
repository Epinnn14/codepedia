---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```c starter
#include <stdio.h>
#include <string.h>

enum { MAX_STUDENTS = 50, MAX_SCORES = 100, NAME_SIZE = 32 };

typedef struct {
    char name[NAME_SIZE];
    int scores[MAX_SCORES];
    int count;
} Student;

typedef struct {
    Student items[MAX_STUDENTS];
    int count;
} Gradebook;

static char message[128]; /* the text of the last error */

/* Ten times the average, rounded half up: 85.5 is 855. */
static int average10(const Student *s) {
    // your code here
    return 0;
}

/* returns NULL, or an error message */
static const char *book_add(Gradebook *b, const char *name, const char *text) {
    // your code here
    return NULL;
}

static const char *book_remove(Gradebook *b, const char *name) {
    // your code here
    return NULL;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Gradebook *b, char **words, int n) {
    // your code here
    return NULL;
}

int main(void) {
    static Gradebook book;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \t\r\n"); w && n < 8; w = strtok(NULL, " \t\r\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&book, words, n);
        if (err != NULL) {
            printf("error: %s\n", err);
        }
    }
    printf("students %d\n", book.count);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_STUDENTS = 50, MAX_SCORES = 100, NAME_SIZE = 32 };

typedef struct {
    char name[NAME_SIZE];
    int scores[MAX_SCORES];
    int count;
} Student;

typedef struct {
    Student items[MAX_STUDENTS];
    int count;
} Gradebook;

static char message[128]; /* the text of the last error */

/* Ten times the average, rounded half up: 85.5 is 855. */
static int average10(const Student *s) {
    int sum = 0;
    for (int i = 0; i < s->count; i++) {
        sum += s->scores[i];
    }
    return (sum * 10 + s->count / 2) / s->count;
}

static int best(const Student *s) {
    int m = s->scores[0];
    for (int i = 1; i < s->count; i++) {
        if (s->scores[i] > m) {
            m = s->scores[i];
        }
    }
    return m;
}

/* the value of a short run of digits, or -1 */
static int whole(const char *text) {
    size_t len = strlen(text);
    if (len == 0 || len > 6) {
        return -1;
    }
    for (size_t i = 0; i < len; i++) {
        if (!isdigit((unsigned char)text[i])) {
            return -1;
        }
    }
    return atoi(text);
}

static int find(const Gradebook *b, const char *name) {
    for (int i = 0; i < b->count; i++) {
        if (strcmp(b->items[i].name, name) == 0) {
            return i;
        }
    }
    return -1;
}

/* returns NULL, or an error message */
static const char *book_add(Gradebook *b, const char *name, const char *text) {
    int score = whole(text);
    if (score < 0 || score > 100) {
        snprintf(message, sizeof message, "bad score %s", text);
        return message;
    }
    int i = find(b, name);
    if (i < 0) {
        if (b->count == MAX_STUDENTS) {
            return "the gradebook is full";
        }
        i = b->count++;
        snprintf(b->items[i].name, NAME_SIZE, "%s", name);
        b->items[i].count = 0;
    }
    Student *s = &b->items[i];
    if (s->count < MAX_SCORES) {
        s->scores[s->count++] = score;
    }
    return NULL;
}

static const char *book_remove(Gradebook *b, const char *name) {
    int i = find(b, name);
    if (i < 0) {
        snprintf(message, sizeof message, "no student %s", name);
        return message;
    }
    memmove(&b->items[i], &b->items[i + 1], (size_t)(b->count - i - 1) * sizeof b->items[0]);
    b->count--;
    return NULL;
}

static int by_rank(const void *x, const void *y) {
    const Student *a = *(const Student *const *)x, *b = *(const Student *const *)y;
    int d = average10(b) - average10(a);
    return d != 0 ? d : strcmp(a->name, b->name);
}

/* fills out with the students in ranking order and returns how many */
static int ranking(Gradebook *b, Student **out) {
    for (int i = 0; i < b->count; i++) {
        out[i] = &b->items[i];
    }
    qsort(out, (size_t)b->count, sizeof out[0], by_rank);
    return b->count;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Gradebook *b, char **words, int n) {
    const char *command = words[0];
    Student *ranked[MAX_STUDENTS];
    if (strcmp(command, "add") == 0) {
        return n == 3 ? book_add(b, words[1], words[2]) : "usage: add <name> <score>";
    }
    if (strcmp(command, "remove") == 0) {
        if (n != 2) {
            return "usage: remove <name>";
        }
        const char *err = book_remove(b, words[1]);
        if (err == NULL) {
            printf("removed %s\n", words[1]);
        }
        return err;
    }
    if (strcmp(command, "top") == 0) {
        if (n != 2) {
            return "usage: top <k>";
        }
        int k = whole(words[1]);
        if (k < 1) {
            snprintf(message, sizeof message, "bad number %s", words[1]);
            return message;
        }
        int total = ranking(b, ranked);
        if (total == 0) {
            printf("(no students)\n");
            return NULL;
        }
        printf("top: ");
        for (int i = 0; i < k && i < total; i++) {
            printf("%s%s", i > 0 ? ", " : "", ranked[i]->name);
        }
        printf("\n");
        return NULL;
    }
    if (strcmp(command, "report") == 0) {
        int total = ranking(b, ranked);
        if (total == 0) {
            printf("(no students)\n");
        }
        for (int i = 0; i < total; i++) {
            int a = average10(ranked[i]);
            printf("%s avg %d.%d best %d n %d\n", ranked[i]->name, a / 10, a % 10, best(ranked[i]), ranked[i]->count);
        }
        return NULL;
    }
    snprintf(message, sizeof message, "unknown command %s", command);
    return message;
}

int main(void) {
    static Gradebook book;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \t\r\n"); w && n < 8; w = strtok(NULL, " \t\r\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&book, words, n);
        if (err != NULL) {
            printf("error: %s\n", err);
        }
    }
    printf("students %d\n", book.count);
    return 0;
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
