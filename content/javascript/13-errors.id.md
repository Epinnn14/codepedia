---
title: Error dan exception
level: intermediate
minutes: 30
summary: throw dan try/catch/finally, jenis-jenis error bawaan, class error buatan sendiri, penyebab error, dan error di kode asinkron.
---

## Error merambat ke atas call stack

`throw` menghentikan fungsi yang sedang berjalan dan error-nya merambat ke para pemanggil sampai ada `try`/`catch` yang menanganinya. Jika tidak ada, program berakhir dengan error dan lokasinya.

<!-- diagram: exception-flow -->

```javascript run
function parseAge(text) {
  const n = Number(text);
  if (!Number.isInteger(n) || n < 0) {
    throw new RangeError(`umur tidak valid: "${text}"`);
  }
  return n;
}
for (const input of ["17", "abc", "-3", "42"]) {
  try {
    console.log("umur", parseAge(input));
  } catch (err) {
    console.log(`${err.name}: ${err.message}`);
  } finally {
    console.log("  diperiksa", input);
  }
}
```
```output
umur 17
  diperiksa 17
RangeError: umur tidak valid: "abc"
  diperiksa abc
RangeError: umur tidak valid: "-3"
  diperiksa -3
umur 42
  diperiksa 42
```

`finally` selalu berjalan, ada error atau tidak; tempat untuk beres-beres. Kamu bisa melempar nilai apa pun, tetapi selalu lempar `Error` (atau subclass-nya): ia merekam stack trace dan sebuah `name`.

## Jenis-jenis bawaan

| Error | Penyebab umum |
| --- | --- |
| `TypeError` | memanggil sesuatu yang bukan fungsi, membaca properti dari `undefined` |
| `ReferenceError` | memakai nama yang tidak ada |
| `RangeError` | angka di luar rentang yang diizinkan |
| `SyntaxError` | kode tidak valid, atau `JSON.parse` pada teks yang salah |

Berbeda dengan banyak bahasa, aritmetika tidak pernah melempar error: `1 / 0` adalah `Infinity` dan `Number("x")` adalah `NaN`. Periksa nilai-nilai itu sendiri.

```javascript run
const attempts = [
  () => null.length,
  () => undefinedFunction(),
  () => JSON.parse("{bad json}"),
  () => new Array(-1),
  () => 1 / 0,
];
for (const attempt of attempts) {
  try {
    console.log("result:", attempt());
  } catch (err) {
    console.log(err.constructor.name, err instanceof TypeError);
  }
}
```
```output
TypeError true
ReferenceError false
SyntaxError false
RangeError false
result: Infinity
```

## Class error buatan sendiri

Turunkan dari `Error` untuk error yang menjadi bagian dari programmu, sehingga pemanggil bisa menangkap tepat error itu dengan `instanceof`. Opsi `cause` menghubungkan error tingkat rendah dengan error yang lebih jelas yang kamu lempar.

```javascript run
class ShopError extends Error {
  constructor(message, options) {
    super(message, options);
    this.name = this.constructor.name;
  }
}
class OutOfStock extends ShopError {}

const stock = { tea: 0, coffee: 3 };
function buy(item) {
  if (!(item in stock)) throw new ShopError(`unknown item ${item}`);
  if (stock[item] === 0) throw new OutOfStock(`${item} is out of stock`);
  stock[item]--;
  return `bought ${item}`;
}
for (const item of ["coffee", "tea", "juice"]) {
  try {
    console.log(buy(item));
  } catch (err) {
    if (err instanceof OutOfStock) console.log("sorry,", err.message);
    else if (err instanceof ShopError) console.log("error:", err.name, err.message);
    else throw err;
  }
}
function loadSettings(text) {
  try {
    return JSON.parse(text);
  } catch (err) {
    throw new ShopError("settings are broken", { cause: err });
  }
}
try {
  loadSettings("{oops");
} catch (err) {
  console.log(err.message, "<-", err.cause.name);
}
```
```output
bought coffee
sorry, tea is out of stock
error: ShopError unknown item juice
settings are broken <- SyntaxError
```

Lempar ulang error yang tidak kamu ketahui cara menanganinya (`else throw err`), agar bug sungguhan tidak tertelan.

## Error di kode asinkron

Error di dalam fungsi `async` membuat promise-nya ditolak (rejected). Tangkap dengan `try`/`catch` di sekitar `await`, atau dengan `.catch()` pada promise. Penolakan yang tidak ditangani siapa pun dilaporkan sebagai error, sama seperti exception yang tidak tertangkap.

```javascript run
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function fetchUser(id) {
  await wait(10);
  if (id < 0) throw new Error(`no user ${id}`);
  return { id, name: "Ana" };
}
async function main() {
  try {
    console.log(await fetchUser(1));
    console.log(await fetchUser(-1));
  } catch (err) {
    console.log("caught:", err.message);
  }
  fetchUser(-2).catch((err) => console.log("caught with .catch:", err.message));
}
main();
```
```output
{ id: 1, name: 'Ana' }
caught: no user -1
caught with .catch: no user -2
```

<!-- quiz -->
1. Apa yang dilakukan `1 / 0` di JavaScript?
   - [ ] Melempar `RangeError`
   - [x] Menghasilkan `Infinity`
   - [ ] Menghasilkan `0`
   > Aritmetika tidak melempar error; periksa `Infinity` dan `NaN` sendiri.
2. Kapan `finally` berjalan?
   - [ ] Hanya setelah error
   - [ ] Hanya tanpa error
   - [x] Selalu
   > Pakai untuk beres-beres yang harus terjadi dalam keadaan apa pun.
3. Mengapa mengatur `this.name` di class error buatan sendiri?
   - [x] Agar pesan dan stack trace menampilkan jenis yang benar
   - [ ] Wajib untuk `instanceof`
   - [ ] Agar menjadi privat
   > Jika tidak, `err.name` tetap `"Error"`. `instanceof` bekerja dalam keadaan apa pun.
4. Bagaimana menangkap error dari `await somePromise`?
   - [ ] Tidak bisa
   - [x] Bungkus dengan `try`/`catch` di dalam fungsi async
   - [ ] Hanya dengan `finally`
   > `await` mengubah penolakan menjadi error yang dilempar di baris itu.
<!-- /quiz -->
