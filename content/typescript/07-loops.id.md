---
title: Perulangan
level: beginner
minutes: 20
summary: for, for…of, while dan do…while, break dan continue, label, serta mengiterasi array, string, map, dan entri objek dengan tipe tetap terjaga.
---

## Loop menghitung

Loop klasik `for (awal; kondisi; langkah)` menghitung. `let i` bertipe `number`, dengan cakupan hanya di dalam loop.

```typescript run
for (let i = 1; i <= 5; i++) {
  console.log(`${i} x 7 = ${i * 7}`);
}
const evens: number[] = [];
for (let i = 10; i > 0; i -= 2) evens.push(i);
console.log(evens);
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
4 x 7 = 28
5 x 7 = 35
[ 10, 8, 6, 4, 2 ]
```

## for…of

`for (const x of items)` mengunjungi setiap elemen; tipe elemennya berasal dari array, jadi `x` di sini bertipe `string` tanpa anotasi apa pun. Pakai `entries()` jika kamu juga butuh indeksnya.

```typescript run
const fruits = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit.toUpperCase());
for (const [i, fruit] of fruits.entries()) console.log(i + 1, fruit);
for (const ch of "Hai!") console.log(ch);
```
```output
MANGO
SALAK
DURIAN
1 mango
2 salak
3 durian
H
a
i
!
```

## Objek dan map

`Object.entries(obj)` menghasilkan pasangan `[kunci, nilai]`. Untuk `Map`, iterasi langsung. Perhatikan bahwa `for…in` mengulang kunci sebagai string dan juga mengunjungi kunci warisan; utamakan `Object.entries` atau `Object.keys`.

```typescript run
const stock: Record<string, number> = { rice: 25, salt: 4, coffee: 7 };
for (const [item, qty] of Object.entries(stock)) {
  console.log(item.padEnd(8), qty);
}
const prices = new Map<string, number>([["tea", 5000], ["milk", 8000]]);
for (const [item, price] of prices) console.log(`${item}: ${price}`);
```
```output
rice     25
salt     4
coffee   7
tea: 5000
milk: 8000
```

`Record<string, number>` berarti "objek dengan kunci string dan nilai number" (dibahas di pelajaran 10).

## while dan do…while

`while` mengulang selama kondisinya terpenuhi dan bisa saja berjalan nol kali. `do…while` menjalankan isinya lebih dulu, jadi berjalan minimal sekali.

```typescript run
let n = 27;
let steps = 0;
while (n !== 1) {
  n = n % 2 === 0 ? n / 2 : 3 * n + 1;
  steps++;
}
console.log("Collatz steps for 27:", steps);

let tries = 0;
do {
  tries++;
} while (tries < 0);
console.log("do…while ran", tries, "time");
```
```output
Collatz steps for 27: 111
do…while ran 1 time
```

## break, continue, dan label

`break` keluar dari loop, `continue` melompat ke putaran berikutnya. **Label** (`outer:`) memungkinkan `break` atau `continue` bekerja pada loop luar dari dalam loop dalam.

```typescript run
const grid = [
  [3, 8, 1],
  [9, -2, 7],
  [4, 6, 5],
];
let found: [number, number] | null = null;
outer: for (const [r, row] of grid.entries()) {
  for (const [c, value] of row.entries()) {
    if (value < 0) {
      found = [r, c];
      break outer;
    }
  }
}
console.log("first negative at", found);

for (let i = 1; i <= 10; i++) {
  if (i % 3 !== 0) continue;
  console.log(i);
}
```
```output
first negative at [ 1, 1 ]
3
6
9
```

## Loop atau method array?

Untuk mengubah atau menyaring array, `map`, `filter`, dan `reduce` (pelajaran 16) biasanya lebih jelas daripada loop, dan pemeriksa menyimpulkan tipe hasilnya. Pakai loop ketika kamu butuh `break`, beberapa hasil sekaligus, atau keadaan yang berubah langkah demi langkah.

<!-- quiz -->
1. Di `for (const fruit of ["mango", "salak"])`, apa tipe `fruit`?
   - [ ] `any`
   - [x] `string`
   - [ ] `string[]`
   > Tipe elemennya berasal dari array.
2. Loop mana yang selalu menjalankan isinya minimal sekali?
   - [ ] `while`
   - [x] `do…while`
   - [ ] `for…of`
   > Kondisinya diperiksa setelah isinya.
3. Bagaimana keluar dari dua loop bersarang sekaligus?
   - [ ] `break break`
   - [x] Label di loop luar dan `break label`
   - [ ] Hanya bisa dengan `return`
   > Label menamai loop untuk `break` dan `continue`.
4. Mengapa memilih `Object.entries` daripada `for…in`?
   - [x] Ia memberi pasangan `[kunci, nilai]` bertipe dan melewati kunci warisan
   - [ ] `for…in` tidak ada di TypeScript
   - [ ] Itu satu-satunya cara mendapat kunci
   > `for…in` juga menelusuri rantai prototype.
<!-- /quiz -->
