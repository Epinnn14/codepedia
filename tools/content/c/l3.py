import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'c'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Fixed-size arrays, passing arrays with their length, 2D arrays, sorting with qsort, a growable array with malloc and realloc, and structs as tuples.',
   'Array berukuran tetap, mengirim array beserta panjangnya, array 2D, mengurutkan dengan qsort, array yang bisa bertambah dengan malloc dan realloc, serta struct sebagai tuple.'),
  30, [
  M('''
  ## Arrays

  `int scores[5];` reserves room for exactly five ints side by side in memory. Indexes run from 0 to 4, and C does **not** check them: writing `scores[5]` silently corrupts whatever comes next. An initialiser can set the values (`{90, 75}`), and any elements not listed become 0.

  When you pass an array to a function, only the address of its first element is passed, so the function cannot know the length: pass it as a separate `size_t` parameter.
  ''', '''
  ## Array

  `int scores[5];` menyediakan tempat untuk tepat lima int yang berdampingan di memori. Indeksnya dari 0 sampai 4, dan C **tidak** memeriksanya: menulis `scores[5]` diam-diam merusak apa pun yang berada setelahnya. Penginisialisasi bisa mengatur nilainya (`{90, 75}`), dan elemen yang tidak disebut menjadi 0.

  Ketika kamu mengirim array ke fungsi, hanya alamat elemen pertamanya yang dikirim, sehingga fungsi tidak bisa mengetahui panjangnya: kirim panjangnya sebagai parameter `size_t` tersendiri.
  '''),
  D('list-index'),
  R(CF(r'''
  #include <stdio.h>

  double average(const int *values, size_t n) {
      long sum = 0;
      for (size_t i = 0; i < n; i++) {
          sum += values[i];
      }
      return n ? (double)sum / n : 0;
  }

  int main(void) {
      int scores[6] = {90, 75, 82};
      size_t n = sizeof scores / sizeof scores[0];
      for (size_t i = 0; i < n; i++) {
          printf("%d ", scores[i]);
      }
      printf("\n%.2f %.2f\n", average(scores, 3), average(scores, n));

      int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};
      grid[1][2] = 60;
      for (int r = 0; r < 2; r++) {
          for (int c = 0; c < 3; c++) {
              printf("%3d", grid[r][c]);
          }
          printf("\n");
      }
      return 0;
  }
  ''')),
  M('''
  A 2D array is stored row after row, so `grid[1][2]` is the sixth int in memory.

  ## Sorting and searching

  `qsort` from `<stdlib.h>` sorts any array. You give it the array, the count, the size of one element and a **comparison function** that receives two `const void *` pointers and returns a negative, zero or positive int. `bsearch` finds an item in a sorted array with the same comparison. Write comparisons with `(a > b) - (a < b)` rather than `a - b`, which can overflow.
  ''', '''
  Array 2D disimpan baris demi baris, jadi `grid[1][2]` adalah int keenam di memori.

  ## Mengurutkan dan mencari

  `qsort` dari `<stdlib.h>` mengurutkan array apa pun. Kamu memberinya array, jumlah elemen, ukuran satu elemen, dan **fungsi pembanding** yang menerima dua pointer `const void *` dan mengembalikan int negatif, nol, atau positif. `bsearch` mencari item di array terurut dengan pembanding yang sama. Tulis pembanding dengan `(a > b) - (a < b)` alih-alih `a - b`, yang bisa overflow.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>
  #include <string.h>

  int by_value(const void *a, const void *b) {
      int x = *(const int *)a, y = *(const int *)b;
      return (x > y) - (x < y);
  }

  int by_name(const void *a, const void *b) {
      return strcmp(*(const char *const *)a, *(const char *const *)b);
  }

  int main(void) {
      int nums[] = {10, 9, 1, 25, 9};
      size_t n = sizeof nums / sizeof nums[0];
      qsort(nums, n, sizeof nums[0], by_value);
      for (size_t i = 0; i < n; i++) {
          printf("%d ", nums[i]);
      }
      int key = 25;
      int *hit = bsearch(&key, nums, n, sizeof nums[0], by_value);
      printf("\n25 at index %td\n", hit ? hit - nums : -1);

      const char *names[] = {"Cici", "ana", "Budi"};
      qsort(names, 3, sizeof names[0], by_name);
      printf("%s %s %s\n", names[0], names[1], names[2]);
      return 0;
  }
  ''')),
  M('''
  For an array of strings, each element is a `const char *`, so the comparison receives pointers **to** those pointers. `strcmp` compares bytes, which is why lower-case `ana` sorts after the capitals.

  ## A growable array

  Fixed arrays cannot grow. For a list whose size is known only at run time, allocate memory on the **heap** with `malloc` and enlarge it with `realloc`, doubling the capacity when it is full so that adding stays fast on average. Every successful `malloc` needs exactly one `free` (lesson 17 goes deeper).
  ''', '''
  Untuk array berisi string, setiap elemennya adalah `const char *`, jadi pembanding menerima pointer **ke** pointer-pointer itu. `strcmp` membandingkan byte, itulah sebabnya `ana` yang berhuruf kecil berada setelah huruf kapital.

  ## Array yang bisa bertambah

  Array tetap tidak bisa bertambah. Untuk list yang ukurannya baru diketahui saat program berjalan, alokasikan memori di **heap** dengan `malloc` dan perbesar dengan `realloc`, menggandakan kapasitas ketika penuh agar penambahan tetap cepat secara rata-rata. Setiap `malloc` yang berhasil butuh tepat satu `free` (pelajaran 17 membahas lebih dalam).
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>

  typedef struct {
      int *items;
      size_t len, cap;
  } IntList;

  int push(IntList *list, int value) {
      if (list->len == list->cap) {
          size_t cap = list->cap ? list->cap * 2 : 4;
          int *bigger = realloc(list->items, cap * sizeof *bigger);
          if (bigger == NULL) {
              return 0; // out of memory: the old block is still valid
          }
          list->items = bigger;
          list->cap = cap;
      }
      list->items[list->len++] = value;
      return 1;
  }

  int main(void) {
      IntList squares = {0};
      for (int i = 1; i <= 10; i++) {
          push(&squares, i * i);
          printf("len %zu cap %zu\n", squares.len, squares.cap);
      }
      printf("last %d\n", squares.items[squares.len - 1]);
      free(squares.items);
      return 0;
  }
  ''')),
  M('''
  `realloc` may move the block, so always assign its result to a temporary first: if it fails and you overwrite the only pointer, the old memory leaks. `IntList squares = {0};` sets every field to zero, and `realloc(NULL, …)` behaves like `malloc`.

  ## Tuples

  C has no tuples; a small `struct` groups values of different types, and you can return it by value: `struct MinMax { int lo, hi; }`. Lesson 11 covers structs in detail.
  ''', '''
  `realloc` bisa memindahkan bloknya, jadi selalu simpan hasilnya ke variabel sementara dulu: jika gagal dan kamu menimpa satu-satunya pointer, memori lama bocor. `IntList squares = {0};` mengatur semua field menjadi nol, dan `realloc(NULL, …)` berperilaku seperti `malloc`.

  ## Tuple

  C tidak punya tuple; `struct` kecil mengelompokkan nilai bertipe berbeda, dan kamu bisa mengembalikannya sebagai nilai: `struct MinMax { int lo, hi; }`. Pelajaran 11 membahas struct secara rinci.
  '''),
], [
  Q(('What happens when you write `arr[10]` into a 10-element array?', 'Apa yang terjadi ketika kamu menulis ke `arr[10]` pada array berisi 10 elemen?'),
    [('A compile error', 'Error kompilasi'), ('Undefined behaviour: memory after the array is overwritten', 'Undefined behaviour: memori setelah array tertimpa'), ('The array grows', 'Array-nya bertambah')], 1,
    ('C does not check indexes.', 'C tidak memeriksa indeks.')),
  Q(('Why pass the length along with an array?', 'Mengapa panjang dikirim bersama array?'),
    [('The function only receives a pointer to the first element', 'Fungsi hanya menerima pointer ke elemen pertama'), ('It is faster', 'Lebih cepat'), ('qsort needs it', 'qsort membutuhkannya')], 0,
    ('Arrays decay to pointers when passed.', 'Array berubah menjadi pointer saat dikirim.')),
  Q(('Why write `(x > y) - (x < y)` in a comparator instead of `x - y`?', 'Mengapa menulis `(x > y) - (x < y)` di pembanding alih-alih `x - y`?'),
    [('x - y can overflow for large values', 'x - y bisa overflow untuk nilai besar'), ('It sorts descending', 'Mengurutkan menurun'), ('qsort requires it', 'qsort mewajibkannya')], 0,
    ('Overflow gives the wrong sign.', 'Overflow memberi tanda yang salah.')),
  Q(('Why assign `realloc`\'s result to a temporary first?', 'Mengapa hasil `realloc` disimpan ke variabel sementara dulu?'),
    [('If it returns NULL, the original pointer is still needed to free the old block', 'Jika mengembalikan NULL, pointer asli masih dibutuhkan untuk membebaskan blok lama'), ('Style only', 'Hanya gaya'), ('realloc returns a copy', 'realloc mengembalikan salinan')], 0,
    ('Overwriting it would leak memory.', 'Menimpanya akan membocorkan memori.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('C has no built-in map: lookup tables with arrays, a hash table with separate chaining written from scratch, counting words, and sets as sorted arrays or bit flags.',
   'C tidak punya map bawaan: tabel pencarian dengan array, hash table dengan separate chaining yang ditulis dari nol, menghitung kata, dan set berupa array terurut atau bit flag.'),
  35, [
  M('''
  ## No built-in map

  The C standard library has no dictionary type. For small, fixed sets of keys, a plain array of structs and a linear search is simple and fast enough. When keys are small integers or characters, the key itself can be the index: counting letters needs only `int counts[26]`.
  ''', '''
  ## Tanpa map bawaan

  Pustaka standar C tidak punya tipe dictionary. Untuk kumpulan kunci yang kecil dan tetap, array berisi struct dan pencarian linear sudah sederhana dan cukup cepat. Ketika kuncinya integer kecil atau karakter, kunci itu sendiri bisa menjadi indeks: menghitung huruf hanya butuh `int counts[26]`.
  '''),
  R(CF(r'''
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
  ''')),
  M('''
  ## A hash table

  For many string keys, a **hash table** gives near-constant lookups. A hash function turns the key into a number; that number modulo the table size picks a **bucket**. Keys that land in the same bucket are kept in a short linked list (separate chaining). Lookup hashes the key, then walks only that bucket's list. This is how Python's `dict` and Java's `HashMap` work inside.
  ''', '''
  ## Hash table

  Untuk banyak kunci string, **hash table** memberi pencarian yang hampir konstan. Fungsi hash mengubah kunci menjadi angka; angka itu modulo ukuran tabel memilih sebuah **bucket**. Kunci yang jatuh di bucket yang sama disimpan dalam linked list pendek (separate chaining). Pencarian meng-hash kuncinya, lalu hanya menelusuri list bucket itu. Begitulah cara kerja `dict` di Python dan `HashMap` di Java di baliknya.
  '''),
  D('hash-buckets'),
  R(CF(r'''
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
  ''')),
  M('''
  `map_put` returns a pointer to the value slot, so `*map_put(&m, key) += 1` both creates and updates, like `dict.get(k, 0) + 1`. The table copies each key with `malloc` so the caller's buffer can be reused. A production table would also grow and rehash when the buckets get crowded, and real projects often use a tested library instead.

  ## Sets

  A set answers "is this value present?". Three common C answers:

  - Small integer range: a `bool seen[N]` array or the bits of an integer.
  - Any sortable values: keep a sorted array without duplicates and use `bsearch`.
  - Strings in large numbers: a hash table that stores keys only.
  ''', '''
  `map_put` mengembalikan pointer ke slot nilai, sehingga `*map_put(&m, key) += 1` sekaligus membuat dan memperbarui, seperti `dict.get(k, 0) + 1`. Tabel menyalin setiap kunci dengan `malloc` agar buffer milik pemanggil bisa dipakai ulang. Tabel untuk produksi juga akan membesar dan melakukan rehash ketika bucket mulai padat, dan proyek nyata sering memakai pustaka yang sudah teruji.

  ## Set

  Set menjawab "apakah nilai ini ada?". Tiga jawaban umum di C:

  - Rentang integer kecil: array `bool seen[N]` atau bit-bit sebuah integer.
  - Nilai apa pun yang bisa diurutkan: simpan array terurut tanpa duplikat lalu pakai `bsearch`.
  - String dalam jumlah besar: hash table yang hanya menyimpan kunci.
  '''),
  R(CF(r'''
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

      unsigned days = 0;           // a set of weekdays in one int
      days |= 1u << 0 | 1u << 3;   // Monday and Thursday
      printf("thursday? %d friday? %d\n", (days >> 3) & 1, (days >> 4) & 1);
      return 0;
  }
  ''')),
], [
  Q(('Does the C standard library provide a hash map?', 'Apakah pustaka standar C menyediakan hash map?'),
    [('Yes, <map.h>', 'Ya, <map.h>'), ('No, you write one or use a library', 'Tidak, kamu menulis sendiri atau memakai pustaka'), ('Only in C23', 'Hanya di C23')], 1,
    ('Arrays and structs are the building blocks.', 'Array dan struct adalah bahan dasarnya.')),
  Q(('What does a hash function decide?', 'Apa yang ditentukan fungsi hash?'),
    [('Which bucket a key goes into', 'Bucket mana yang menjadi tempat sebuah kunci'), ('The order of keys', 'Urutan kunci'), ('The value', 'Nilainya')], 0,
    ('hash(key) % BUCKETS.', 'hash(key) % BUCKETS.')),
  Q(('How does separate chaining handle two keys in the same bucket?', 'Bagaimana separate chaining menangani dua kunci di bucket yang sama?'),
    [('It overwrites one', 'Menimpa salah satunya'), ('Both live in that bucket\'s linked list', 'Keduanya tinggal di linked list bucket itu'), ('It crashes', 'Crash')], 1,
    ('Lookup walks the short list.', 'Pencarian menelusuri list pendek itu.')),
  Q(('What is the simplest set for values 0 to 9?', 'Apa set paling sederhana untuk nilai 0 sampai 9?'),
    [('A `bool seen[10]` array', 'Array `bool seen[10]`'), ('A hash table', 'Hash table'), ('A linked list', 'Linked list')], 0,
    ('The value is the index.', 'Nilainya adalah indeks.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Structs and typedef, initialising with designated initialisers, functions that take a struct pointer as "methods", constructors and destructors by convention, enums, and hiding fields with an opaque type.',
   'Struct dan typedef, inisialisasi dengan designated initializer, fungsi yang menerima pointer struct sebagai "method", konstruktor dan destruktor menurut konvensi, enum, dan menyembunyikan field dengan tipe opaque.'),
  30, [
  M('''
  ## Structs

  C has no classes, but a `struct` groups named fields into one value, and `typedef` gives it a short name. **Designated initialisers** (`.name = …`) set fields by name and zero the rest. Access fields with `.` on a value and `->` on a pointer. Assigning one struct to another copies all its fields.
  ''', '''
  ## Struct

  C tidak punya class, tetapi `struct` mengelompokkan field bernama menjadi satu nilai, dan `typedef` memberinya nama pendek. **Designated initializer** (`.name = …`) mengatur field berdasarkan nama dan membuat sisanya nol. Akses field dengan `.` pada nilai dan `->` pada pointer. Memberikan satu struct ke struct lain menyalin semua field-nya.
  '''),
  D('class-instances'),
  R(CF(r'''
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
  ''')),
  M('''
  Functions that only read take `const Account *`, which documents and enforces it. Methods in C++, Java or Python work the same way underneath: the object is passed as a hidden first argument (`this` or `self`).

  ## Constructors, destructors and enums

  When an object owns heap memory, provide a pair of functions by convention: `thing_new` allocates and initialises, `thing_free` releases everything. An `enum` names a set of integer constants, which makes states readable and lets `switch` check them.
  ''', '''
  Fungsi yang hanya membaca menerima `const Account *`, yang mendokumentasikan sekaligus menegakkannya. Method di C++, Java, atau Python bekerja dengan cara yang sama di baliknya: objeknya dikirim sebagai argumen pertama yang tersembunyi (`this` atau `self`).

  ## Konstruktor, destruktor, dan enum

  Ketika sebuah objek memiliki memori heap, sediakan sepasang fungsi menurut konvensi: `thing_new` mengalokasikan dan menginisialisasi, `thing_free` melepaskan semuanya. `enum` menamai sekumpulan konstanta integer, yang membuat status mudah dibaca dan memungkinkan `switch` memeriksanya.
  '''),
  R(CF(r'''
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
  ''')),
  M('''
  ## Hiding the fields

  To keep outside code from touching fields directly, a library declares only `typedef struct Counter Counter;` in its header (an **opaque type**) and defines the struct in its `.c` file. Callers can hold a `Counter *` and call the functions, but cannot see inside. This is how `FILE` in `<stdio.h>` works. In one file we can only imitate it, by convention.
  ''', '''
  ## Menyembunyikan field

  Agar kode luar tidak menyentuh field secara langsung, sebuah pustaka hanya mendeklarasikan `typedef struct Counter Counter;` di header-nya (**tipe opaque**) dan mendefinisikan struct-nya di file `.c`. Pemanggil bisa memegang `Counter *` dan memanggil fungsinya, tetapi tidak bisa melihat isinya. Begitulah cara kerja `FILE` di `<stdio.h>`. Dalam satu file kita hanya bisa menirunya, lewat konvensi.
  '''),
  S('''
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
  '''),
], [
  Q(('Which operator accesses a field through a struct pointer?', 'Operator mana yang mengakses field lewat pointer struct?'),
    [('`.`', '`.`'), ('`->`', '`->`'), ('`::`', '`::`')], 1,
    ('p->x is (*p).x.', 'p->x sama dengan (*p).x.')),
  Q(('What does `Account copy = nina;` do?', 'Apa yang dilakukan `Account copy = nina;`?'),
    [('Copies every field into a new struct', 'Menyalin setiap field ke struct baru'), ('Makes copy point to nina', 'Membuat copy menunjuk ke nina'), ('A compile error', 'Error kompilasi')], 0,
    ('Pointers inside are copied as addresses, though.', 'Namun pointer di dalamnya tersalin sebagai alamat.')),
  Q(('What is an opaque type?', 'Apa itu tipe opaque?'),
    [('A struct whose fields are only visible in its own .c file', 'Struct yang field-nya hanya terlihat di file .c miliknya'), ('An encrypted struct', 'Struct yang dienkripsi'), ('An enum', 'Sebuah enum')], 0,
    ('FILE is a well-known example.', 'FILE adalah contoh yang terkenal.')),
  Q(('Why pair `order_new` with `order_free`?', 'Mengapa `order_new` dipasangkan dengan `order_free`?'),
    [('The object owns heap memory that someone must release', 'Objeknya memiliki memori heap yang harus dilepas seseorang'), ('C requires it', 'C mewajibkannya'), ('For speed', 'Demi kecepatan')], 0,
    ('C has no destructors, so it is a convention.', 'C tidak punya destruktor, jadi itu konvensi.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Function pointers, a table of function pointers as an interface, polymorphism by hand, void pointers for generic code, and type-generic macros with _Generic.',
   'Pointer fungsi, tabel pointer fungsi sebagai interface, polimorfisme secara manual, pointer void untuk kode generik, dan macro generik tipe dengan _Generic.'),
  30, [
  M('''
  ## Function pointers

  A function has an address, and a variable can hold it: `double (*op)(double, double) = add;` declares `op` as a pointer to a function taking two doubles and returning a double. Calling `op(2, 3)` calls whatever function it points to. A `typedef` makes the type readable. Function pointers are how C passes behaviour around, as you saw with `qsort`.
  ''', '''
  ## Pointer fungsi

  Fungsi punya alamat, dan sebuah variabel bisa menyimpannya: `double (*op)(double, double) = add;` mendeklarasikan `op` sebagai pointer ke fungsi yang menerima dua double dan mengembalikan double. Memanggil `op(2, 3)` memanggil fungsi apa pun yang ditunjuknya. `typedef` membuat tipenya mudah dibaca. Pointer fungsi adalah cara C mengirim perilaku ke sana kemari, seperti yang kamu lihat pada `qsort`.
  '''),
  R(CF(r'''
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
  ''')),
  M('''
  ## An interface as a table of functions

  An interface says "anything that can do these operations". In C, write a struct of function pointers (a **vtable**) and give every concrete type a pointer to its own table as the first field. Code that works on the interface calls through the table and never needs to know the concrete type. This is how the Linux kernel's file systems and many C libraries do polymorphism, and how C++ virtual functions work inside.
  ''', '''
  ## Interface sebagai tabel fungsi

  Interface menyatakan "apa pun yang bisa melakukan operasi-operasi ini". Di C, tulis struct berisi pointer fungsi (**vtable**) dan beri setiap tipe konkret pointer ke tabelnya sendiri sebagai field pertama. Kode yang bekerja pada interface memanggil lewat tabel itu dan tidak pernah perlu tahu tipe konkretnya. Begitulah file system di kernel Linux dan banyak pustaka C mewujudkan polimorfisme, dan begitulah cara kerja fungsi virtual C++ di baliknya.
  '''),
  R(CF(r'''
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
  ''')),
  M('''
  Because `base` is the first field, a pointer to a `Circle` and a pointer to its `base` hold the same address, which makes the casts inside `circle_area` valid. Adding a triangle means writing two functions and a table; `describe` does not change.

  ## Generic code with void pointers

  `void *` can point to anything. Generic functions take a `void *` plus the element size and a function pointer that knows how to handle the real type, exactly like `qsort`. The price is that the compiler can no longer check types, so mistakes show up at run time. C11's `_Generic` picks an expression by the static type of its argument, which lets one macro name call the right function for each type.
  ''', '''
  Karena `base` adalah field pertama, pointer ke `Circle` dan pointer ke `base`-nya berisi alamat yang sama, sehingga cast di dalam `circle_area` sah. Menambahkan segitiga berarti menulis dua fungsi dan satu tabel; `describe` tidak berubah.

  ## Kode generik dengan pointer void

  `void *` bisa menunjuk ke apa saja. Fungsi generik menerima `void *` ditambah ukuran elemen dan pointer fungsi yang tahu cara menangani tipe sebenarnya, persis seperti `qsort`. Harganya, compiler tidak lagi bisa memeriksa tipe, sehingga kesalahan baru muncul saat program berjalan. `_Generic` dari C11 memilih ekspresi berdasarkan tipe statis argumennya, sehingga satu nama macro bisa memanggil fungsi yang tepat untuk setiap tipe.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <string.h>

  // returns a pointer to the largest element, or NULL for an empty array
  const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *)) {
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
  #define show(x) _Generic((x), int: show_int, double: show_double, char *: show_str, const char *: show_str)(x)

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
  ''')),
], [
  Q(('What does `double (*op)(double, double)` declare?', 'Apa yang dideklarasikan `double (*op)(double, double)`?'),
    [('A pointer to a function taking two doubles and returning a double', 'Pointer ke fungsi yang menerima dua double dan mengembalikan double'), ('A function returning a pointer', 'Fungsi yang mengembalikan pointer'), ('An array of doubles', 'Array berisi double')], 0,
    ('The parentheses around *op matter.', 'Kurung di sekitar *op itu penting.')),
  Q(('What is a vtable?', 'Apa itu vtable?'),
    [('A struct of function pointers shared by all objects of a type', 'Struct berisi pointer fungsi yang dipakai bersama semua objek sebuah tipe'), ('A virtual table in a database', 'Tabel virtual di database'), ('A list of variables', 'Daftar variabel')], 0,
    ('Calls go through it at run time.', 'Pemanggilan melewatinya saat berjalan.')),
  Q(('What is the cost of `void *` generic code?', 'Apa harga dari kode generik dengan `void *`?'),
    [('The compiler cannot check the real types', 'Compiler tidak bisa memeriksa tipe sebenarnya'), ('It cannot be compiled', 'Tidak bisa dikompilasi'), ('It only works for ints', 'Hanya bekerja untuk int')], 0,
    ('A wrong cast is undefined behaviour.', 'Cast yang salah adalah undefined behaviour.')),
  Q(('What does `_Generic` choose by?', 'Berdasarkan apa `_Generic` memilih?'),
    [('The value at run time', 'Nilainya saat berjalan'), ('The static type of the expression', 'Tipe statis ekspresinya'), ('The variable name', 'Nama variabel')], 1,
    ('It is resolved at compile time.', 'Diputuskan saat kompilasi.')),
])
