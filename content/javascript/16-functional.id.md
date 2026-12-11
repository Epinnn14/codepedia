---
title: Alat fungsional
level: advanced
minutes: 35
summary: Fungsi sebagai nilai, closure, map, filter, dan reduce, rangkaian method, generator dan iterasi malas, serta menyusun fungsi-fungsi kecil.
---

## Fungsi adalah nilai

Fungsi bisa disimpan, dioper, dan dikembalikan seperti nilai lainnya. Fungsi yang menerima atau mengembalikan fungsi disebut **higher-order**; `sort`, `map`, dan `setTimeout` adalah contoh yang sudah kamu pakai.

```javascript run
const shout = (s) => s.toUpperCase() + "!";
const whisper = (s) => s.toLowerCase() + "...";
const styles = { loud: shout, quiet: whisper };
for (const [name, style] of Object.entries(styles)) console.log(name, style("Hello"));
const twice = (f) => (x) => f(f(x));
const addThree = (x) => x + 3;
console.log(twice(addThree)(10), twice(shout)("hi"));
```
```output
loud HELLO!
quiet hello...
16 HI!!
```

## Closure

Fungsi di dalam mengingat variabel dari panggilan yang membuatnya, bahkan setelah panggilan itu selesai. Setiap panggilan membuat himpunan variabel yang terpisah.

```javascript run
function makeCounter(step = 1) {
  let count = 0;
  return () => (count += step);
}
const byOne = makeCounter();
const byTen = makeCounter(10);
console.log(byOne(), byOne(), byOne(), byTen(), byTen(), byOne());
const callbacks = [];
for (var i = 0; i < 3; i++) callbacks.push(() => i);
const fixed = [];
for (let j = 0; j < 3; j++) fixed.push(() => j);
console.log(callbacks.map((f) => f()), fixed.map((f) => f()));
```
```output
1 2 3 10 20 4
[ 3, 3, 3 ] [ 0, 1, 2 ]
```

Loop `var` hanya punya satu `i` bersama, sehingga setiap callback melihat nilai akhirnya 3; `let` memberi setiap putaran ikatannya sendiri.

## map, filter, reduce

`map` mengubah setiap item, `filter` menyimpan item yang lolos uji, dan `reduce` melipat array menjadi satu nilai. Semuanya mengembalikan array baru dan mudah dirangkai.

```javascript run
const orders = [
  { item: "teh", price: 4500, qty: 3 },
  { item: "beras", price: 72000, qty: 1 },
  { item: "telur", price: 2500, qty: 12 },
  { item: "garam", price: 3000, qty: 0 },
];
const lines = orders
  .filter((o) => o.qty > 0)
  .map((o) => ({ ...o, total: o.price * o.qty }))
  .toSorted((a, b) => b.total - a.total);
console.log(lines.map((o) => `${o.item}: ${o.total}`));
const grand = lines.reduce((sum, o) => sum + o.total, 0);
const byFirstLetter = orders.reduce((acc, o) => ({ ...acc, [o.item[0]]: (acc[o.item[0]] ?? 0) + 1 }), {});
console.log(grand, byFirstLetter);
```
```output
[ 'beras: 72000', 'telur: 30000', 'teh: 13500' ]
115500 { t: 2, b: 1, g: 1 }
```

Setiap langkah membuat array baru. Itu wajar untuk sebagian besar data; untuk urutan yang sangat besar atau tanpa akhir, generator memproses satu item setiap kali.

## Generator dan pipeline malas

Fungsi yang dideklarasikan dengan `function*` adalah **generator**: memanggilnya mengembalikan iterator, dan isinya hanya berjalan sampai `yield` berikutnya setiap kali sebuah nilai diminta. Generator yang dirangkai membentuk pipeline malas.

<!-- diagram: pipeline -->

```javascript run
function* naturals() {
  let n = 1;
  while (true) yield n++;
}
function* filter(it, test) {
  for (const x of it) if (test(x)) yield x;
}
function* map(it, f) {
  for (const x of it) yield f(x);
}
function* take(it, count) {
  if (count <= 0) return;
  for (const x of it) {
    yield x;
    if (--count === 0) return;
  }
}
const evenSquares = take(map(filter(naturals(), (n) => n % 2 === 0), (n) => n * n), 5);
console.log([...evenSquares]);
console.log([...evenSquares]);
const gen = naturals();
console.log(gen.next(), gen.next().value);
```
```output
[ 4, 16, 36, 64, 100 ]
[]
{ value: 1, done: false } 2
```

`naturals()` tidak berujung, tetapi pipeline-nya hanya menghitung lima nilai. Generator habis setelah satu kali jalan: spread kedua menghasilkan array kosong. (Mesin terbaru juga punya iterator helper: `naturals().filter(...).map(...).take(5)`.)

## Menyusun fungsi-fungsi kecil

Fungsi murni yang kecil (input sama, output sama, tanpa efek samping) bisa digabung menjadi fungsi yang lebih besar. Fungsi bantu `pipe` menerapkan fungsi dari kiri ke kanan.

```javascript run
const pipe = (...fns) => (x) => fns.reduce((acc, f) => f(acc), x);
const trim = (s) => s.trim();
const lower = (s) => s.toLowerCase();
const dashes = (s) => s.replace(/[^a-z0-9]+/g, "-");
const tidyEnds = (s) => s.replace(/^-+|-+$/g, "");
const slugify = pipe(trim, lower, dashes, tidyEnds);
console.log(slugify("  Learn JavaScript in 2026!  "));
function memoize(f) {
  const cache = new Map();
  return (n) => {
    if (!cache.has(n)) cache.set(n, f(n));
    return cache.get(n);
  };
}
let calls = 0;
const fib = memoize((n) => (calls++, n < 2 ? n : fib(n - 1) + fib(n - 2)));
console.log(fib(70), "with", calls, "calls");
```
```output
learn-javascript-in-2026
190392490709135 with 71 calls
```

<!-- quiz -->
1. Apa hasil `[1, 2, 3].map((x) => x * 2)`?
   - [ ] `12`
   - [x] `[2, 4, 6]`
   - [ ] `undefined`
   > `map` mengembalikan array baru dengan setiap item diubah.
2. Mengapa callback yang dibuat di `for (var i …)` semuanya melihat 3?
   - [x] `var` hanya punya satu ikatan untuk seluruh loop
   - [ ] Callback menyalin nilainya
   - [ ] Acak
   > Closure menangkap variabel, bukan nilai; `let` membuat ikatan baru di setiap putaran.
3. Apa yang dilakukan `reduce((a, b) => a + b, 0)` pada array kosong?
   - [x] Mengembalikan 0, nilai awalnya
   - [ ] Melempar `TypeError`
   - [ ] Mengembalikan `undefined`
   > Tanpa nilai awal, `reduce` pada array kosong melempar error.
4. Kapan isi sebuah generator dijalankan?
   - [ ] Langsung saat dipanggil
   - [x] Selangkah demi selangkah, saat nilai diminta
   - [ ] Hanya sekali saat dimuat
   > Setiap `next()` melanjutkannya sampai `yield` berikutnya.
<!-- /quiz -->
