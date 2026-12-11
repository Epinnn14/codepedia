---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika, === dibanding ==, operator logika dan short-circuit, ?? dan ?., operator ternary, dan kejutan floating point.
---

## Aritmetika

`+ - * /` bekerja seperti biasa, `%` adalah sisa bagi, `**` adalah pangkat. Hanya ada satu tipe angka, jadi `/` selalu menghasilkan pecahan; pakai `Math.trunc` atau `Math.floor` untuk pembagian bulat.

```javascript run
console.log(7 + 2, 7 - 2, 7 * 2, 7 / 2);
console.log(7 % 2, -7 % 2, 2 ** 10);
console.log(Math.trunc(7 / 2), Math.floor(-7 / 2), Math.trunc(-7 / 2));
console.log(Math.round(2.5), Math.round(-2.5), Math.max(3, 9, 4), Math.abs(-5));
let n = 5;
n++;
n *= 2;
console.log(n, 1 / 0, 0 / 0);
```
```output
9 5 14 3.5
1 -1 1024
3 -4 -3
3 -2 9 5
12 Infinity NaN
```

Sisa bagi mengikuti tanda sisi kiri (`-7 % 2` adalah `-1`). `Math.floor` membulatkan ke arah −∞, `Math.trunc` ke arah 0. Pembagian dengan nol tidak melempar error: hasilnya `Infinity` atau `NaN`.

## Membandingkan: selalu ===

`===` membandingkan nilai **dan** tipe tanpa konversi. `==` mengonversi dulu dan punya aturan yang jarang diingat orang. Pakai `===` dan `!==`.

```javascript run
console.log(1 === 1, "1" === 1, "1" == 1);
console.log(0 == "", null == undefined, null === undefined);
console.log("b" > "a", "B" > "a", "10" < "9", 10 < 9);
console.log(NaN === NaN, [1] === [1]);
```
```output
true false true
true true false
true false true false
false false
```

String dibandingkan karakter demi karakter berdasarkan kodenya (`"B"` lebih kecil dari `"a"`, dan `"10"` lebih kecil dari `"9"`). Dua objek atau array bernilai `===` hanya jika objeknya **sama**, bukan sekadar tampak sama.

## Operator logika dan short-circuit

`&&` dan `||` mengembalikan salah satu operandnya, tidak selalu `true` atau `false`, dan berhenti begitu jawabannya diketahui. `??` mengembalikan sisi kanan hanya ketika sisi kiri `null` atau `undefined`, berbeda dengan `||` yang juga mengganti `0` dan `""`.

```javascript run
const count = 0;
console.log(count || 10, count ?? 10);
console.log("" || "default", null ?? "default");
console.log(true && "yes", false && "yes", !true, !!"text");
const user = { profile: { city: "Solo" } };
console.log(user.profile?.city, user.settings?.theme, user.settings?.theme ?? "light");
const age = 20;
console.log(age >= 18 ? "adult" : "minor");
```
```output
10 0
default default
yes false false true
Solo undefined light
adult
```

`?.` (optional chaining) berhenti dan mengembalikan `undefined` alih-alih melempar error ketika sisi kiri `null` atau `undefined`. Dipadukan dengan `??`, ia membaca pengaturan yang tidak ada dengan aman.

## Floating point

Angka adalah float biner, jadi sebagian besar desimal hanyalah perkiraan.

```javascript run
console.log(0.1 + 0.2, 0.1 + 0.2 === 0.3);
console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
console.log((0.1 + 0.2).toFixed(2), 1.005 * 100);
console.log(Math.round(19.99 * 100), 1999 / 100);
```
```output
0.30000000000000004 false
true
0.30 100.49999999999999
1999 19.99
```

Untuk uang, hitung dalam satuan utuh (sen atau rupiah) dan bagi hanya saat menampilkan. `toFixed` mengembalikan **string** untuk tampilan, bukan angka yang dibulatkan.

Urutan operasi mengikuti matematika: `**` lebih dulu, lalu `* / %`, lalu `+ -`, lalu perbandingan, lalu `&&`, lalu `||` dan `??`. Pakai kurung setiap kali pembaca mungkin ragu.

<!-- quiz -->
1. Apa hasil `"3" == 3`, dan apa hasil `"3" === 3`?
   - [ ] `true` dan `true`
   - [x] `true` dan `false`
   - [ ] `false` dan `false`
   > `==` mengubah string menjadi angka dulu; `===` tidak mengonversi.
2. Berapa `0 || 5` dan `0 ?? 5`?
   - [ ] 5 dan 5
   - [x] 5 dan 0
   - [ ] 0 dan 0
   > `||` mengganti nilai falsy apa pun; `??` hanya `null` dan `undefined`.
3. Apa hasil `user.address?.street` ketika `address` tidak ada?
   - [ ] `TypeError`
   - [x] `undefined`
   - [ ] `null`
   > Optional chaining berhenti dan menghasilkan `undefined` alih-alih melempar error.
4. Bagaimana mendapatkan bagian bulat dari 7 / 2?
   - [ ] `7 // 2`
   - [x] `Math.trunc(7 / 2)`
   - [ ] `7 % 2`
   > `//` memulai komentar di JavaScript. `Math.trunc` membuang pecahannya.
<!-- /quiz -->
