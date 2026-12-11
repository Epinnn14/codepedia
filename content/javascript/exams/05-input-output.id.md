---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Bagaimana membaca setiap baris input di codepedia?
   - [x] `while ((line = prompt()) !== null)`
   - [ ] `prompt(all)`
   - [ ] `for (line of input)`
   > `prompt()` mengembalikan `null` ketika baris sudah habis.
2. Apa hasil `(3.14159).toFixed(2)`?
   - [ ] `3.14` (angka)
   - [x] `"3.14"` (string)
   - [ ] `"3.15"`
   > `toFixed` membulatkan dan mengembalikan teks untuk tampilan.
3. Panggilan mana yang meratakan `"tea"` ke kiri dalam 8 karakter?
   - [ ] `"tea".padStart(8)`
   - [x] `"tea".padEnd(8)`
   - [ ] `"tea".repeat(8)`
   > `padEnd` menambah spasi setelah teks, sehingga teks tetap di kiri.
4. Bagaimana membaca input di Node.js?
   - [ ] `prompt()`
   - [x] Dari `process.stdin`, misalnya dengan `readline` atau `readFileSync(0)`
   - [ ] `input()`
   > Node.js tidak punya `prompt`; input standar berupa stream.
<!-- /quiz -->

<!-- task -->
## Jumlah dan rata-rata

Baris pertama berisi `n`, baris kedua `n` bilangan bulat dipisah spasi (n ≥ 1). Cetak jumlahnya, lalu rata-ratanya dengan dua desimal.

```javascript starter
const n = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const n = Number(prompt());
const numbers = prompt().split(" ").map(Number);
const total = numbers.reduce((a, b) => a + b, 0);
console.log(total);
console.log((total / n).toFixed(2));
```

```tests
in:
4
2 9 4 5
out:
20
5.00
---
in:
1
7
out:
7
7.00
---
in:
3
1 2 2
out:
5
1.67
---
in:
5
-3 0 3 10 -10
out:
0
0.00
```

<!-- explain -->
**Teori.** Satu `prompt()` membaca satu baris utuh. `split(" ").map(Number)` mengubahnya menjadi angka, dan `reduce` menjumlahkannya.

**Praktik.** Memanggil `prompt()` sekali per angka gagal di sini, karena semua angka berada di satu baris. Format hanya saat mencetak dengan `toFixed(2)`; `0` tercetak sebagai `0.00`.
<!-- /task -->

<!-- task -->
## Struk

Setiap baris input berisi nama barang (satu kata) dan harga (bilangan bulat), sampai input habis. Cetak setiap barang dengan nama rata kiri dalam 10 karakter dan harga rata kanan dalam 8, lalu baris berisi 18 `-`, lalu `TOTAL` dengan perataan yang sama.

```javascript starter
let line;
let total = 0;
while ((line = prompt()) !== null) {
  // tulis kodemu di sini
}
```

```javascript solution
let line;
let total = 0;
while ((line = prompt()) !== null) {
  const [name, price] = line.split(" ");
  total += Number(price);
  console.log(name.padEnd(10) + price.padStart(8));
}
console.log("-".repeat(18));
console.log("TOTAL".padEnd(10) + String(total).padStart(8));
```

```tests
in:
tea 4500
bread 12000
out:
tea           4500
bread        12000
------------------
TOTAL        16500
---
in:
rice 72000
out:
rice         72000
------------------
TOTAL        72000
---
in:
a 1
b 2
c 3
out:
a                1
b                2
c                3
------------------
TOTAL            6
```

<!-- explain -->
**Teori.** `padEnd(10)` mengisi spasi di kanan sampai 10 karakter; `padStart(8)` mengisi di kiri. Keduanya bekerja pada string, jadi ubah totalnya dengan `String()` lebih dulu.

**Praktik.** Simpan total berjalan di dalam loop lalu cetak ringkasannya setelah loop. Destructuring `const [name, price] = line.split(" ")` menamai kedua bagian dalam satu langkah.
<!-- /task -->
