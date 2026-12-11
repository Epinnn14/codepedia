---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: let dan const, tipe-tipe primitif, typeof, mengonversi antartipe, dan mengapa NaN dan undefined muncul.
---

## let dan const

`const` mengikat nama yang tidak bisa diberi nilai ulang; `let` mengikat nama yang bisa. Utamakan `const` dan pakai `let` hanya ketika nilainya memang berubah. `var` yang lama masih bekerja tetapi mengabaikan block scope; hindari di kode baru.

```javascript run
const city = "Bandung";
let visits = 1;
visits = visits + 1;
visits += 3;
console.log(city, visits);
city = "Medan";
```
```output
Bandung 5
TypeError: Assignment to constant variable.
    at main.js:6:6
```

Program berhenti di penugasan ulang `const` dengan `TypeError`. Perhatikan bahwa `const` melindungi **nama**, bukan nilainya: array `const` tetap bisa diubah dengan `push` (pelajaran 17).

## Tipe-tipe

JavaScript punya tujuh tipe primitif dan objek. `typeof` memberi tahu tipe sebuah nilai.

```javascript run
console.log(typeof 42, typeof 3.14);       // one number type for both
console.log(typeof "text", typeof true);
console.log(typeof undefined, typeof null); // null says "object": a historic bug
console.log(typeof 10n, typeof Symbol("id"));
console.log(typeof [1, 2], typeof { a: 1 }, typeof (() => 1));
console.log(Number.MAX_SAFE_INTEGER, 2 ** 53 + 1, 2n ** 64n);
```
```output
number number
string boolean
undefined object
bigint symbol
object object function
9007199254740991 9007199254740992 18446744073709551616n
```

| Tipe | Contoh | Catatan |
| --- | --- | --- |
| `number` | `42`, `3.14`, `NaN`, `Infinity` | satu tipe float 64-bit untuk semua angka |
| `bigint` | `10n` | bilangan bulat ukuran berapa pun |
| `string` | `"hai"` | teks, immutable |
| `boolean` | `true`, `false` | |
| `undefined` | `undefined` | "belum diberi nilai" |
| `null` | `null` | "sengaja dikosongkan" |
| `symbol` | `Symbol("id")` | kunci yang unik |
| `object` | `{}`, `[]`, fungsi, tanggal | semua yang lain |

Angka hanya tepat sampai `Number.MAX_SAFE_INTEGER` (2⁵³ − 1); di atas itu, pakai `bigint`.

## Mengonversi

Nilai dari input berupa string. Konversi secara eksplisit dengan `Number()`, `String()`, dan `Boolean()`; `parseInt` dan `parseFloat` membaca angka dari awal sebuah string.

```javascript run
console.log(Number("42") + 1, "42" + 1);
console.log(Number("3.5"), Number(""), Number("12px"));
console.log(parseInt("12px"), parseFloat("3.5kg"), parseInt("ff", 16));
console.log(String(99) + "!", (255).toString(2));
console.log(Boolean(""), Boolean("0"), Boolean(0), Boolean([]));
console.log(Number.isNaN(Number("abc")), Number.isInteger(5.0));
```
```output
43 421
3.5 0 NaN
12 3.5 255
99! 11111111
false true false true
true true
```

`"42" + 1` menghasilkan `"421"`: jika salah satu sisinya string, `+` menggabungkan teks. `Number("12px")` menghasilkan `NaN` ("not a number") karena seluruh string harus berupa angka, sedangkan `parseInt` berhenti di karakter pertama yang bukan angka. Uji `NaN` dengan `Number.isNaN`, karena `NaN === NaN` bernilai false.

## undefined dan null

Variabel yang dideklarasikan tanpa nilai bernilai `undefined`, begitu pula properti objek yang tidak ada. `null` adalah nilai yang sengaja kamu berikan untuk berarti "tidak ada". Keduanya "kosong"; `??` (pelajaran 3) memberi nilai bawaan untuk keduanya.

```javascript run
let answer;
const user = { name: "Ana" };
console.log(answer, user.age, user.name);
const middleName = null;
console.log(middleName ?? "(none)", user.age ?? 0);
```
```output
undefined undefined Ana
(none) 0
```

<!-- quiz -->
1. Deklarasi mana yang sebaiknya dipakai secara bawaan?
   - [ ] `var`
   - [x] `const`, dan `let` ketika nilainya harus berubah
   - [ ] `let` di mana-mana
   > `const` menjelaskan bahwa nama itu tidak akan diikat ulang; `var` punya function scope yang membingungkan.
2. Berapa `"5" + 2`?
   - [ ] `7`
   - [x] `"52"`
   - [ ] `NaN`
   > Jika salah satu operand string, `+` menggabungkan. Konversi dulu: `Number("5") + 2`.
3. Apa hasil `typeof null`?
   - [ ] `"null"`
   - [x] `"object"`
   - [ ] `"undefined"`
   > Bug dari versi pertama JavaScript yang tidak pernah diperbaiki. Uji dengan `x === null`.
4. Bagaimana memeriksa apakah sebuah nilai adalah `NaN`?
   - [ ] `x === NaN`
   - [x] `Number.isNaN(x)`
   - [ ] `x == undefined`
   > `NaN` tidak sama dengan apa pun, termasuk dirinya sendiri.
<!-- /quiz -->
