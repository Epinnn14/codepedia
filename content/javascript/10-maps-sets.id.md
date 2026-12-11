---
title: Map, dictionary, dan set
level: intermediate
minutes: 30
summary: Objek biasa sebagai dictionary, Map untuk kunci apa pun, Set untuk nilai unik, menghitung dan mengelompokkan, serta kapan memilih yang mana.
---

## Objek sebagai dictionary

Objek biasa memetakan kunci string ke nilai. Baca dengan `obj.kunci` atau `obj["kunci"]` (wajib jika kuncinya ada di variabel), uji dengan `in` atau `Object.hasOwn`, dan hapus dengan `delete`.

```javascript run
const stok = { beras: 25, gula: 10, garam: 4 };
stok.kopi = 7;
stok["garam"] -= 1;
delete stok.gula;
const barang = "beras";
console.log(stok, stok[barang], stok.teh);
console.log("garam" in stok, Object.hasOwn(stok, "teh"));
console.log(Object.keys(stok), Object.values(stok).reduce((a, b) => a + b));
```
```output
{ beras: 25, garam: 3, kopi: 7 } 25 undefined
true false
[ 'beras', 'garam', 'kopi' ] 35
```

## Mengapa pencarian tetap cepat

Objek, `Map`, dan `Set` adalah hash table: mesin mengubah setiap kunci menjadi angka (hash) lalu melompat hampir langsung ke slotnya. Pencarian butuh waktu yang hampir sama untuk sepuluh kunci maupun sepuluh juta.

<!-- diagram: hash-buckets -->

## Map

`Map` memang dibuat untuk dictionary: kuncinya boleh **nilai apa pun** (angka, objek), urutan penambahan dipertahankan, `size` adalah properti, dan tidak ada kunci warisan seperti `toString` yang bisa menjebak.

```javascript run
const visits = new Map();
visits.set("home", 3).set("cart", 1);
visits.set("home", visits.get("home") + 1);
console.log(visits, visits.size, visits.get("missing"), visits.has("cart"));
for (const [page, n] of visits) console.log(page, n);
const byId = new Map([[101, "Ana"], [102, "Budi"]]);
console.log(byId.get(101), typeof [...byId.keys()][0]);
const plain = {};
plain[101] = "Ana";
console.log(typeof Object.keys(plain)[0], "toString" in plain);
```
```output
Map(2) { 'home' => 4, 'cart' => 1 } 2 undefined true
home 4
cart 1
Ana number
string true
```

Kunci objek selalu diubah menjadi string (`101` menjadi `"101"`), dan objek mewarisi nama seperti `toString`. Pakai `Map` untuk data yang kuncinya berasal dari pengguna atau file.

## Menghitung dan mengelompokkan

Menghitung adalah tugas klasik dictionary. `Object.groupBy` dan `Map.groupBy` mengelompokkan item berdasarkan fungsi kunci.

```javascript run
const text = "the cat and the hat and the bat";
const counts = new Map();
for (const word of text.split(" ")) {
  counts.set(word, (counts.get(word) ?? 0) + 1);
}
const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
console.log(top);
const words = ["apple", "avocado", "banana", "cherry", "blueberry"];
console.log(Object.groupBy(words, (w) => w[0]));
```
```output
[ [ 'the', 3 ], [ 'and', 2 ], [ 'bat', 1 ] ]
[Object: null prototype] {
  a: [ 'apple', 'avocado' ],
  b: [ 'banana', 'blueberry' ],
  c: [ 'cherry' ]
}
```

## Set

`Set` menyimpan setiap nilai sekali saja. Ia membuang duplikat dan menjawab "apakah ini ada di dalamnya?" dengan cepat. Mesin terbaru menambahkan `union`, `intersection`, dan `difference`.

```javascript run
const tags = new Set(["js", "web", "js", "css"]);
tags.add("web");
console.log(tags, tags.size, tags.has("css"));
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);
const a = new Set(["tea", "coffee", "milk"]);
const b = new Set(["milk", "juice", "tea"]);
console.log(a.intersection(b), a.difference(b), a.union(b));
```
```output
Set(3) { 'js', 'web', 'css' } 3 true
[ 3, 1, 2 ]
Set(2) { 'tea', 'milk' } Set(1) { 'coffee' } Set(4) { 'tea', 'coffee', 'milk', 'juice' }
```

| Kebutuhan | Pakai |
| --- | --- |
| rekaman tetap dengan nama field yang diketahui | objek |
| dictionary dengan kunci dari data | `Map` |
| nilai unik, pemeriksaan keanggotaan cepat | `Set` |
| data tambahan yang ditempelkan ke objek tanpa membuatnya tetap hidup | `WeakMap` |

<!-- quiz -->
1. Apa tipe kunci objek biasa setelah `obj[1] = "a"`?
   - [ ] number
   - [x] string
   - [ ] bigint
   > Kunci objek berupa string (atau symbol). `Map` mempertahankan tipe kunci aslinya.
2. Apa hasil `new Map().get("x")`?
   - [ ] `null`
   - [x] `undefined`
   - [ ] Melempar error
   > Kunci yang tidak ada menghasilkan `undefined`; padukan dengan `??` untuk nilai bawaan.
3. Bagaimana membuang duplikat dari sebuah array?
   - [ ] `arr.unique()`
   - [x] `[...new Set(arr)]`
   - [ ] `arr.sort()`
   > `Set` menyimpan satu salinan setiap nilai dan mempertahankan urutan kemunculan pertamanya.
4. Mengapa pencarian di `Map` dan objek cepat?
   - [ ] Isinya diurutkan
   - [x] Memakai hashing untuk melompat ke slot sebuah kunci
   - [ ] Memeriksa dari belakang
   > Hash table membuat pencarian butuh waktu hampir konstan.
<!-- /quiz -->
