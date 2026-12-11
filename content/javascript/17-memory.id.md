---
title: Memori, referensi, dan mutabilitas
level: advanced
minutes: 30
summary: Primitif dibanding objek, referensi dan aliasing, const tidak berarti beku, salinan dangkal dan dalam, kesamaan objek, dan garbage collection.
---

## Primitif disalin, objek dipakai bersama

Nilai primitif (angka, string, boolean, `null`, `undefined`, bigint, symbol) bersifat immutable, sehingga memberikannya ke variabel lain berperilaku seperti salinan. Objek, array, dan fungsi dijangkau lewat **referensi**: penugasan menyalin referensinya, dan kedua nama menunjuk ke satu objek.

<!-- diagram: names-objects -->

```javascript run
let a = 5;
let b = a;
b += 1;
console.log(a, b);
const list = [1, 2, 3];
const alias = list;
alias.push(4);
console.log(list, list === alias);
function addItem(cart, item) {
  cart.push(item);
}
function replaceCart(cart) {
  cart = ["new"];
}
const shopping = ["milk"];
addItem(shopping, "bread");
replaceCart(shopping);
console.log(shopping);
```
```output
5 6
[ 1, 2, 3, 4 ] true
[ 'milk', 'bread' ]
```

Fungsi menerima salinan referensinya: mengubah isi objek di dalam terlihat di luar, mengikat ulang parameternya tidak.

## const tidak membekukan

`const` mencegah **nama** diikat ulang; objeknya sendiri tetap bisa berubah. `Object.freeze` membuat properti milik objek hanya-baca, tetapi hanya satu tingkat.

```javascript run
const config = { theme: "dark", sizes: [12, 14] };
config.theme = "light";
config.sizes.push(16);
console.log(config);
const frozen = Object.freeze({ theme: "dark", sizes: [12] });
try {
  frozen.theme = "light";
} catch (err) {
  console.log(err.name);
}
frozen.sizes.push(99);
console.log(frozen, Object.isFrozen(frozen), Object.isFrozen(frozen.sizes));
```
```output
{ theme: 'light', sizes: [ 12, 14, 16 ] }
TypeError
{ theme: 'dark', sizes: [ 12, 99 ] } true false
```

Dalam strict mode (setiap modul, dan halaman ini) menulis ke properti yang dibekukan melempar `TypeError`; objek bersarang tetap bisa diubah.

## Salinan dangkal dan dalam

Spread (`[...arr]`, `{...obj}`), `Array.from`, `slice`, dan `Object.assign` membuat salinan **dangkal**: wadah luar yang baru, tetapi tetap berbagi objek di dalamnya. `structuredClone` membuat salinan **dalam**, termasuk tanggal, map, dan set (tetapi bukan fungsi).

<!-- diagram: shallow-copy -->

```javascript run
const grid = [[0, 0], [0, 0]];
const dangkal = [...grid];
const dalam = structuredClone(grid);
dangkal[0][0] = 1;
dangkal.push([7, 7]);
dalam[1][1] = 9;
console.log("grid   ", grid);
console.log("dangkal", dangkal);
console.log("dalam  ", dalam);
const salah = Array(2).fill([0, 0, 0]);
const benar = Array.from({ length: 2 }, () => [0, 0, 0]);
salah[0][0] = 5;
benar[0][0] = 5;
console.log(salah, benar);
```
```output
grid    [ [ 1, 0 ], [ 0, 0 ] ]
dangkal [ [ 1, 0 ], [ 0, 0 ], [ 7, 7 ] ]
dalam   [ [ 0, 0 ], [ 0, 9 ] ]
[ [ 5, 0, 0 ], [ 5, 0, 0 ] ] [ [ 5, 0, 0 ], [ 0, 0, 0 ] ]
```

`Array(2).fill([0, 0, 0])` mengevaluasi array dalam sekali dan menaruh objek yang sama itu di setiap slot.

## Kesamaan objek

`===` pada objek bertanya "objek yang sama?", tidak pernah "isinya sama?". Bandingkan isinya sendiri: field demi field, atau dengan `JSON.stringify` untuk data sederhana (urutan kuncinya harus sama).

```javascript run
const p = { x: 1, y: 2 };
const q = { x: 1, y: 2 };
const r = p;
console.log(p === q, p === r);
const sameShape = (a, b) => Object.keys(a).length === Object.keys(b).length && Object.keys(a).every((k) => a[k] === b[k]);
console.log(sameShape(p, q), JSON.stringify(p) === JSON.stringify(q));
console.log(new Set([p, q, r]).size, [p, q].includes({ x: 1, y: 2 }));
```
```output
false true
true true
2 false
```

## Garbage collection

Kamu tidak pernah membebaskan memori sendiri. Garbage collector milik mesin menemukan objek yang tidak lagi bisa dijangkau dari kodemu lalu mengambil kembali memorinya, termasuk kelompok objek yang saling merujuk. "Kebocoran" memori di JavaScript adalah objek yang tanpa sengaja masih kamu jangkau: cache yang terus membesar, timer yang terlupa, event listener yang tidak pernah dilepas.

`WeakMap` dan `WeakSet` memegang kuncinya secara lemah: sebuah entri tidak membuat objek kuncinya tetap hidup, sehingga cocok untuk menempelkan data ke objek yang bukan milikmu.

```javascript run
const visits = new WeakMap();
function track(user) {
  visits.set(user, (visits.get(user) ?? 0) + 1);
  return visits.get(user);
}
let ana = { name: "Ana" };
track(ana);
console.log(track(ana), visits.has(ana));
ana = null;
console.log("the entry can now be collected; a WeakMap has no size to check:", "size" in visits);
```
```output
2 true
the entry can now be collected; a WeakMap has no size to check: false
```

<!-- quiz -->
1. Setelah `const b = a` dengan `a` sebuah array, apa yang diubah `b.push(1)`?
   - [ ] Hanya `b`
   - [x] Satu array yang dirujuk kedua nama
   - [ ] Tidak ada, `const` mencegahnya
   > Penugasan menyalin referensinya; `const` hanya mencegah nama diikat ulang.
2. Apa yang disalin `[...grid]` untuk array berisi array?
   - [x] Hanya array luarnya
   - [ ] Setiap tingkat
   - [ ] Tidak ada
   > Spread bersifat dangkal; pakai `structuredClone` untuk salinan dalam.
3. Berapa nilai `{ a: 1 } === { a: 1 }`?
   - [ ] `true`
   - [x] `false`
   - [ ] Error
   > Dua objek terpisah tidak pernah `===`, apa pun isinya.
4. Kapan sebuah objek dibebaskan?
   - [ ] Saat kamu memanggil `delete` padanya
   - [x] Saat tidak ada lagi yang terjangkau yang merujuk kepadanya
   - [ ] Saat fungsi yang membuatnya selesai
   > Garbage collector mengambil kembali objek yang tidak terjangkau; `delete` hanya menghapus sebuah properti.
<!-- /quiz -->
