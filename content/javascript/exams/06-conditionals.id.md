---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Nilai mana yang falsy?
   - [ ] `"0"`
   - [ ] `[]`
   - [x] `NaN`
   > Falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN` (dan `-0`, `0n`). String dan array berisi apa pun, bahkan `"0"` dan `[]`, bersifat truthy.
2. Apa salahnya case `switch` tanpa `break`?
   - [ ] Tidak ada
   - [x] Eksekusi jatuh ke case berikutnya
   - [ ] Error sintaks
   > Tambahkan `break` (atau `return`) kecuali fall-through memang disengaja dan diberi komentar.
3. Apa hasil `score >= 60 ? "pass" : "fail"` untuk 60?
   - [x] `"pass"`
   - [ ] `"fail"`
   - [ ] `true`
   > Kondisinya benar, jadi nilai pertama yang dipilih.
4. Bagaimana menguji bahwa array `items` kosong?
   - [ ] `if (!items)`
   - [x] `if (items.length === 0)`
   - [ ] `if (items == [])`
   > Array kosong bersifat truthy, dan `==` membandingkan referensi, bukan isi.
<!-- /quiz -->

<!-- task -->
## Nilai huruf

Baca skor dari 0 sampai 100 lalu cetak nilai hurufnya: `A` untuk 85 ke atas, `B` untuk 70 sampai 84, `C` untuk 55 sampai 69, `D` untuk 40 sampai 54, dan `E` di bawah 40. Di luar 0 sampai 100, cetak `invalid`.

```javascript starter
const score = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const score = Number(prompt());
if (score < 0 || score > 100) console.log("invalid");
else if (score >= 85) console.log("A");
else if (score >= 70) console.log("B");
else if (score >= 55) console.log("C");
else if (score >= 40) console.log("D");
else console.log("E");
```

```tests
in:
85
out:
A
---
in:
84
out:
B
---
in:
55
out:
C
---
in:
40
out:
D
---
in:
0
out:
E
---
in:
101
out:
invalid
---
in:
-5
out:
invalid
```

<!-- explain -->
**Teori.** Rangkaian `if`/`else if` berhenti di kondisi pertama yang benar, jadi tes berikutnya cukup memeriksa batas bawah. JavaScript tidak punya perbandingan berantai: `0 <= score <= 100` tidak berarti seperti tulisannya (yang dibandingkan dengan 100 adalah `true` atau `false`). Tulis `score >= 0 && score <= 100`.

**Praktik.** Tolak input tidak valid lebih dulu, lalu mulai dari nilai tertinggi ke bawah. Uji batas-batasnya (84, 85, 55, 40), persis seperti yang dilakukan tes.
<!-- /task -->

<!-- task -->
## Jenis segitiga

Baca tiga panjang sisi dalam satu baris. Cetak `not a triangle` jika ada dua sisi yang jumlahnya tidak lebih panjang dari sisi ketiga, selain itu `equilateral`, `isosceles` (tepat dua sama), atau `scalene`.

```javascript starter
const [a, b, c] = prompt().split(" ").map(Number);
// tulis kodemu di sini
```

```javascript solution
const [a, b, c] = prompt().split(" ").map(Number).sort((x, y) => x - y);
if (a + b <= c) console.log("not a triangle");
else if (a === c) console.log("equilateral");
else if (a === b || b === c) console.log("isosceles");
else console.log("scalene");
```

```tests
in:
3 3 3
out:
equilateral
---
in:
5 5 8
out:
isosceles
---
in:
3 4 5
out:
scalene
---
in:
1 2 3
out:
not a triangle
---
in:
8 5 5
out:
isosceles
---
in:
10 1 1
out:
not a triangle
```

<!-- explain -->
**Teori.** Mengurutkan sisi membuat hanya sisi terbesar yang perlu diperiksa: `a + b <= c`. Setelah diurutkan, "semua sama" cukup `a === c`, dan dua sisi yang sama pasti bersebelahan.

**Praktik.** Urutkan angka dengan fungsi pembanding (`(x, y) => x - y`); pengurutan bawaan membandingkan teks dan menaruh 10 sebelum 5. Periksa "equilateral" sebelum "isosceles", karena tiga sisi sama juga punya dua sisi sama.
<!-- /task -->
