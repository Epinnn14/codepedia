---
title: Ujian: Memori, referensi, dan mutabilitas
---

<!-- quiz -->
1. Setelah `const b = a` (sebuah objek), apa yang diubah `b.x = 1`?
   - [ ] Hanya `b`
   - [x] Objek yang dirujuk kedua nama
   - [ ] Tidak ada: `const`
   > Penugasan menyalin referensinya, bukan objeknya.
2. Mana yang membuat salinan dalam?
   - [ ] `{ ...obj }`
   - [x] `structuredClone(obj)`
   - [ ] `Object.assign({}, obj)`
   > Spread dan `Object.assign` hanya menyalin tingkat teratas.
3. Apa yang dilindungi `Object.freeze(obj)`?
   - [ ] Setiap objek bersarang
   - [x] Hanya properti milik `obj` sendiri
   - [ ] Tidak ada
   > Pembekuan bersifat dangkal; objek bersarang tetap bisa diubah.
4. Apa salahnya `Array(3).fill([])`?
   - [ ] Melempar error
   - [x] Ketiga slot berisi array yang sama
   - [ ] Tidak ada
   > Pakai `Array.from({ length: 3 }, () => [])` untuk array-array terpisah.
<!-- /quiz -->

<!-- task -->
## Memperbarui tanpa mengubah

Tulis `addTag(user, tag)` yang mengembalikan objek user **baru** dengan `tag` ditambahkan ke array `tags` yang **baru**, tanpa mengubah aslinya. Baca tag awal di baris pertama dan satu tag baru per baris sesudahnya; buat user baru untuk setiap tag dari user **asli**, lalu cetak tag asli dan tag setiap user baru, masing-masing digabung dengan `,`.

```javascript starter
function addTag(user, tag) {
  // tulis kodemu di sini
  user.tags.push(tag);
  return user;
}

const original = { name: "Ana", tags: prompt().split(" ") };
const updated = [];
let line;
while ((line = prompt()) !== null) updated.push(addTag(original, line));
console.log(original.tags.join(","));
for (const u of updated) console.log(u.tags.join(","));
```

```javascript solution
function addTag(user, tag) {
  return { ...user, tags: [...user.tags, tag] };
}

const original = { name: "Ana", tags: prompt().split(" ") };
const updated = [];
let line;
while ((line = prompt()) !== null) updated.push(addTag(original, line));
console.log(original.tags.join(","));
for (const u of updated) console.log(u.tags.join(","));
```

```tests
in:
admin
editor
viewer
out:
admin
admin,editor
admin,viewer
---
in:
a b
c
out:
a,b
a,b,c
---
in:
x
out:
x
```

<!-- explain -->
**Teori.** Kode awal mengubah objek bersama, sehingga setiap user yang "diperbarui" adalah objek yang sama dan tag-nya menumpuk. Spread membuat objek baru (`{ ...user }`) dan array baru (`[...user.tags, tag]`), sehingga aslinya tetap utuh.

**Praktik.** Spread bersifat dangkal: menyalin objeknya saja masih berbagi array `tags`, jadi salin juga array yang kamu ubah. Gaya "salin saat memperbarui" ini diandalkan oleh state React dan banyak reducer.
<!-- /task -->

<!-- task -->
## Grid yang mandiri

Baris pertama berisi `baris kolom`. Buat grid berisi nol, buat salinan dalam dengan `structuredClone` dan salinan dangkal dengan spread, lalu set `deep[0][0] = 1`, `shallow[0][0] = 2`, dan tambahkan baris berisi angka 9 ke `shallow`. Cetak ketiga grid sebagai JSON, masing-masing satu baris.

```javascript starter
const [rows, cols] = prompt().split(" ").map(Number);
// tulis kodemu di sini
```

```javascript solution
const [rows, cols] = prompt().split(" ").map(Number);
const grid = Array.from({ length: rows }, () => Array(cols).fill(0));
const deep = structuredClone(grid);
const shallow = [...grid];
deep[0][0] = 1;
shallow[0][0] = 2;
shallow.push(Array(cols).fill(9));
console.log(JSON.stringify(grid));
console.log(JSON.stringify(deep));
console.log(JSON.stringify(shallow));
```

```tests
in:
2 2
out:
[[2,0],[0,0]]
[[1,0],[0,0]]
[[2,0],[0,0],[9,9]]
---
in:
1 3
out:
[[2,0,0]]
[[1,0,0]]
[[2,0,0],[9,9,9]]
---
in:
3 1
out:
[[2],[0],[0]]
[[1],[0],[0]]
[[2],[0],[0],[9]]
```

<!-- explain -->
**Teori.** `[...grid]` hanya menyalin array luar, sehingga baris-barisnya adalah objek yang sama dengan milik `grid`: `shallow[0][0] = 2` terlihat di `grid`. `structuredClone` menyalin setiap tingkat.

**Praktik.** Bangun baris dengan `Array.from` dan sebuah fungsi; `Array(rows).fill(Array(cols).fill(0))` akan membuat setiap baris menjadi array yang sama. `Array(cols).fill(0)` aman untuk angka, karena angka bukan objek yang dipakai bersama.
<!-- /task -->
