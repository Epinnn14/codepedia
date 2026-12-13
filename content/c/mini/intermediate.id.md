---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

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
    // tulis kodemu di sini
    return 0;
}

/* returns NULL, or an error message */
static const char *book_add(Gradebook *b, const char *name, const char *text) {
    // tulis kodemu di sini
    return NULL;
}

static const char *book_remove(Gradebook *b, const char *name) {
    // tulis kodemu di sini
    return NULL;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Gradebook *b, char **words, int n) {
    // tulis kodemu di sini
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
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
