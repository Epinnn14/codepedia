---
title: File dan format data
level: intermediate
minutes: 30
summary: JSON dengan parse dan stringify, membaca CSV dengan benar, teks sebagai Blob di browser, dan modul fs di Node.js.
---

## Tempat file berada

Halaman web tidak bisa membuka file di disk dengan sendirinya: pengguna memilih file (`<input type="file">`) atau menjatuhkannya, lalu halaman menerima objek `File`. Node.js, Deno, dan Bun membaca dan menulis file secara langsung dengan modul file system masing-masing. Di kedua tempat itu **format**-nya sama, dan itulah fokus pelajaran ini, dengan contoh yang bisa dijalankan untuk format-formatnya dan kode file Node.js ditampilkan berdampingan.

## JSON

`JSON.stringify` mengubah objek, array, string, angka, boolean, dan `null` menjadi teks; `JSON.parse` membacanya kembali. Argumen ketiga `stringify` mengatur indentasi output.

```javascript run
const settings = { tema: "gelap", ukuranFont: 14, terakhir: ["a.js", "b.js"], beta: false, token: null };
const text = JSON.stringify(settings, null, 2);
console.log(text);
const back = JSON.parse(text);
console.log(back.terakhir[1], back.beta === false);
console.log(JSON.stringify({ when: new Date(0), set: new Set([1]), skip: undefined, n: NaN }));
```
```output
{
  "tema": "gelap",
  "ukuranFont": 14,
  "terakhir": [
    "a.js",
    "b.js"
  ],
  "beta": false,
  "token": null
}
b.js true
{"when":"1970-01-01T00:00:00.000Z","set":{},"n":null}
```

JSON tidak punya tanggal, set, map, atau `undefined`: tanggal menjadi string ISO, `Set` menjadi `{}`, properti `undefined` hilang, dan `NaN` menjadi `null`. Konversi sendiri, atau berikan *replacer* ke `stringify` dan *reviver* ke `parse`.

```javascript run
const data = { name: "launch", at: new Date(Date.UTC(2026, 7, 17, 9, 0)), tags: new Set(["a", "b"]) };
const json = JSON.stringify(data, (key, value) => (value instanceof Set ? [...value] : value));
console.log(json);
const restored = JSON.parse(json, (key, value) => (key === "at" ? new Date(value) : key === "tags" ? new Set(value) : value));
console.log(restored.at.getUTCHours(), restored.tags.has("b"));
try {
  JSON.parse("{'single': 'quotes'}");
} catch (err) {
  console.log(err.name);
}
```
```output
{"name":"launch","at":"2026-08-17T09:00:00.000Z","tags":["a","b"]}
9 true
SyntaxError
```

## CSV

CSV tampak sederhana, tetapi sebuah nilai bisa berisi koma di dalam tanda kutip (`"Beras, 5 kg"`) dan tanda kutip ditulis dua kali (`""`). Memecah berdasarkan koma merusak baris seperti itu. Parser kecil yang membaca karakter demi karakter menangani aturannya; di proyek sungguhan pakai pustaka seperti `papaparse` atau `csv-parse` milik Node.

```javascript run
function parseCsvLine(line) {
  const fields = [];
  let field = "";
  let quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (quoted) {
      if (ch === '"' && line[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ",") { fields.push(field); field = ""; }
    else field += ch;
  }
  fields.push(field);
  return fields;
}
const csv = `barang,harga,jumlah
"Beras, 5 kg",72000,1
"Teh ""Emas""",4500,10`;
const [header, ...rows] = csv.split("\n").map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, r[i]])));
console.log(records);
console.log("split biasa:", csv.split("\n")[1].split(","));
console.log("total:", records.reduce((sum, r) => sum + Number(r.harga) * Number(r.jumlah), 0));
```
```output
[
  { barang: 'Beras, 5 kg', harga: '72000', jumlah: '1' },
  { barang: 'Teh "Emas"', harga: '4500', jumlah: '10' }
]
split biasa: [ '"Beras', ' 5 kg"', '72000', '1' ]
total: 117000
```

## Teks sebagai file di browser

`Blob` adalah data mirip file di memori; `File` (yang diberikan `<input type="file">`) adalah `Blob` yang punya nama. Keduanya punya `text()`, `arrayBuffer()`, dan `size`. Agar pengguna bisa mengunduh teks yang kamu buat, buat sebuah `Blob` lalu tautkan ke `URL.createObjectURL(blob)`.

```javascript run
const file = new File(["first line\nsecond line\nCafé ☕\n"], "notes.txt", { type: "text/plain" });
console.log(file.name, file.size, "bytes", file.type);
const text = await file.text();
const lines = text.trimEnd().split("\n");
console.log(lines.length, "lines, longest:", lines.reduce((a, b) => (b.length > a.length ? b : a)));
const bytes = new Uint8Array(await file.arrayBuffer());
console.log(bytes.slice(-7));
```
```output
notes.txt 33 bytes text/plain
3 lines, longest: second line
Uint8Array(7) [
  195, 169,  32,
  226, 152, 149,
   10
]
```

`size` dihitung dalam **byte** UTF-8, jadi `é` dan `☕` terhitung 2 dan 3 byte.

## File di Node.js

Modul `fs/promises` membaca dan menulis seluruh file; stream (`fs.createReadStream` dengan `readline`) memproses file besar baris demi baris tanpa memuat semuanya ke memori.

```javascript
import { readFile, writeFile, appendFile } from "node:fs/promises";
import { createReadStream } from "node:fs";
import * as readline from "node:readline";

await writeFile("diary.txt", "Monday: started JavaScript\n", "utf8");
await appendFile("diary.txt", "Tuesday: wrote a loop\n", "utf8");
console.log(await readFile("diary.txt", "utf8"));

try {
  await readFile("missing.txt", "utf8");
} catch (err) {
  if (err.code === "ENOENT") console.log("no such file, starting empty");
  else throw err;
}

const rl = readline.createInterface({ input: createReadStream("big.log") });
let errors = 0;
for await (const line of rl) if (line.includes("ERROR")) errors++;
console.log(errors);
```

<!-- quiz -->
1. Apa hasil `JSON.stringify({ a: undefined, b: 1 })`?
   - [ ] `{"a":undefined,"b":1}`
   - [x] `{"b":1}`
   - [ ] `{"a":null,"b":1}`
   > JSON tidak punya `undefined`; properti seperti itu dihilangkan.
2. Mengapa tidak mengurai CSV dengan `line.split(",")`?
   - [x] Nilai bertanda kutip bisa berisi koma
   - [ ] `split` lambat
   - [ ] CSV memakai tab
   > Aturan tanda kutip butuh parser sungguhan.
3. Bagaimana halaman web mendapatkan file dari disk pengguna?
   - [ ] `fs.readFile`
   - [x] Pengguna memilih atau menjatuhkannya dan halaman menerima `File`
   - [ ] Path apa pun bisa dibuka
   > Browser mengurung halaman; hanya file yang diserahkan pengguna yang bisa dibaca.
4. Apa arti `err.code === "ENOENT"` di Node.js?
   - [ ] Akses ditolak
   - [x] File atau direktori tidak ada
   - [ ] Disk penuh
   > Periksa kodenya untuk menangani file yang tidak ada dan lempar ulang yang lain.
<!-- /quiz -->
