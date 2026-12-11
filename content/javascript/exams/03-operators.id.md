---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 % 3`?
   - [ ] 2
   - [x] -1
   - [ ] 1
   > Sisa bagi mengikuti tanda operand kiri.
2. Perbandingan mana yang sebaiknya dipakai secara bawaan?
   - [ ] `==`
   - [x] `===`
   - [ ] `=`
   > `===` tidak mengonversi tipe; `=` adalah penugasan.
3. Berapa `null ?? "x"` dan `0 ?? "x"`?
   - [ ] `"x"` dan `"x"`
   - [x] `"x"` dan `0`
   - [ ] `null` dan `0`
   > `??` hanya mengganti `null` dan `undefined`.
4. Bagaimana mendapatkan jam utuh dari `minutes`?
   - [ ] `minutes // 60`
   - [x] `Math.floor(minutes / 60)`
   - [ ] `minutes / 60`
   > `/` menghasilkan pecahan; `//` adalah komentar di JavaScript.
<!-- /quiz -->

<!-- task -->
## Menit ke jam

Baca jumlah menit (0 atau lebih) lalu cetak jumlah jam dan sisa menitnya, dipisah satu spasi.

```text
input: 135     output: 2 15
```

```javascript starter
const minutes = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const minutes = Number(prompt());
console.log(Math.floor(minutes / 60), minutes % 60);
```

```tests
in:
135
out:
2 15
---
in:
59
out:
0 59
---
in:
60
out:
1 0
---
in:
0
out:
0 0
---
in:
1441
out:
24 1
```

<!-- explain -->
**Teori.** JavaScript tidak punya operator pembagian bulat: bagi dengan `/` lalu bulatkan ke bawah dengan `Math.floor`. `%` memberi sisa menitnya.

**Praktik.** `minutes / 60` saja mencetak `2.25`. Untuk bilangan tidak negatif `Math.floor` dan `Math.trunc` memberi hasil sama; keduanya berbeda untuk bilangan negatif.
<!-- /task -->

<!-- task -->
## Tahun kabisat

Baca sebuah tahun lalu cetak `true` jika tahun kabisat, selain itu `false`: habis dibagi 4, kecuali tahun yang habis dibagi 100, yang harus juga habis dibagi 400.

```javascript starter
const year = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const year = Number(prompt());
console.log(year % 4 === 0 && (year % 100 !== 0 || year % 400 === 0));
```

```tests
in:
2024
out:
true
---
in:
1900
out:
false
---
in:
2000
out:
true
---
in:
2023
out:
false
---
in:
2100
out:
false
```

<!-- explain -->
**Teori.** `n % k === 0` berarti "n habis dibagi k". Perbandingan menghasilkan boolean, `&&` dan `||` menggabungkannya, dan `console.log` mencetak `true` atau `false`.

**Praktik.** Pertahankan kurungnya: `&&` lebih kuat daripada `||`, dan tanpa kurung 1900 akan dianggap kabisat.
<!-- /task -->
