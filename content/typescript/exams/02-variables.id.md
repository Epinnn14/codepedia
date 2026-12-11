---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa tipe `const city = "Bandung"`?
   - [ ] `string`
   - [x] Tipe literal `"Bandung"`
   - [ ] `any`
   > Sebuah `const` mempertahankan tipe literal persisnya.
2. Mana yang lebih aman untuk data yang bentuknya belum kamu ketahui?
   - [ ] `any`
   - [x] `unknown`
   - [ ] `object`
   > `unknown` harus dipersempit sebelum dipakai.
3. Apa hasil `Number("12px")`?
   - [ ] `12`
   - [x] `NaN`
   - [ ] Error
   > `parseInt("12px")` akan menghasilkan 12.
4. Penugasan mana yang gagal untuk `let size: "s" | "m" | "l"`?
   - [ ] `size = "m"`
   - [x] `size = "xl"`
   - [ ] `size = "s"`
   > Hanya literal yang terdaftar yang diizinkan.
<!-- /quiz -->

<!-- task -->
## Angka yang aman

Setiap baris berisi teks. Cetak `<n> doubled is <2n>` jika barisnya angka, selain itu `"<teks>" is not a number`. Pakai `Number` dan `Number.isNaN`; anggap baris kosong bukan angka.

```typescript starter
let line: string | null;
while ((line = prompt()) !== null) {
  // tulis kodemu di sini
}
```

```typescript solution
let line: string | null;
while ((line = prompt()) !== null) {
  const n = Number(line);
  if (line.trim() === "" || Number.isNaN(n)) console.log(`"${line}" is not a number`);
  else console.log(`${n} doubled is ${n * 2}`);
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
3.5
out:
"abc" is not a number
3.5 doubled is 7
---
in:
-4
12px
out:
-4 doubled is -8
"12px" is not a number
```

<!-- explain -->
**Teori.** Mengonversi tidak pernah mengubah tipe dengan sendirinya: `Number(teks)` mengembalikan `number`, yang mungkin `NaN`. `NaN` adalah satu-satunya nilai yang tidak sama dengan dirinya sendiri, jadi uji dengan `Number.isNaN`.

**Praktik.** `Number("")` bernilai `0`, bukan `NaN`, itulah sebabnya baris kosong perlu pemeriksaan sendiri. Di dalam loop `line` bertipe `string`, karena kondisinya sudah menyingkirkan `null`.
<!-- /task -->

<!-- task -->
## Jelaskan nilainya

Tulis `describe(value: unknown): string` yang mengembalikan `number <v>`, `string "<v>"` (dengan tanda kutip), `boolean <v>`, `null`, atau `other` untuk lainnya. Program mengurai setiap baris input sebagai JSON lalu mencetak penjelasannya.

```typescript starter
function describe(value: unknown): string {
  // tulis kodemu di sini
  return "other";
}

let line: string | null;
while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
```

```typescript solution
function describe(value: unknown): string {
  if (value === null) return "null";
  if (typeof value === "number") return `number ${value}`;
  if (typeof value === "string") return `string "${value}"`;
  if (typeof value === "boolean") return `boolean ${value}`;
  return "other";
}

let line: string | null;
while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
```

```tests
in:
42
out:
number 42
---
in:
"hi"
true
null
out:
string "hi"
boolean true
null
---
in:
[1,2]
{"a":1}
-0.5
out:
other
other
number -0.5
```

<!-- explain -->
**Teori.** `unknown` tidak mengizinkan apa pun sampai kamu memeriksanya. `typeof` mempersempit menjadi `number`, `string`, atau `boolean`; `typeof null` bernilai `"object"`, jadi `null` butuh pemeriksaan kesamaan.

**Praktik.** Periksa `null` lebih dulu, lalu setiap tipe primitif, dan biarkan sisanya jatuh ke `other`. Beginilah seharusnya kamu memperlakukan JSON hasil urai di kode sungguhan.
<!-- /task -->
