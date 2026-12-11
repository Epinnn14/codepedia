---
title: File dan format data
level: intermediate
minutes: 25
summary: Membaca dan menulis file dengan Node.js, mengapa JSON hasil urai bertipe unknown, memvalidasi data dengan type guard, dan CSV menjadi record bertipe.
---

## File di Node.js

Bahasanya sendiri tidak punya API file; runtime yang menyediakannya. Di Node.js, `node:fs/promises` membaca dan menulis file secara asinkron. Halaman ini berjalan di browser, yang tidak bisa menyentuh disk-mu, jadi potongan kode file hanya untuk dibaca; pengolahan data sesudahnya berjalan di sini.

```typescript
import { readFile, writeFile, appendFile } from "node:fs/promises";

await writeFile("notes.txt", "first line\nsecond line\n", "utf8");
await appendFile("notes.txt", "third line\n", "utf8");

const text: string = await readFile("notes.txt", "utf8");
for (const line of text.split("\n").filter(Boolean)) console.log(line);

try {
  await readFile("missing.txt", "utf8");
} catch (e) {
  if (e instanceof Error && "code" in e && e.code === "ENOENT") console.log("no such file");
  else throw e;
}
```

## JSON bertipe unknown sampai diperiksa

`JSON.parse` mengembalikan `any`, yang diam-diam memercayai apa pun isi file-nya. Berikan ke `unknown` saja dan periksa bentuknya sebelum dipakai. **Type guard** adalah fungsi yang mengembalikan `value is T`: ketika ia mengembalikan true, pemeriksa memperlakukan nilainya sebagai `T`.

```typescript run
interface Book {
  title: string;
  year: number;
  tags: string[];
}

function isBook(v: unknown): v is Book {
  if (typeof v !== "object" || v === null) return false;
  const b = v as Record<string, unknown>;
  return typeof b.title === "string" && typeof b.year === "number" &&
    Array.isArray(b.tags) && b.tags.every((t) => typeof t === "string");
}

const text = '[{"title":"Laskar Pelangi","year":2005,"tags":["novel"]},{"title":"Bumi","year":"2014"}]';
const data: unknown = JSON.parse(text);
const books: Book[] = Array.isArray(data) ? data.filter(isBook) : [];
const rejected = Array.isArray(data) ? data.length - books.length : 0;
for (const b of books) console.log(`${b.title} (${b.year}) ${b.tags.join(", ")}`);
console.log(`${rejected} record(s) rejected`);
console.log(JSON.stringify(books, null, 2));
```
```output
Laskar Pelangi (2005) novel
1 record(s) rejected
[
  {
    "title": "Laskar Pelangi",
    "year": 2005,
    "tags": [
      "novel"
    ]
  }
]
```

Menulis guard dengan tangan jadi panjang. Pustaka seperti **Zod** atau **Valibot** memungkinkanmu menggambarkan bentuknya sekali lalu mendapatkan pemeriksaan sekaligus tipenya, misalnya `const Book = z.object({ title: z.string(), year: z.number() })` dan `type Book = z.infer<typeof Book>`.

## CSV menjadi record bertipe

CSV adalah teks dalam baris dan kolom. Untuk file sederhana (tanpa koma di dalam tanda kutip), pecah baris dan field-nya, lalu ubah setiap field ke tipe yang tepat. Validasi sambil jalan dan laporkan nomor baris dari baris yang salah.

```typescript run
type Row = { date: string; item: string; qty: number; price: number };

const csv = `date,item,qty,price
2026-08-01,tea,3,5000
2026-08-01,cake,1,18000
2026-08-02,tea,two,5000
2026-08-02,rice,2,12000`;

const [header, ...lines] = csv.split("\n");
console.log("columns:", header.split(","));
const rows: Row[] = [];
for (const [i, line] of lines.entries()) {
  const [date, item, qtyText, priceText] = line.split(",");
  const qty = Number(qtyText), price = Number(priceText);
  if (!Number.isInteger(qty) || !Number.isFinite(price)) {
    console.log(`line ${i + 2}: bad number in "${line}"`);
    continue;
  }
  rows.push({ date, item, qty, price });
}
const revenue = rows.reduce((sum, r) => sum + r.qty * r.price, 0);
console.log(rows.length, "rows, revenue", revenue.toLocaleString("id-ID"));
```
```output
columns: [ 'date', 'item', 'qty', 'price' ]
line 4: bad number in "2026-08-02,tea,two,5000"
3 rows, revenue 57.000
```

Untuk CSV sungguhan (field berkutip, koma di dalam nilai, akhir baris yang berbeda), pakai pustaka seperti `csv-parse` atau Papa Parse.

## Menulis JSON

`JSON.stringify(value, null, 2)` menghasilkan JSON yang mudah dibaca dengan indentasi dua spasi. Tanggal menjadi string ISO, properti `undefined` dibuang, dan Map serta Set menjadi `{}`, jadi konversi dulu.

```typescript run
const report = {
  created: new Date(Date.UTC(2026, 0, 2)),
  note: undefined,
  tags: new Set(["a", "b"]),
  totals: Object.fromEntries(new Map([["tea", 15000]])),
};
console.log(JSON.stringify(report));
console.log(JSON.stringify({ ...report, tags: [...report.tags] }, null, 2));
```
```output
{"created":"2026-01-02T00:00:00.000Z","tags":{},"totals":{"tea":15000}}
{
  "created": "2026-01-02T00:00:00.000Z",
  "tags": [
    "a",
    "b"
  ],
  "totals": {
    "tea": 15000
  }
}
```

<!-- quiz -->
1. Mengapa memberikan `JSON.parse(text)` ke `unknown`?
   - [x] `any` akan memercayai bentuk apa pun tanpa pemeriksaan
   - [ ] `JSON.parse` mewajibkannya
   - [ ] Mengurai lebih cepat
   > Lalu pemeriksa memaksamu memvalidasi.
2. Apa arti tipe kembali `v is Book`?
   - [ ] Fungsi mengembalikan Book
   - [x] Ketika ia mengembalikan true, `v` diperlakukan sebagai `Book`
   - [ ] Ia mengubah `v` menjadi Book
   > Itu adalah type guard.
3. Bisakah kode di halaman ini membaca file dari disk-mu?
   - [ ] Ya, dengan `node:fs`
   - [x] Tidak, kode berjalan di browser
   - [ ] Hanya file JSON
   > API file berasal dari runtime, seperti Node.js.
4. Apa yang dilakukan `JSON.stringify` terhadap `Set`?
   - [ ] Menulis array
   - [x] Menulis `{}`
   - [ ] Melempar error
   > Sebar dulu menjadi array.
<!-- /quiz -->
