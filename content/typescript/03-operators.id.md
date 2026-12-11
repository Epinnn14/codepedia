---
title: Operator dan ekspresi
level: beginner
minutes: 15
summary: Aritmetika, perbandingan dengan ===, operator logika, ?? dan ?., dan cara pemeriksa menangkap operasi yang tidak masuk akal.
---

## Aritmetika

Operatornya sama dengan JavaScript: `+ - * / % **`. `/` selalu menghasilkan pecahan; pakai `Math.floor` atau `Math.trunc` untuk pembagian bilangan bulat. Pemeriksa menolak aritmetika pada nilai yang bukan number atau bigint, padahal JavaScript diam-diam akan menghasilkan `NaN`.

```typescript run
const a = 17, b = 5;
console.log(a + b, a - b, a * b, a / b);
console.log(Math.floor(a / b), a % b, 2 ** 10);
console.log(0.1 + 0.2, (0.1 + 0.2).toFixed(2));
```
```output
22 12 85 3.4
3 2 1024
0.30000000000000004 0.30
```

```typescript run
const price = 12_000;
const label = "items";
console.log(price * label);
```
```output
main.ts:3:21 - error TS2363: The right-hand side of an arithmetic operation must be of type 'any', 'number', 'bigint' or an enum type.
```

`+` dengan string menggabungkan teks, dan TypeScript mengizinkannya, karena membangun string itu umum. Tidak sengaja mencampur angka ke dalam teks tetap merupakan bug klasik, jadi utamakan template literal, yang membuat maksudnya jelas.

## Perbandingan

Pakai `===` dan `!==`. Keduanya membandingkan tanpa mengonversi tipe. Pemeriksa juga melaporkan perbandingan yang tidak mungkin benar, seperti angka dengan string.

```typescript run
const score: number = 72;
console.log(score >= 70, score === 72, score !== 70);
console.log("apple" < "banana", "Zebra" < "apple");
```
```output
true true true
true true
```

```typescript run
const id: number = 7;
const fromForm: string = "7";
console.log(id === fromForm);
```
```output
main.ts:3:13 - error TS2367: This comparison appears to be unintentional because the types 'number' and 'string' have no overlap.
```

Di JavaScript `7 === "7"` hanya bernilai `false`; TypeScript melaporkannya, karena perbandingan yang tidak mungkin benar hampir selalu bug (di sini: ubah dulu nilai formulir dengan `Number`).

String dibandingkan menurut kode karakter, sehingga huruf kapital diurutkan sebelum huruf kecil; pelajaran 4 menunjukkan `localeCompare` untuk pengurutan yang benar.

## Operator logika, ?? dan ?.

`&&`, `||`, dan `!` bekerja seperti di JavaScript dan mengembalikan salah satu operannya. `a ?? b` menghasilkan `b` hanya ketika `a` bernilai `null` atau `undefined` (bukan untuk `0` atau `""`). `obj?.prop` membaca properti hanya jika `obj` ada. Pemeriksa memahami keduanya dan membuang `undefined` dari tipe hasil ketika kamu memberi nilai bawaan.

```typescript run
type User = { name: string; nickname?: string; address?: { city: string } };
const ana: User = { name: "Ana", address: { city: "Bandung" } };
const budi: User = { name: "Budi", nickname: "" };

const shown: string = budi.nickname ?? budi.name;   // "" is kept
console.log(JSON.stringify(shown), budi.nickname || budi.name);
console.log(ana.address?.city, budi.address?.city);
console.log(ana.address?.city ?? "unknown", budi.address?.city ?? "unknown");
```
```output
"" Budi
Bandung undefined
Bandung unknown
```

`nickname?: string` menandai **properti opsional**: tipenya `string | undefined`. Tanpa `??` atau `?.`, memakai `budi.address.city` akan menjadi error tipe, karena `address` mungkin tidak ada.

## Penugasan gabungan dan increment

`+=`, `-=`, `*=`, `??=`, dan `++` bekerja seperti biasa. `x ??= nilai` memberi nilai hanya ketika `x` bernilai `null` atau `undefined`, berguna untuk mengisi nilai bawaan.

```typescript run
let total = 0;
total += 5;
total *= 3;
total++;
let theme: string | undefined;
theme ??= "dark";
console.log(total, theme);
```
```output
16 dark
```

<!-- quiz -->
1. Apa hasil `Math.floor(17 / 5)`?
   - [ ] 3,4
   - [x] 3
   - [ ] 4
   > `/` menghasilkan 3,4; `Math.floor` membulatkannya ke bawah.
2. Apa kata TypeScript tentang `12000 * "items"`?
   - [ ] Hasilnya NaN
   - [x] Itu error tipe
   - [ ] Hasilnya "12000items"
   > Operan aritmetika harus number atau bigint.
3. Berapa `0 ?? 10`?
   - [x] `0`
   - [ ] `10`
   - [ ] `null`
   > `??` hanya mengganti `null` dan `undefined`; `0 || 10` akan menghasilkan 10.
4. Apa tipe `user.nickname` jika dideklarasikan `nickname?: string`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `any`
   > Opsional berarti mungkin tidak ada.
<!-- /quiz -->
