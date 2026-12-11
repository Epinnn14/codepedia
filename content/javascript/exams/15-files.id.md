---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Apa hasil `JSON.stringify({ d: new Date(0) })` untuk `d`?
   - [ ] Objek tanggal
   - [x] String tanggal ISO
   - [ ] `{}`
   > Tanggal punya method `toJSON`; ubah kembali sendiri atau dengan reviver.
2. Bagaimana halaman web membaca file dari komputer pengguna?
   - [x] Lewat `File` yang dipilih atau dijatuhkan pengguna, dengan `await file.text()`
   - [ ] `fs.readFileSync("C:/...")`
   - [ ] `fetch("file:///...")`
   > Halaman dikurung; hanya file yang diserahkan pengguna yang bisa dibaca.
3. Modul Node.js mana yang membaca dan menulis file dengan promise?
   - [x] `node:fs/promises`
   - [ ] `node:path`
   - [ ] `node:url`
   > `readFile`, `writeFile`, dan `appendFile` mengembalikan promise.
4. Berapa `new Blob(["é"]).size`?
   - [ ] 1
   - [x] 2
   - [ ] 0
   > Ukuran Blob menghitung byte UTF-8, dan `é` butuh dua.
<!-- /quiz -->

<!-- task -->
## CSV ke JSON

Inputnya tabel CSV dengan header `name,city,score`; nilai bisa bertanda kutip dan berisi koma. Cetak satu array JSON dengan satu objek per baris dan `score` sebagai angka, memakai `JSON.stringify` dengan pengaturan bawaan.

```javascript starter
function parseCsvLine(line) {
  // tulis kodemu di sini
  return line.split(",");
}

const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const [header, ...rows] = lines.map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
console.log(JSON.stringify(records));
```

```javascript solution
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

const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const [header, ...rows] = lines.map(parseCsvLine);
const records = rows.map((r) => Object.fromEntries(header.map((h, i) => [h, h === "score" ? Number(r[i]) : r[i]])));
console.log(JSON.stringify(records));
```

```tests
in:
name,city,score
Ana,Bandung,90
out:
[{"name":"Ana","city":"Bandung","score":90}]
---
in:
name,city,score
"Lee, Jr.",Medan,75
Budi,"Jakarta, Pusat",80
out:
[{"name":"Lee, Jr.","city":"Medan","score":75},{"name":"Budi","city":"Jakarta, Pusat","score":80}]
---
in:
name,city,score
out:
[]
```

<!-- explain -->
**Teori.** Field CSV bertanda kutip bisa berisi koma dan tanda kutip ganda, jadi parser harus melacak apakah ia berada di dalam tanda kutip. `JSON.stringify` menulis angka tanpa tanda kutip hanya jika nilainya memang angka di JavaScript.

**Praktik.** Baca satu karakter setiap kali, sambil mengubah flag `quoted`; `""` di dalam tanda kutip berarti satu tanda kutip. Ubah `score` dengan `Number` saat menyusun setiap objek. `Object.fromEntries` memasangkan nama header dengan nilainya.
<!-- /task -->

<!-- task -->
## Statistik teks

Baca teks sampai input habis lalu masukkan ke `Blob` (baris digabung dengan `\n` ditambah `\n` di akhir). Cetak jumlah baris, jumlah baris yang tidak kosong, baris terpanjang (yang pertama jika seri), dan ukurannya dalam byte dari `blob.size`.

```javascript starter
const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const blob = new Blob([lines.join("\n") + "\n"]);
// tulis kodemu di sini
```

```javascript solution
const lines = [];
let line;
while ((line = prompt()) !== null) lines.push(line);
const blob = new Blob([lines.join("\n") + "\n"]);
const text = await blob.text();
const back = text.split("\n").slice(0, -1);
console.log(back.length);
console.log(back.filter((l) => l.trim() !== "").length);
console.log(back.reduce((a, b) => (b.length > a.length ? b : a), ""));
console.log(blob.size);
```

```tests
in:
first

the longest line
end
out:
4
3
the longest line
28
---
in:
only
out:
1
1
only
5
---
in:
Café crème
out:
1
1
Café crème
13
```

<!-- explain -->
**Teori.** `Blob` menyimpan byte mirip file di memori; `await blob.text()` mendekodenya sebagai UTF-8. `size` menghitung **byte**, jadi huruf beraksen terhitung dua kali.

**Praktik.** Memecah teks yang diakhiri `\n` menyisakan item kosong di akhir; buang dengan `slice(0, -1)`. `reduce` dengan `>` yang ketat mempertahankan baris terpanjang yang pertama.
<!-- /task -->
