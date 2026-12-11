---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Apa itu JavaScript dan di mana ia berjalan, cara halaman ini menjalankan kodemu, console.log, komentar, dan membaca error pertamamu.
---

## Apa itu JavaScript

JavaScript adalah bahasa web: setiap browser punya mesin JavaScript (V8 di Chrome dan Edge, SpiderMonkey di Firefox, JavaScriptCore di Safari), dan mesin yang sama menjalankan JavaScript di luar browser lewat **Node.js**, **Deno**, dan **Bun**. Bahasa ini bertipe dinamis, memakai garbage collector, dan menjalankan satu potong kode pada satu waktu di atas **event loop**, yang dijelaskan di pelajaran 18.

Di halaman ini kodemu berjalan di mesin milik browsermu sendiri, di dalam Web Worker, sehingga program yang lambat tidak membekukan halaman. Output `console.log` diformat seperti yang dicetak Node.js, jadi yang kamu lihat di sini sama dengan di terminal.

<!-- diagram: how-code-runs -->

## Program pertamamu

`console.log` mencetak argumennya dalam satu baris, dipisah spasi. Teks ditulis di dalam tanda kutip: tunggal, ganda, atau backtick.

```javascript run
console.log("hello what can we build now?");
console.log('single quotes work too');
console.log("two", "values", 42, true);
```
```output
hello what can we build now?
single quotes work too
two values 42 true
```

Pernyataan diakhiri titik koma. JavaScript menyisipkan titik koma yang hilang secara otomatis di sebagian besar tempat, tetapi menuliskannya sendiri menghindari beberapa kasus yang mengejutkan, dan sebagian besar panduan gaya (serta formatter seperti Prettier) tetap memakainya.

## Komentar

`//` memulai komentar sampai akhir baris; `/* … */` bisa mencakup beberapa baris. Komentar ditujukan untuk manusia: jelaskan **mengapa**, bukan apa yang sudah dikatakan kodenya.

```javascript run
// harga dalam rupiah, tanpa desimal
const price = 12500;
/* pajak 11%, dibulatkan
   ke rupiah utuh */
const tax = Math.round(price * 0.11);
console.log(price, tax, price + tax);
```
```output
12500 1375 13875
```

## Template literal

String dengan backtick bisa terdiri dari beberapa baris dan menyisipkan nilai dengan `${…}`. Kamu akan sering sekali memakainya.

```javascript run
const name = "Sari";
const lessons = 20;
console.log(`Hai ${name}, ${lessons} pelajaran menunggu.`);
console.log(`Dua baris:
pertama, lalu kedua`);
```
```output
Hai Sari, 20 pelajaran menunggu.
Dua baris:
pertama, lalu kedua
```

## Membaca error

Ketika ada yang salah, mesin melempar sebuah **error**: jenisnya, pesannya, dan tempatnya di filemu. Di sini baris 3 memakai nama yang tidak pernah didefinisikan. Baris sebelum error sudah berjalan, itulah sebabnya baris pertama tetap tercetak.

```javascript run
console.log("start");
const total = 10;
console.log(totl * 2);
console.log("never reached");
```
```output
start
ReferenceError: totl is not defined
    at main.js:3:13
```

`ReferenceError` berarti "nama ini tidak ada di sini", biasanya salah ketik (`totl` alih-alih `total`). Baca baris pertama error untuk penyebabnya dan bagian `at main.js:3:13` untuk baris dan kolomnya.

## Langkah berikutnya

Untuk menjalankan JavaScript di komputermu sendiri, pasang Node.js lalu jalankan `node main.js` di terminal, atau buka developer tools browser (F12) dan pakai tab Console. Semua isi pelajaran ini bekerja di kedua tempat, kecuali membaca input, yang dijelaskan di pelajaran 5.

<!-- quiz -->
1. Di mana JavaScript bisa berjalan?
   - [ ] Hanya di browser web
   - [x] Di browser dan di runtime seperti Node.js, Deno, dan Bun
   - [ ] Hanya di server
   > Mesin yang sama yang menggerakkan browser juga menggerakkan runtime sisi server.
2. Apa yang dicetak `console.log("a", 1)`?
   - [ ] `a1`
   - [x] `a 1`
   - [ ] `"a", 1`
   > Argumen dipisah satu spasi.
3. String mana yang menyisipkan nilai dengan `${x}`?
   - [ ] `"total ${x}"`
   - [ ] `'total ${x}'`
   - [x] `` `total ${x}` ``
   > Hanya template literal (backtick) yang menyisipkan nilai; di dalam tanda kutip `${x}` hanya teks biasa.
4. Apa arti `ReferenceError` biasanya?
   - [x] Ada nama yang dipakai padahal tidak ada, sering karena salah ketik
   - [ ] Angkanya terlalu besar
   - [ ] Ada file yang hilang
   > Periksa ejaan nama di baris yang ditunjuk error.
<!-- /quiz -->
