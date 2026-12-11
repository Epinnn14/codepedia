---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Pointer fungsi, tabel pointer fungsi sebagai interface, polimorfisme secara manual, pointer void untuk kode generik, dan macro generik tipe dengan _Generic.
---

## Pointer fungsi

Fungsi punya alamat, dan sebuah variabel bisa menyimpannya: `double (*op)(double, double) = add;` mendeklarasikan `op` sebagai pointer ke fungsi yang menerima dua double dan mengembalikan double. Memanggil `op(2, 3)` memanggil fungsi apa pun yang ditunjuknya. `typedef` membuat tipenya mudah dibaca. Pointer fungsi adalah cara C mengirim perilaku ke sana kemari, seperti yang kamu lihat pada `qsort`.

```c run
#include <stdio.h>
#include <string.h>

typedef double (*BinaryOp)(double, double);

double add(double a, double b) {
    return a + b;
}
double mul(double a, double b) {
    return a * b;
}
double power_of(double a, double b) {
    double r = 1;
    for (int i = 0; i < (int)b; i++) {
        r *= a;
    }
    return r;
}

typedef struct {
    const char *name;
    BinaryOp fn;
} Command;

int main(void) {
    Command commands[] = {{"add", add}, {"mul", mul}, {"pow", power_of}};
    const char *wanted[] = {"mul", "pow", "div"};
    for (int w = 0; w < 3; w++) {
        BinaryOp op = NULL;
        for (int i = 0; i < 3; i++) {
            if (strcmp(commands[i].name, wanted[w]) == 0) {
                op = commands[i].fn;
            }
        }
        if (op) {
            printf("%s(2, 5) = %g\n", wanted[w], op(2, 5));
        } else {
            printf("%s: unknown\n", wanted[w]);
        }
    }
    return 0;
}
```
```output
mul(2, 5) = 10
pow(2, 5) = 32
div: unknown
```

## Interface sebagai tabel fungsi

Interface menyatakan "apa pun yang bisa melakukan operasi-operasi ini". Di C, tulis struct berisi pointer fungsi (**vtable**) dan beri setiap tipe konkret pointer ke tabelnya sendiri sebagai field pertama. Kode yang bekerja pada interface memanggil lewat tabel itu dan tidak pernah perlu tahu tipe konkretnya. Begitulah file system di kernel Linux dan banyak pustaka C mewujudkan polimorfisme, dan begitulah cara kerja fungsi virtual C++ di baliknya.

```c run
#include <stdio.h>

typedef struct Shape Shape;
typedef struct {
    const char *name;
    double (*area)(const Shape *);
    double (*perimeter)(const Shape *);
} ShapeVTable;

struct Shape {
    const ShapeVTable *vt; // every shape starts with its table
};

typedef struct {
    Shape base;
    double r;
} Circle;

typedef struct {
    Shape base;
    double w, h;
} Rect;

static double circle_area(const Shape *s) {
    const Circle *c = (const Circle *)s;
    return 3.14159265 * c->r * c->r;
}
static double circle_perimeter(const Shape *s) {
    return 2 * 3.14159265 * ((const Circle *)s)->r;
}
static double rect_area(const Shape *s) {
    const Rect *r = (const Rect *)s;
    return r->w * r->h;
}
static double rect_perimeter(const Shape *s) {
    const Rect *r = (const Rect *)s;
    return 2 * (r->w + r->h);
}

static const ShapeVTable CIRCLE = {"circle", circle_area, circle_perimeter};
static const ShapeVTable RECT = {"rect", rect_area, rect_perimeter};

void describe(const Shape *s) { // knows only the interface
    printf("%-6s area %6.2f perimeter %6.2f\n", s->vt->name, s->vt->area(s), s->vt->perimeter(s));
}

int main(void) {
    Circle c = {{&CIRCLE}, 1.0};
    Rect r = {{&RECT}, 2.0, 3.5};
    const Shape *shapes[] = {&c.base, &r.base};
    for (int i = 0; i < 2; i++) {
        describe(shapes[i]);
    }
    return 0;
}
```
```output
circle area   3.14 perimeter   6.28
rect   area   7.00 perimeter  11.00
```

Karena `base` adalah field pertama, pointer ke `Circle` dan pointer ke `base`-nya berisi alamat yang sama, sehingga cast di dalam `circle_area` sah. Menambahkan segitiga berarti menulis dua fungsi dan satu tabel; `describe` tidak berubah.

## Kode generik dengan pointer void

`void *` bisa menunjuk ke apa saja. Fungsi generik menerima `void *` ditambah ukuran elemen dan pointer fungsi yang tahu cara menangani tipe sebenarnya, persis seperti `qsort`. Harganya, compiler tidak lagi bisa memeriksa tipe, sehingga kesalahan baru muncul saat program berjalan. `_Generic` dari C11 memilih ekspresi berdasarkan tipe statis argumennya, sehingga satu nama macro bisa memanggil fungsi yang tepat untuk setiap tipe.

```c run
#include <stdio.h>
#include <string.h>

// returns a pointer to the largest element, or NULL for an empty array
const void *largest(const void *base, size_t n, size_t size,
                    int (*cmp)(const void *, const void *)) {
    if (n == 0) {
        return NULL;
    }
    const char *best = base;
    for (size_t i = 1; i < n; i++) {
        const char *item = (const char *)base + i * size;
        if (cmp(item, best) > 0) {
            best = item;
        }
    }
    return best;
}

int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
int cmp_str(const void *a, const void *b) {
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

void show_int(int x) {
    printf("int %d\n", x);
}
void show_double(double x) {
    printf("double %.2f\n", x);
}
void show_str(const char *s) {
    printf("string \"%s\"\n", s);
}
#define show(x)                                                                                    \
    _Generic((x), int: show_int, double: show_double, char *: show_str, const char *: show_str)(x)

int main(void) {
    int nums[] = {3, 9, 4};
    const char *words[] = {"pear", "apple", "zebra"};
    printf("%d\n", *(const int *)largest(nums, 3, sizeof nums[0], cmp_int));
    printf("%s\n", *(const char *const *)largest(words, 3, sizeof words[0], cmp_str));
    show(42);
    show(2.5);
    show("hi");
    return 0;
}
```
```output
9
zebra
int 42
double 2.50
string "hi"
```

<!-- quiz -->
1. Apa yang dideklarasikan `double (*op)(double, double)`?
   - [x] Pointer ke fungsi yang menerima dua double dan mengembalikan double
   - [ ] Fungsi yang mengembalikan pointer
   - [ ] Array berisi double
   > Kurung di sekitar *op itu penting.
2. Apa itu vtable?
   - [x] Struct berisi pointer fungsi yang dipakai bersama semua objek sebuah tipe
   - [ ] Tabel virtual di database
   - [ ] Daftar variabel
   > Pemanggilan melewatinya saat berjalan.
3. Apa harga dari kode generik dengan `void *`?
   - [x] Compiler tidak bisa memeriksa tipe sebenarnya
   - [ ] Tidak bisa dikompilasi
   - [ ] Hanya bekerja untuk int
   > Cast yang salah adalah undefined behaviour.
4. Berdasarkan apa `_Generic` memilih?
   - [ ] Nilainya saat berjalan
   - [x] Tipe statis ekspresinya
   - [ ] Nama variabel
   > Diputuskan saat kompilasi.
<!-- /quiz -->
