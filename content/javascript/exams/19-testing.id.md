---
title: Ujian: Pengujian
---

<!-- quiz -->
1. Apa yang dilakukan `console.assert(1 === 2, "math")`?
   - [ ] Melempar error
   - [x] Melaporkan "Assertion failed: math" lalu lanjut
   - [ ] Tidak ada
   > Ia hanya melapor; `assert` dari `node:assert` melempar error.
2. Bagaimana menjalankan tes yang ditulis dengan `node:test`?
   - [x] `node --test`
   - [ ] `npm test-runner`
   - [ ] `node test.js --assert`
   > Ia menemukan file tes lalu menjalankannya.
3. Mengapa mengoper dependensi seperti jam ke dalam fungsi?
   - [ ] Kecepatan
   - [x] Agar tes bisa mengendalikannya dan mendapat hasil yang bisa diulang
   - [ ] Diwajibkan JavaScript
   > Tiruan menggantikan hal yang tidak bisa kamu kendalikan.
4. Framework mana yang umum di proyek yang dibangun dengan Vite?
   - [x] Vitest
   - [ ] JUnit
   - [ ] pytest
   > Vitest berbagi konfigurasi dengan Vite; Jest umum di proyek lama.
<!-- /quiz -->

<!-- task -->
## Buat tesnya lolos

Kode awal berisi `slugify(title)` yang punya bug beserta tesnya. Slug adalah judul dalam huruf kecil, dengan setiap rangkaian karakter yang bukan `a`–`z` atau `0`–`9` diganti satu `-`, dan tanpa `-` di kedua ujung. Perbaiki agar tesnya lolos; program lalu mencetak `all tests pass` dan slug dari baris input.

```javascript starter
function slugify(title) {
  // tulis kodemu di sini
  return title.toLowerCase().replaceAll(" ", "-");
}

function check(actual, expected) {
  if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
}
check(slugify("Hello World"), "hello-world");
check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
check(slugify("a--b"), "a-b");
check(slugify("!!!"), "");
console.log("all tests pass");
console.log(slugify(prompt()));
```

```javascript solution
function slugify(title) {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

function check(actual, expected) {
  if (actual !== expected) throw new Error(`expected "${expected}", got "${actual}"`);
}
check(slugify("Hello World"), "hello-world");
check(slugify("  JavaScript 2026: what's new?  "), "javascript-2026-what-s-new");
check(slugify("a--b"), "a-b");
check(slugify("!!!"), "");
console.log("all tests pass");
console.log(slugify(prompt()));
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
?! ?!
out:
all tests pass
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Teori.** Setiap baris `check` menyatakan satu perilaku yang diharapkan; ketika salah satunya melempar error, pesannya menampilkan kedua nilai. Kasus tepian (spasi di awal, tanda baca, pemisah berulang, tidak ada yang tersisa) adalah tempat versi satu baris gagal.

**Praktik.** `/[^a-z0-9]+/g` mencocokkan setiap rangkaian karakter yang tidak diinginkan dan menggantinya dengan satu `-`; `/^-+|-+$/g` memangkas tanda strip di kedua ujung. `é` tidak termasuk `a`–`z`, jadi ia menjadi pemisah; mendukung huruf beraksen adalah kebutuhan baru dengan tes baru.
<!-- /task -->

<!-- task -->
## Menguji dengan jam palsu

`greeting(hours, minutes)` harus mengembalikan `Good morning` dari 05:00 sampai 11:59, `Good afternoon` dari 12:00 sampai 17:59, dan `Good evening` selain itu. Fungsi ini menerima waktu sebagai parameter, sehingga bisa diuji tanpa jam sungguhan. Implementasikan; program membaca baris `HH:MM` lalu mencetak salam untuk masing-masing.

```javascript starter
function greeting(hours, minutes) {
  // tulis kodemu di sini
  return "";
}

let line;
while ((line = prompt()) !== null) {
  const [h, m] = line.split(":").map(Number);
  console.log(greeting(h, m));
}
```

```javascript solution
function greeting(hours, minutes) {
  const t = hours * 60 + minutes;
  if (t >= 5 * 60 && t < 12 * 60) return "Good morning";
  if (t >= 12 * 60 && t < 18 * 60) return "Good afternoon";
  return "Good evening";
}

let line;
while ((line = prompt()) !== null) {
  const [h, m] = line.split(":").map(Number);
  console.log(greeting(h, m));
}
```

```tests
in:
07:30
out:
Good morning
---
in:
11:59
12:00
17:59
18:00
out:
Good morning
Good afternoon
Good afternoon
Good evening
---
in:
04:59
05:00
00:00
out:
Good evening
Good morning
Good evening
```

<!-- explain -->
**Teori.** Fungsi yang memanggil `new Date()` sendiri memberi jawaban berbeda di setiap jalan; menerima waktu sebagai input menjadikannya fungsi murni yang bisa dijalankan tes dengan nilai apa pun.

**Praktik.** Ubah ke menit sejak tengah malam dan pakai rentang setengah terbuka (`awal <= t < akhir`), sehingga 11:59 dan 12:00 berada di sisi yang benar tanpa celah atau tumpang tindih.
<!-- /task -->
