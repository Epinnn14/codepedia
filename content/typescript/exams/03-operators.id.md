---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `7 % 3`?
   - [ ] `2,33`
   - [x] `1`
   - [ ] `2`
   > `%` adalah sisa bagi.
2. Apa hasil `"" ?? "x"`?
   - [x] `""`
   - [ ] `"x"`
   - [ ] `null`
   > `??` hanya mengganti `null` dan `undefined`.
3. Mengapa TypeScript menolak `count === "5"` ketika `count: number`?
   - [ ] `===` tidak boleh untuk angka
   - [x] Perbandingannya tidak mungkin benar
   - [ ] String butuh `==`
   > Tipe yang tidak beririsan tidak mungkin sama.
<!-- /quiz -->

<!-- task -->
## Uang kembalian dalam koin

Baca jumlah rupiah (bilangan bulat). Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai, `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` untuk sisanya (selalu dicetak).

```typescript starter
let amount = Number(prompt());
const coins: number[] = [1000, 500, 100];
// tulis kodemu di sini
console.log(`rest ${amount}`);
```

```typescript solution
let amount = Number(prompt());
const coins: number[] = [1000, 500, 100];
for (const coin of coins) {
  const count = Math.floor(amount / coin);
  if (count > 0) console.log(`${coin} x ${count}`);
  amount %= coin;
}
console.log(`rest ${amount}`);
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Teori.** `Math.floor(a / b)` adalah pembagian bilangan bulat dan `a % b` sisanya; bersama-sama keduanya membagi sebuah jumlah. `%=` memperbarui variabelnya di tempat.

**Praktik.** Kerjakan dari koin terbesar ke bawah, lewati koin yang jumlahnya 0, dan cetak sisanya di akhir. `let` dibutuhkan karena `amount` berubah.
<!-- /task -->

<!-- task -->
## Nama tampilan

Setiap baris adalah objek JSON dengan `name` dan opsional `nickname` serta `city`. Cetak `<tampilan> (<kota>)` dengan tampilan berupa nickname jika ada (meskipun kosong), selain itu name, dan kota bernilai `unknown` jika tidak ada. Pakai `??`.

```typescript starter
type Person = { name: string; nickname?: string; city?: string };

function display(p: Person): string {
  // tulis kodemu di sini
  return p.name;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
```

```typescript solution
type Person = { name: string; nickname?: string; city?: string };

function display(p: Person): string {
  return `${p.nickname ?? p.name} (${p.city ?? "unknown"})`;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
```

```tests
in:
{"name":"Ana","city":"Medan"}
out:
Ana (Medan)
---
in:
{"name":"Budi","nickname":"Bud"}
out:
Bud (unknown)
---
in:
{"name":"Cici","nickname":"","city":"Solo"}
out:
 (Solo)
```

<!-- explain -->
**Teori.** Properti opsional bertipe `T | undefined`. `a ?? b` mempertahankan `a` kecuali nilainya `null` atau `undefined`, sehingga nickname kosong tetap dipakai, berbeda dengan `||`.

**Praktik.** Satu template literal dengan dua ekspresi `??` sudah cukup. Cast `as Person` memercayai input; pelajaran 15 menunjukkan cara memeriksanya.
<!-- /task -->
