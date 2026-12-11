---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Berapa `"  Hai  ".trim().length`?
   - [ ] `7`
   - [x] `3`
   - [ ] `5`
   > `trim` membuang spasi di kedua ujung.
2. Nilai mana yang cocok dengan `` type Id = `user-${number}` ``?
   - [x] `"user-42"`
   - [ ] `"user-ana"`
   - [ ] `42`
   > Bagian setelah `user-` harus berbentuk angka.
3. Mengapa `"🍵".length` bernilai 2?
   - [ ] Itu bug
   - [x] Emoji itu memakai dua unit kode UTF-16
   - [ ] Emoji sengaja dihitung ganda
   > `[...s].length` menghitung code point.
<!-- /quiz -->

<!-- task -->
## Huruf awal kapital

Untuk setiap baris, cetak dalam bentuk huruf awal kapital: setiap kata (dipisah satu spasi) mendapat huruf pertama kapital dan sisanya huruf kecil. Spasi di awal dan akhir dibuang lebih dulu.

```typescript starter
function titleCase(text: string): string {
  // tulis kodemu di sini
  return text;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(titleCase(line));
```

```typescript solution
function titleCase(text: string): string {
  return text
    .trim()
    .split(" ")
    .map((w) => w.slice(0, 1).toUpperCase() + w.slice(1).toLowerCase())
    .join(" ");
}

let line: string | null;
while ((line = prompt()) !== null) console.log(titleCase(line));
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO wORLD  
out:
Hello World
---
in:
a
TYPESCRIPT is fun
out:
A
Typescript Is Fun
```

<!-- explain -->
**Teori.** String tidak bisa diubah: `trim`, `split`, `slice`, `toUpperCase`, dan `join` masing-masing mengembalikan nilai baru, sehingga langkah-langkahnya bisa dirangkai dengan alami.

**Praktik.** `w.slice(0, 1)` aman untuk kata kosong (hasilnya `""`), sedangkan `w[0].toUpperCase()` akan gagal. Pemeriksa menyimpulkan `string[]` setelah `split` dan `string` setelah `join`.
<!-- /task -->

<!-- task -->
## Hashtag

Tulis `tags(text: string): `#${string}`[]` yang mengembalikan kata-kata dalam sebuah baris yang diawali `#` dan punya minimal satu karakter lagi, dalam huruf kecil, tanpa duplikat, sesuai urutan pertama muncul. Cetak gabungannya dengan `, `, atau `(none)`.

```typescript starter
type Tag = `#${string}`;

function tags(text: string): Tag[] {
  // tulis kodemu di sini
  return [];
}

let line: string | null;
while ((line = prompt()) !== null) {
  const found = tags(line);
  console.log(found.length ? found.join(", ") : "(none)");
}
```

```typescript solution
type Tag = `#${string}`;

const isTag = (w: string): w is Tag => w.startsWith("#") && w.length > 1;

function tags(text: string): Tag[] {
  const words = text.split(" ").map((w) => w.toLowerCase()).filter(isTag);
  return [...new Set(words)];
}

let line: string | null;
while ((line = prompt()) !== null) {
  const found = tags(line);
  console.log(found.length ? found.join(", ") : "(none)");
}
```

```tests
in:
Belajar #TypeScript di #rumah #typescript
out:
#typescript, #rumah
---
in:
no tags here
out:
(none)
---
in:
# #a #B #a
out:
#a, #b
```

<!-- explain -->
**Teori.** Template literal type menggambarkan bentuk sebuah string. Type guard (`w is Tag`) memungkinkan `filter` mempersempit `string[]` menjadi `Tag[]`, sehingga tipe kembali terpenuhi tanpa cast.

**Praktik.** Ubah ke huruf kecil sebelum membuang duplikat, agar `#TypeScript` dan `#typescript` dihitung sekali. `Set` mempertahankan urutan pertama muncul, dan `#` sendirian tersingkir oleh pemeriksaan panjang.
<!-- /task -->
