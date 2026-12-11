---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Bagaimana JavaScript memutuskan apakah sebuah objek bisa dipakai sebagai "bentuk"?
   - [ ] Memeriksa klausa `implements`
   - [x] Tidak memeriksa: memanggil `area()` berhasil jika method-nya ada
   - [ ] Dari nama class-nya
   > Itu duck typing; TypeScript menambahkan pemeriksaan saat kompilasi.
2. Apa yang membuat objek bersifat iterable?
   - [x] Method dengan kunci `Symbol.iterator`
   - [ ] Method `forEach`
   - [ ] Mewarisi `Array`
   > Maka `for…of`, spread, dan destructuring bisa dipakai dengannya.
3. Bagaimana memeriksa dengan aman bahwa `x` punya method `area`?
   - [ ] `x instanceof Shape`
   - [x] `typeof x?.area === "function"`
   - [ ] `"area" == x`
   > Periksa kemampuannya, bukan asal-usulnya; `?.` juga menangani `null`.
4. Apa yang diubah komentar tipe JSDoc saat program berjalan?
   - [ ] Menambah pemeriksaan
   - [x] Tidak ada; editor dan alat-alat membacanya
   - [ ] Membuat kode lebih cepat
   > Bagi mesin, itu hanya komentar.
<!-- /quiz -->

<!-- task -->
## Bentuk menurut luas

Setiap baris menjelaskan sebuah bentuk: `circle r`, `square s`, atau `rect w h`. Lengkapi ketiga class sehingga masing-masing punya `area()` dan `name()`, lalu cetak `nama: luas` dengan dua desimal, dari luas terbesar ke terkecil. Pakai `Math.PI`.

```javascript starter
class Circle {
  constructor(r) { this.r = r; }
  // tulis kodemu di sini
}
class Square {
  constructor(s) { this.s = s; }
}
class Rect {
  constructor(w, h) { this.w = w; this.h = h; }
}

const kinds = { circle: Circle, square: Square, rect: Rect };
const shapes = [];
let line;
while ((line = prompt()) !== null) {
  const [kind, ...nums] = line.split(" ");
  shapes.push(new kinds[kind](...nums.map(Number)));
}
for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
```

```javascript solution
class Circle {
  constructor(r) { this.r = r; }
  area() { return Math.PI * this.r ** 2; }
  name() { return "circle"; }
}
class Square {
  constructor(s) { this.s = s; }
  area() { return this.s ** 2; }
  name() { return "square"; }
}
class Rect {
  constructor(w, h) { this.w = w; this.h = h; }
  area() { return this.w * this.h; }
  name() { return "rect"; }
}

const kinds = { circle: Circle, square: Square, rect: Rect };
const shapes = [];
let line;
while ((line = prompt()) !== null) {
  const [kind, ...nums] = line.split(" ");
  shapes.push(new kinds[kind](...nums.map(Number)));
}
for (const s of shapes.toSorted((a, b) => b.area() - a.area())) console.log(`${s.name()}: ${s.area().toFixed(2)}`);
```

```tests
in:
circle 1
square 2
rect 2 3
out:
rect: 6.00
square: 4.00
circle: 3.14
---
in:
square 1.5
out:
square: 2.25
---
in:
rect 10 0.5
circle 2
out:
circle: 12.57
rect: 5.00
```

<!-- explain -->
**Teori.** Ketiga class tidak punya induk yang sama, tetapi loop pengurutan memperlakukannya sama karena masing-masing punya `area()` dan `name()`: duck typing. Objek pencarian memetakan kata ke class, dan `new kinds[kind](...)` membuat yang sesuai.

**Praktik.** Buat setiap class tetap kecil dan beri setiap class kedua method; `name()` yang hilang baru gagal saat bentuk itu dicetak. TypeScript atau JSDoc bisa menegakkan kontrak bersama itu.
<!-- /task -->

<!-- task -->
## Fungsi largest generik

Tulis `largest(items, key)` yang mengembalikan item dengan `key(item)` terbesar, mempertahankan yang **pertama** jika seri, tanpa `Math.max` atau pengurutan. Baca kata-kata dalam satu baris lalu cetak yang terpanjang; lalu angka di baris berikutnya dan cetak yang nilai mutlaknya terbesar.

```javascript starter
function largest(items, key) {
  // tulis kodemu di sini
  return items[0];
}

const words = prompt().split(" ");
const numbers = prompt().split(" ").map(Number);
console.log(largest(words, (w) => w.length));
console.log(largest(numbers, Math.abs));
```

```javascript solution
function largest(items, key) {
  let best = items[0];
  for (const item of items.slice(1)) {
    if (key(item) > key(best)) best = item;
  }
  return best;
}

const words = prompt().split(" ");
const numbers = prompt().split(" ").map(Number);
console.log(largest(words, (w) => w.length));
console.log(largest(numbers, Math.abs));
```

```tests
in:
kiwi banana fig cherry
3 -7 5
out:
banana
-7
---
in:
a bb cc
-4 4
out:
bb
-4
---
in:
solo
0
out:
solo
0
```

<!-- explain -->
**Teori.** Mengoper fungsi sebagai `key` membuat satu algoritma bekerja untuk tipe apa pun: kata menurut panjang, angka menurut nilai mutlak, objek menurut sebuah field. `Math.abs` bisa langsung dioper karena fungsi adalah nilai.

**Praktik.** Pakai `>` yang ketat agar nilai seri berikutnya tidak menggantikan item pertama. Di TypeScript fungsi yang sama ditulis `largest<T>(items: T[], key: (t: T) => number): T`.
<!-- /task -->
