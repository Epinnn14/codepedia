---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang dikembalikan `prompt()` ketika input tidak punya baris lagi?
   - [ ] `""`
   - [x] `null`
   - [ ] Menunggu selamanya
   > Itulah sebabnya tipenya `string | null`.
2. Mana yang mengisi `"7"` menjadi `"007"`?
   - [ ] `"7".padEnd(3, "0")`
   - [x] `"7".padStart(3, "0")`
   - [ ] `"7".repeat(3)`
   > `padStart` menambah di kiri.
3. Apa yang dikembalikan `(2.5).toFixed(2)`?
   - [ ] Angka 2,5
   - [x] String `"2.50"`
   - [ ] `2.50` sebagai angka
   > Ia memformat; hasilnya teks.
<!-- /quiz -->

<!-- task -->
## Struk

Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama diisi sampai 10 karakter, lalu `jumlah x harga` dan total baris rata kanan dalam 10 karakter. Akhiri dengan baris berisi 30 `-` dan `TOTAL` diisi sampai 20 karakter diikuti total keseluruhan rata kanan dalam 10.

```typescript starter
let line: string | null;
let total = 0;
while ((line = prompt()) !== null) {
  // tulis kodemu di sini
}
```

```typescript solution
let line: string | null;
let total = 0;
while ((line = prompt()) !== null) {
  const [name, priceText, qtyText] = line.split(" ");
  const price = Number(priceText), qty = Number(qtyText);
  const sum = price * qty;
  total += sum;
  console.log(name.padEnd(10) + `${qty} x ${price}`.padEnd(10) + String(sum).padStart(10));
}
console.log("-".repeat(30));
console.log("TOTAL".padEnd(20) + String(total).padStart(10));
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Teori.** `padEnd` dan `padStart` membangun kolom dengan lebar tetap dari string; angka harus diubah menjadi teks dulu (`String(n)` atau template literal).

**Praktik.** Destructure baris hasil pecahan menjadi bagian-bagian bernama, konversi dengan `Number`, dan simpan `total` berjalan yang dideklarasikan di luar loop. Lebar setiap kolom tetap, sehingga barisnya sejajar.
<!-- /task -->

<!-- task -->
## Statistik

Baca bilangan bulat yang dipisah spasi di sejumlah baris berapa pun. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` dengan rata-rata 2 desimal. Jika tidak ada angka, cetak hanya `no data`.

```typescript starter
const numbers: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  // tulis kodemu di sini
}
```

```typescript solution
const numbers: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  for (const word of line.split(" ")) if (word !== "") numbers.push(Number(word));
}
if (numbers.length === 0) {
  console.log("no data");
} else {
  const mean = numbers.reduce((a, b) => a + b, 0) / numbers.length;
  console.log(`count ${numbers.length}`);
  console.log(`min ${Math.min(...numbers)}`);
  console.log(`max ${Math.max(...numbers)}`);
  console.log(`mean ${mean.toFixed(2)}`);
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Teori.** Array kosong butuh tipe (`number[]`) agar `push` tahu apa yang diterimanya. `Math.min(...numbers)` menyebarkan array menjadi argumen.

**Praktik.** Lewati kata kosong (dua spasi berurutan menghasilkan satu) dan tangani input kosong sebelum membagi, kalau tidak rata-ratanya `NaN` dan `min` bernilai `Infinity`.
<!-- /task -->
