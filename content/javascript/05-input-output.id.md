---
title: Input dan output
level: beginner
minutes: 25
summary: Membaca input dengan prompt() di sini dan readline di Node.js, mengurai angka, memformat output dengan toFixed, padStart, dan Intl, serta fungsi bantu console.
---

## Membaca input di halaman ini

JavaScript tidak punya satu cara standar untuk membaca input yang diketik: browser punya `prompt()`, Node.js membaca `process.stdin`. Di codepedia, `prompt()` mengembalikan **baris berikutnya** dari kotak input (atau `null` jika baris sudah habis), sehingga kode yang sama berlaku untuk setiap contoh dan ujian. Nilainya datang sebagai string.

```javascript run stdin="Sari\n19\n"
const name = prompt();
const age = Number(prompt());
console.log(`Halo ${name}! Tahun depan umurmu ${age + 1}.`);
```
```output
Halo Sari! Tahun depan umurmu 20.
```

## Beberapa nilai dalam satu baris, dan setiap baris

`split` memecah satu baris menjadi potongan dan `map(Number)` mengonversinya. Untuk membaca sampai input habis, lakukan loop selama `prompt()` tidak `null`.

```javascript run stdin="3 8 1\n10\n20\n30\n"
const [a, b, c] = prompt().split(" ").map(Number);
console.log(a + b + c);
let line;
let total = 0;
while ((line = prompt()) !== null) {
  total += Number(line);
}
console.log("sum of the rest:", total);
```
```output
12
sum of the rest: 60
```

## Di Node.js

Di luar browser kamu membaca aliran input standar. Untuk program kecil, baca semuanya sekaligus; untuk memproses baris demi baris, pakai modul `readline`.

```javascript
// all input at once (Node.js)
import { readFileSync } from "node:fs";
const lines = readFileSync(0, "utf8").trim().split("\n");

// line by line (Node.js)
import * as readline from "node:readline/promises";
const rl = readline.createInterface({ input: process.stdin });
for await (const line of rl) {
  console.log(line.toUpperCase());
}
```

## Memformat angka

`toFixed(n)` membulatkan ke `n` desimal untuk tampilan dan mengembalikan string. `Intl.NumberFormat` (dan `toLocaleString`) menambahkan pemisah ribuan dan mata uang dalam bahasa apa pun. `padStart` dan `padEnd` meratakan kolom.

```javascript run
const items = [["teh", 4500], ["roti", 12000], ["kopi", 18000]];
const rupiah = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
for (const [name, price] of items) {
  console.log(name.padEnd(8) + String(price).padStart(7));
}
const total = items.reduce((sum, [, price]) => sum + price, 0);
console.log("-".repeat(15));
console.log("TOTAL".padEnd(8) + String(total).padStart(7));
console.log(rupiah.format(total), (total / 3).toFixed(2), (0.257).toLocaleString("en-US", { style: "percent", minimumFractionDigits: 1 }));
```
```output
teh        4500
roti      12000
kopi      18000
---------------
TOTAL     34500
Rp 34.500 11500.00 25.7%
```

## Lebih jauh dengan console

`console.error` menulis ke aliran error, `console.table` dan `console.dir` menampilkan struktur, dan `console.group` mengindentasi baris yang berkaitan. Di browser, developer tools menampilkannya dengan format tambahan. Di sini aliran error ditampilkan setelah output biasa, sehingga peringatannya muncul paling akhir.

```javascript run
console.group("order 17");
console.log("2 items");
console.log("paid");
console.groupEnd();
console.error("warning: stock low");
console.log({ id: 17, items: ["tea", "bread"], paid: true });
```
```output
order 17
  2 items
  paid
{ id: 17, items: [ 'tea', 'bread' ], paid: true }
warning: stock low
```

<!-- quiz -->
1. Di codepedia, apa yang dikembalikan `prompt()` ketika input sudah tidak punya baris lagi?
   - [ ] String kosong
   - [x] `null`
   - [ ] Melempar error
   > Lakukan loop dengan `while ((line = prompt()) !== null)` untuk membaca semuanya.
2. Apa tipe `(2.5).toFixed(1)`?
   - [ ] number
   - [x] string
   - [ ] bigint
   > `toFixed` untuk tampilan dan mengembalikan string.
3. Bagaimana mengubah baris `"3 8 1"` menjadi angka?
   - [ ] `Number("3 8 1")`
   - [x] `"3 8 1".split(" ").map(Number)`
   - [ ] `parseInt("3 8 1")`
   > `Number` pada seluruh baris menghasilkan `NaN`; `parseInt` berhenti di spasi pertama dan hanya memberi 3.
4. Panggilan mana yang meratakan `42` ke kanan dalam 6 karakter?
   - [ ] `String(42).padEnd(6)`
   - [x] `String(42).padStart(6)`
   - [ ] `(42).toFixed(6)`
   > `padStart` menambah spasi di kiri; `padEnd` di kanan.
<!-- /quiz -->
