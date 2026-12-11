---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Mengapa memakai `Map` alih-alih objek biasa untuk menghitung kata?
   - [ ] Objek tidak bisa menyimpan angka
   - [x] Kata seperti `constructor` atau `toString` akan bentrok dengan properti warisan
   - [ ] `Map` diwajibkan oleh `for…of`
   > `Map` tidak punya kunci warisan dan menyimpan tipe kunci apa pun.
2. Berapa `new Set([1, 1, 2]).size`?
   - [ ] 3
   - [x] 2
   - [ ] 1
   > Duplikat disimpan sekali saja.
3. Apa hasil `map.get("missing") ?? 0`?
   - [ ] `undefined`
   - [x] `0`
   - [ ] Melempar error
   > `get` mengembalikan `undefined` untuk kunci yang tidak ada dan `??` memberi 0.
4. Dalam urutan apa `Map` diiterasi?
   - [ ] Diurutkan menurut kunci
   - [x] Urutan penambahan
   - [ ] Acak
   > Map dan Set mengingat urutan kunci pertama kali ditambahkan.
<!-- /quiz -->

<!-- task -->
## Kata terbanyak

Baca teks sampai input habis. Hitung kata-katanya (pisah berdasarkan spasi, bandingkan dalam huruf kecil) lalu cetak 3 kata terbanyak sebagai `kata jumlah`, terbanyak lebih dulu, urut abjad jika seri. Cetak lebih sedikit baris jika kata berbedanya kurang dari 3.

```javascript starter
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\s+/).filter(Boolean));
// tulis kodemu di sini
```

```javascript solution
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(/\s+/).filter(Boolean));
const counts = new Map();
for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
for (const [word, n] of top) console.log(word, n);
```

```tests
in:
the cat and the hat
the end
out:
the 3
and 1
cat 1
---
in:
B a b A c
out:
a 2
b 2
c 1
---
in:
one
out:
one 1
---
in:
x y x y x z z z
out:
x 3
z 3
y 2
```

<!-- explain -->
**Teori.** `Map` dari kata ke jumlah adalah struktur penghitung klasik: `(counts.get(w) ?? 0) + 1` memulai kata yang belum ada dari nol. Menyebar map memberi pasangan `[kunci, nilai]` yang bisa diurutkan.

**Praktik.** Urutkan menurut jumlah menurun (`b[1] - a[1]`), lalu abjad untuk yang seri dengan `||`. `split(/\s+/)` memisah berdasarkan rangkaian spasi apa pun; `filter(Boolean)` membuang string kosong yang bisa tersisa.
<!-- /task -->

<!-- task -->
## Sama dan hanya di satu

Baca dua baris kata. Cetak tiga baris: kata yang ada di kedua baris, kata yang hanya ada di baris pertama, dan kata yang hanya ada di baris kedua, masing-masing diurutkan menurut abjad dan dipisah spasi (baris kosong jika tidak ada).

```javascript starter
const a = new Set(prompt().split(" "));
const b = new Set(prompt().split(" "));
// tulis kodemu di sini
```

```javascript solution
const a = new Set(prompt().split(" "));
const b = new Set(prompt().split(" "));
const both = [...a].filter((w) => b.has(w));
const onlyA = [...a].filter((w) => !b.has(w));
const onlyB = [...b].filter((w) => !a.has(w));
for (const group of [both, onlyA, onlyB]) console.log(group.sort().join(" "));
```

```tests
in:
tea coffee milk
milk juice tea
out:
milk tea
coffee
juice
---
in:
a b
a b
out:
a b
---
in:
x
y
out:

x
y
---
in:
a a b
b b c c
out:
b
a
c
```

<!-- explain -->
**Teori.** `Set.has` menjawab keanggotaan dalam waktu hampir konstan, sehingga memfilter satu set dengan set lain berlangsung cepat. Irisan menyimpan kata yang ada di keduanya; selisih menyimpan kata yang ada di satu tetapi tidak di yang lain.

**Praktik.** Mesin terbaru juga menyediakan `a.intersection(b)` dan `a.difference(b)`; cara filter bekerja di mana saja. Urutkan sebelum digabung, karena set menyimpan urutan penambahan.
<!-- /task -->
