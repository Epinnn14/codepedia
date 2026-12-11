---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Struct dan typedef, inisialisasi dengan designated initializer, fungsi yang menerima pointer struct sebagai "method", konstruktor dan destruktor menurut konvensi, enum, dan menyembunyikan field dengan tipe opaque.
---

## Struct

C tidak punya class, tetapi `struct` mengelompokkan field bernama menjadi satu nilai, dan `typedef` memberinya nama pendek. **Designated initializer** (`.name = …`) mengatur field berdasarkan nama dan membuat sisanya nol. Akses field dengan `.` pada nilai dan `->` pada pointer. Memberikan satu struct ke struct lain menyalin semua field-nya.

<!-- diagram: class-instances -->

```c run
#include <stdio.h>

typedef struct {
    char owner[20];
    long balance;
} Account;

// "methods": functions that take the object as their first argument
void deposit(Account *a, long amount) {
    a->balance += amount;
}

int withdraw(Account *a, long amount) {
    if (amount > a->balance) {
        return 0;
    }
    a->balance -= amount;
    return 1;
}

void print_account(const Account *a) {
    printf("%s: %ld\n", a->owner, a->balance);
}

int main(void) {
    Account nina = {.owner = "Nina"};
    deposit(&nina, 75000);
    printf("withdraw 100000: %d\n", withdraw(&nina, 100000));
    printf("withdraw 25000: %d\n", withdraw(&nina, 25000));
    print_account(&nina);

    Account copy = nina; // copies every field
    deposit(&copy, 1);
    print_account(&nina);
    print_account(&copy);
    return 0;
}
```
```output
withdraw 100000: 0
withdraw 25000: 1
Nina: 50000
Nina: 50000
Nina: 50001
```

Fungsi yang hanya membaca menerima `const Account *`, yang mendokumentasikan sekaligus menegakkannya. Method di C++, Java, atau Python bekerja dengan cara yang sama di baliknya: objeknya dikirim sebagai argumen pertama yang tersembunyi (`this` atau `self`).

## Konstruktor, destruktor, dan enum

Ketika sebuah objek memiliki memori heap, sediakan sepasang fungsi menurut konvensi: `thing_new` mengalokasikan dan menginisialisasi, `thing_free` melepaskan semuanya. `enum` menamai sekumpulan konstanta integer, yang membuat status mudah dibaca dan memungkinkan `switch` memeriksanya.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef enum { PENDING, PAID, SHIPPED } Status;

typedef struct {
    int id;
    char *note; // owned: allocated by order_new, freed by order_free
    Status status;
} Order;

Order *order_new(int id, const char *note) {
    Order *o = malloc(sizeof *o);
    if (o == NULL) {
        return NULL;
    }
    o->id = id;
    o->note = malloc(strlen(note) + 1);
    strcpy(o->note, note);
    o->status = PENDING;
    return o;
}

void order_free(Order *o) {
    if (o) {
        free(o->note);
        free(o);
    }
}

const char *status_name(Status s) {
    switch (s) {
        case PENDING: return "pending";
        case PAID: return "paid";
        case SHIPPED: return "shipped";
    }
    return "?";
}

int main(void) {
    Order *o = order_new(7, "leave at the door");
    printf("#%d %s (%s)\n", o->id, status_name(o->status), o->note);
    o->status = PAID;
    printf("#%d %s, status value %d\n", o->id, status_name(o->status), o->status);
    order_free(o);
    return 0;
}
```
```output
#7 pending (leave at the door)
#7 paid, status value 1
```

## Menyembunyikan field

Agar kode luar tidak menyentuh field secara langsung, sebuah pustaka hanya mendeklarasikan `typedef struct Counter Counter;` di header-nya (**tipe opaque**) dan mendefinisikan struct-nya di file `.c`. Pemanggil bisa memegang `Counter *` dan memanggil fungsinya, tetapi tidak bisa melihat isinya. Begitulah cara kerja `FILE` di `<stdio.h>`. Dalam satu file kita hanya bisa menirunya, lewat konvensi.

```c
// counter.h: what users see
typedef struct Counter Counter;
Counter *counter_new(int start);
void counter_add(Counter *c, int n);
int counter_value(const Counter *c);
void counter_free(Counter *c);

// counter.c: the only file that knows the fields
struct Counter {
    int value;
    int changes;
};
```

<!-- quiz -->
1. Operator mana yang mengakses field lewat pointer struct?
   - [ ] `.`
   - [x] `->`
   - [ ] `::`
   > p->x sama dengan (*p).x.
2. Apa yang dilakukan `Account copy = nina;`?
   - [x] Menyalin setiap field ke struct baru
   - [ ] Membuat copy menunjuk ke nina
   - [ ] Error kompilasi
   > Namun pointer di dalamnya tersalin sebagai alamat.
3. Apa itu tipe opaque?
   - [x] Struct yang field-nya hanya terlihat di file .c miliknya
   - [ ] Struct yang dienkripsi
   - [ ] Sebuah enum
   > FILE adalah contoh yang terkenal.
4. Mengapa `order_new` dipasangkan dengan `order_free`?
   - [x] Objeknya memiliki memori heap yang harus dilepas seseorang
   - [ ] C mewajibkannya
   - [ ] Demi kecepatan
   > C tidak punya destruktor, jadi itu konvensi.
<!-- /quiz -->
