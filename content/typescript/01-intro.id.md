---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Apa yang ditambahkan TypeScript pada JavaScript, cara halaman ini memeriksa dan menjalankan kodemu, program bertipe pertamamu, dan membaca error tipe.
---

## Apa itu TypeScript

TypeScript adalah JavaScript dengan **tipe**. Kamu menulis file `.ts` yang menjelaskan jenis nilai yang disimpan setiap nama; compiler TypeScript (`tsc`) memeriksa bahwa kode memakai nilai-nilai itu secara konsisten, lalu membuang tipenya sehingga tersisa JavaScript biasa. Tipe hanya ada selama kamu menulis dan memeriksa kode: saat berjalan, ia JavaScript biasa, dengan mesin yang sama, pustaka yang sama, dan perilaku yang sama.

Mengapa repot? Kesalahan seperti memanggil method yang tidak ada, mengoper string ketika yang diharapkan angka, atau lupa bahwa sebuah nilai bisa `undefined` dilaporkan **sebelum** program berjalan, dan editormu bisa melengkapi nama serta menampilkan dokumentasi karena ia tahu tipenya.

Di halaman ini compiler TypeScript 5.9 berjalan di browsermu dalam mode `strict`. Jika kodenya punya error tipe, error itu ditampilkan dan program **tidak** dijalankan, jadi kamu selalu melihat putusan pemeriksa lebih dulu.

<!-- diagram: how-code-runs -->

## Program pertamamu

`console.log` mencetak argumennya dalam satu baris, dipisah spasi. `: string` setelah sebuah nama adalah **anotasi tipe**: ia menyatakan apa yang boleh disimpan nama itu.

```typescript run
const greeting: string = "hello what can we build now?";
console.log(greeting);
console.log("two", "values", 42, true);
```
```output
hello what can we build now?
two values 42 true
```

Hampir selalu kamu tidak perlu menulis anotasinya: TypeScript **menyimpulkan** tipe dari nilainya. `const year = 2026` adalah angka tanpa perlu dinyatakan. Beri anotasi di tempat inferensi tidak bisa membantu, seperti parameter fungsi (pelajaran 8).

## Membaca error tipe

Di sini sebuah angka diberikan ke nama yang dideklarasikan sebagai `string`. Pemeriksa berhenti sebelum apa pun berjalan, jadi baris pertama pun tidak tercetak.

```typescript run
console.log("start");
let title: string = "Codepedia";
title = 2026;
console.log(title);
```
```output
main.ts:3:1 - error TS2322: Type 'number' is not assignable to type 'string'.
```

Pesannya berbunyi `main.ts:3:1 - error TS2322: …`: file, baris 3, kolom 1, lalu kode error yang bisa kamu cari, lalu penjelasannya. Perbaiki dengan memberikan string, atau ubah tipe yang dideklarasikan jika nama itu memang seharusnya menyimpan angka.

Error tipe berbeda dengan **error saat berjalan**. Kode di bawah lolos pemeriksaan tipe, tetapi `JSON.parse` gagal ketika program berjalan, setelah baris pertama sudah tercetak.

```typescript run
console.log("start");
const data: unknown = JSON.parse("{not json");
console.log(data);
```
```output
start
SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)
```

## Komentar

Komentar `//` berlaku sampai akhir baris dan `/* … */` bisa mencakup beberapa baris, sama seperti JavaScript. `/** … */` di atas sebuah deklarasi adalah komentar **JSDoc** yang ditampilkan editor ketika kamu mengarahkan kursor ke nama itu.

## Menjalankan TypeScript di komputermu

- **Node.js 24** menjalankan file `.ts` secara langsung (`node main.ts`) dengan membuang tipenya, tetapi tidak memeriksanya.
- **Deno** dan **Bun** juga menjalankan TypeScript secara langsung.
- Untuk **memeriksa** tipe, pasang compiler di proyek (`npm install --save-dev typescript`) lalu jalankan `npx tsc --noEmit`. Editor seperti VS Code memeriksa sambil kamu mengetik.

Susunan yang umum: editor menampilkan error selama kamu bekerja, `tsc --noEmit` berjalan di continuous integration, dan Node, Deno, Bun, atau bundler seperti Vite menjalankan kodenya.

<!-- quiz -->
1. Apa yang terjadi pada tipe ketika kode TypeScript berjalan?
   - [ ] Diperiksa lagi saat berjalan
   - [x] Dibuang; program berjalan sebagai JavaScript biasa
   - [ ] Membuat program lebih cepat
   > Tipe hanya untuk pemeriksa dan editor.
2. Di halaman ini, apa yang terjadi ketika kode punya error tipe?
   - [x] Error ditampilkan dan tidak ada yang dijalankan
   - [ ] Berjalan sampai baris yang salah
   - [ ] Error diabaikan
   > Pemeriksa berjalan lebih dulu, seperti `tsc --noEmit` lalu menjalankan.
3. Apakah `const year = 2026` harus diberi anotasi?
   - [ ] Ya, selalu
   - [x] Tidak, TypeScript menyimpulkan `number` dari nilainya
   - [ ] Hanya di mode strict
   > Beri anotasi di tempat inferensi tidak punya petunjuk, seperti parameter.
4. Perintah mana yang memeriksa tipe tanpa menghasilkan file?
   - [ ] `node main.ts`
   - [x] `npx tsc --noEmit`
   - [ ] `npm start`
   > Node hanya membuang tipe; ia tidak memeriksanya.
<!-- /quiz -->
