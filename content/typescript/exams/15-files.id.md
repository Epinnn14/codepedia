---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Modul mana yang membaca file di Node.js dengan promise?
   - [x] `node:fs/promises`
   - [ ] `node:path`
   - [ ] `fetch`
   > `readFile(path, "utf8")` mengembalikan `Promise<string>`.
2. Apa yang dilakukan type guard `function isUser(v: unknown): v is User` ketika mengembalikan true?
   - [ ] Mengonversi v
   - [x] Mempersempit v menjadi `User` bagi pemeriksa
   - [ ] Melempar error
   > Tidak ada yang berubah saat berjalan.
3. Apa hasil `JSON.stringify({ a: undefined, b: 1 })`?
   - [ ] `{"a":null,"b":1}`
   - [x] `{"b":1}`
   - [ ] `{"a":undefined,"b":1}`
   > Properti `undefined` dibuang.
<!-- /quiz -->

<!-- task -->
## Memvalidasi record JSON

Input berupa satu array JSON. Simpan elemen yang berupa objek dengan `name` bertipe string dan `score` bertipe angka antara 0 dan 100, lalu cetak `<name>: <score>` untuk masing-masing; kemudian `<k> valid, <r> rejected`. Jika input bukan JSON yang sah atau bukan array, cetak `invalid input`.

```typescript starter
interface Entry {
  name: string;
  score: number;
}

function isEntry(v: unknown): v is Entry {
  // tulis kodemu di sini
  return false;
}

const text = prompt() ?? "";
```

```typescript solution
interface Entry {
  name: string;
  score: number;
}

function isEntry(v: unknown): v is Entry {
  if (typeof v !== "object" || v === null) return false;
  const o = v as Record<string, unknown>;
  return typeof o.name === "string" && typeof o.score === "number" && o.score >= 0 && o.score <= 100;
}

const text = prompt() ?? "";
let data: unknown;
try {
  data = JSON.parse(text);
} catch {
  data = null;
}
if (!Array.isArray(data)) {
  console.log("invalid input");
} else {
  const valid = data.filter(isEntry);
  for (const e of valid) console.log(`${e.name}: ${e.score}`);
  console.log(`${valid.length} valid, ${data.length - valid.length} rejected`);
}
```

```tests
in:
[{"name":"Ana","score":90},{"name":"Budi","score":"80"},{"name":"Cici","score":101}]
out:
Ana: 90
1 valid, 2 rejected
---
in:
{"name":"Ana"}
out:
invalid input
---
in:
[1, null, {"name":"X","score":0}]
out:
X: 0
1 valid, 2 rejected
```

<!-- explain -->
**Teori.** JSON hasil urai bertipe `unknown` sampai terbukti sebaliknya. Type guard menggabungkan pemeriksaan saat berjalan dengan janji saat kompilasi: setelah `filter(isEntry)`, array-nya bertipe `Entry[]`.

**Praktik.** Tangkap error penguraian secara terpisah dari validasi; `catch` tanpa variabel diizinkan ketika kamu tidak butuh error-nya. Hitung yang ditolak sebagai selisih panjangnya.
<!-- /task -->

<!-- task -->
## Total CSV

Input berupa CSV dengan header `item,qty,price`. Urai setiap baris menjadi `{ item: string; qty: number; price: number }`, lewati baris dengan jumlah field yang salah atau nilai yang bukan angka (cetak `skip line <n>` dengan nomor baris di input, mulai 1). Lalu cetak satu objek JSON per baris berisi `item` dan `total`, diurutkan menurut total dari tinggi ke rendah.

```typescript starter
type Row = { item: string; qty: number; price: number };
const rows: Row[] = [];
prompt(); // header
let n = 1;
let line: string | null;
while ((line = prompt()) !== null) {
  n++;
  // tulis kodemu di sini
}
```

```typescript solution
type Row = { item: string; qty: number; price: number };
const rows: Row[] = [];
prompt(); // header
let n = 1;
let line: string | null;
while ((line = prompt()) !== null) {
  n++;
  const fields = line.split(",");
  const [item, qty, price] = [fields[0], Number(fields[1]), Number(fields[2])];
  if (fields.length !== 3 || Number.isNaN(qty) || Number.isNaN(price)) {
    console.log(`skip line ${n}`);
    continue;
  }
  rows.push({ item, qty, price });
}
const totals = rows.map((r) => ({ item: r.item, total: r.qty * r.price })).toSorted((a, b) => b.total - a.total);
for (const t of totals) console.log(JSON.stringify(t));
```

```tests
in:
item,qty,price
tea,2,5000
cake,1,18000
out:
{"item":"cake","total":18000}
{"item":"tea","total":10000}
---
in:
item,qty,price
rice,x,12000
milk,1
salt,3,1000
out:
skip line 2
skip line 3
{"item":"salt","total":3000}
---
in:
item,qty,price
out:

```

<!-- explain -->
**Teori.** Memberi tipe `Row` pada setiap baris membuat bagian program lainnya memercayai field-nya; loop penguraian adalah satu-satunya tempat yang wajib memeriksa. `Number` mengembalikan `NaN` untuk teks yang salah.

**Praktik.** Simpan penghitung baris yang ikut menghitung header, agar nomor yang dilaporkan sesuai dengan yang dilihat orang di file. `JSON.stringify` dari objek kecil mencetaknya dalam satu baris.
<!-- /task -->
