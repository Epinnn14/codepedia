---
title: Percabangan
level: beginner
minutes: 25
summary: if dan else, switch, mempersempit union type dengan typeof, in, dan pemeriksaan kesamaan, discriminated union, serta kelengkapan dengan never.
---

## if, else if, else

Kondisi bekerja seperti di JavaScript: nilai apa pun dianggap benar atau salah ("truthy" atau "falsy"; `0`, `""`, `null`, `undefined`, dan `NaN` bernilai falsy). Ternary `kondisi ? a : b` memilih di antara dua nilai.

```typescript run
function grade(score: number): string {
  if (score >= 85) return "A";
  else if (score >= 70) return "B";
  else if (score >= 55) return "C";
  return "D";
}
for (const s of [92, 70, 54]) console.log(s, grade(s), s >= 55 ? "pass" : "fail");
```
```output
92 A pass
70 B pass
54 D fail
```

## Mempersempit tipe

Di sinilah TypeScript bersinar. Ketika sebuah nilai bertipe union, pemeriksaan di dalam `if` **mempersempit** tipenya: di setiap cabang pemeriksa tahu tipe yang lebih tepat, dan hanya mengizinkan apa yang dimiliki tipe itu.

- `typeof x === "string"` untuk tipe primitif,
- `x === null`, `x !== undefined`, atau cukup `if (x)` untuk nilai yang tidak ada,
- `"prop" in x` untuk objek dengan properti berbeda,
- `x instanceof Date` untuk instance class,
- `Array.isArray(x)` untuk array.

```typescript run
function describe(value: string | number | string[] | null): string {
  if (value === null) return "nothing";
  if (typeof value === "number") return `number ${value.toFixed(1)}`;
  if (Array.isArray(value)) return `list of ${value.length}`;
  return `text "${value.toUpperCase()}"`;   // only string is left
}
console.log(describe(3), describe("hi"), describe(["a", "b"]), describe(null));
```
```output
number 3.0 text "HI" list of 2 nothing
```

## Discriminated union

Pola yang paling berguna: setiap anggota union punya properti **tag** yang sama dengan nilai literal berbeda. Memeriksa tag mempersempit seluruh objeknya.

```typescript run
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "square"; side: number };

function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    case "square":
      return s.side ** 2;
  }
}

const shapes: Shape[] = [{ kind: "circle", radius: 1 }, { kind: "rect", width: 2, height: 3 }, { kind: "square", side: 4 }];
for (const s of shapes) console.log(s.kind, area(s).toFixed(2));
```
```output
circle 3.14
rect 6.00
square 16.00
```

Fungsinya tidak butuh `return` di akhir: pemeriksa melihat bahwa `switch` mencakup setiap `kind`. Di dalam `case "circle"` hanya `radius` yang tersedia; `s.width` di sana akan menjadi error.

## Kelengkapan dengan never

Ketika anggota baru ditambahkan ke union nanti, kamu ingin setiap `switch` yang menanganinya protes. Memberikan nilai sisa ke `never` melakukan hal itu: jika ada case yang terlewat, nilai sisanya bukan `never` dan kodenya berhenti terkompilasi.

```typescript run
type Status = "draft" | "published" | "archived";

function label(status: Status): string {
  switch (status) {
    case "draft":
      return "Draft";
    case "published":
      return "Live";
    default: {
      const unhandled: never = status;
      return unhandled;
    }
  }
}
console.log(label("draft"));
```
```output
main.ts:10:13 - error TS2322: Type '"archived"' is not assignable to type 'never'.
```

Error-nya menyebut case yang terlewat, `"archived"`. Tambahkan `case "archived": return "Archived";` dan kodenya terkompilasi.

## switch dengan rentang

`switch` membandingkan dengan `===`, jadi cocok untuk nilai tetap. Untuk rentang, pakai `if`/`else if`, atau idiom `switch (true)`, yang juga dipersempit oleh TypeScript.

```typescript run
function bmiClass(bmi: number): string {
  switch (true) {
    case bmi < 18.5: return "underweight";
    case bmi < 25: return "normal";
    case bmi < 30: return "overweight";
    default: return "obese";
  }
}
console.log([17.2, 22, 27.5, 31].map(bmiClass));
```
```output
[ 'underweight', 'normal', 'overweight', 'obese' ]
```

<!-- quiz -->
1. Setelah `if (typeof x === "number") return;`, apa yang tersisa dari `x: string | number`?
   - [ ] `string | number`
   - [x] `string`
   - [ ] `never`
   > Kasus number sudah return, jadi hanya string yang tersisa.
2. Apa yang membuat sebuah union "discriminated"?
   - [x] Setiap anggota punya properti yang sama dengan nilai literal berbeda
   - [ ] Punya lebih dari dua anggota
   - [ ] Memakai class
   > Memeriksa tag itu mempersempit objeknya.
3. Mengapa memberikan nilai sisa ke `never` di cabang `default`?
   - [ ] Agar lebih cepat
   - [x] Agar case yang terlupa menjadi error kompilasi
   - [ ] Diwajibkan oleh `switch`
   > Hanya sisa yang kosong yang cocok dengan `never`.
4. Pemeriksaan mana yang mempersempit union objek berdasarkan nama properti?
   - [x] `"radius" in s`
   - [ ] `typeof s === "radius"`
   - [ ] `s instanceof radius`
   > `in` memeriksa apakah propertinya ada.
<!-- /quiz -->
