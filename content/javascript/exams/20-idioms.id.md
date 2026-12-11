---
title: Ujian: Idiom JavaScript
---

<!-- quiz -->
1. Mana yang idiomatik untuk "nama, atau nilai bawaan jika tidak ada"?
   - [x] `user.name ?? "guest"`
   - [ ] `user.name == null ? "guest" : user.name`
   - [ ] `if (user.name === undefined) …`
   > `??` menyatakan persis hal itu dalam satu operator.
2. Apa salahnya `for (let i = 0; i < arr.length; i++) out.push(arr[i] * 2)`?
   - [ ] Tidak bekerja
   - [x] Tidak salah, tetapi `arr.map((x) => x * 2)` menyatakannya lebih langsung
   - [ ] `push` sudah usang
   > Method array menamai maksudnya (ubah, saring, lipat).
3. Apa yang dilakukan `{ ...a, ...b }` ketika keduanya punya `x`?
   - [ ] Mempertahankan `a.x`
   - [x] Mempertahankan `b.x`
   - [ ] Melempar error
   > Spread yang belakangan menimpa yang sebelumnya.
4. Alat mana yang menemukan kemungkinan bug seperti variabel yang tidak dipakai?
   - [x] ESLint
   - [ ] Prettier
   - [ ] npm
   > Prettier hanya memformat.
<!-- /quiz -->

<!-- task -->
## Tulis ulang dengan gaya idiomatik

Baris pertama berisi nama, baris kedua skor yang bersesuaian. Cetak masing-masing sebagai `peringkat. nama skor` dari skor tertinggi ke terendah (A sampai Z jika seri), lalu `best: <nama>` dan `passed: <n>` (skor 60 ke atas). Pakai destructuring, `map`, `toSorted`, `entries()`, dan `filter`; tanpa hitung-hitungan indeks.

```javascript starter
const names = prompt().split(" ");
const scores = prompt().split(" ").map(Number);
// tulis kodemu di sini
```

```javascript solution
const names = prompt().split(" ");
const scores = prompt().split(" ").map(Number);
const ranked = names
  .map((name, i) => ({ name, score: scores[i] }))
  .toSorted((a, b) => b.score - a.score || a.name.localeCompare(b.name));
for (const [i, { name, score }] of ranked.entries()) console.log(`${i + 1}. ${name} ${score}`);
console.log(`best: ${ranked[0].name}`);
console.log(`passed: ${scores.filter((s) => s >= 60).length}`);
```

```tests
in:
Ana Budi Cici
95 58 95
out:
1. Ana 95
2. Cici 95
3. Budi 58
best: Ana
passed: 2
---
in:
Solo
60
out:
1. Solo 60
best: Solo
passed: 1
---
in:
d c b a
10 20 30 40
out:
1. a 40
2. b 30
3. c 20
4. d 10
best: a
passed: 0
```

<!-- explain -->
**Teori.** Memasangkan nama dan skor menjadi objek lebih dulu (`map` dengan indeks) menjaga setiap skor tetap bersama namanya selama pengurutan. `entries()` menghasilkan pasangan `[indeks, nilai]`, yang langsung di-destructure menjadi nama-nama.

**Praktik.** Mengurutkan kedua array secara terpisah akan merusak pasangannya. `filter(...).length` menghitung yang cocok dengan jelas; template literal menjaga format output tetap mudah dibaca.
<!-- /task -->

<!-- task -->
## Mengelompokkan kata

Baca kata sampai input habis (berapa pun per baris). Kelompokkan menurut huruf pertama (huruf kecil) lalu cetak satu baris per huruf sesuai urutan abjad sebagai `huruf: kata-kata`, dengan kata diurutkan, unik, dan dipisah `, `. Pakai `Map` (atau `Map.groupBy`) dan `Set`.

```javascript starter
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
// tulis kodemu di sini
```

```javascript solution
const words = [];
let line;
while ((line = prompt()) !== null) words.push(...line.toLowerCase().split(" ").filter(Boolean));
const groups = Map.groupBy(new Set(words), (w) => w[0]);
for (const letter of [...groups.keys()].sort()) {
  console.log(`${letter}: ${groups.get(letter).sort().join(", ")}`);
}
```

```tests
in:
apple Avocado banana
cherry apple
out:
a: apple, avocado
b: banana
c: cherry
---
in:
zeta
out:
z: zeta
---
in:
b a b a
out:
a: a
b: b
```

<!-- explain -->
**Teori.** `Set` membuang kata duplikat; `Map.groupBy` membangun map dari fungsi kunci, di sini huruf pertama. Map menyimpan urutan penambahan, jadi urutkan kuncinya sebelum mencetak.

**Praktik.** Ubah ke huruf kecil sekali saat membaca, agar `Avocado` dan `apple` masuk kelompok yang sama. `filter(Boolean)` membuang string kosong yang ditinggalkan `split(" ")` untuk spasi berulang.
<!-- /task -->
