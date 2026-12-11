---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Apa nilai `k` pada `for (const k in ["a", "b"])`?
   - [ ] `"a"`, `"b"`
   - [x] `"0"`, `"1"`
   - [ ] `0`, `1`
   > `for…in` memberi kunci sebagai string; pakai `for…of` untuk nilai.
2. Berapa kali `for (let i = 0; i < 10; i += 3)` berjalan?
   - [ ] 3
   - [x] 4
   - [ ] 10
   > i = 0, 3, 6, 9.
3. Apa yang dilakukan `continue`?
   - [ ] Keluar dari loop
   - [x] Melompat ke putaran berikutnya
   - [ ] Memulai ulang loop dari nol
   > `break` keluar; `continue` melewati sisa putaran ini.
4. Mengapa tidak bisa `break` dari `forEach`?
   - [x] `forEach` memanggil fungsi untuk setiap item; `break` tidak boleh di dalam badan fungsi
   - [ ] Bisa, dengan `return`
   - [ ] `forEach` bersifat asinkron
   > `return` hanya mengakhiri satu callback itu. Pakai `for…of`, `some`, atau `find` jika perlu berhenti lebih awal.
<!-- /quiz -->

<!-- task -->
## Jumlah digit

Baca bilangan bulat tidak negatif lalu cetak jumlah digitnya, memakai loop dengan `% 10` dan `Math.floor(n / 10)`.

```javascript starter
let n = Number(prompt());
let total = 0;
// tulis kodemu di sini
console.log(total);
```

```javascript solution
let n = Number(prompt());
let total = 0;
while (n > 0) {
  total += n % 10;
  n = Math.floor(n / 10);
}
console.log(total);
```

```tests
in:
9045
out:
18
---
in:
0
out:
0
---
in:
7
out:
7
---
in:
99999
out:
45
---
in:
1000000
out:
1
```

<!-- explain -->
**Teori.** `n % 10` adalah digit terakhir dan `Math.floor(n / 10)` membuangnya; loop `while` cocok karena jumlah putarannya bergantung pada data.

**Praktik.** `n / 10` saja menyisakan pecahan (`904.5`), sehingga loop tidak akan mencapai 0 dengan rapi; selalu bulatkan ke bawah. Deklarasikan `n` dengan `let` karena nilainya berubah.
<!-- /task -->

<!-- task -->
## FizzBuzz

Baca `n` lalu cetak 1 sampai `n`, satu per baris, tetapi `Fizz` untuk kelipatan 3, `Buzz` untuk kelipatan 5, dan `FizzBuzz` untuk kelipatan keduanya.

```javascript starter
const n = Number(prompt());
// tulis kodemu di sini
```

```javascript solution
const n = Number(prompt());
for (let i = 1; i <= n; i++) {
  if (i % 15 === 0) console.log("FizzBuzz");
  else if (i % 3 === 0) console.log("Fizz");
  else if (i % 5 === 0) console.log("Buzz");
  else console.log(i);
}
```

```tests
in:
5
out:
1
2
Fizz
4
Buzz
---
in:
15
out:
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1
out:
1
---
in:
0
out:

```

<!-- explain -->
**Teori.** `for` penghitung dengan `i <= n` ikut menyertakan `n`. Habis dibagi 3 dan 5 berarti habis dibagi 15.

**Praktik.** Uji kasus gabungan lebih dulu, jika tidak 15 mencetak `Fizz`. Dengan `n = 0` isi loop tidak pernah berjalan dan tidak ada yang dicetak.
<!-- /task -->
