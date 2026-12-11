---
title: Gaya fungsional dan iterator
level: advanced
minutes: 25
summary: map, filter, dan reduce dengan tipe yang disimpulkan, helper tingkat tinggi dan generic, menyusun fungsi, generator, dan iterator helper.
---

## map, filter, reduce

Method array menerima fungsi dan mengembalikan nilai baru, sehingga data mengalir melalui pipeline tanpa loop atau variabel sementara. Tipe setiap langkah disimpulkan: setelah `map((p) => p.price)` pemeriksa tahu kamu memegang `number[]`.

<!-- diagram: pipeline -->

```typescript run
type Order = { customer: string; total: number; paid: boolean };
const orders: Order[] = [
  { customer: "Ana", total: 120_000, paid: true },
  { customer: "Budi", total: 45_000, paid: false },
  { customer: "Ana", total: 80_000, paid: true },
  { customer: "Cici", total: 200_000, paid: true },
];

const paidTotals = orders.filter((o) => o.paid).map((o) => o.total);
const revenue = paidTotals.reduce((sum, t) => sum + t, 0);
const perCustomer = orders.reduce<Record<string, number>>((acc, o) => {
  acc[o.customer] = (acc[o.customer] ?? 0) + o.total;
  return acc;
}, {});
console.log(paidTotals, revenue);
console.log(perCustomer);
console.log(orders.some((o) => !o.paid), orders.every((o) => o.total > 0));
```
```output
[ 120000, 80000, 200000 ] 400000
{ Ana: 200000, Budi: 45000, Cici: 200000 }
true true
```

`reduce<Record<string, number>>` memberi tahu `reduce` tipe akumulatornya, karena `{}` yang kosong tidak memberi pemeriksa apa pun untuk disimpulkan. `flatMap` memetakan dan meratakan satu tingkat dalam satu langkah.

## Filter yang mempersempit

`filter` dengan kondisi biasa mempertahankan tipe elemen seperti semula. Sejak TypeScript 5.5, pemeriksaan sederhana seperti `(x) => x !== null` dipahami sebagai type guard, sehingga `filter` juga membuang `null` dari tipenya.

```typescript run
const raw: (string | null)[] = ["12", null, "7", "x", null];
const present = raw.filter((s) => s !== null);         // string[]
const numbers = present.map(Number).filter((n) => !Number.isNaN(n));
console.log(present.map((s) => s.padStart(3, "0")), numbers);

const sentences = ["the cat sat", "on the mat"];
console.log(sentences.flatMap((s) => s.split(" ")));
```
```output
[ '012', '007', '00x' ] [ 12, 7 ]
[ 'the', 'cat', 'sat', 'on', 'the', 'mat' ]
```

## Helper tingkat tinggi dan generic

Fungsi yang menerima atau mengembalikan fungsi disebut **tingkat tinggi** (higher-order). Dengan generic, ia tetap bertipe penuh: `memoize` di bawah bekerja untuk fungsi apa pun dengan satu argumen string dan mengembalikan fungsi bertipe sama.

```typescript run
function memoize<R>(fn: (key: string) => R): (key: string) => R {
  const cache = new Map<string, R>();
  return (key) => {
    if (!cache.has(key)) cache.set(key, fn(key));
    return cache.get(key)!;
  };
}

let calls = 0;
const slowLength = (s: string): number => { calls++; return s.length; };
const fastLength = memoize(slowLength);
console.log(fastLength("hello"), fastLength("hello"), fastLength("hi"), "calls:", calls);

const compose = <A, B, C>(f: (a: A) => B, g: (b: B) => C) => (a: A): C => g(f(a));
const shout = compose((s: string) => s.trim(), (s) => s.toUpperCase() + "!");
console.log(shout("  hai  "));
```
```output
5 5 2 calls: 2
HAI!
```

`cache.get(key)!` memakai **non-null assertion** `!`: "aku tahu ini bukan undefined". Di sini aman karena baris di atasnya menjamin kuncinya ada; pakai `!` seperlunya, karena asersi yang salah adalah bug yang tidak bisa lagi ditangkap pemeriksa.

## Generator

Fungsi generator (`function*`) menghasilkan nilai satu per satu dengan `yield`, hanya ketika diminta. Tipenya `Generator<T>`. Generator bisa menggambarkan barisan tanpa akhir, karena tidak ada yang dihitung sampai ia dipakai.

```typescript run
function* fibonacci(): Generator<number> {
  let [a, b] = [0, 1];
  while (true) {
    yield a;
    [a, b] = [b, a + b];
  }
}

function* take<T>(items: Iterable<T>, n: number): Generator<T> {
  if (n <= 0) return;
  for (const item of items) {
    yield item;
    if (--n === 0) return;
  }
}

console.log([...take(fibonacci(), 10)]);
```
```output
[
  0, 1,  1,  2,  3,
  5, 8, 13, 21, 34
]
```

## Iterator helper

Iterator kini punya `map`, `filter`, `take`, `drop`, `flatMap`, `reduce`, dan `toArray` sendiri, jadi pipeline malas tidak lagi butuh generator yang ditulis tangan. Ia memproses satu item pada satu waktu dan berhenti begitu hasilnya cukup.

```typescript run
function* naturals(): Generator<number> {
  for (let n = 1; ; n++) yield n;
}
const firstSquaresOver50 = naturals()
  .map((n) => n * n)
  .filter((sq) => sq > 50)
  .take(4)
  .toArray();
console.log(firstSquaresOver50);
```
```output
[ 64, 81, 100, 121 ]
```

<!-- quiz -->
1. Mengapa menulis `reduce<Record<string, number>>(…, {})`?
   - [x] Untuk memberi akumulator tipe yang tidak bisa diberikan `{}` kosong
   - [ ] Lebih cepat
   - [ ] `reduce` butuh dua argumen tipe
   > Kalau tidak, akumulatornya bertipe `{}`.
2. Apa arti `x!`?
   - [ ] Negasi x
   - [x] Menegaskan bahwa x bukan null atau undefined
   - [ ] Mengubah x menjadi boolean
   > Ia membuang null dan undefined dari tipe tanpa pemeriksaan apa pun saat berjalan.
3. Kapan generator menghitung nilai berikutnya?
   - [ ] Semua nilai dihitung di awal
   - [x] Hanya ketika nilai berikutnya diminta
   - [ ] Di thread latar belakang
   > Itulah yang membuat barisan tanpa akhir menjadi mungkin.
4. Apa tipe `[1, null, 2].filter((x) => x !== null)` di TypeScript 5.5+?
   - [ ] `(number | null)[]`
   - [x] `number[]`
   - [ ] `null[]`
   > Pemeriksaan sederhana disimpulkan sebagai type guard.
<!-- /quiz -->
