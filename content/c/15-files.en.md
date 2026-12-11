---
title: Files and data formats
level: intermediate
minutes: 25
summary: Opening files with fopen and its modes, writing with fprintf and fputs, reading lines with fgets, checking errors, binary files with fwrite and fread, and parsing CSV lines.
---

## Opening, writing and reading

`fopen(path, mode)` returns a `FILE *`, or `NULL` with `errno` set when it fails. Modes: `"r"` read, `"w"` write (creates or empties the file), `"a"` append, and a `b` suffix for binary on systems that care. The same functions you use on the console work on files: `fprintf`, `fputs`, `fgets`, `fscanf`. Always `fclose` the file, which also flushes what is still buffered.

```c run
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        perror("notes.txt");
        return 1;
    }
    fprintf(f, "buy rice\n");
    fputs("call Budi\n", f);
    fclose(f);

    f = fopen("notes.txt", "a");
    fprintf(f, "pay %s bill\n", "electricity");
    fclose(f);

    f = fopen("notes.txt", "r");
    char line[100];
    int n = 0;
    while (fgets(line, sizeof line, f) != NULL) {
        printf("%d: %s", ++n, line);
    }
    fclose(f);

    if (fopen("missing.txt", "r") == NULL) {
        printf("missing.txt: %s\n", strerror(errno));
    }
    remove("notes.txt");
    return 0;
}
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
missing.txt: No such file or directory
```

`fgets` keeps the newline, which is why `printf("%s", line)` needs no `\n`. `remove` deletes a file and returns 0 on success.

## Binary files

Text files store numbers as digits. Binary files store the raw bytes of values with `fwrite(ptr, size, count, f)` and read them back with `fread`; both return how many items they actually transferred. Binary files are compact and fast but depend on the machine's byte order and type sizes, so use them for caches, not for exchanging data.

```c run
#include <stdio.h>

typedef struct {
    int id;
    double price;
} Item;

int main(void) {
    Item items[3] = {{1, 5000}, {2, 18000.5}, {3, 12500}};
    FILE *f = fopen("items.bin", "wb");
    size_t written = fwrite(items, sizeof items[0], 3, f);
    fclose(f);

    Item loaded[10];
    f = fopen("items.bin", "rb");
    size_t count = fread(loaded, sizeof loaded[0], 10, f);
    fseek(f, 0, SEEK_END);
    long bytes = ftell(f);
    fclose(f);

    printf("wrote %zu, read %zu items, file has %ld bytes\n", written, count, bytes);
    for (size_t i = 0; i < count; i++) {
        printf("#%d %.1f\n", loaded[i].id, loaded[i].price);
    }
    remove("items.bin");
    return 0;
}
```
```output
wrote 3, read 3 items, file has 48 bytes
#1 5000.0
#2 18000.5
#3 12500.0
```

`fread` asked for 10 items and returned 3, the number actually in the file. `fseek` and `ftell` move to a position and report it, here the end of the file, which gives its size.

## Parsing CSV

For simple comma-separated data, read each line with `fgets`, then split it. `strtok` is tempting but skips empty fields and changes global state; `strchr` or `sscanf` with a scan set like `%31[^,]` (read up to 31 characters that are not commas) is more predictable. Real CSV with quoted fields needs a proper parser.

```c run
#include <stdio.h>

int main(void) {
    FILE *f = fopen("sales.csv", "w");
    fputs("item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n", f);
    fclose(f);

    f = fopen("sales.csv", "r");
    char line[128], item[32];
    int qty, line_no = 0;
    long price, total = 0;
    while (fgets(line, sizeof line, f)) {
        line_no++;
        if (line_no == 1) {
            continue; // header
        }
        if (sscanf(line, "%31[^,],%d,%ld", item, &qty, &price) != 3) {
            printf("line %d skipped\n", line_no);
            continue;
        }
        printf("%-5s %2d x %6ld\n", item, qty, price);
        total += qty * price;
    }
    fclose(f);
    remove("sales.csv");
    printf("total %ld\n", total);
    return 0;
}
```
```output
tea    2 x   5000
cake   1 x  18000
line 4 skipped
rice   3 x  12000
total 64000
```

<!-- quiz -->
1. What does `fopen` return when the file cannot be opened?
   - [ ] An empty FILE
   - [x] `NULL`, with errno set
   - [ ] -1
   > Check it before using the file.
2. What does mode `"w"` do to an existing file?
   - [ ] Appends to it
   - [x] Empties it first
   - [ ] Fails
   > Use "a" to keep the contents.
3. What does `fread(buf, size, 10, f)` return when only 3 items remain?
   - [ ] 10
   - [x] 3
   - [ ] -1
   > It reports what it actually read.
4. What does `%31[^,]` read in sscanf?
   - [x] Up to 31 characters that are not commas
   - [ ] 31 commas
   - [ ] A number
   > A scan set with a width limit.
<!-- /quiz -->
