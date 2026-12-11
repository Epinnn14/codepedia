---
title: Map, dictionary, dan set
level: intermediate
minutes: 35
summary: C tidak punya map bawaan: tabel pencarian dengan array, hash table dengan separate chaining yang ditulis dari nol, menghitung kata, dan set berupa array terurut atau bit flag.
---

## Tanpa map bawaan

Pustaka standar C tidak punya tipe dictionary. Untuk kumpulan kunci yang kecil dan tetap, array berisi struct dan pencarian linear sudah sederhana dan cukup cepat. Ketika kuncinya integer kecil atau karakter, kunci itu sendiri bisa menjadi indeks: menghitung huruf hanya butuh `int counts[26]`.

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

## Hash table

Untuk banyak kunci string, **hash table** memberi pencarian yang hampir konstan. Fungsi hash mengubah kunci menjadi angka; angka itu modulo ukuran tabel memilih sebuah **bucket**. Kunci yang jatuh di bucket yang sama disimpan dalam linked list pendek (separate chaining). Pencarian meng-hash kuncinya, lalu hanya menelusuri list bucket itu. Begitulah cara kerja `dict` di Python dan `HashMap` di Java di baliknya.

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

`map_put` mengembalikan pointer ke slot nilai, sehingga `*map_put(&m, key) += 1` sekaligus membuat dan memperbarui, seperti `dict.get(k, 0) + 1`. Tabel menyalin setiap kunci dengan `malloc` agar buffer milik pemanggil bisa dipakai ulang. Tabel untuk produksi juga akan membesar dan melakukan rehash ketika bucket mulai padat, dan proyek nyata sering memakai pustaka yang sudah teruji.

## Set

Set menjawab "apakah nilai ini ada?". Tiga jawaban umum di C:

- Rentang integer kecil: array `bool seen[N]` atau bit-bit sebuah integer.
- Nilai apa pun yang bisa diurutkan: simpan array terurut tanpa duplikat lalu pakai `bsearch`.
- String dalam jumlah besar: hash table yang hanya menyimpan kunci.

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
1. Apakah pustaka standar C menyediakan hash map?
   - [ ] Ya, <map.h>
   - [x] Tidak, kamu menulis sendiri atau memakai pustaka
   - [ ] Hanya di C23
   > Array dan struct adalah bahan dasarnya.
2. Apa yang ditentukan fungsi hash?
   - [x] Bucket mana yang menjadi tempat sebuah kunci
   - [ ] Urutan kunci
   - [ ] Nilainya
   > hash(key) % BUCKETS.
3. Bagaimana separate chaining menangani dua kunci di bucket yang sama?
   - [ ] Menimpa salah satunya
   - [x] Keduanya tinggal di linked list bucket itu
   - [ ] Crash
   > Pencarian menelusuri list pendek itu.
4. Apa set paling sederhana untuk nilai 0 sampai 9?
   - [x] Array `bool seen[10]`
   - [ ] Hash table
   - [ ] Linked list
   > Nilainya adalah indeks.
<!-- /quiz -->
