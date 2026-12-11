---
title: String dan teks
level: beginner
minutes: 25
summary: Template literal, indeks dan slicing, method string sehari-hari, immutability, panjang Unicode, dan perkenalan regular expression.
---

## Karakter dan potongan

String adalah urutan immutable dari unit kode UTF-16. Akses indeks dengan `[i]` atau `.at(i)` (yang menerima posisi negatif), dan potong dengan `slice(awal, akhir)`, dengan `akhir` tidak ikut.

```javascript run
const word = "javascript";
console.log(word.length, word[0], word.at(-1));
console.log(word.slice(0, 4), word.slice(4), word.slice(-6));
console.log(word.indexOf("a"), word.lastIndexOf("a"), word.includes("script"));
console.log(word.toUpperCase(), word[0].toUpperCase() + word.slice(1));
```
```output
10 j t
java script script
1 3 true
JAVASCRIPT Javascript
```

## Method sehari-hari

Method string tidak pernah mengubah aslinya; semuanya mengembalikan string baru. Rangkai sesukamu.

```javascript run
const raw = "  Rice, Eggs,  Tea ";
const items = raw.trim().split(",").map((s) => s.trim().toLowerCase());
console.log(items, items.join(" | "));
console.log("a-b-c".replace("-", "+"), "a-b-c".replaceAll("-", "+"));
console.log("7".padStart(3, "0"), "ok".padEnd(5, ".") + "|");
console.log("ha".repeat(3), "Hello".startsWith("He"), "file.js".endsWith(".js"));
const s = "cat";
s.toUpperCase();
console.log(s);
```
```output
[ 'rice', 'eggs', 'tea' ] rice | eggs | tea
a+b-c a+b+c
007 ok...|
hahaha true true
cat
```

Baris terakhir mencetak `cat`: `toUpperCase` mengembalikan string baru yang dibuang. Simpan hasilnya jika ingin memakainya.

## Menyusun teks

Template literal adalah cara paling jelas untuk menggabungkan teks dan nilai, termasuk ekspresi dan panggilan fungsi.

```javascript run
const item = "kopi";
const qty = 3;
const price = 18000;
console.log(`${qty} × ${item} = Rp ${(qty * price).toLocaleString("id-ID")}`);
console.log(`${item.padEnd(10)}|${String(qty).padStart(4)}|`);
const lines = ["pertama", "kedua"].map((t, i) => `${i + 1}. ${t}`).join("\n");
console.log(lines);
```
```output
3 × kopi = Rp 54.000
kopi      |   3|
1. pertama
2. kedua
```

## Unicode dan panjang

`length` menghitung unit kode UTF-16, sehingga satu emoji bisa terhitung 2. Sebar string-nya (`[...s]`) untuk menghitung karakter seperti yang dilihat manusia (code point).

```javascript run
const s = "café ☕ 😀";
console.log(s.length, [...s].length);
console.log([..."😀"], "😀".codePointAt(0).toString(16));
console.log("é".localeCompare("f"), ["b", "a", "C"].sort(), ["b", "a", "C"].sort((x, y) => x.localeCompare(y)));
```
```output
9 8
[ '😀' ] 1f600
-1 [ 'C', 'a', 'b' ] [ 'a', 'b', 'C' ]
```

Pakai `localeCompare` untuk mengurutkan kata seperti yang diharapkan orang; pengurutan bawaan membandingkan unit kode, sehingga huruf kapital lebih dulu.

## Regular expression pertama

Regular expression menjelaskan pola. `/\d+/g` berarti "satu digit atau lebih, di mana saja". `test` memeriksa, `match` dan `matchAll` mengambil, `replace` menulis ulang.

```javascript run
const text = "Order 12 shipped, order 7 pending";
console.log(/\d+/.test(text), text.match(/\d+/g));
console.log(text.replace(/order/gi, "#"));
const email = "ana@example.com";
console.log(/^[^@\s]+@[^@\s]+\.[a-z]+$/i.test(email));
```
```output
true [ '12', '7' ]
# 12 shipped, # 7 pending
true
```

<!-- quiz -->
1. Apa hasil `"hello".slice(1, 3)`?
   - [ ] `"he"`
   - [x] `"el"`
   - [ ] `"ell"`
   > Mulai di indeks 1 dan berhenti sebelum indeks 3.
2. Setelah `const s = "hi"; s.toUpperCase();`, apa isi `s`?
   - [ ] `"HI"`
   - [x] `"hi"`
   - [ ] Error
   > String bersifat immutable; method itu mengembalikan string baru yang tidak disimpan.
3. Mengapa `"😀".length` bisa bernilai 2?
   - [x] Emoji disimpan sebagai dua unit kode UTF-16
   - [ ] Bug di mesin
   - [ ] `length` menghitung byte
   > Karakter di luar bidang dasar memakai pasangan surrogate. `[..."😀"].length` bernilai 1.
4. Mana yang mengganti **setiap** `-` dalam string?
   - [ ] `s.replace("-", "+")`
   - [x] `s.replaceAll("-", "+")`
   - [ ] `s.split("-")`
   > `replace` dengan pola string hanya mengganti kecocokan pertama; pakai `replaceAll` atau regex dengan flag `g`.
<!-- /quiz -->
