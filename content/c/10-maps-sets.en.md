---
title: Maps, dictionaries and sets
level: intermediate
minutes: 35
summary: C has no built-in map: lookup tables with arrays, a hash table with separate chaining written from scratch, counting words, and sets as sorted arrays or bit flags.
---

## No built-in map

The C standard library has no dictionary type. For small, fixed sets of keys, a plain array of structs and a linear search is simple and fast enough. When keys are small integers or characters, the key itself can be the index: counting letters needs only `int counts[26]`.

```c run
#include <ctype.h>
#include <stdio.h>
#include <string.h>

typedef struct {
    const char *code;
    int percent;
} Discount;

static const Discount DISCOUNTS[] = {{"HEMAT10", 10}, {"MERDEKA", 17}, {"VIP", 25}};

int discount_for(const char *code) {
    for (size_t i = 0; i < sizeof DISCOUNTS / sizeof DISCOUNTS[0]; i++) {
        if (strcmp(DISCOUNTS[i].code, code) == 0) {
            return DISCOUNTS[i].percent;
        }
    }
    return 0;
}

int main(void) {
    printf("%d %d\n", discount_for("MERDEKA"), discount_for("NOPE"));

    const char *text = "Hello Hidden Hills";
    int counts[26] = {0};
    for (const char *p = text; *p; p++) {
        if (isalpha((unsigned char)*p)) {
            counts[tolower((unsigned char)*p) - 'a']++;
        }
    }
    for (int i = 0; i < 26; i++) {
        if (counts[i] > 1) {
            printf("%c:%d ", 'a' + i, counts[i]);
        }
    }
    printf("\n");
    return 0;
}
```
```output
17 0
d:2 e:2 h:3 i:2 l:4 
```

## A hash table

For many string keys, a **hash table** gives near-constant lookups. A hash function turns the key into a number; that number modulo the table size picks a **bucket**. Keys that land in the same bucket are kept in a short linked list (separate chaining). Lookup hashes the key, then walks only that bucket's list. This is how Python's `dict` and Java's `HashMap` work inside.

<!-- diagram: hash-buckets -->

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BUCKETS 16

typedef struct Entry {
    char *key;
    int value;
    struct Entry *next;
} Entry;

typedef struct {
    Entry *buckets[BUCKETS];
} Map;

unsigned long hash(const char *s) { // djb2
    unsigned long h = 5381;
    while (*s) {
        h = h * 33 + (unsigned char)*s++;
    }
    return h;
}

int *map_get(Map *m, const char *key) {
    for (Entry *e = m->buckets[hash(key) % BUCKETS]; e; e = e->next) {
        if (strcmp(e->key, key) == 0) {
            return &e->value;
        }
    }
    return NULL;
}

int *map_put(Map *m, const char *key) { // returns the slot, creating it with 0
    int *found = map_get(m, key);
    if (found) {
        return found;
    }
    Entry *e = malloc(sizeof *e);
    size_t b = hash(key) % BUCKETS;
    e->key = malloc(strlen(key) + 1);
    strcpy(e->key, key);
    e->value = 0;
    e->next = m->buckets[b];
    m->buckets[b] = e;
    return &e->value;
}

void map_free(Map *m) {
    for (int b = 0; b < BUCKETS; b++) {
        Entry *e = m->buckets[b];
        while (e) {
            Entry *next = e->next;
            free(e->key);
            free(e);
            e = next;
        }
    }
}

int main(void) {
    Map stock = {0};
    *map_put(&stock, "rice") += 25;
    *map_put(&stock, "salt") += 4;
    *map_put(&stock, "rice") -= 5;
    int *tea = map_get(&stock, "tea");
    printf("rice %d, salt %d, tea %s\n", *map_get(&stock, "rice"), *map_get(&stock, "salt"),
           tea ? "found" : "missing");
    printf("rice is in bucket %lu\n", hash("rice") % BUCKETS);
    map_free(&stock);
    return 0;
}
```
```output
rice 20, salt 4, tea missing
rice is in bucket 8
```

`map_put` returns a pointer to the value slot, so `*map_put(&m, key) += 1` both creates and updates, like `dict.get(k, 0) + 1`. The table copies each key with `malloc` so the caller's buffer can be reused. A production table would also grow and rehash when the buckets get crowded, and real projects often use a tested library instead.

## Sets

A set answers "is this value present?". Three common C answers:

- Small integer range: a `bool seen[N]` array or the bits of an integer.
- Any sortable values: keep a sorted array without duplicates and use `bsearch`.
- Strings in large numbers: a hash table that stores keys only.

```c run
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(void) {
    int raw[] = {5, 3, 5, 9, 3, 1};
    size_t n = sizeof raw / sizeof raw[0];

    bool seen[10] = {false};
    for (size_t i = 0; i < n; i++) {
        if (seen[raw[i]]) {
            printf("duplicate %d\n", raw[i]);
        }
        seen[raw[i]] = true;
    }

    qsort(raw, n, sizeof raw[0], cmp_int);
    size_t unique = 0;
    for (size_t i = 0; i < n; i++) {
        if (unique == 0 || raw[i] != raw[unique - 1]) {
            raw[unique++] = raw[i];
        }
    }
    for (size_t i = 0; i < unique; i++) {
        printf("%d ", raw[i]);
    }
    int key = 9;
    printf("\n9 present: %d\n", bsearch(&key, raw, unique, sizeof raw[0], cmp_int) != NULL);

    unsigned days = 0;         // a set of weekdays in one int
    days |= 1u << 0 | 1u << 3; // Monday and Thursday
    printf("thursday? %d friday? %d\n", (days >> 3) & 1, (days >> 4) & 1);
    return 0;
}
```
```output
duplicate 5
duplicate 3
1 3 5 9 
9 present: 1
thursday? 1 friday? 0
```

<!-- quiz -->
1. Does the C standard library provide a hash map?
   - [ ] Yes, <map.h>
   - [x] No, you write one or use a library
   - [ ] Only in C23
   > Arrays and structs are the building blocks.
2. What does a hash function decide?
   - [x] Which bucket a key goes into
   - [ ] The order of keys
   - [ ] The value
   > hash(key) % BUCKETS.
3. How does separate chaining handle two keys in the same bucket?
   - [ ] It overwrites one
   - [x] Both live in that bucket's linked list
   - [ ] It crashes
   > Lookup walks the short list.
4. What is the simplest set for values 0 to 9?
   - [x] A `bool seen[10]` array
   - [ ] A hash table
   - [ ] A linked list
   > The value is the index.
<!-- /quiz -->
