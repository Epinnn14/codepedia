---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa yang terjadi pada `const x = 1; x = 2;`?
   - [ ] `x` menjadi 2
   - [x] `TypeError`: penugasan ke konstanta
   - [ ] Tidak ada
   > Nama `const` tidak bisa diikat ulang.
2. Apa `typeof prompt()` ketika pengguna mengetik `42`?
   - [ ] `"number"`
   - [x] `"string"`
   - [ ] `"bigint"`
   > Input berupa teks; konversi dengan `Number()`.
3. Apa hasil `Number("12px")`?
   - [ ] 12
   - [x] `NaN`
   - [ ] Error
   > `Number` butuh seluruh string berupa angka; `parseInt("12px")` memberi 12.
4. Nilai mana yang berarti "sengaja dikosongkan"?
   - [ ] `undefined`
   - [x] `null`
   - [ ] `0`
   > `undefined` berarti "belum diberi nilai"; `null` diberikan dengan sengaja.
<!-- /quiz -->

<!-- task -->
## Persegi panjang

Baca lebar dan tinggi persegi panjang (dua bilangan bulat, satu per baris). Cetak luasnya di baris pertama dan kelilingnya di baris kedua.

```javascript starter
const width = prompt();
const height = prompt();
// tulis kodemu di sini
```

```javascript solution
const width = Number(prompt());
const height = Number(prompt());
console.log(width * height);
console.log(2 * (width + height));
```

```tests
in:
4
3
out:
12
14
---
in:
10
10
out:
100
40
---
in:
1
250
out:
250
502
---
in:
0
7
out:
0
14
```

<!-- explain -->
**Teori.** `prompt()` mengembalikan string, dan `+` pada string menggabungkannya: `"4" + "3"` menjadi `"43"`. `Number()` mengubah teks menjadi angka.

**Praktik.** Konversi langsung saat membaca (`Number(prompt())`). Perkalian kebetulan bekerja pada string (`"4" * "3"` bernilai 12, karena `*` mengonversi), tetapi kelilingnya akan salah: `2 * ("4" + "3")` bernilai 86.
<!-- /task -->

<!-- task -->
## Celsius ke Fahrenheit

Baca suhu dalam derajat Celsius (bisa berdesimal) lalu cetak dalam Fahrenheit dengan tepat satu desimal. Rumusnya `F = C × 9 / 5 + 32`.

```javascript starter
const celsius = prompt();
// tulis kodemu di sini
```

```javascript solution
const celsius = Number(prompt());
const fahrenheit = celsius * 9 / 5 + 32;
console.log(fahrenheit.toFixed(1));
```

```tests
in:
36.6
out:
97.9
---
in:
100
out:
212.0
---
in:
-40
out:
-40.0
---
in:
0
out:
32.0
```

<!-- explain -->
**Teori.** Semua angka adalah float, jadi hasil seperti `97.88000000000001` bisa muncul. `toFixed(1)` membulatkan untuk tampilan dan mengembalikan string dengan tepat satu desimal.

**Praktik.** Tes mengharapkan `212.0`, bukan `212`, dan itulah yang diberikan `toFixed(1)`. Bulatkan hanya saat mencetak, jangan di tengah perhitungan.
<!-- /task -->
