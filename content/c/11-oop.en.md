---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Structs and typedef, initialising with designated initialisers, functions that take a struct pointer as "methods", constructors and destructors by convention, enums, and hiding fields with an opaque type.
---

## Structs

C has no classes, but a `struct` groups named fields into one value, and `typedef` gives it a short name. **Designated initialisers** (`.name = …`) set fields by name and zero the rest. Access fields with `.` on a value and `->` on a pointer. Assigning one struct to another copies all its fields.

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

Functions that only read take `const Account *`, which documents and enforces it. Methods in C++, Java or Python work the same way underneath: the object is passed as a hidden first argument (`this` or `self`).

## Constructors, destructors and enums

When an object owns heap memory, provide a pair of functions by convention: `thing_new` allocates and initialises, `thing_free` releases everything. An `enum` names a set of integer constants, which makes states readable and lets `switch` check them.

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

## Hiding the fields

To keep outside code from touching fields directly, a library declares only `typedef struct Counter Counter;` in its header (an **opaque type**) and defines the struct in its `.c` file. Callers can hold a `Counter *` and call the functions, but cannot see inside. This is how `FILE` in `<stdio.h>` works. In one file we can only imitate it, by convention.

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
1. Which operator accesses a field through a struct pointer?
   - [ ] `.`
   - [x] `->`
   - [ ] `::`
   > p->x is (*p).x.
2. What does `Account copy = nina;` do?
   - [x] Copies every field into a new struct
   - [ ] Makes copy point to nina
   - [ ] A compile error
   > Pointers inside are copied as addresses, though.
3. What is an opaque type?
   - [x] A struct whose fields are only visible in its own .c file
   - [ ] An encrypted struct
   - [ ] An enum
   > FILE is a well-known example.
4. Why pair `order_new` with `order_free`?
   - [x] The object owns heap memory that someone must release
   - [ ] C requires it
   - [ ] For speed
   > C has no destructors, so it is a convention.
<!-- /quiz -->
