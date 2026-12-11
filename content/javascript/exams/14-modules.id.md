---
title: Ujian: Modul dan package
---

<!-- quiz -->
1. Bagaimana meng-import export bernama `circleArea` dari `./shapes.js`?
   - [ ] `import circleArea from "./shapes.js"`
   - [x] `import { circleArea } from "./shapes.js"`
   - [ ] `require circleArea`
   > Export bernama memakai kurung kurawal; tanpa kurung kurawal kamu mendapat export default.
2. Awalan apa yang menandai modul bawaan Node.js?
   - [x] `node:`
   - [ ] `std:`
   - [ ] `@node/`
   > Misalnya `import { readFile } from "node:fs/promises"`.
3. Apa yang dikembalikan `import()`?
   - [x] Promise berisi modul
   - [ ] Objek modul secara langsung
   - [ ] String
   > Import dinamis memuat sesuai kebutuhan dan harus di-await.
4. Fitur bawaan mana yang mengurai URL dan query string-nya?
   - [x] `URL` dengan `searchParams`
   - [ ] `JSON.parse`
   - [ ] Hanya `String.split`
   > Class `URL` standar di browser dan Node.js.
<!-- /quiz -->

<!-- task -->
## Query string

Setiap baris input adalah sebuah URL. Dengan class bawaan `URL`, cetak nama host-nya, lalu setiap parameter query sebagai `nama=nilai` diurutkan menurut nama dan dipisah spasi (atau `-` jika tidak ada).

```text
input:  https://shop.example/search?q=tea&page=2      output: shop.example page=2 q=tea
```

```javascript starter
let line;
while ((line = prompt()) !== null) {
  const url = new URL(line);
  // tulis kodemu di sini
}
```

```javascript solution
let line;
while ((line = prompt()) !== null) {
  const url = new URL(line);
  const params = [...url.searchParams].sort((a, b) => a[0].localeCompare(b[0]));
  const query = params.map(([k, v]) => `${k}=${v}`).join(" ") || "-";
  console.log(url.hostname, query);
}
```

```tests
in:
https://shop.example/search?q=tea&page=2
out:
shop.example page=2 q=tea
---
in:
http://localhost:5173/
out:
localhost -
---
in:
https://a.b/c?x=1%202&lang=id
https://x.y/?z=
out:
a.b lang=id x=1 2
x.y z=
```

<!-- explain -->
**Teori.** Modul dan class bawaan membebaskanmu dari menulis parser: `URL` memecah URL menjadi bagian-bagian dan `searchParams` mendekode `%20` menjadi spasi. Menyebar `searchParams` memberi pasangan `[nama, nilai]`.

**Praktik.** Memecah dengan `?` dan `&` secara manual gagal pada karakter yang di-encode dan kasus tepian. `|| "-"` mengganti string kosong ketika tidak ada parameter.
<!-- /task -->

<!-- task -->
## Objek modul

Buat "modul" kecil berupa objek dengan keadaan privat memakai fungsi (IIFE) yang mengembalikan `{ add, total, count }`. `add(n)` menyimpan angka, `total()` mengembalikan jumlahnya, `count()` berapa yang sudah ditambahkan; tidak ada hal lain yang boleh terjangkau dari luar. Baca angka sampai input habis, tambahkan masing-masing, lalu cetak `count total`, dan cetak `typeof counter.items` untuk menunjukkan list-nya privat.

```javascript starter
const counter = (() => {
  // tulis kodemu di sini
  return {};
})();

let line;
while ((line = prompt()) !== null) counter.add(Number(line));
console.log(counter.count(), counter.total());
console.log(typeof counter.items);
```

```javascript solution
const counter = (() => {
  const items = [];
  const add = (n) => items.push(n);
  const total = () => items.reduce((a, b) => a + b, 0);
  const count = () => items.length;
  return { add, total, count };
})();

let line;
while ((line = prompt()) !== null) counter.add(Number(line));
console.log(counter.count(), counter.total());
console.log(typeof counter.items);
```

```tests
in:
1
2
3
out:
3 6
undefined
---
in:
10
out:
1 10
undefined
---
in:
-5
5
out:
2 0
undefined
```

<!-- explain -->
**Teori.** Sebelum ES module ada, "module pattern" memakai fungsi yang langsung dijalankan (IIFE) untuk membuat variabel privat dan hanya mengembalikan fungsi publiknya. ES module memberi privasi yang sama per file: apa pun yang tidak di-export tidak terlihat.

**Praktik.** Fungsi-fungsi yang dikembalikan adalah closure atas `items`, sehingga mereka berbagi `items` sementara kode luar tidak bisa menjangkaunya; `counter.items` bernilai `undefined`.
<!-- /task -->
