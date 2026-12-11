---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Setelah `if (x === null) return;` dengan `x: string | null`, apa `x`?
   - [ ] `string | null`
   - [x] `string`
   - [ ] `null`
   > Cabang null sudah return.
2. Apa peran properti `kind` di `{ kind: "circle"; r: number } | { kind: "square"; side: number }`?
   - [ ] Komentar
   - [x] Diskriminan yang mempersempit union
   - [ ] Method
   > Memeriksanya memberi tahu pemeriksa anggota mana yang kamu pegang.
3. Apa yang terjadi ketika sebuah `switch` melupakan satu case dan `default` memberikan nilai ke `never`?
   - [ ] Berjalan normal
   - [x] Error kompilasi menyebut case yang terlewat
   - [ ] Melempar error saat berjalan
   > Itu pemeriksaan kelengkapan.
<!-- /quiz -->

<!-- task -->
## Harga tiket

Setiap baris berisi `umur hari` dengan hari `weekday` atau `weekend`. Harga: di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000. Di akhir pekan tambahkan 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` untuk umur yang bukan bilangan bulat 0 sampai 130 atau hari yang tidak dikenal.

```typescript starter
type Day = "weekday" | "weekend";

function price(age: number, day: Day): number {
  // tulis kodemu di sini
  return 0;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [ageText, day] = line.split(" ");
  const age = Number(ageText);
  if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
  else console.log(price(age, day));
}
```

```typescript solution
type Day = "weekday" | "weekend";

function price(age: number, day: Day): number {
  let base: number;
  if (age < 3) return 0;
  else if (age <= 12) base = 20000;
  else if (age >= 60) base = 25000;
  else base = 40000;
  return day === "weekend" ? base + 10000 : base;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [ageText, day] = line.split(" ");
  const age = Number(ageText);
  if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
  else console.log(price(age, day));
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
7.5 weekday
out:
invalid
invalid
invalid
```

<!-- explain -->
**Teori.** Pemeriksaan di loop utama mempersempit `day` dari `string` menjadi `"weekday" | "weekend"`, itulah sebabnya ia bisa dioper ke `price` tanpa cast.

**Praktik.** Urutkan kondisinya agar setiap rentang diputuskan sekali: gratis lebih dulu (return lebih awal), lalu anak-anak, lalu lansia, lalu yang lainnya. Terapkan biaya tambahan akhir pekan di satu tempat di akhir.
<!-- /task -->

<!-- task -->
## Bangun datar

Setiap baris menggambarkan bangun datar: `circle r`, `rect w h`, atau `triangle b h`. Urai menjadi discriminated union `Shape` lalu cetak luasnya dengan 2 desimal memakai `switch` pada `kind`. Untuk lainnya cetak `unknown shape`.

```typescript starter
type Shape =
  | { kind: "circle"; r: number }
  | { kind: "rect"; w: number; h: number }
  | { kind: "triangle"; b: number; h: number };

function parse(line: string): Shape | null {
  const [kind, x, y] = line.split(" ");
  // tulis kodemu di sini
  return null;
}

function area(s: Shape): number {
  // tulis kodemu di sini
  return 0;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const s = parse(line);
  console.log(s ? area(s).toFixed(2) : "unknown shape");
}
```

```typescript solution
type Shape =
  | { kind: "circle"; r: number }
  | { kind: "rect"; w: number; h: number }
  | { kind: "triangle"; b: number; h: number };

function parse(line: string): Shape | null {
  const [kind, x, y] = line.split(" ");
  if (kind === "circle") return { kind, r: Number(x) };
  if (kind === "rect") return { kind, w: Number(x), h: Number(y) };
  if (kind === "triangle") return { kind, b: Number(x), h: Number(y) };
  return null;
}

function area(s: Shape): number {
  switch (s.kind) {
    case "circle": return Math.PI * s.r ** 2;
    case "rect": return s.w * s.h;
    case "triangle": return (s.b * s.h) / 2;
  }
}

let line: string | null;
while ((line = prompt()) !== null) {
  const s = parse(line);
  console.log(s ? area(s).toFixed(2) : "unknown shape");
}
```

```tests
in:
circle 1
out:
3.14
---
in:
rect 2 3
triangle 4 5
out:
6.00
10.00
---
in:
hexagon 2
circle 2
out:
unknown shape
12.57
```

<!-- explain -->
**Teori.** Di setiap `case`, pemeriksa tahu persis anggota mana `s` itu, sehingga `s.r` hanya diizinkan untuk lingkaran. Karena setiap `kind` ditangani, fungsinya tidak butuh `return` di akhir.

**Praktik.** Di `parse`, membandingkan `kind` dengan literal mempersempitnya, sehingga `{ kind, r }` punya tipe literal yang dibutuhkan union. Mengembalikan `Shape | null` memaksa pemanggil menangani input yang tidak dikenal.
<!-- /task -->
