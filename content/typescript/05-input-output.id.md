---
title: Input dan output
level: beginner
minutes: 20
summary: Mencetak dengan console.log, memformat angka, membaca baris dengan prompt() dan menangani string | null, serta mengurai input dengan aman.
---

## Output

`console.log` mencetak argumennya dipisah spasi; objek dan array ditampilkan seperti cara Node.js menampilkannya. `console.error` menulis ke aliran error. Untuk tata letak yang persis, bangun string-nya sendiri dengan template literal, `padStart`/`padEnd`, dan `toFixed`.

```typescript run
const items: [string, number][] = [["Coffee", 18_000], ["Croissant", 22_500], ["Water", 5_000]];
for (const [name, price] of items) {
  console.log(`${name.padEnd(10)}${price.toLocaleString("id-ID").padStart(8)}`);
}
const total = items.reduce((sum, [, price]) => sum + price, 0);
console.log("-".repeat(18));
console.log(`${"Total".padEnd(10)}${total.toLocaleString("id-ID").padStart(8)}`);
console.log({ total, count: items.length });
```
```output
Coffee      18.000
Croissant   22.500
Water        5.000
------------------
Total       45.500
{ total: 45500, count: 3 }
```

`toLocaleString("id-ID")` mengelompokkan ribuan dengan titik, cara Indonesia; `"en-US"` memakai koma. `Intl.NumberFormat` melakukan hal yang sama dengan lebih banyak pilihan, seperti mata uang.

## Membaca input

Di halaman ini `prompt()` membaca baris berikutnya dari input program (kotak di bawah editor), dan mengembalikan `null` ketika tidak ada baris lagi. Tipenya `string | null`, sehingga TypeScript memaksamu menangani kasus `null` sebelum memakai teksnya.

```typescript run stdin="Sari\n"
const name = prompt("Your name?");
console.log(name.toUpperCase());
```
```output
main.ts:2:13 - error TS18047: 'name' is possibly 'null'.
```

```typescript run stdin="Sari\n24\n"
const name = prompt("Your name?") ?? "friend";
const ageText = prompt("Your age?") ?? "";
const age = Number(ageText);
if (Number.isNaN(age)) {
  console.log(`Hi ${name}, "${ageText}" is not a number`);
} else {
  console.log(`Hi ${name}, next year you will be ${age + 1}`);
}
```
```output
Your name?
Your age?
Hi Sari, next year you will be 25
```

Ketika sebuah pertanyaan dioper, `prompt` mencetaknya lebih dulu, seperti program terminal (jawabannya sendiri berasal dari kotak input, jadi tidak ikut tercetak). Di program sungguhan: browser juga punya `prompt()` (sebuah dialog), sementara Node.js membaca baris dengan modul `readline`, Deno juga menyediakan `prompt()`, dan Bun membaca `console` sebagai async iterator berisi baris.

## Membaca sampai input habis

`while ((line = prompt()) !== null)` membaca setiap baris. Di dalam loop `line` bertipe `string`, karena kondisinya sudah menyingkirkan `null`.

```typescript run stdin="4 8 15\n16 23\nforty-two 42\n"
let line: string | null;
let count = 0;
let sum = 0;
while ((line = prompt()) !== null) {
  for (const word of line.split(" ")) {
    const n = Number(word);
    if (word !== "" && !Number.isNaN(n)) {
      sum += n;
      count++;
    }
  }
}
console.log(`${count} numbers, sum ${sum}, average ${count ? (sum / count).toFixed(2) : "-"}`);
```
```output
6 numbers, sum 108, average 18.00
```

## Mengurai baris yang terstruktur

Memecah dan destructuring mengubah baris seperti `Sari 85 92` menjadi nilai-nilai bernama. Beri tipe pada hasilnya agar bagian program lainnya tahu apa yang sedang dikerjakan.

```typescript run stdin="Sari 85 92 78\n"
type Student = { name: string; scores: number[] };

function parseStudent(line: string): Student {
  const [name, ...rest] = line.trim().split(/\s+/);
  return { name, scores: rest.map(Number) };
}

const s = parseStudent(prompt() ?? "");
const avg = s.scores.reduce((a, b) => a + b, 0) / s.scores.length;
console.log(s);
console.log(`${s.name}: ${avg.toFixed(1)}`);
```
```output
{ name: 'Sari', scores: [ 85, 92, 78 ] }
Sari: 85.0
```

<!-- quiz -->
1. Tipe apa yang dikembalikan `prompt()` di halaman ini?
   - [ ] `string`
   - [x] `string | null`
   - [ ] `any`
   > Ia mengembalikan `null` ketika input tidak punya baris lagi.
2. Mengapa `prompt().toUpperCase()` gagal dikompilasi?
   - [ ] `toUpperCase` tidak ada
   - [x] Nilainya mungkin `null`
   - [ ] `prompt` butuh argumen
   > Tangani `null` lebih dulu, misalnya dengan `?? ""`.
3. Apa hasil `(1234.5).toLocaleString("id-ID")`?
   - [ ] `1,234.5`
   - [x] `1.234,5`
   - [ ] `1234.5`
   > Bahasa Indonesia memakai titik untuk ribuan dan koma untuk desimal.
4. Di dalam `while ((line = prompt()) !== null) { … }`, apa tipe `line`?
   - [ ] `string | null`
   - [x] `string`
   - [ ] `unknown`
   > Kondisinya mempersempit dengan menyingkirkan `null`.
<!-- /quiz -->
