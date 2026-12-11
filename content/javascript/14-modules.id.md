---
title: Modul dan package
level: intermediate
minutes: 25
summary: ES module dengan import dan export, export bernama dibanding default, import dinamis, modul bawaan Node.js, dan memasang package dengan npm.
---

## Satu file, satu modul

ES module adalah file dengan scope sendiri: nama di dalamnya privat kecuali kamu meng-`export`-nya, dan file lain meng-`import` yang mereka butuhkan. Ini menjaga program besar tetap rapi dan menghindari nama yang bentrok.

```javascript
// shapes.js
export const PI = 3.14159;
export function circleArea(r) {
  return PI * r * r;
}
export default function square(side) {
  return side * side;
}
```

```javascript
// main.js
import square, { circleArea, PI as pi } from "./shapes.js";
import * as shapes from "./shapes.js";

console.log(square(3), circleArea(2).toFixed(2), pi);
console.log(Object.keys(shapes)); // [ 'PI', 'circleArea', 'default' ]
```

- **Export bernama** (`export function circleArea`) di-import dengan namanya di dalam kurung kurawal dan bisa diganti namanya dengan `as`.
- **Export default** di-import tanpa kurung kurawal dengan nama apa pun yang kamu pilih. Banyak tim hanya memakai export bernama, karena namanya tetap konsisten di semua file.
- `import * as shapes` memberi satu objek namespace berisi semua export.

Di browser, muat file utama dengan `<script type="module" src="main.js">`. Di Node.js, pakai ekstensi `.mjs` atau `"type": "module"` di `package.json`.

## Modul hanya berjalan sekali

Berapa pun file yang meng-import sebuah modul, kode tingkat atasnya berjalan **sekali** dan semua pengimpor berbagi nilai export yang sama. Karena itu modul adalah tempat alami untuk keadaan bersama, misalnya cache.

Halaman ini menjalankan satu file saja, tetapi `import()` (import dinamis) bisa memuat modul dari URL saat program berjalan, dan mengembalikan promise. Contoh berikut membuat modul kecil sebagai data URL untuk menunjukkan cara kerjanya.

```javascript run
const source = `
  console.log("module code runs");
  export const greet = (name) => "Hello, " + name;
  export default 42;
`;
const url = "data:text/javascript," + encodeURIComponent(source);
const mod = await import(url);
const again = await import(url);
console.log(mod.greet("Sari"), mod.default, mod === again);
```
```output
Hello, Sari 42 true
```

Pesannya hanya tercetak sekali dan kedua import mengembalikan objek modul yang sama. `await` di tingkat atas seperti ini bekerja di modul (dan di halaman ini).

## Modul bawaan di Node.js

Node.js menyertakan modul untuk file, path, proses, dan lainnya. Import dengan awalan `node:`.

```javascript
import { readFile } from "node:fs/promises";
import path from "node:path";
import { randomUUID } from "node:crypto";

const text = await readFile(path.join("data", "notes.txt"), "utf8");
console.log(text.length, randomUUID());
```

## Package dengan npm

Kode pihak ketiga berasal dari registry npm. `npm install` mencatat dependensi di `package.json` dan versi persisnya di `package-lock.json`; commit keduanya dan jangan pernah mengubah `node_modules` secara manual.

```text
npm init -y                 # create package.json
npm install date-fns        # a dependency
npm install -D vitest       # a development-only dependency
npm run test                # run a script from package.json
```

Pustaka standar browser dan Node.js sudah mencakup banyak hal (`Intl`, `URL`, `crypto.randomUUID`, `structuredClone`, `fetch`); periksa di sana sebelum menambah package.

```javascript run
const url = new URL("https://example.com/search?q=codepedia&page=2");
console.log(url.hostname, url.searchParams.get("q"), Number(url.searchParams.get("page")) + 1);
const copy = structuredClone({ when: new Date(0), tags: new Set(["a"]) });
console.log(copy.when.toISOString(), copy.tags.has("a"));
console.log(typeof crypto.randomUUID(), crypto.randomUUID().length);
```
```output
example.com codepedia 3
1970-01-01T00:00:00.000Z true
string 36
```

<!-- quiz -->
1. Bagaimana meng-import export default?
   - [ ] `import { default } from "./m.js"`
   - [x] `import namaApaSaja from "./m.js"`
   - [ ] `require.default("./m.js")`
   > Import default tidak memakai kurung kurawal dan boleh diberi nama apa pun.
2. Berapa kali kode tingkat atas sebuah modul berjalan ketika tiga file meng-import-nya?
   - [ ] Tiga
   - [x] Sekali
   - [ ] Tidak pernah
   > Modul dievaluasi sekali lalu disimpan; para pengimpor berbagi instance yang sama.
3. Apa yang dikembalikan `import("./m.js")`?
   - [ ] Objek modul secara langsung
   - [x] Promise berisi objek modul
   - [ ] Sebuah string
   > Import dinamis memuat sesuai kebutuhan dan di-await.
4. File mana yang mencatat versi persis package npm yang terpasang?
   - [ ] `package.json`
   - [x] `package-lock.json`
   - [ ] `node_modules/.versions`
   > `package.json` berisi rentang yang diizinkan; file lock mengunci versi persis agar instalasi bisa diulang.
<!-- /quiz -->
