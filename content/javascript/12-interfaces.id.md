---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Duck typing, menjelaskan kontrak di komentar dan JSDoc, protokol iterable, polimorfisme tanpa pewarisan, dan di mana TypeScript menambahkan interface dan generic sungguhan.
---

## Duck typing

JavaScript tidak punya kata kunci `interface`. Kode bergantung pada **apa yang bisa dilakukan sebuah objek**: jika ia punya method `area()`, kamu bisa memperlakukannya sebagai bentuk, apa pun class-nya. Ini disebut duck typing ("kalau jalannya seperti bebek…").

```javascript run
class Circle {
  constructor(r) { this.r = r; }
  area() { return Math.PI * this.r ** 2; }
}
class Square {
  constructor(s) { this.s = s; }
  area() { return this.s ** 2; }
}
const triangle = { base: 4, height: 3, area() { return (this.base * this.height) / 2; } };
const shapes = [new Circle(1), new Square(2), triangle];
for (const s of shapes) console.log(s.constructor.name, s.area().toFixed(2));
const total = shapes.reduce((sum, s) => sum + s.area(), 0);
console.log("total", total.toFixed(2));
```
```output
Circle 3.14
Square 4.00
Object 6.00
total 13.14
```

Objek biasa `triangle` pun bekerja: tidak ada yang mewajibkan class induk yang sama. Harganya, method yang tidak ada baru ketahuan saat dipanggil.

## Memeriksa kemampuan

Ketika sebuah argumen mungkin mendukung sesuatu atau tidak, uji keberadaan method-nya (`typeof x.area === "function"`) alih-alih class-nya. Jelaskan bentuk yang diharapkan dengan komentar **JSDoc**; editor seperti VS Code membacanya dan memberi peringatan kesalahan bahkan di JavaScript biasa.

```javascript run
/**
 * @typedef {{ area(): number, name?: string }} Shape
 * @param {Shape[]} shapes
 * @returns {number}
 */
function totalArea(shapes) {
  let total = 0;
  for (const s of shapes) {
    if (typeof s?.area !== "function") {
      throw new TypeError(`not a shape: ${JSON.stringify(s)}`);
    }
    total += s.area();
  }
  return total;
}
console.log(totalArea([{ area: () => 2 }, { area: () => 3 }]));
console.log(totalArea([{ area: () => 1 }, { size: 4 }]));
```
```output
5
TypeError: not a shape: {"size":4}
    at main.js:10:13
```

## Protokol: iterable

JavaScript punya kontrak bawaan, yang disebut **protokol**. Sebuah objek bersifat **iterable** jika ia punya method dengan kunci `Symbol.iterator`; maka `for…of`, spread, dan destructuring semuanya bisa dipakai dengannya.

```javascript run
class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }
  *[Symbol.iterator]() {
    for (let i = this.from; i <= this.to; i++) yield i;
  }
}
const r = new Range(1, 5);
console.log([...r], Math.max(...r));
for (const n of new Range(3, 4)) console.log(n);
const [first, second] = r;
console.log(first, second);
```
```output
[ 1, 2, 3, 4, 5 ] 5
3
4
1 2
```

Protokol lain bekerja dengan cara yang sama: objek dengan method `then` diperlakukan seperti promise ("thenable"), dan `toString` atau `Symbol.toPrimitive` menentukan cara objek diubah menjadi teks atau angka.

## Kode generik

Fungsi yang bekerja untuk tipe apa pun terasa wajar di JavaScript, karena tidak ada yang bertipe. Fungsi yang menerima fungsi `key`, seperti `largest(items, key)`, bekerja untuk kata, angka, maupun objek.

```javascript run
function largest(items, key = (x) => x) {
  let best = items[0];
  for (const item of items.slice(1)) {
    if (key(item) > key(best)) best = item;
  }
  return best;
}
console.log(largest([3, 9, 4]));
console.log(largest(["kiwi", "banana", "fig"], (w) => w.length));
console.log(largest([{ name: "Ana", score: 80 }, { name: "Budi", score: 92 }], (p) => p.score));
```
```output
9
banana
{ name: 'Budi', score: 92 }
```

Yang tidak bisa dilakukan JavaScript adalah **memeriksa** kontrak-kontrak itu sebelum program berjalan. TypeScript menambahkan `interface`, `type`, dan generic (`function largest<T>(items: T[], key: (t: T) => number): T`) yang diverifikasi oleh compiler lalu dihapus; jilid TypeScript di codepedia membahasnya.

<!-- quiz -->
1. Apa itu duck typing?
   - [ ] Memeriksa class objek sebelum setiap panggilan
   - [x] Memakai objek apa pun yang punya method yang dibutuhkan
   - [ ] Menyalin method antar-class
   > Yang penting perilakunya, bukan asal-usulnya.
2. Apa yang membuat objek bisa dipakai di `for…of`?
   - [ ] Mewarisi `Array`
   - [x] Method dengan kunci `Symbol.iterator`
   - [ ] Properti `length`
   > Method itu mengembalikan iterator; method generator (`*[Symbol.iterator]`) adalah cara termudah menulisnya.
3. Kapan method yang tidak ada ketahuan di JavaScript biasa?
   - [ ] Saat file dimuat
   - [x] Saat kode mencoba memanggilnya
   - [ ] Tidak pernah
   > Tidak ada pemeriksaan saat kompilasi; TypeScript atau editor yang membaca JSDoc menangkapnya lebih awal.
4. Apa fungsi komentar JSDoc seperti `@param {Shape[]} shapes`?
   - [ ] Mengubah cara kode berjalan
   - [x] Mendokumentasikan tipe agar editor bisa memeriksa panggilan
   - [ ] Tidak ada sama sekali
   > Bagi mesin itu komentar, tetapi alat-alat membacanya untuk pemeriksaan dan pelengkapan otomatis.
<!-- /quiz -->
