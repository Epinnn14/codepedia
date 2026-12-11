---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Apa yang dihasilkan compiler TypeScript dari file `.ts`-mu?
   - [ ] Kode mesin
   - [x] JavaScript biasa tanpa tipe
   - [ ] Bytecode untuk VM TypeScript
   > Tipe diperiksa lalu dihapus.
2. Sebuah error tipe dilaporkan. Di halaman ini, baris mana yang berjalan?
   - [ ] Baris sebelum error
   - [x] Tidak ada
   - [ ] Semua kecuali baris yang salah
   > Pemeriksaan terjadi sebelum berjalan.
3. Di `main.ts:3:1 - error TS2322`, apa itu `3`?
   - [ ] Jumlah error
   - [x] Nomor baris
   - [ ] Tingkat keparahan
   > File, baris, kolom, lalu kode error.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to TypeScript.`, dan `<nama> has <n> letters.` dengan `n` panjang nama itu.

```typescript starter
const name: string = prompt() ?? "";
// tulis kodemu di sini
```

```typescript solution
const name: string = prompt() ?? "";
console.log(`Hello, ${name}!`);
console.log("Welcome to TypeScript.");
console.log(`${name} has ${name.length} letters.`);
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to TypeScript.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to TypeScript.
Budi Santoso has 12 letters.
---
in:
X
out:
Hello, X!
Welcome to TypeScript.
X has 1 letters.
```

<!-- explain -->
**Teori.** `prompt()` mengembalikan `string | null`; `?? ""` mengubah kasus "tidak ada input" menjadi string kosong, sehingga `name` bertipe `string` biasa dan `.length` diizinkan.

**Praktik.** Template literal menaruh nilai ke dalam teks tanpa `+`. Output dibandingkan baris demi baris, jadi ejaan dan tanda baca harus persis sama.
<!-- /task -->

<!-- task -->
## Perbaiki error tipe

Kode awal tidak terkompilasi: `total` dideklarasikan sebagai `string` tetapi berisi angka. Perbaiki deklarasinya agar program membaca dua angka (satu per baris) lalu mencetak `total: <jumlah>`.

```typescript starter
const a = Number(prompt());
const b = Number(prompt());
// tulis kodemu di sini
const total: string = String(a + b);
console.log(`total: ${total}`);
```

```typescript solution
const a = Number(prompt());
const b = Number(prompt());
const total: number = a + b;
console.log(`total: ${total}`);
```

```tests
in:
2
3
out:
total: 5
---
in:
10
-4
out:
total: 6
---
in:
0.5
0.25
out:
total: 0.75
```

<!-- explain -->
**Teori.** Anotasi adalah janji tentang isi sebuah nama; pemeriksa menolak nilai apa pun yang melanggarnya. Di sini tipe yang jujur untuk `a + b` adalah `number`.

**Praktik.** Kode awal "memperbaiki" error dengan `String(...)`, yang memang terkompilasi; perbaikan yang bersih adalah mendeklarasikan tipe yang sesuai dengan nilainya (atau menghapusnya dan membiarkan inferensi bekerja).
<!-- /task -->
