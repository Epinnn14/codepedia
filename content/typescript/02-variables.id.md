---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: let dan const, tipe-tipe dasar, inferensi, tipe literal, any versus unknown, dan mengonversi nilai.
---

## let dan const

`const` mengikat nama yang tidak bisa diberi nilai baru; `let` mengikat nama yang bisa. Utamakan `const`. Setelah sebuah `let` punya tipe, setiap penugasan berikutnya harus cocok dengannya.

```typescript run
let count = 3;          // inferred: number
count = count + 1;
const name = "Sari";    // inferred: the literal type "Sari"
const price: number = 12_500;
console.log(count, name, price);
```
```output
4 Sari 12500
```

## Tipe-tipe dasar

| Tipe | Nilai |
| --- | --- |
| `number` | semua angka, bulat atau tidak (float 64-bit) |
| `bigint` | bilangan bulat sebesar apa pun, ditulis `10n` |
| `string` | teks |
| `boolean` | `true` dan `false` |
| `null`, `undefined` | "tidak ada nilai"; di mode strict keduanya **bukan** bagian dari tipe lain |
| `T[]` | array berisi `T` (pelajaran 9) |

`typeof` saat berjalan tetap melaporkan tipe JavaScript, karena itulah yang ada ketika program berjalan.

```typescript run
const age: number = 25;
const big: bigint = 2n ** 64n;
const ok: boolean = age >= 18;
let nickname: string | null = null;   // a union: string or null
nickname = "Sa";
console.log(typeof age, typeof big, ok, nickname, big);
```
```output
number bigint true Sa 18446744073709551616n
```

`string | null` adalah **union type**: nilainya salah satu dari keduanya. Union ada di mana-mana dalam TypeScript; pelajaran 6 menunjukkan cara mengetahui yang mana yang sedang kamu pegang.

## Tipe literal

String `const` menyimpan nilai persisnya sebagai tipe: `const name = "Sari"` bertipe `"Sari"`, bukan sekadar `string`. Union dari literal mendaftar nilai yang diizinkan, sehingga salah ketik tertangkap.

```typescript run
type Size = "small" | "medium" | "large";
let cup: Size = "medium";
cup = "large";
cup = "huge";
console.log(cup);
```
```output
main.ts:4:1 - error TS2322: Type '"huge"' is not assignable to type 'Size'.
```

`type Size = …` memberi nama pada sebuah tipe (**type alias**). Di sini pemeriksa menolak `"huge"`; hapus baris itu dan programnya berjalan.

## any dan unknown

`any` mematikan pemeriksaan untuk sebuah nilai: semuanya diizinkan, sehingga kesalahan lolos. `unknown` berarti "suatu nilai, belum diperiksa": kamu harus mempersempitnya (mencari tahu apa itu) sebelum memakainya. Utamakan `unknown` untuk data dari luar, seperti JSON yang diurai.

```typescript run
const loose: any = "text";
console.log(loose.toFixed(2));   // compiles, then fails at run time
```
```output
TypeError: loose.toFixed is not a function
```

```typescript run
const value: unknown = JSON.parse("42");
if (typeof value === "number") {
  console.log(value.toFixed(2));  // inside the if, value is a number
} else {
  console.log("not a number");
}
```
```output
42.00
```

## Mengonversi nilai

Tipe tidak mengonversi apa pun; kamu tetap mengonversi dengan fungsi JavaScript. `Number(teks)` menghasilkan `NaN` untuk teks yang bukan angka, jadi periksa dengan `Number.isNaN`.

```typescript run
const n: number = Number("42");
const bad: number = Number("4x2");
const s: string = String(99);
console.log(n + 1, bad, Number.isNaN(bad), s + "!", parseInt("12px"), Math.round(7.5));
```
```output
43 NaN true 99! 12 8
```

<!-- quiz -->
1. Tipe apa yang didapat `let count = 3`?
   - [ ] `any`
   - [x] `number`
   - [ ] `3`
   > Sebuah `let` bisa berubah, jadi ia mendapat tipe yang lebih luas; `const` akan mempertahankan `3`.
2. Apa arti `string | null`?
   - [ ] String yang mungkin kosong
   - [x] Entah string atau `null`
   - [ ] Array berisi string
   > Itu adalah union type.
3. Mengapa memilih `unknown` daripada `any` untuk JSON yang diurai?
   - [ ] `unknown` lebih cepat
   - [x] `unknown` memaksamu memeriksa nilainya sebelum memakainya
   - [ ] `any` dilarang di mode strict
   > Dengan `any` kesalahan lolos dari pemeriksa dan gagal saat berjalan.
4. Apakah `const n: number = "5" as any` mengonversi string-nya?
   - [ ] Ya, menjadi 5
   - [x] Tidak, saat berjalan tetap string "5"
   - [ ] Melempar error
   > Tipe tidak pernah mengubah nilai; pakai `Number(...)` untuk mengonversi.
<!-- /quiz -->
