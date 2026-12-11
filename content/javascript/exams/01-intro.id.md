---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Runtime mana yang memungkinkan JavaScript berjalan di luar browser?
   - [x] Node.js
   - [ ] HTML
   - [ ] CSS
   > Node.js (serta Deno, Bun) menjalankan bahasa yang sama di server dan terminal.
2. Apa yang dicetak `console.log("a" + "b", 1 + 2)`?
   - [x] `ab 3`
   - [ ] `a b 1 2`
   - [ ] `ab3`
   > `+` menggabungkan string, menjumlahkan angka, dan kedua argumen dipisah spasi.
3. Mana yang memulai komentar sampai akhir baris?
   - [ ] `#`
   - [x] `//`
   - [ ] `--`
   > `//` untuk satu baris, `/* … */` untuk beberapa baris.
4. Apa hasil `` `${2 * 3} apples` ``?
   - [ ] `"${2 * 3} apples"`
   - [x] `"6 apples"`
   - [ ] Error
   > Template literal mengevaluasi ekspresi di dalam `${}`.
<!-- /quiz -->

<!-- task -->
## Salam

Baca sebuah nama (satu baris, dengan `prompt()`) lalu cetak dua baris:

```text
Hello, <nama>!
Welcome to codepedia.
```

```javascript starter
const name = prompt();
// tulis kodemu di sini
```

```javascript solution
const name = prompt();
console.log(`Hello, ${name}!`);
console.log("Welcome to codepedia.");
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to codepedia.
---
in:
Budi
out:
Hello, Budi!
Welcome to codepedia.
---
in:
Ada Lovelace
out:
Hello, Ada Lovelace!
Welcome to codepedia.
```

<!-- explain -->
**Teori.** Di codepedia `prompt()` mengembalikan baris input berikutnya sebagai string. Template literal menyusun teks persisnya, dan setiap panggilan `console.log` mencetak satu baris.

**Praktik.** `console.log("Hello,", name, "!")` menambah spasi di antara argumen dan mencetak `Hello, Sari !`. Susun seluruh baris sebagai satu string. Jangan memberi pertanyaan ke `prompt("Nama?")` dalam ujian: pertanyaan itu ikut tercetak sebagai output.
<!-- /task -->

<!-- task -->
## Kata berbingkai

Baca satu kata lalu cetak di dalam bingkai `*` dengan satu spasi di kiri dan kanan. Baris atas dan bawah sama panjang dengan baris tengah.

```text
********
* code *
********
```

```javascript starter
const word = prompt();
// tulis kodemu di sini
```

```javascript solution
const word = prompt();
const middle = `* ${word} *`;
const border = "*".repeat(middle.length);
console.log(border);
console.log(middle);
console.log(border);
```

```tests
in:
code
out:
********
* code *
********
---
in:
a
out:
*****
* a *
*****
---
in:
JavaScript
out:
**************
* JavaScript *
**************
```

<!-- explain -->
**Teori.** `"*".repeat(n)` membuat string berisi `n` bintang, dan `length` menghitung karakter sebuah string.

**Praktik.** Susun baris tengah dulu lalu pakai `length`-nya untuk bingkai, sehingga bingkainya selalu pas apa pun jarak spasinya.
<!-- /task -->
