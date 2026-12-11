---
title: List, array, dan tuple
level: intermediate
minutes: 30
summary: Array yang bisa bertambah dan berkurang, indeks, slice dan splice, mengurutkan dengan benar, mencari, destructuring dan spread, serta array bersarang.
---

## Array

Array menyimpan nilai secara berurutan dan boleh mencampur tipe. Membaca `nilai[i]` langsung cepat berapa pun panjangnya. `length` adalah jumlahnya; `at(-1)` membaca dari belakang.

<!-- diagram: list-index -->

```javascript run
const nilai = [72, 88, 95];
nilai.push(64);           // tambah di akhir
console.log(nilai, nilai.length, nilai[0], nilai.at(-1));
console.log(nilai.slice(1, 3), nilai[10]);
nilai.unshift(100);       // tambah di awal
const terakhir = nilai.pop();
const pertama = nilai.shift();
console.log(pertama, terakhir, nilai);
```
```output
[ 72, 88, 95, 64 ] 4 72 64
[ 88, 95 ] undefined
100 64 [ 72, 88, 95 ]
```

Membaca melewati akhir menghasilkan `undefined`, bukan error. `push`/`pop` di akhir cepat; `unshift`/`shift` di awal harus menggeser setiap item.

## splice: mengubah di tengah

`slice(awal, akhir)` menyalin sebagian dan membiarkan array apa adanya. `splice(awal, jumlah, ...item)` **mengubah** array: menghapus `jumlah` item di posisi `awal` lalu menyisipkan yang baru, dan mengembalikan item yang dihapus.

```javascript run
const letters = ["a", "b", "c", "d", "e"];
const removed = letters.splice(1, 2, "X", "Y", "Z");
console.log(removed, letters);
letters.splice(-1, 1);
console.log(letters, letters.toSpliced(0, 1), letters);
```
```output
[ 'b', 'c' ] [ 'a', 'X', 'Y', 'Z', 'd', 'e' ]
[ 'a', 'X', 'Y', 'Z', 'd' ] [ 'X', 'Y', 'Z', 'd' ] [ 'a', 'X', 'Y', 'Z', 'd' ]
```

Method yang lebih baru (`toSpliced`, `toSorted`, `toReversed`, `with`) mengembalikan **salinan** yang sudah diubah alih-alih mengubah aslinya, sehingga tidak ada kejutan ketika array dipakai bersama.

## Mengurutkan dengan benar

`sort()` tanpa argumen mengubah item menjadi string lalu membandingkannya, sehingga `10` diletakkan sebelum `9`. Selalu berikan fungsi pembanding untuk angka. `sort` mengubah array di tempat; `toSorted` mengembalikan array baru.

```javascript run
const nums = [10, 9, 1, 100, 25];
console.log([...nums].sort());
console.log(nums.toSorted((a, b) => a - b), nums.toSorted((a, b) => b - a));
const people = [{ name: "Rina", age: 30 }, { name: "Andi", age: 25 }, { name: "Budi", age: 30 }];
const byAgeThenName = people.toSorted((p, q) => q.age - p.age || p.name.localeCompare(q.name));
console.log(byAgeThenName.map((p) => `${p.name} ${p.age}`));
```
```output
[ 1, 10, 100, 25, 9 ]
[ 1, 9, 10, 25, 100 ] [ 100, 25, 10, 9, 1 ]
[ 'Budi 30', 'Rina 30', 'Andi 25' ]
```

Fungsi pembanding mengembalikan angka negatif jika `a` lebih dulu, positif jika `b` lebih dulu, dan 0 untuk mempertahankan urutannya. `||` menyambung kunci kedua untuk nilai yang seri. Pengurutannya stabil: item yang sama tetap pada urutan aslinya.

## Mencari dan mengubah

`includes` dan `indexOf` mencari sebuah nilai; `find`, `findIndex`, `some`, dan `every` menerima fungsi uji. `map` mengubah setiap item dan `filter` menyimpan sebagiannya (pelajaran 16 membahas lebih jauh).

```javascript run
const prices = [12000, 4500, 30000, 8000];
console.log(prices.includes(4500), prices.indexOf(999));
console.log(prices.find((p) => p > 10000), prices.findIndex((p) => p > 10000));
console.log(prices.some((p) => p > 25000), prices.every((p) => p > 1000));
console.log(prices.map((p) => p * 2), prices.filter((p) => p < 10000));
console.log(Math.max(...prices), prices.reduce((a, b) => a + b, 0));
```
```output
true -1
12000 0
true true
[ 24000, 9000, 60000, 16000 ] [ 4500, 8000 ]
30000 54500
```

## Destructuring, spread, dan "tuple"

JavaScript tidak punya tipe tuple; array pendek dengan panjang tetap memainkan peran itu. Destructuring membongkarnya menjadi nama-nama, dan spread (`...`) menyalin atau menggabungkan array.

```javascript run
const point = [3, 4];
const [x, y] = point;
const [head, ...rest] = [1, 2, 3, 4];
let a = 1, b = 2;
[a, b] = [b, a];
console.log(x, y, head, rest, a, b);
const merged = [...rest, ...point, 99];
const grid = Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => r * 3 + c));
console.log(merged, grid, grid[1][2], grid.flat());
```
```output
3 4 1 [ 2, 3, 4 ] 2 1
[ 2, 3, 4, 3, 4, 99 ] [ [ 0, 1, 2 ], [ 3, 4, 5 ], [ 6, 7, 8 ] ] 5 [
  0, 1, 2, 3, 4,
  5, 6, 7, 8
]
```

Bangun array bersarang dengan `Array.from` dan sebuah fungsi. `Array(3).fill([])` akan menaruh array dalam yang **sama** di setiap slot (pelajaran 17 menjelaskan alasannya).

<!-- quiz -->
1. Apa hasil `[10, 9, 1].sort()`?
   - [ ] `[1, 9, 10]`
   - [x] `[1, 10, 9]`
   - [ ] `[10, 9, 1]`
   > Tanpa fungsi pembanding, item dibandingkan sebagai string: "1" < "10" < "9".
2. Apa beda `slice` dan `splice`?
   - [ ] Tidak ada
   - [x] `slice` menyalin sebagian; `splice` mengubah array
   - [ ] `splice` hanya untuk string
   > `splice` menghapus dan menyisipkan di tempat lalu mengembalikan item yang dihapus.
3. Apa hasil `arr[100]` untuk array yang pendek?
   - [x] `undefined`
   - [ ] `RangeError`
   - [ ] `null`
   > Membaca melewati akhir bukan error di JavaScript.
4. Mana yang mengembalikan **salinan** terurut dan membiarkan aslinya?
   - [ ] `arr.sort()`
   - [x] `arr.toSorted()`
   - [ ] `arr.reverse()`
   > `sort` dan `reverse` mengubah aslinya; versi `to…` menyalin.
<!-- /quiz -->
