---
title: Exam: Files and data formats
---

<!-- quiz -->
1. Which mode adds to the end of a file without erasing it?
   - [ ] `"w"`
   - [x] `"a"`
   - [ ] `"r"`
   > "w" empties the file first.
2. Why call `fclose`?
   - [x] It flushes buffered data and releases the file
   - [ ] To delete the file
   - [ ] It is optional
   > Unflushed writes can be lost.
3. What do `fseek(f, 0, SEEK_END)` and `ftell(f)` give together?
   - [x] The file size in bytes
   - [ ] The number of lines
   - [ ] The file name
   > ftell reports the current position.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`, one per line. Then open the file again in append mode and add `(<count> notes)`. Finally read the file back and print it exactly. Lines are at most 200 characters.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        return 1;
    }
    // your code here
    fclose(f);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <string.h>

char *trim(char *s) {
    while (isspace((unsigned char)*s)) {
        s++;
    }
    size_t n = strlen(s);
    while (n > 0 && isspace((unsigned char)s[n - 1])) {
        s[--n] = '\0';
    }
    return s;
}

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        return 1;
    }
    char line[256];
    int count = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *text = trim(line);
        if (*text != '\0') {
            fprintf(f, "%d. %s\n", ++count, text);
        }
    }
    fclose(f);

    f = fopen("notes.txt", "a");
    fprintf(f, "(%d notes)\n", count);
    fclose(f);

    f = fopen("notes.txt", "r");
    while (fgets(line, sizeof line, f) != NULL) {
        fputs(line, stdout);
    }
    fclose(f);
    return 0;
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** Mode `"w"` creates or empties the file, so running the program twice gives the same result; `"a"` opens it for adding at the end. `fclose` flushes the buffer, which is why the file is closed before it is reopened for reading. `fputs` copies each line, newline included, to standard output.

**Practice.** `trim` returns a pointer into the same buffer: it moves the start forward and writes `'\0'` over trailing spaces.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with `fgets`, skipping the header. Lines that do not parse as `city,number` (city up to 31 characters, no extra fields) count as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`. There are at most 50 cities.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    FILE *out = fopen("temps.csv", "w");
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        fputs(line, out);
    }
    fclose(out);
    // your code here
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char city[32];
    double sum;
    int count;
} CityTemp;

int by_city(const void *a, const void *b) {
    return strcmp(((const CityTemp *)a)->city, ((const CityTemp *)b)->city);
}

int main(void) {
    FILE *out = fopen("temps.csv", "w");
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        fputs(line, out);
    }
    fclose(out);

    CityTemp cities[50];
    size_t n = 0;
    int bad = 0, first = 1;
    FILE *in = fopen("temps.csv", "r");
    while (fgets(line, sizeof line, in) != NULL) {
        if (first) {
            first = 0;
            continue;
        }
        char city[32], rest[8];
        double t;
        if (sscanf(line, "%31[^,],%lf %7s", city, &t, rest) != 2) {
            bad++;
            continue;
        }
        size_t i = 0;
        while (i < n && strcmp(cities[i].city, city) != 0) {
            i++;
        }
        if (i == n) {
            snprintf(cities[n].city, sizeof cities[n].city, "%s", city);
            cities[n].sum = 0;
            cities[n].count = 0;
            n++;
        }
        cities[i].sum += t;
        cities[i].count++;
    }
    fclose(in);
    qsort(cities, n, sizeof cities[0], by_city);
    for (size_t i = 0; i < n; i++) {
        printf("%s avg %.1f\n", cities[i].city, cities[i].sum / cities[i].count);
    }
    printf("bad lines: %d\n", bad);
    return 0;
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `%31[^,]` reads the city up to the comma, `%lf` the temperature, and a third `%7s` that must **fail** catches extra fields: `sscanf` returns 2 only for a clean line (the trailing newline is whitespace and does not count). A small array of (sum, count) records gives the averages, and `qsort` with `strcmp` sorts the cities.

**Practice.** Skipping the header with a `first` flag keeps the loop simple.
<!-- /task -->
