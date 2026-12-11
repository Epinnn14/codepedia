---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa hasil `[1, 2, 3].at(-1)`?
   - [ ] 1
   - [x] 3
   - [ ] `undefined`
   > `at` menerima posisi negatif yang dihitung dari belakang.
2. Bagaimana mengurutkan angka menaik?
   - [ ] `nums.sort()`
   - [x] `nums.sort((a, b) => a - b)`
   - [ ] `nums.order()`
   > Tanpa fungsi pembanding, item dibandingkan sebagai teks.
3. Apa nilai `rest` dari `const [first, ...rest] = [1, 2, 3]`?
   - [x] `[2, 3]`
   - [ ] `2`
   - [ ] `[1, 2, 3]`
   > Elemen rest mengumpulkan sisa item ke array baru.
4. Method mana yang mengubah array di tempat?
   - [ ] `slice`
   - [x] `splice`
   - [ ] `toSorted`
   > `slice` dan `toSorted` mengembalikan salinan.
<!-- /quiz -->

<!-- task -->
## Terbesar kedua

Baca bilangan bulat dalam satu baris lalu cetak nilai terbesar kedua yang **berbeda**, atau `none` jika tidak ada.

```javascript starter
const nums = prompt().split(" ").map(Number);
// tulis kodemu di sini
```

```javascript solution
const nums = prompt().split(" ").map(Number);
const distinct = [...new Set(nums)].sort((a, b) => b - a);
console.log(distinct.length >= 2 ? distinct[1] : "none");
```

```tests
in:
3 9 4 9 7
out:
7
---
in:
5 5 5
out:
none
---
in:
42
out:
none
---
in:
-1 -5 -3
out:
-3
---
in:
1 2
out:
1
```

<!-- explain -->
**Teori.** `Set` menyimpan satu salinan setiap nilai; menyebarnya kembali menjadi array membuatmu bisa mengurutkan dengan fungsi pembanding angka, terbesar lebih dulu.

**Praktik.** Mengurutkan tanpa membuang duplikat menghasilkan 9 lagi untuk `3 9 4 9 7`. Periksa panjangnya sebelum membaca indeks 1, karena membaca melewati akhir diam-diam menghasilkan `undefined`.
<!-- /task -->

<!-- task -->
## Memutar list

Baris pertama berisi item (kata dipisah spasi), baris kedua bilangan bulat `k`. Putar list sebanyak `k` langkah ke kanan lalu cetak dipisah spasi. `k` bisa lebih besar dari panjang list atau 0.

```javascript starter
const items = prompt().split(" ");
let k = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const items = prompt().split(" ");
let k = Number(prompt());
k %= items.length;
const rotated = [...items.slice(items.length - k), ...items.slice(0, items.length - k)];
console.log(rotated.join(" "));
```

```tests
in:
a b c d e
2
out:
d e a b c
---
in:
a b c
0
out:
a b c
---
in:
a b c
3
out:
a b c
---
in:
1 2 3 4
5
out:
4 1 2 3
---
in:
x
7
out:
x
```

<!-- explain -->
**Teori.** `slice(awal, akhir)` menyalin sebuah rentang; dua potongan yang digabung dengan spread menghasilkan array yang sudah diputar. `k % length` memperkecil `k` berapa pun menjadi putaran yang lebih pendek dari list-nya.

**Praktik.** Pakai `items.length - k` sebagai titik potong alih-alih `-k`: `slice(-0)` mengembalikan seluruh array dan merusak kasus `k = 0`. Perkecil `k` lebih dulu, atau memutar 4 item sebanyak 5 tidak akan mengubah apa pun.
<!-- /task -->
